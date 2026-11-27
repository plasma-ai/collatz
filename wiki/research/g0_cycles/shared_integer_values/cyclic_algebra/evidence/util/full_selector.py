"""Full capped cells: compute the norm before expensive rational rows.

Only actual D-divisibility candidates incur shared-value and factor checks.
Progress is reported every million words. No height cutoff or random sample.
"""
import sys
from math import gcd,comb
import json,time
import flint
from common import capped_words,word_data
from member_tests import core,canonical,norm
from target_cells import minimum_numerator,slot_profile
from norm_divisibility_branch import best_division


def fast_omega(w,k,e):
    d=0;ds=[]
    for a in w:
        ds.append(d);d+=e-k*a
    dm=max(ds);v=[0]*k
    for di in ds:
        q,r=divmod(dm-di,k);v[r]=1<<q
    return v


def run(k,e):
    if gcd(k,e)!=1 or 2**e<=3**k or 2**e*5**k>16**k:
        raise ValueError('eligible coprime cell')
    D=2**e-3**k;f=flint.fmpz_poly([-2]+[0]*(k-1)+[1]);t0=time.monotonic()
    branches=[];excluded=[];count=0
    for w in capped_words(k,e):
        count+=1;v=fast_omega(w,k,e);N=int(f.resultant(flint.fmpz_poly(v)))
        if count<=10 and core(N)!=norm(canonical(w),f):
            raise RuntimeError('norm representation mismatch')
        if N%D==0:
            C=word_data(w)[4];minimum=minimum_numerator(w,C,D)
            row=dict(word=w,G=gcd(C,D),norm=core(N),minimum_numerator=minimum)
            if minimum>=5*D:
                row['profile']=slot_profile(w)
                row['best']=best_division(canonical(w),k,e,D,f)
                branches.append(row)
                print(json.dumps(dict(candidate=row,K=k,E=e)),flush=True)
            else:excluded.append(row)
        if count%1000000==0:
            print(json.dumps(dict(progress=count,K=k,E=e,seconds=round(time.monotonic()-t0,2))),flush=True)
    if count*k!=comb(e-1,k-1):raise RuntimeError('capped word count')
    return dict(K=k,E=e,D=D,words=count,branches=branches,
                below_five=excluded,seconds=round(time.monotonic()-t0,3))


if __name__=='__main__':
    for cell in sys.argv[1:]:
        print(json.dumps(run(*map(int,cell.split(',')))),flush=True)
