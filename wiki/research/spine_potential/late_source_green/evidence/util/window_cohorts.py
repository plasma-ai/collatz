"""First test of uniform contraction of the still-open source cohorts.

Complete dyadic source bands, with exactly the original v and the same
sources at every sampled horizon. The cohort is stopped at its first
v-comparison window closure. Decisions and mass enclosures are exact.
No conclusion is inferred for bands beyond the declared finite range.
"""
from collections import defaultdict
from fractions import Fraction
import json
from max_envelope import need, jump, v4, root_floor

D=2**96


def test(N, kmax=12):
    # Each value records lower mass numerator and number of root intervals.
    mass = defaultdict(lambda: [0,0])
    witnesses = defaultdict(list)
    for m in range(1,2**(kmax+1)):
        k = m.bit_length()-1
        x, coeff = m, Fraction(1)
        for j in range(257):
            value=v4(m)*coeff
            if j and value <= v4(x):
                break
            lo = root_floor(value,D)
            mass[k,j][0] += lo
            mass[k,j][1] += 1
            if j >= 2:
                witnesses[k,j].append(m)
            y,O,T,_=jump(x,N)
            coeff *= Fraction(3**O,2**T)
            x = y
        else:
            raise RuntimeError(('window cap exhausted',m,N))
    expansions=[]
    for (k,j),(lo,n) in sorted(mass.items()):
        if j<1 or n==0:
            continue
        lo2,n2=mass.get((k,j+1),(0,0))
        if lo2>lo+n:
            expansions.append(dict(k=k,j=j,count=n,next_count=n2,
                                   lower_ratio=f'{lo2}/{lo+n}',
                                   ratio_diagnostic=lo2/(lo+n),
                                   source_witnesses=witnesses[k,j+1][:20]))
    return dict(N=N,kmax=kmax,expansions=expansions,
                largest_ratio=max((r['ratio_diagnostic'] for r in expansions),default=0),
                rows=[dict(k=k,j=j,lower=f'{lo}/{D}',upper=f'{lo+n}/{D}',count=n)
                      for (k,j),(lo,n) in sorted(mass.items())])


def run():
    results=[]
    for N in (1,2,4,8,16):
        r=test(N)
        results.append(r)
        print(json.dumps(dict(N=N,expansions=len(r['expansions']),
                              largest_ratio=r['largest_ratio'],
                              largest=max(r['expansions'],key=lambda x:x['ratio_diagnostic'],default=None))),flush=True)
    need(any(r['k'] == 4 and r['j'] == 5 and r['count'] == 1 and
             r['next_count'] == 1 and r['source_witnesses'] == [27]
             for r in results[0]['expansions']),
         'declared complete-band cohort counterexample')
    return results


if __name__=='__main__':
    run()
