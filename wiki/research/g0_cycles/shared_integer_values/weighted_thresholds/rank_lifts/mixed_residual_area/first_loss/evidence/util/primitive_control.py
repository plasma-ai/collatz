"""Check whether the new central control can retain primitive clearing."""

from itertools import product
from fractions import Fraction as F
import json
from .terminal import L,R,OUT,dependent


def main():
    tested=central=congruent=eligible=above=central_above=eligible_above=0; examples=[]
    for K in range(2,9):
        for tup in product(range(1,5),repeat=K):
            word=list(tup)
            if word!=min(word[j:]+word[:j] for j in range(K)):
                continue
            nums,q=R.reduced(*R.cycle(word))
            if min(nums)<=0 or len(set(nums))!=K or q==1:
                continue
            tested+=1
            is_above=min(nums)>q
            above+=is_above
            order=sorted(range(K),key=nums.__getitem__)
            a=[(nums[order[0]]-3)//2]+[(nums[j]-nums[i])//2-1 for i,j in zip(order,order[1:])]
            if min(a)<0:
                continue
            d=1
            while 6*d <= max(a):
                if q%(12*d)==1:
                    eligible+=1
                    eligible_above+=is_above
                n=[x//d for x in a]
                if all(x%6 in (0,1) for x in n):
                    central+=1
                    central_above+=is_above
                    if q%(12*d)==1:
                        congruent+=1
                    if len(examples)<5 or q%(12*d)==1:
                        examples.append(dict(word=word,q=q,y=nums,d=d,unit_congruent=q%(12*d)==1))
                d*=2
    data=dict(tested=tested,above_forcing=above,central=central,central_above=central_above,
              unit_congruent=congruent,eligible=eligible,eligible_above=eligible_above,examples=examples)
    (OUT/'primitive_control.json').write_text(json.dumps(data,indent=2)+'\n')
    print(data,flush=True)

    return data
