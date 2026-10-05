#!/usr/bin/env python3
"""Parse a fresh exact census and test the pre-registered C=1 envelope."""
from __future__ import annotations
import argparse, json, re
from decimal import Decimal, getcontext
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('--input',type=Path,required=True)
p.add_argument('--output-json',type=Path,required=True)
p.add_argument('--output-table',type=Path,required=True)
a=p.parse_args()
text=a.input.read_text()
complete='WRAPPER_STATUS: complete' in text
row_re=re.compile(r'^\s*(\d+)\s+(\d+)\s+(?:\d+|-)\s+(>\d+|\d+)(?:\s|$)')
rows=[]
for line in text.splitlines():
    m=row_re.match(line)
    if not m: continue
    tau=int(m.group(1)); token=m.group(3)
    if token.startswith('>'): continue
    minimum=int(token)
    # Exact C=1 envelope, equivalent to c'(tau)<=1.
    envelope=(minimum*(1<<tau)*tau >= 3**tau)
    rows.append((tau,minimum,envelope))
if not complete: raise SystemExit('census did not complete')
if not rows: raise SystemExit('no table rows parsed')
getcontext().prec=60
ln=Decimal.ln
out=[]
for tau,m,envelope in rows:
    ratio=(Decimal(3)/Decimal(2))**tau/Decimal(m)
    cp=ln(ratio)/ln(Decimal(tau))
    out.append({'tau':tau,'min_offstem':m,'cprime':str(cp),'c1_envelope':envelope,
                'integer_margin':m*(1<<tau)*tau-3**tau})
new=[r for r in out if r['tau']>53]
all_c1=all(r['c1_envelope'] for r in out if r['tau']>=2)
if new and all_c1:
    verdict='BOUNDED-TREND'
else:
    # Apply the pre-registered drift arm only when >=5 newly certified depths.
    vals=[Decimal(r['cprime']) for r in new]
    terminal_records=(len(vals)>=5 and all(vals[i]>max(vals[:i]) for i in range(len(vals)-5,len(vals)) if i>0))
    verdict='UNBOUNDED-TREND' if (not all_c1 and terminal_records) else 'INCONCLUSIVE-AT-RANGE'
record={'fresh_census_complete':complete,'certified_tau_min':min(r['tau'] for r in out),
        'certified_tau_max':max(r['tau'] for r in out),'new_depths_past_53':[r['tau'] for r in new],
        'all_c1_envelope':all_c1,'verdict':verdict,'rows':out}
a.output_json.write_text(json.dumps(record,indent=2)+'\n')
with a.output_table.open('w') as f:
    f.write('tau min_offstem cprime c1_envelope integer_margin\n')
    for r in out:
        f.write(f"{r['tau']} {r['min_offstem']} {r['cprime']} {r['c1_envelope']} {r['integer_margin']}\n")
print(json.dumps({k:v for k,v in record.items() if k!='rows'},indent=2))
