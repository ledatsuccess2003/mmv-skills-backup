"""Read-only OUT/Movement/Movement 2 multiset check; does not change workbooks."""
import argparse,json,re,unicodedata
from collections import Counter
from decimal import Decimal,InvalidOperation
from pathlib import Path
import openpyxl

def text(v):return str(v if v is not None else '').strip()
def flat(v):
 return ''.join(c for c in unicodedata.normalize('NFD',text(v).replace('Đ','D').replace('đ','d')) if not unicodedata.combining(c)).lower()
def qty(v):
 try:
  if isinstance(v,bool) or v is None:raise ValueError('Missing/nonnumeric Qty')
  return Decimal(str(v))
 except (InvalidOperation,ValueError) as e:raise ValueError('Qty must be numeric, not guessed from formatted text: '+repr(v)) from e
def find_header(row,out=False):
 m={}
 for i,v in enumerate(row):
  s=flat(v)
  if s=='code' or s.startswith('code\n') or 'ma hang' in s:m['code']=i
  if s.startswith('description') or 'ten hang' in s:m['name']=i
  if s.startswith('unit') or s=='uni' or 'dvt' in s:m['unit']=i
  if out and (s.startswith('qty') or 'so luong' in s):m['qty']=i
  if not out and s=='issue':m['qty']=i
  if s=='siv':m['siv']=i
  if s.startswith('job code') or s.startswith('job no'):m['job']=i
  if s.startswith('rema'):m['remark']=i
  if 'vat tu tieu hao' in s:m['flag']=i
  if s.startswith('no') or s.startswith('stt'):m['stt']=i
 return m
def parse_out(sheet):
 blocks=[];b=None;header=None
 for r,row in enumerate(sheet.iter_rows(values_only=True),1):
  a=flat(row[0])
  if 'issue voucher' in a or 'xuat kho so' in a:
   if b:blocks.append(b)
   match=re.search(r'\d{6,}(?:-\d+)*',text(row[0]))
   if not match:raise ValueError('Cannot identify full voucher at OUT row '+str(r))
   b={'siv':match.group(),'job':'','consumable':False,'items':[]};header=None
  if not b:continue
  if 'liferaft no' in a:b['consumable']='consumable material' in a
  if any('job no' in flat(v) for v in row):
   jobs=[re.search(r'WO\d{2}-\d+(?:-\d+)*',text(v),re.I) for v in row]
   b['job']=next((m.group() for m in jobs if m),'')
  h=find_header(row,True)
  if all(k in h for k in ['code','name','unit','qty']):header=h;continue
  if header is None:continue
  if any(any(flat(v).startswith(term) for term in ['received by','checked by','store keeper','nguoi nhan','nguoi kiem tra','thu kho','requested by','approved by']) for v in row):
   header=None;continue
  code=text(row[header['code']]);q=row[header['qty']]
  if not code or q is None:continue
  b['items'].append({'row':r,'code':code,'name':text(row[header['name']]),'unit':text(row[header['unit']]),'qty':qty(q),'stt':text(row[header.get('stt',0)])})
 if b:blocks.append(b)
 return [b for b in blocks if b['items']]
def rowkey(b,x):return (b['siv'],b['job'],x['code'],x['name'],x['unit'],x['qty'])
def audit(path,prefix='',require_flags=False):
 w=openpyxl.load_workbook(path,read_only=True,data_only=True)
 def sheet(label):
  matches=[s for s in w if s.title.strip().casefold()==label.casefold()]
  if len(matches)!=1:raise ValueError('Expected unique sheet '+label)
  return matches[0]
 blocks=parse_out(sheet('OUT'));chosen=[b for b in blocks if b['consumable'] and b['siv'].startswith(prefix)]
 if not chosen:raise ValueError('No consumable vouchers in requested prefix')
 expected=Counter(rowkey(b,x) for b in chosen for x in b['items']);scope={k[:3] for k in expected}
 pairs={(b['siv'],b['job']) for b in chosen};other={rowkey(b,x)[:3] for b in blocks if not b['consumable'] for x in b['items']}
 issues=[];details={}
 if scope&other:issues.append({'ambiguous_consumable_and_other_keys':sorted(scope&other)})
 for b in chosen:
  if not b['job']:issues.append({'missing_job':b['siv']})
  if [x['stt'] for x in b['items']]!=[f'{i:02d}' for i in range(1,len(b['items'])+1)]:issues.append({'STT':b['siv']})
  if b['items'][-1]['row']-b['items'][0]['row']+1!=len(b['items']):issues.append({'blank_OUT_rows':b['siv']})
 for label in ['Movement','Movement 2']:
  s=sheet(label);header=None;actual=Counter();flags=0;errors=[]
  for r,row in enumerate(s.iter_rows(values_only=True),1):
   if header is None:
    h=find_header(row)
    if all(k in h for k in ['siv','job','code','name','unit','qty']):header=h
    continue
   def get(k):return row[header[k]] if k in header and header[k]<len(row) else None
   code=text(get('code'));siv=text(get('siv'));job=text(get('job'));triple=(siv,job,code)
   flag=text(get('flag')).lower()=='x'
   if not code:continue
   if triple in scope:
    actual[(siv,job,code,text(get('name')),text(get('unit')),qty(get('qty')))]+=1
    if flag:flags+=1
    if require_flags and not flag:errors.append({'row':r,'unflagged':triple})
    if 'ex-stock' in flat(get('remark')):errors.append({'row':r,'consumable_exstock':triple})
   elif (siv,job) in pairs and triple not in other:errors.append({'row':r,'unclassified_extra':triple})
   elif flag and siv.startswith(prefix):errors.append({'row':r,'unexpected_flag':triple})
  if header is None:raise ValueError('Unrecognized headers in '+label)
  if require_flags and 'flag' not in header:errors.append({'missing_flag_header':label})
  result={'rows':sum(actual.values()),'flags':flags,'missing':list((expected-actual).items()),'extra':list((actual-expected).items()),'errors':errors}
  details[label]=result
  if result['missing'] or result['extra'] or errors:issues.append({'sheet':label,'QC_failed':True})
 w.close()
 return {'file':str(path),'prefix':prefix,'vouchers':len(chosen),'OUT_rows':sum(expected.values()),'sheets':details,'issues':issues,'passed':not issues,'scope':'Data synchronization only; does not certify prices, raft counts, formula recalculation or visual layout.'}
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('file',type=Path);p.add_argument('--prefix',default='');p.add_argument('--require-flags',action='store_true');p.add_argument('--json',type=Path)
 a=p.parse_args();result=audit(a.file,a.prefix,a.require_flags);payload=json.dumps(result,ensure_ascii=False,indent=2,default=str)
 if a.json:a.json.write_text(payload,encoding='utf-8')
 print(json.dumps({'passed':result['passed'],'vouchers':result['vouchers'],'OUT_rows':result['OUT_rows'],'sheets':{k:{'rows':v['rows'],'flags':v['flags'],'missing':len(v['missing']),'extra':len(v['extra']),'errors':len(v['errors'])} for k,v in result['sheets'].items()}},ensure_ascii=True))
 raise SystemExit(0 if result['passed'] else 1)
