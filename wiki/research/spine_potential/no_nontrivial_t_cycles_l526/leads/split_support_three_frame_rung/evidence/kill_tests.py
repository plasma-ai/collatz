#!/usr/bin/env python3
import json
from pathlib import Path
CF=[1,1,1,2,2,3,1,5,2,23,2,2,1,1,55]
pm2,pm1=0,1;qm2,qm1=1,0;conv=[]
for a in CF:
 p=a*pm1+pm2;q=a*qm1+qm2;conv.append((p,q));pm2,pm1=pm1,p;qm2,qm1=qm1,q
WORDS=[(1,),(2,)]
for j in range(2,len(CF)):WORDS.append(WORDS[-1]*CF[j]+WORDS[-2])
def rho(w):
 a=0;t=1
 for e in w:a=3*a+t;t<<=e
 return a
p,q=11,7;D=2**p-3**q
twin=(1,1,1,2,1,1,4);S=rho(twin)
semiconv=(conv[3][0]+conv[2][0],conv[3][1]+conv[2][1])
assert semiconv==(11,7) and (11,7) not in conv and D==-139 and S==2363 and S%D==0
out={'twin_cell':{'p':p,'q':q,'Delta':D,'rho_word':S,'word':twin,'is_convergent':False,'is_semiconvergent_p3_plus_p2':True,'direct_hit':True},'scope_result':'Delta < 0 semiconvergent mirror; outside the probed positive convergent j=5..7 cells'}
output=Path(__file__).resolve().parent/'output'/'kill_tests.json'
output.parent.mkdir(parents=True,exist_ok=True)
output.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
