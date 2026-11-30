"""Read-only MMV code-level audit. Never recalculate or save the input workbook."""
import argparse
from collections import defaultdict
from decimal import Decimal
import hashlib
import json
from pathlib import Path
import unicodedata

import openpyxl
from openpyxl.utils import get_column_letter


def norm(value):
    return ''.join(c for c in unicodedata.normalize('NFKD', str(value or '')).lower()
                   if c.isalnum() and not unicodedata.combining(c))


ALIASES = {
    'code': {'code', 'mahang', 'itemcode', 'materialcode'},
    'receipt': {'receipt', 'receive', 'received', 'nhap', 'slnhap'},
    'issue': {'issue', 'issued', 'xuat', 'slxuat'},
}


def find_header(ws):
    candidates = []
    for r, cells in enumerate(ws.iter_rows(min_row=1, max_row=min(ws.max_row, 30)), 1):
        found = defaultdict(list)
        for cell in cells:
            for key, aliases in ALIASES.items():
                if norm(cell.value) in aliases:
                    found[key].append(cell.column)
        if all(key in found for key in ALIASES):
            if any(len(found[key]) != 1 for key in ALIASES):
                raise ValueError(f'Ambiguous header at {ws.title}!{r}')
            candidates.append((r, {k: v[0] for k, v in found.items()}))
    if len(candidates) != 1:
        raise ValueError(f'{ws.title}: expected one Code/Receipt/Issue header; found {len(candidates)}. Inspect manually.')
    return candidates[0]


def collect(formulas, cached, sheet):
    ws, values = formulas[sheet], cached[sheet]
    header, columns = find_header(ws)
    groups, warnings = defaultdict(list), []
    for r, (row, cached_row) in enumerate(zip(ws.iter_rows(min_row=header + 1), values.iter_rows(min_row=header + 1)), header + 1):
        raw = cached_row[columns['code'] - 1].value
        code_formula = row[columns['code'] - 1].value
        if raw is None:
            if isinstance(code_formula, str) and code_formula.startswith('='):
                warnings.append({'cell': f'{sheet}!{get_column_letter(columns["code"])}{r}', 'reason': 'Missing cached code'})
            continue
        code = str(raw)  # Preserve exact source; do not silently merge whitespace/code variants.
        entry = {'row': r, 'code': code, 'source_code': raw}
        for key in ('receipt', 'issue'):
            cell = row[columns[key] - 1]
            value = cached_row[columns[key] - 1].value
            entry[key + '_formula'] = cell.value if cell.data_type == 'f' else None
            entry[key + '_cell'] = f'{sheet}!{get_column_letter(columns[key])}{r}'
            if cell.data_type == 'f' and value is None:
                entry[key] = None
                warnings.append({'cell': entry[key + '_cell'], 'reason': 'Missing cached formula result'})
            elif value is None:
                entry[key] = '0'
            elif isinstance(value, (int, float)) and not isinstance(value, bool):
                entry[key] = str(Decimal(str(value)))
            else:
                entry[key] = None
                warnings.append({'cell': entry[key + '_cell'], 'reason': 'Non-numeric quantity; excluded, not converted', 'value': value})
        groups[code].append(entry)
    return header, columns, groups, warnings


def total(rows, key):
    if any(row[key] is None for row in rows):
        return None
    return str(sum((Decimal(row[key]) for row in rows), Decimal(0)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('workbook', type=Path)
    parser.add_argument('--material', required=True)
    parser.add_argument('--movement', required=True)
    parser.add_argument('--json', required=True, type=Path)
    args = parser.parse_args()
    source, output = args.workbook.resolve(), args.json.resolve()
    if source == output or output.exists():
        parser.error('Output must be a NEW path, different from the source workbook.')
    before = hashlib.sha256(source.read_bytes()).hexdigest()
    formulas = openpyxl.load_workbook(source, data_only=False, read_only=True)
    cached = openpyxl.load_workbook(source, data_only=True, read_only=True)
    try:
        mh, mc, material, mw = collect(formulas, cached, args.material)
        jh, jc, movement, jw = collect(formulas, cached, args.movement)
        records = []
        for code in sorted(set(material) | set(movement)):
            mat, mov = material.get(code, []), movement.get(code, [])
            record = {'code': code, 'material': mat, 'movement': mov,
                      'orphan_movement_code': bool(mov and not mat), 'duplicate_material_code': len(mat) > 1}
            for key in ('receipt', 'issue'):
                a, b = total(mat, key), total(mov, key)
                record[key] = {'material': a, 'movement': b,
                               'delta_material_minus_movement': str(Decimal(a) - Decimal(b)) if a is not None and b is not None else None}
            records.append(record)
        normalized = defaultdict(set)
        for code in set(material) | set(movement):
            normalized[code.replace('\u00a0', ' ').strip()].add(code)
        report = {'source': str(source), 'source_sha256': before, 'sheet_names': formulas.sheetnames,
                  'scope': 'All code rows, ignoring display filters. Formula cached values may be stale; no recalculation performed. Mixed units are NOT physical totals.',
                  'headers': {args.material: {'row': mh, 'columns': mc}, args.movement: {'row': jh, 'columns': jc}},
                  'warnings': mw + jw,
                  'whitespace_candidates_not_merged': [sorted(v) for v in normalized.values() if len(v) > 1],
                  'records': records}
    finally:
        formulas.close()
        cached.close()
    if hashlib.sha256(source.read_bytes()).hexdigest() != before:
        raise RuntimeError('Source changed during reading; discard this audit and use a stable snapshot.')
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2, default=str), encoding='utf-8')
    differences = sum(any(r[k]['delta_material_minus_movement'] not in ('0', None) for k in ('receipt', 'issue')) for r in records)
    print(f'Read-only audit: {len(records)} codes; {differences} differing codes; {len(report["warnings"])} warnings. Source hash unchanged. Output: {output}')


if __name__ == '__main__':
    main()
