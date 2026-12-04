"""Complete native-cycle controls; no partial language gate is substituted."""
from pathlib import Path
import json
cycles=[(3,-1,[5,7,10]),(3,-1,[17,25,37,55,82,41,61,91,136,68,34]),(5,1,[13,33,83,208,104,52,26]),(5,1,[17,43,108,54,27,68,34])]
out=[]
for (a,b,cycle),expected in zip(cycles,[2,7,3,3]):
    edges=list(zip(cycle,cycle[1:]+cycle[:1]))
    for n,y in edges:
        if ((a*n+b)//2 if n%2 else n//2)!=y:raise ValueError('native edge')
    margin=sum(n%2 for n in cycle)
    if margin!=expected or margin<=0:raise ValueError('odd margin')
    if sum(n-y for n,y in edges)!=0:raise ValueError('telescoping')
    out.append({'multiplier':a,'offset':b,'cycle':cycle,'odd_margin':margin,'all_vertices_retained':True,'scalar_telescoping_balance':0})
(Path(__file__).resolve().parents[1] / 'output' / 'controls.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS complete native controls: odd margins', [r['odd_margin'] for r in out])
