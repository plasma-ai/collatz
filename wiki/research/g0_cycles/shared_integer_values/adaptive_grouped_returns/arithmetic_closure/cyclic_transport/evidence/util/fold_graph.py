"""First tests of compositions of admitted literal folds on actual sources."""
from pathlib import Path
from math import gcd
import json
import sys
from shared import ROOT, OUT
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from stationary_fast import scan

if __name__=='__main__':
    base=ROOT/'wiki/research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure'
    words=json.loads((base/'matched_paths/evidence/assets/words.json').read_text())
    other=json.loads((base/'evidence/assets/fixtures.json').read_text())
    inputs=[('run_zeros_39',words['run_zeros_39']),
            ('square_free_179',list(map(int,other['anchor_counterexample'])))]
    results={}
    for name,w in inputs:
        first=scan(name,w,2)
        children=[]
        for index,t in enumerate(first['targets']):
            if not t['source_admitted'] or t['unit']:
                continue
            h=t['root'];g=gcd(len(h),sum(h))
            # The prime divisor reduces the full common clock strictly.
            p=next((p for p in range(2,g+1) if g%p==0),None)
            if p is None or p>3:
                continue
            child=scan(f'{name}_child_{index}',h,p,ordinary_word=True,uniform15=False)
            children.append(dict(entrance=t,scan=child))
        results[name]=dict(first=first,children=children)
        (OUT/'fold_graph.json').write_text(json.dumps(results,indent=2))
        print(name,'distinct first targets',len(first['targets']),'children',len(children),flush=True)
