"""First tests, not a proof, of a source-coupled one-turn band horizon."""

from common import ASSETS, LOCAL_WORD, OUTPUT, require
import json
import os
import random
from pathlib import Path
from guarded_orbit import coordinate_family

ROOT = OUTPUT
print('pid',os.getpid(),flush=True)
rng=random.Random(111381)
records=[]
for K,A in ((17,27),(41,65),(53,85),(97,154),(306,485),(971,1539)):
    for z in range(40):
        w=[2]*(A-K)+[1]*(2*K-A)
        rng.shuffle(w)
        r=coordinate_family(w,count=2*K,limit=K,require_band=True)
        rec=dict(K=K,A=A,seed_index=z,exists=r['exists'],tested=r['tested'])
        if r['exists']:rec.update(j=r['j'],label=r['label'],shift=r['shift'])
        else:rec['word']=w
        records.append(rec)
    print('K',K,'passed',sum(z['exists'] for z in records),'/',len(records),flush=True)
out=dict(random_seed=111381,band_horizon='K',count=len(records),
         passed=sum(z['exists'] for z in records),records=records)
(ROOT/'horizon_test.json').write_text(json.dumps(out,indent=2))
