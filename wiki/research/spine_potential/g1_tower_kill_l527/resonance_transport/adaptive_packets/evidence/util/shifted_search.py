"""Bounded first test of three-correction packets with a shifted bank.

The odd correction coefficients are bounded by 31, shifts by 12,
and ternary slack by 6. The third coefficient is priced, not truncated.
Negative output would concern only this construction search.
"""

from __future__ import annotations

from .validation import OUTPUT, require

import json
import math
from pathlib import Path

from .support_search import normalize,nonzero_subsums,value
from .enumeration import pole_fixture

HERE = OUTPUT


def main():
    row=pole_fixture('ladder_five',list(range(2,8)),[1]*5)
    a,C=row['a'],row['C']
    odd_terms=[(c,0,v) for v in range(a+7) for cp in range(1,32,2)
               if cp%3 for c in (cp,-cp)]
    odd_values=[value(t) for t in odd_terms]
    states=set()
    tested=0
    for b in (1,5,7,11):
        for s in range(1,13):
            target=b*(C << s)
            for i,t1 in enumerate(odd_terms):
                n1=odd_values[i]
                for j in range(i,len(odd_terms)):
                    tested+=1
                    t2=odd_terms[j]
                    rem=target-n1-odd_values[j]
                    if rem:
                        t3=normalize(rem)
                        if t3[2]>a+6:
                            continue
                        terms=tuple(sorted((t1,t2,t3)))
                    else:
                        terms=tuple(sorted((t1,t2)))
                    envelope=max(a,*(t[2] for t in terms))
                    P=b*math.prod(abs(t[0]) for t in terms)
                    power=2*row['K']-row['D']+2*s-(envelope-a)
                    if power<=0 or P**3>=1 << power:
                        continue
                    if not nonzero_subsums(terms):
                        continue
                    require((sum(value(t) for t in terms)==target), 'shifted_search: sum(value(t) for t in terms)==target')
                    require((row['N']+s>(target+sum(abs(value(t)) for t in terms)).bit_length()), "shifted_search: row['N']+s>(target+sum(abs(value(t)) for t in terms)).bit_length()")
                    require((all(0<=t[1]<=row['N']+s for t in terms)), "shifted_search: all(0<=t[1]<=row['N']+s for t in terms)")
                    states.add((b,s,terms,envelope))
            print('shifted three',b,s,'supports so far',len(states),flush=True)
    records=[dict(b=b,shift=s,terms=ts,envelope=e,P=b*math.prod(abs(t[0]) for t in ts),
                  width=1+len(ts)) for b,s,ts,e in sorted(states)]
    output=dict(scope=__doc__,fixture=row,tested=tested,states=records)
    (HERE/'shifted_search.json').write_text(json.dumps(output,indent=2)+'\n')
    print('total',tested,'supports',len(records),flush=True)
    for st in records[:10]:
        print(st,flush=True)


if __name__=='__main__':
    main()
