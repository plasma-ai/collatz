"""Compare the restricted mu<=3 selector with retained obstructions."""
from collections import Counter
import json

from .common import check, ROOT


def mu_exact(e):
    k=len(e)
    best=k
    best_shift=None
    for h in range(1,k):
        d=0
        counts=Counter()
        for j in range(k):
            counts[d]+=1
            d+=e[j]-e[(j+h)%k]
        check(d==0,'equal cyclic sums')
        score=k-max(counts.values())
        if score<best:
            best=score;best_shift=h
    return dict(K=k,E=sum(e),mu=best,shift=best_shift)


def support_lower_bound(e, bound=3):
    # If at most bound prefix cuts differ, the exponent difference
    # (the discrete derivative) has support at most 2*bound.
    k=len(e)
    least_observed=k
    for h in range(1,k):
        disagreements=0
        for j in range(k):
            disagreements+=(e[j] != e[(j+h)%k])
            if disagreements>2*bound:
                break
        check(disagreements>2*bound,'shift requires exact support analysis')
        least_observed=min(least_observed,disagreements)
    return dict(K=k,E=sum(e),mu_at_least=bound+1,
                shifts_checked=k-1,letter_mismatches_at_least=least_observed)


def run():
    root=ROOT/'wiki/theory/g0_cycles'
    pair=json.loads((root/'L1057_uniform_weighted_pair_certificate/evidence/assets/word.json').read_text())
    packing=json.loads((root/'L2183_pair_and_rank_packing_obstructions/evidence/assets/packing.json').read_text())
    result={'L1057':mu_exact(pair),
            'L2183_pair':mu_exact(packing['pair_fixture']['word']),
            'L2183_prefix':support_lower_bound(packing['prefix_fixture']['word'])}
    check(result['L1057']['mu']>3,'L1057 outside restricted class')
    check(result['L2183_pair']['mu']>3,'L2183 pair outside restricted class')
    pass
    pass

    check(result['L1057']['mu']==110 and result['L2183_pair']['mu']==6,'resolved obstruction domains')

    return result
