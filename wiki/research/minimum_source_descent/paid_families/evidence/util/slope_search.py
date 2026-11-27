"""Different numerator cores in a changing-slope run-boundary compiler.

Search dyadic p<8/9, denominator<=1024, and centers -12..12.
States at A-run length d have p_d=p*(9/8)^(d-3).  The sampled alphabet
is d'=3,4 and m=3..8.  Any survivor still needs unbounded-B proof and
full ordinary-source admission/positivity, not an incidence conclusion.
"""

from .checks import need
from fractions import Fraction as F
import json,time
from .centers import decode, subset_failure

def main():
    # The held (13x-1215)/256 rectangle reads A^3 B^3.
    need((decode(5*(9**6-8**6)+52*(9**3-8**3),18,12) is not None), 'exact obligation: decode(5 * (9 ** 6 - 8 ** 6) + 52 * (9 ** 3 - 8 ** 3), 18, 12) is not None')
    started=time.monotonic();centers=range(-12,13);survivors=[];failures=[];count=0
    for a in range(1,11):
        hits=[]
        for u in range(1,2**a,2):
            if 9*u>=8*2**a:continue
            count+=1;v=2**(10-a)*u
            out={};dead=None;complete=True
            for m in range(3,9):
                for d in [3,4]:
                    edges={}
                    for ci in centers:
                        nxt=set()
                        for cj in centers:
                            c=ci*9**(d+m)-cj*8**(d+m)+v*9**(d-3)*(9**m-8**m)
                            if c>0 and c%3 and decode(c,3*(d+m),2*(d+m)) is not None:nxt.add(cj)
                        edges[ci]=nxt
                    out[d,m]=edges
                    dead,subsets,complete=subset_failure(out,centers)
                    if dead is not None:break
                if dead is not None:break
            row=dict(a=a,u=u,price=str(F(u,2**a)),dead_word=dead,
                     subsets=subsets,subset_complete=complete)
            if dead is None:
                hits.append(row);survivors.append(row)
            else:
                failures.append(row)
        print('a',a,'survivors',hits,flush=True)
    need((count==910 and len(failures)==910 and not survivors), 'exact obligation: count == 910 and len(failures) == 910 and (not survivors)')
    result=dict(slopes=count,centers=[-12,12],alphabet=dict(next_A=[3,4],B=list(range(3,9))),
                survivors=survivors,failures=failures,seconds=time.monotonic()-started)
    print(json.dumps(result, indent=2))
    print('seconds',result['seconds'])

if __name__=='__main__':main()
