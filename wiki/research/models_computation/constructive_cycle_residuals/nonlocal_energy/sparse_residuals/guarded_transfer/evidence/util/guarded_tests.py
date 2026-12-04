"""First counterexample tests of guarded orbit forcing, all exact."""

from common import ASSETS, LOCAL_WORD, OUTPUT, require
import itertools
import json
import math
import os
from pathlib import Path

from guarded_orbit import orbit, vp, coordinate_family

ROOT = OUTPUT


def point(N,D):
    out=[]
    for sign in (-1,1):
        B=N-sign*D
        if not B:
            continue
        b,s=vp(B,2),vp(B,3)
        V=B//(2**(b-1)*3**s)
        r=orbit(D,V,D,limit=abs(V),stop=True)
        out.append(dict(sign=sign,b=b,s=s,V=V,exists=r['exists'],
                        complete=r['complete'],steps=r['steps'],
                        min=r['norm_numerator'],j=r['best_j'],t=r['t']))
        if r['exists']:return True,out
    return False,out


print('pid',os.getpid(),flush=True)
fail=None
count=0
for N in range(7,20001,2):
    for D in range(5,min(N,60),2):
        if D%3==0 or math.gcd(N,D)>1:continue
        ok,rs=point(N,D)
        count+=1
        if not ok:
            require((all(z['complete'] for z in rs)), 'guarded_tests: 38')
            fail=dict(N=N,D=D,channels=rs,points_tested=count)
            break
    if fail:break
require((fail), 'guarded_tests: 42')
print('two_channel_failure',fail,flush=True)

cases=success=unknown=nonterminal_failures=0
hard=[]
# This census only checks the particular source-coupled strengthening.
for K in range(2,10):
    for w in itertools.product((1,2,3),repeat=K):
        A=sum(w)
        if 2**A<=3**K:continue
        if w[0]!=min(w):continue
        if tuple(w)!=min(tuple(w[i:]+w[:i]) for i in range(K)):continue
        if all(e==2 for e in w):continue
        cases+=1
        r=coordinate_family(w,count=100,limit=K,require_band=True)
        if r['exists']:success+=1
        elif r['all_complete']:
            nonterminal_failures+=1
            hard.append(dict(word=w,result=r))
        else:
            unknown+=1
            if len(hard)<10:hard.append(dict(word=w,result=r))
    print('K',K,'cases',cases,'success',success,'complete failures',nonterminal_failures,
          'truncated',unknown,flush=True)
out=dict(two_channel_point_failure=fail,cycle_cases=cases,success=success,band_horizon='K',
         complete_failures=nonterminal_failures,truncated=unknown,hard=hard)
(ROOT/'guarded_tests.json').write_text(json.dumps(out,indent=2))
