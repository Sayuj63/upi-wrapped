#!/usr/bin/env python3
"""Generate a private, offline UPI Wrapped HTML from a GPay PDF or normalized CSV."""
import argparse, csv, json, re, sys
from collections import defaultdict, Counter
from datetime import datetime, timedelta
from decimal import Decimal
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
ROW=re.compile(r'^\s*(\d{1,2} [A-Za-z]{3}, \d{4})\s+(Paid to|Received from)\s+(.+?)\s+₹\s*([\d,]+(?:\.\d{1,2})?)\s*$',re.M)
TIME=re.compile(r'^\s*(\d{1,2}:\d{2} [AP]M)\s+',re.M)
HEAD=re.compile(r'(\d{1,2} [A-Za-z]+ \d{4})\s*-\s*(\d{1,2} [A-Za-z]+ \d{4})\s+₹\s*([\d,.]+)\s+₹\s*([\d,.]+)')
def cents(v):
    d=Decimal(str(v).replace(',','').replace('₹','').strip())
    if not d.is_finite() or d<=0 or d*100!=(d*100).to_integral_value(): raise ValueError('Amounts must be positive with at most two decimal places')
    return int(d*100)
def key(n): return ' '.join(n.casefold().split())
def load_pdf(path):
    import fitz
    rows=[]
    with fitz.open(path) as doc:
        first=doc[0].get_text(sort=True); h=HEAD.search(first)
        expected=(int(Decimal(h[3].replace(',',''))*100),int(Decimal(h[4].replace(',',''))*100)) if h else None
        period=[datetime.strptime(h[i],'%d %B %Y').date().isoformat() for i in (1,2)] if h else None
        for page in doc:
            t=page.get_text(sort=True); ms=list(ROW.finditer(t))
            ids=len(re.findall(r'UPI Transaction ID\s*:',t))
            if ids!=len(ms): raise ValueError(f'Page {page.number+1}: {ids} transaction IDs but {len(ms)} parsed rows. Unsupported layout; normalize to CSV.')
            for i,m in enumerate(ms):
                tail=t[m.end():ms[i+1].start() if i+1<len(ms) else len(t)]; tm=TIME.search(tail)
                if not tm: raise ValueError(f'Page {page.number+1}: missing transaction time')
                date=datetime.strptime(m[1]+' '+tm[1],'%d %b, %Y %I:%M %p')
                rows.append((date,'sent' if m[2]=='Paid to' else 'received',m[3].strip(),cents(m[4])))
    return rows,expected,period
def load_csv(path):
    rows=[]
    with open(path,encoding='utf-8-sig',newline='') as f:
        reader=csv.DictReader(f)
        if not {'date','direction','name','amount'}<=set(reader.fieldnames or []): raise ValueError('CSV requires date,direction,name,amount')
        for r in reader:
            dt=datetime.fromisoformat(r['date']); direction=r['direction'].strip().lower(); name=r['name'].strip()
            if direction not in ('sent','received') or not name: raise ValueError('Invalid direction or empty name')
            if dt.tzinfo: raise ValueError('Use local, timezone-naive timestamps in CSV')
            rows.append((dt,direction,name,cents(r['amount'])))
    return rows,None,None
def analyse(rows, config, expected=None, period=None, demo=False, allow_mismatch=False):
    if not rows: raise ValueError('No transactions found')
    rows=sorted(rows); totals=[sum(a for _,d,_,a in rows if d==x) for x in ('sent','received')]
    if expected is not None and tuple(totals)!=tuple(expected) and not allow_mismatch: raise ValueError('Parsed totals differ from statement header. Review the source; use --allow-mismatch only after investigation.')
    aliases={key(k):v for k,v in config.get('aliases',{}).items()}; kinds={key(k):v for k,v in config.get('kinds',{}).items()}; own={key(n) for n in config.get('self_names',[])}
    contacts={}; months=defaultdict(lambda:[0,0,0]); days=Counter(); hours=[0]*24; tiny=0; late=0; largest={'sent':[],'received':[]}
    for dt,d,n,a in rows:
        label=aliases.get(key(n),n); k=key(label); kind='self' if key(n) in own or k in own else kinds.get(k,'unknown')
        if kind not in ('self','person','merchant','unknown'): raise ValueError('Unknown contact kind')
        c=contacts.setdefault(k,{'name':label,'kind':kind,'sent':0,'received':0,'out':0,'in':0})
        if c['kind']!=kind: raise ValueError('Conflicting contact classifications; check aliases')
        c[d]+=a;c['out' if d=='sent' else 'in']+=1
        m=months[dt.strftime('%Y-%m')];m[0 if d=='sent' else 1]+=a;m[2]+=1
        days[dt.date()]+=1;hours[dt.hour]+=1; late+=int(dt.hour>=22 or dt.hour<5);tiny+=int(d=='sent' and a<=5000)
        if kind!='self': largest[d].append({'name':label,'amount':a,'date':dt.date().isoformat(),'kind':kind})
    start,end=period or [rows[0][0].date().isoformat(),rows[-1][0].date().isoformat()]; cur=datetime.fromisoformat(start).date().replace(day=1); stop=datetime.fromisoformat(end).date()
    while cur<=stop:
        months[cur.strftime('%Y-%m')];cur=(cur.replace(day=28)+timedelta(days=4)).replace(day=1)
    streak=run=0;prev=None
    for day in sorted(days):
        run=run+1 if prev and day-prev==timedelta(days=1) else 1;streak=max(streak,run);prev=day
    cs=list(contacts.values()); selftot=[sum(c[d] for c in cs if c['kind']=='self') for d in ('sent','received')]
    return dict(demo=demo,period=[start,end],count=len(rows),totals=totals,counts=[sum(d==x for _,d,_,_ in rows) for x in ('sent','received')],months=sorted(months.items()),hours=hours,active=len(days),streak=streak,tiny=tiny,late=late,contacts=cs,selftot=selftot,largest={d:sorted(v,key=lambda x:-x['amount'])[:10] for d,v in largest.items()},reconciliation='matched' if expected is not None and tuple(totals)==tuple(expected) else 'mismatch' if expected is not None else 'no statement header')
def render(data, output):
    payload=json.dumps(data,ensure_ascii=True,separators=(',',':')).replace('<','\\u003c').replace('>','\\u003e').replace('&','\\u0026')
    html=(ROOT/'assets'/'story.html').read_text(encoding='utf-8').replace('__WRAPPED_DATA__',payload)
    Path(output).write_text(html,encoding='utf-8')
def main():
    p=argparse.ArgumentParser();p.add_argument('input',type=Path);p.add_argument('-o','--output',type=Path,default=Path('upi-wrapped.private.html'));p.add_argument('--config',type=Path);p.add_argument('--demo',action='store_true',help='Label independently generated synthetic data');p.add_argument('--allow-mismatch',action='store_true');a=p.parse_args()
    config=json.loads(a.config.read_text()) if a.config else {};loader=load_pdf if a.input.suffix.lower()=='.pdf' else load_csv if a.input.suffix.lower()=='.csv' else None
    if loader is None:p.error('Only PDF or CSV supported')
    try:
        rows,expected,period=loader(a.input);d=analyse(rows,config,expected,period,a.demo,a.allow_mismatch);render(d,a.output);print(f'Generated {a.output} | reconciliation: {d["reconciliation"]} | keep private unless synthetic')
    except Exception as e: print(f'Error: {e}',file=sys.stderr);sys.exit(1)
if __name__=='__main__':main()
