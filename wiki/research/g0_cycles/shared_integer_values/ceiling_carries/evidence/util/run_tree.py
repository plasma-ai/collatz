from core import *
from height_prefix import base_numerator
import json,subprocess,time,sys
HERE=Path(__file__).parent
K,E=47468,75235;eps,T=balanced(K,E);D=(1<<E)-3**K
N=base_numerator(eps,3);ns=[N]
for i in range(200):
 N=3*N+D;assert N%(1<<eps[i])==0;N>>=eps[i];ns.append(N)
out={}
for H in map(int,sys.argv[1:] or ['0','1','2','3']):
 caps=[((1<<H)*v)//D for v in ns]
 inp=f'3 1 {H} 200\n'+ ' '.join(map(str,eps[:200]))+'\n'+' '.join(map(str,caps))+'\n'
 st=time.monotonic()
 r=json.loads(subprocess.run([str(HERE/'height_tree')],input=inp,text=True,capture_output=True,check=True).stdout)
 assert r['survivors']==0 and r['last_tested_row']=={0:21,1:41,2:69,3:98}[H]
 r['seconds']=time.monotonic()-st;r['cap0']=caps[0];out[H]=r
 print(json.dumps(r),file=sys.stderr,flush=True)
print(json.dumps(out))
