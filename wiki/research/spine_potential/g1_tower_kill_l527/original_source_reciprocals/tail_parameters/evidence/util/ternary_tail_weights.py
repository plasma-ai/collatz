"""Positive one-parameter tail pencils with exact ternary cost."""
from pathlib import Path

OUTPUT=Path(__file__).resolve().parents[1]/'output'
OUTPUT.mkdir(exist_ok=True)
import json,os
from polynomial_tail_weights import run,h

rows=[]
for n in (4,8):
    for b in (0,2,8,24,64):
        rows.append(run('thue',n,1,1,parameter=3**b))
(OUTPUT/(Path(__file__).stem+'.json')).write_text(json.dumps(dict(checks=h.CHECKS,rows=rows),indent=2)+'\n')
print('PASS',h.CHECKS,'complete ternary-tail pencil checks',flush=True)
