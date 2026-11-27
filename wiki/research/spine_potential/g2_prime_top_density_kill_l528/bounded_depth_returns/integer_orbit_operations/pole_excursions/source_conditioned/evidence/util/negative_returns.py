"""The bounded negative-prehistory return test, at its stated scope."""
import json
from collections import Counter
from pathlib import Path

from .arithmetic import need, step

HERE = Path(__file__).resolve().parents[1] / 'output'


def charge(a):
    seen=set()
    length=odd=0
    while a not in seen:
        if a==-17:
            return 11*odd-7*length
        need(length<10000,'negative return first-test bound')
        seen.add(a)
        odd+=a&1
        length+=1
        a=step(a)
    return None


def main():
    counts=Counter()
    witnesses=[]
    for j in range(1,100001):
        qi=charge(-17-206*j)
        if qi is None:
            continue
        qo=charge(-17-81*j)
        if qo is None:
            continue
        counts[qo-qi]+=1
        if qo-qi==-22:
            witnesses.append(j)
    result=dict(maximum_j=100000,target_charge_difference=-22,
                witnesses=witnesses,charge_difference_counts=dict(sorted(counts.items())),
                scope='Only these two families of ordinary negative prehistories; not all affine bridges.')
    (HERE/'negative_returns.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(matches=len(witnesses),both_reach_minus17=sum(counts.values()),
                          minimum_difference=min(counts),maximum_difference=max(counts))),flush=True)


if __name__=='__main__':
    main()
