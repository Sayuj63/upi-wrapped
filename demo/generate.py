"""Independent fictional fixture; never consumes an actual financial statement."""
import csv, random, json
from pathlib import Path
from datetime import datetime, timedelta
p=Path(__file__).parent;r=random.Random(4926)
names=['Demo Friend A','Demo Friend B','Demo Friend C','Demo Contact D','Demo Family E','Demo Café','Demo Metro','Demo Grocery','Demo Streaming','Demo Own Account']
weights=[12,11,8,7,10,13,16,13,5,5]
rows=[]
for i in range(192):
    dt=datetime(2026,1,1)+timedelta(days=r.randrange(180),hours=r.choice([9,12,18,20,21,22,22,23]),minutes=r.randrange(60));n=r.choices(names,weights)[0]; d='received' if n in names[:5]+names[-1:] and r.random()<.48 else 'sent';a=r.choice([29,45,89,129,225,450,700,1600,2400,3200]) if n in names[:5]+names[-1:] else r.choice([15,30,50,95,145,199,299,349]);rows.append([dt.isoformat(),d,n,a])
with (p/'synthetic.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['date','direction','name','amount']);w.writerows(sorted(rows))
(p/'synthetic-config.json').write_text(json.dumps({'self_names':[names[-1]],'kinds':{n:'person' for n in names[:5]}|{n:'merchant' for n in names[5:-1]}},indent=2)+'\n')
