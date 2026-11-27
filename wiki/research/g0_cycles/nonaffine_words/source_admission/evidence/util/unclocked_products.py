"""Remove the clock restriction; test actual primitive target cycles."""
from pathlib import Path
import json
import sys

HERE=Path(__file__).resolve().parent
OUT = HERE.parent / "output"
OUT.mkdir(exist_ok=True)
sys.path.insert(0,str(HERE))
from relative_product_graph import graph_source,transient_test


if __name__=='__main__':
    controls=[('minus5',[1,2],-1,3),('minus17',[1,1,1,2,1,1,4],-1,3),
              ('negative5',[1,2],1,3),('negative17',[1,1,1,2,1,1,4],1,3),
              ('five13',[1,1,5],1,5),('five17',[1,3,3],1,5),
              ('native13',[1,1,1,3,1,1,1,1,1,2,1,2,1,2,5],13,3),
              ('native191',[2,3,2,1,1,2,1,1,2,2,2,1,1,2,3,1,2,2,1,2,2,5,1,4],191,3)]
    out=dict(controls=[])
    for theta,matching in [(1,False),(2,True),(2,False)]:
        for args in controls:
            r=graph_source(*args,theta=theta,clock_match=matching)
            out['controls'].append(r)
            print('graph',args[0],theta,matching,r.get('vertices'),r.get('edges'),
                  'cycles',[(c['graph_length'],c['ranks'],c['useful']) for c in r.get('cycles',[])],flush=True)
    out['transients']=transient_test(limit=1023,theta=2,clock_match=False)
    (OUT/'unclocked_products.json').write_text(json.dumps(out,indent=2)+'\n')
    print('SUMMARY',json.dumps({k:v for k,v in out['transients'].items() if k!='longest'}),flush=True)
