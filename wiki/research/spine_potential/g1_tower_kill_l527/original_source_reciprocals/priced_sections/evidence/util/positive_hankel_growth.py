"""Continue the native positive-pencil test where the aperiodic gain falls."""
import json
import os
from pathlib import Path

OUTPUT=Path(__file__).resolve().parents[1]/'output'
OUTPUT.mkdir(exist_ok=True)
import positive_hankel as h

rows=[]
for n in (10,12):
    for name in ('constant','alternating','thue','sturmian','rudin'):
        rows.append(h.run(name,n))
(OUTPUT/(Path(__file__).stem+'.json')).write_text(json.dumps(dict(checks=h.CHECKS,rows=rows),indent=2)+'\n')
print('PASS',h.CHECKS,'complete larger-order pencil checks',flush=True)
