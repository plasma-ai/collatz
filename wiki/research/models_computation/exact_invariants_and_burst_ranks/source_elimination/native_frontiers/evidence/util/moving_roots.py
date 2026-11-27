"""Exact same-source nonmonotone root fixture with all original prices."""
import json
from pathlib import Path

OUT=Path(__file__).resolve().parents[1]/"output"
OUT.mkdir(exist_ok=True)
from lift_core import *

av,period=first_roots(1)[0]
rows=[]
for b in range(1,17):
    k=lift_k(1,av,period,b,8)
    a=av+period*k
    state=step_odds(step_even(step_odds(step_even((A0,B0,K0),a),1),b),8)
    relation=price(state)
    need(relation>0,'actual whole word remains strictly unpaid')
    rows.append({'b':b,'k':k,'a':a,'full_actual_price_sign':relation})
need(rows[0]['k']==5123 and rows[1]['k']==1842,'exact moving-root drop')
out={'v':1,'w':8,'first_root':av,'first_period':period,'rows':rows,
     'scope':'fixed actual input; nonmonotone ordinary lifts, no payment or coverage'}
(OUT/(Path(__file__).stem+'.json')).write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'rows':len(rows),'first_two':rows[:2],'all_native_and_unpaid':True}),flush=True)
