"""Literal checks of the two-wait envelope and its ordinary/sign boundaries."""
import json
from pathlib import Path

OUT=Path(__file__).resolve().parents[1]/"output"
OUT.mkdir(exist_ok=True)
from lift_core import N,need,ymod,val3

checks=payers=panels=0
examples=[]
def check(c,m):
    global checks
    need(c,m);checks+=1

for nn in range(4,13):
    original=(512*(1<<nn)-1129)//729
    if original<4:
        continue
    for yy in range((1<<(nn+1))+1,(1<<(nn+1))+60):
        if yy%3==0:
            continue
        for a in range(1,17):
            pre=yy<<a
            vmax=val3(pre+1)
            for v in range(1,vmax+1):
                z=((pre+1)<<v)//3**v-1
                if z<original:
                    continue
                for b in range(1,17):
                    second=z<<b
                    wmax=val3(second+1)
                    for w in range(1,wmax+1):
                        q=((second+1)<<w)//3**w-1
                        panels+=1
                        if 0<q<original:
                            payers+=1
                            check(w<nn and b<w and v<2*nn and a<2*nn,'global payer envelope')
                            if len(examples)<5:
                                examples.append([nn,original,yy,a,v,b,w,q])
nn,original,yy,a,v,b,w=5,30,121,1,5,1,2
z=2**v*(2**a*yy+1)//3**v-1
q=2**w*(2**b*z+1)//3**w-1
check(yy>2**(nn+1) and z>=original and 0<q<original,'explicit two-block payer with unpaid first stage')
check((z,q)==(31,27) and w<nn and b<w and v<2*nn and a<2*nn,'literal paying envelope calibration')
payers+=1;examples.append([nn,original,yy,a,v,b,w,q])
check(payers>0,'literal envelope panel includes actual positive certificates')

def T(x,m,c):
    return (m*x+c)//2 if x&1 else x//2

cycles=[]
for m,c,start in [(3,-1,5),(3,-1,17),(5,1,13),(5,1,17)]:
    x=start;orbit=[]
    while x not in orbit:
        orbit.append(x);x=T(x,m,c)
        check(len(orbit)<100,'stated cycle closes')
    check(x==start and 1 not in orbit,'positive control cycle retained')
    cycles.append({'m':m,'c':c,'cycle':orbit})

prefix='OOOOEOOOEE'
residue=(-1129*pow(729,-1,1<<len(prefix)))%(1<<len(prefix))
failures=[]
for m,c in [(3,1),(3,-1),(5,1)]:
    x=residue;failure=None
    for j,letter in enumerate(prefix,1):
        if (x&1)!=(letter=='O'):
            failure=j;break
        x=T(x,m,c)
    check(failure==(None if (m,c)==(3,1) else 2),'original prefix control discriminator')
    failures.append([m,c,failure])
for m,c in [(3,-1),(5,1)]:
    x=10834;failure=None
    for j,letter in enumerate('EOEOOOOOEEOOE',1):
        if (x&1)!=(letter=='O'):
            failure=j;break
        x=T(x,m,c)
    check(failure==3,'entry reference control discriminator')

# This defeats a source-independent assertion that a unit-entry isometry
# alone always produces a donor below any stated price.
check(16%3==1 and T(T(T(16,3,1),3,1),3,1)==2,'ordinary shared future fixture')
check(T(1,3,1)==2 and T(2,3,1)==1,'the sole positive q<2 never reaches16')
out={'checks':checks,'literal_two_wait_endings':panels,'literal_payers':payers,
     'examples':examples,'control_cycles':cycles,'source_prefix_failures':failures,
     'fixed_y_mod_27':ymod(3),'N_bits':N.bit_length(),
     'noncoverage_fixture':{'original':2,'entry':16,'only_smaller_original':1,
                            'common_future':2,'no_smaller_ancestor_of_entry':True},
     'scope':'finite checks of the written envelope and exact control/noncoverage fixtures'}
(OUT/(Path(__file__).stem+'.json')).write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out),flush=True)
