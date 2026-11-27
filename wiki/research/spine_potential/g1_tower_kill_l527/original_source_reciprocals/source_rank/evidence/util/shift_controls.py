"""First varying-start tests and a periodic-defect content comparison."""
from pathlib import Path
import json
import head_deflation as hd

out=[]
for n,start,name in [(2,2,'thue'),(3,4,'thue'),(5,2,'thue'),(8,4,'thue'),
                     (4,1,'alternating'),(8,1,'alternating'),(12,1,'alternating')]:
    out.append(hd.run(n,start=start,stride=2,name=name))
    (Path(__file__).resolve().parents[1]/'output'/Path(__file__).with_suffix('.json').name).write_text(
        json.dumps(dict(rows=out,checks=hd.h.CHECKS),indent=2)+'\n')
print('PASS',hd.h.CHECKS,flush=True)
