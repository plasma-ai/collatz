"""A complete dyadic-order test after the falling aperiodic margins."""
import json,os
from pathlib import Path

OUTPUT=Path(__file__).resolve().parents[1]/'output'
OUTPUT.mkdir(exist_ok=True)
import positive_hankel as h

rows=[]
for n in (2,4,16):
    for name in ('constant','thue'):
        rows.append(h.run(name,n,algorithm='bareiss'))
(OUTPUT/(Path(__file__).stem+'.json')).write_text(json.dumps(dict(checks=h.CHECKS,rows=rows),indent=2)+'\n')
print('PASS',h.CHECKS,'fraction-free dyadic-order pencil checks',flush=True)
