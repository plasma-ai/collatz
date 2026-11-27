from pathlib import Path
import json,sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from window import first_hit
rows=[]
for v in [190,326]:
 H=360;M=v+H+4;mod=1<<M;o=4*(v//8)+4
 Y=(363+(1<<v)*pow(3,-o,mod)*(-297))*pow(35,-1,mod)%mod
 hit=first_hit(Y,v+H)
 rows.append({'v':v,'H':H,'hit':hit})
 print(json.dumps(rows[-1]),flush=True)
open(str(WORK / 'complete_negative.json'),'w').write(json.dumps(rows,indent=2)+'\n')
