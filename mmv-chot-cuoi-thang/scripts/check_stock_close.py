"""Read-only QA of an MMV stock close. Requires openpyxl."""
import argparse
from collections import Counter, defaultdict, deque
from datetime import date
from decimal import Decimal
import json
import re
import sys

from openpyxl import load_workbook


def text(value):
    return str(value if value is not None else '').strip()


def normalized(value):
    return ' '.join(text(value).casefold().split())


def unit(value):
    value = normalized(value)
    return {'pcs': 'pc', 'piece': 'pc', 'mtr': 'm', 'meter': 'm'}.get(value, value)


def key(siv, job, code, uom, qty):
    return (text(siv), text(job).upper(), text(code).upper(), unit(uom), qty)


def date_key(value):
    if isinstance(value, date):
        return value.strftime('%d%m%y')
    digits = re.sub(r'\D', '', text(value))
    if len(digits) == 8:
        return digits[:4] + digits[-2:]
    return digits.zfill(6) if len(digits) == 5 else digits


def out_records(sheet, prefix):
    records, discrepancies = [], []
    voucher = None
    in_items = False
    for i, values in enumerate(sheet.iter_rows(values_only=True), 1):
        title = text(values[0])
        upper = title.upper()
        if upper.startswith('ISSUE VOUCHER'):
            m = re.search(r'\d{6,}(?:-\d+)*', title)
            voucher = {'siv': m.group() if m else '', 'job': '', 'date': '', 'vessel': ''}
            in_items = False
        if not voucher or not voucher['siv'].startswith(prefix):
            continue
        if 'XUẤT KHO SỐ' in upper:
            m = re.search(r'\d{6,}(?:-\d+)*', title)
            if m and m.group() != voucher['siv']:
                discrepancies.append([i, voucher['siv'], m.group()])
        if upper.startswith('DATE('):
            voucher['date'] = title.partition(':')[2].strip()
        if upper.startswith('VESSEL('):
            voucher['vessel'] = title.partition(':')[2].strip()
        if any('JOB NO.' in text(v).upper() for v in values[:8]):
            voucher['job'] = next((m.group() for v in values[:8] if (m := re.fullmatch(r'WO\d{2}-\d+(?:-[A-Z0-9]+)*', text(v), re.I))), '')
        if 'code' in normalized(values[1]) and 'description' in normalized(values[2]):
            in_items = True
            continue
        if in_items and any(term in ' '.join(text(v).upper() for v in values[:6]) for term in ('RECEIVED BY', 'STORE KEEPER', 'CHECKED BY')):
            in_items = False
        if in_items and all(text(values[c]) for c in (1, 2, 3)):
            records.append((i, key(voucher['siv'], voucher['job'], values[1], values[3], values[4]), dict(voucher), values[2]))
    return records, discrepancies


def sheet_by_title(book, title):
    return next(s for s in book.worksheets if s.title.strip().casefold() == title.casefold())


def active_rows(sheet):
    header = next(sheet.iter_rows(min_row=4, max_row=4, values_only=True))
    if tuple(normalized(v) for v in header[2:9]) != ('siv', 'date', 'code', 'description', 'unit', 'receipt', 'issue'):
        raise ValueError(f'{sheet.title}: expected MMV transaction columns C:I')
    if not normalized(header[9]).startswith('job') or not normalized(header[11]).startswith('rem'):
        raise ValueError(f'{sheet.title}: expected job in J and Remarks in L')
    return [(i, row) for i, row in enumerate(sheet.iter_rows(min_row=5, values_only=True), 5) if text(row[4])]


def canonical_row(row):
    return tuple(row)[:16] + (None,) * max(0, 16-len(row)) if len(row) <= 16 else tuple(row)


def aggregate(rows, column, errors):
    totals = defaultdict(Decimal)
    for i, row in rows:
        value = row[column]
        if value is None:
            continue
        if isinstance(value, (int, float)):
            totals[text(row[4]).upper()] += Decimal(str(value))
        elif text(value):
            errors.append([i, text(row[4]), column + 1, str(value)])
    return totals


def numeric(value):
    return Decimal(str(value)) if isinstance(value, (int, float)) else None


def same(left, right):
    return left is not None and right is not None and abs(left-right) <= Decimal('0.00000001')


def qc(book, draft, prefix, exclude):
    out, title_notes = out_records(sheet_by_title(book, 'OUT'), prefix)
    if not out:
        raise ValueError('No OUT item rows matched the specified SIV prefix.')
    m = active_rows(sheet_by_title(book, 'Movement'))
    m2 = active_rows(sheet_by_title(book, 'Movement 2'))
    groups = defaultdict(deque)
    for i, r in m:
        if text(r[2]).startswith(prefix):
            groups[key(r[2],r[9],r[4],r[6],r[8])].append((i, r))
    missing, differences = [], []
    for i, k, v, name in out:
        if not groups[k]:
            missing.append([i, k]);continue
        mov_i, r = groups[k].popleft()
        for field, a, b, transform in [('Name',name,r[5],normalized), ('Vessel',v['vessel'],r[10],normalized), ('Date',v['date'],r[3],date_key)]:
            if transform(a) != transform(b):
                differences.append([i, mov_i, field, str(a), str(b)])
    surplus = [[i,k] for k, queue in groups.items() for i, _ in queue]
    tagged = [(i,r) for i,r in m if normalized(r[11]) in exclude]
    expected = [canonical_row(r) for _,r in m if normalized(r[11]) not in exclude]
    actual = [canonical_row(r) for _,r in m2]
    structural = []
    if expected != actual:
        e, a = Counter(expected), Counter(actual)
        structural.append({'movement2_missing':sum((e-a).values()),'movement2_extra':sum((a-e).values()),'order_matches':expected==actual})
    if [i for i,_ in m2] != list(range(5,5+len(m2))):
        structural.append('Movement 2 has blank rows between records')
    if draft:
        ds = sheet_by_title(draft,'Movement 2')
        draft_rows = list(ds.iter_rows(min_row=5, max_row=max(i for i,_ in m), values_only=True))
        blanks = {i for i,r in enumerate(draft_rows,5) if not any(v is not None for v in r)}
        if blanks != {i for i,_ in tagged} or [canonical_row(r) for r in draft_rows if text(r[4])] != expected:
            structural.append('Draft blank coordinates or retained rows do not match Movement')
    material=sheet_by_title(book,'Material')
    head=next(material.iter_rows(min_row=3,max_row=3,values_only=True))
    if tuple(normalized(v) for v in head[8:12]) != ('beginning','receipt','issue','closing'):
        raise ValueError('Material: expected Beginning, Receipt, Issue, Closing in I:L')
    qty_errors=[]
    receipt=aggregate(m,7,qty_errors)
    if aggregate(m2,7,qty_errors) != receipt:
        structural.append('Receipts differ between Movement and Movement 2')
    issue=aggregate(m2,8,qty_errors)
    verified, negatives, blank_beginning_errors = {}, [], []
    material_errors=[]
    seen=set()
    for i,row in enumerate(material.iter_rows(min_row=4,values_only=True),4):
        code=text(row[5]).upper()
        if not code:
            if row[8] == '#N/A':blank_beginning_errors.append(i)
            continue
        if code in seen:
            material_errors.append([i,code,'duplicate code']);continue
        seen.add(code)
        begin, got_r, got_i, close = map(numeric, row[8:12])
        r,i_qty=receipt.get(code,Decimal(0)),issue.get(code,Decimal(0))
        targets=(r,i_qty,begin+r-i_qty if begin is not None else None)
        if all(same(a,b) for a,b in zip((got_r,got_i,close),targets)):
            verified[code]=close
            if close < 0:negatives.append([i,code,close])
        else:material_errors.append([i,code,list(row[8:12]),targets])
    orphans=sorted({c for c,q in [*receipt.items(),*issue.items()] if q and c not in seen})
    sums=next(material.iter_rows(min_row=2,max_row=2,values_only=True))[8:12]
    if not all(same(numeric(got),want) for got,want in zip(sums[1:],(sum(receipt.values()),sum(issue.values()),sum(verified.values())))):
        material_errors.append(['Material summary J2:L2',list(sums[1:])])
    full_issue=sum(aggregate(m,8,qty_errors).values())
    excluded_qty=defaultdict(Decimal)
    for _,r in tagged:
        value=numeric(r[8]);excluded_qty[normalized(r[11])]+=value or Decimal(0)
    posted=sum(issue.values())
    if full_issue - sum(excluded_qty.values()) != posted:
        structural.append('Movement Issue minus excluded Qty differs from Movement 2 Issue')
    return {'result':'FAIL' if any((missing,surplus,differences,structural,material_errors,orphans,qty_errors,negatives)) else 'PASS',
            'out_rows':len(out), 'out_blank_qty':sum(k[-1] is None for _,k,_,_ in out), 'out_title_number_notes':title_notes,
            'out_missing_in_movement':missing,'movement_extra_vs_out':surplus,'metadata_differences':differences,
            'excluded_rows':dict(Counter(normalized(r[11]) for _,r in tagged)), 'movement2_rows':len(m2),'structural_errors':structural,
            'issue_movement':full_issue,'excluded_qty':dict(excluded_qty),'issue_movement2':posted,'receipt':sum(receipt.values()),
            'material_verified_codes':len(verified),'material_errors':material_errors,'material_negative':negatives,'orphan_codes':orphans,
            'nonnumeric_movement_quantities':qty_errors,'material_total_beginning':sums[0],'blank_material_rows_with_beginning_na':blank_beginning_errors}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('workbook');parser.add_argument('--siv-prefix',required=True)
    parser.add_argument('--exclude',action='append',help='Repeat for every authorized exact Remark. Default: ex-stock.')
    parser.add_argument('--draft')
    args=parser.parse_args()
    book=load_workbook(args.workbook, read_only=True, data_only=True)
    draft=load_workbook(args.draft, read_only=True, data_only=True) if args.draft else None
    try:
        report=qc(book,draft,args.siv_prefix,{normalized(v) for v in args.exclude or ['ex-stock']})
        print(json.dumps(report,ensure_ascii=False,indent=2,default=str))
        return 0 if report['result']=='PASS' else 1
    finally:
        book.close()
        if draft:draft.close()


if __name__=='__main__':
    sys.exit(main())
