"""Optional uniform-source OH diagnostic; no confidence or unseen-tail bound."""
import json
import random
from pathlib import Path
from odd_reveal import test

OUT=Path(__file__).resolve().parents[1]/'output'
OUT.mkdir(exist_ok=True)
rows=[]
for h in (75,90):
    count=1_000_000
    rng=random.Random(20261029+h)
    xs=((1<<h)+(rng.getrandbits(h-1)<<1)+1 for _ in range(count))
    row=test(h,xs,scale=2**(h-1)/count)
    row['sample_size']=count
    row['seed']=20261029+h
    row['standing']='Diagnostic only; positive-part sampling bias and no confidence or unseen-tail bound.'
    rows.append(row)
(OUT/'sample_reveal.json').write_text(json.dumps(rows,indent=2))
