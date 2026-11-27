import json,time
from pathlib import Path

OUT=Path(__file__).resolve().parents[1]/"output"
OUT.mkdir(exist_ok=True)
from lift_core import *

start=time.monotonic()
roots=first_roots(4800)
v=next((i for i,(a,p) in enumerate(roots,1) if a>=2*N),None)
need(v is not None,'no mathematical first-root cutoff found')
a,p=roots[v-1]
need((pow(2,a,3**v)*ymod(v)+1)%3**v==0,'independent final native guard')
need(all(roots[i][0]<=roots[i+1][0] for i in range(len(roots)-1)),'least roots monotone')
out={'N_bits':N.bit_length(),'cutoff_v':v,'cutoff_a_bits':a.bit_length(),
     'a_ge_2N':a>=2*N,'previous_a_lt_2N':roots[v-2][0]<2*N,
     'actual_a':str(a),'actual_2N':str(2*N),'seconds':time.monotonic()-start,
     'scope':'all two-wait payers have v below cutoff, using proved a<2N envelope; no two-wait exclusion'}
(OUT/(Path(__file__).stem+'.json')).write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if not k.startswith('actual_')}),flush=True)
