"""L1457 controls do not satisfy the complete positive staircase restriction."""

from paths import OUT, SLOW_PATH
from checks import require
import json

from partition_prices import outside

from window_checks import greedy


def powers(n):
    a = (n & -n).bit_length()-1
    n >>= a
    b = 0
    while n % 3 == 0:
        n //= 3
        b += 1
    require(n == 1, 'smooth_control: n == 1')
    return a, b


rows = []
for n in (32,64,128,256,512,1024):
    terms = greedy(n)
    require(sum(terms) == 1 << n and 1 in terms, 'smooth_control: sum(terms) == 1 << n and 1 in terms')
    require(all(outside(t) == 1 for t in terms), 'smooth_control: all((outside(t) == 1 for t in terms))')
    exps = list(map(powers,terms))
    valid_sources = []
    for i,(b,p) in enumerate(exps):
        if b:
            continue
        rest = sorted(exps[:i]+exps[i+1:])
        if (rest and rest[0][0] == 0 and rest[-1][1] == 0
                and p > rest[0][1]
                and all(x[0] < y[0] and x[1] > y[1] for x,y in zip(rest,rest[1:]))):
            valid_sources.append(i)
    require(not valid_sources, 'smooth_control: not valid_sources')
    rows.append(dict(N=n,support=len(terms),pure_ternary_choices=sum(b==0 for b,p in exps),
                     valid_strict_staircases=len(valid_sources)))
out = dict(smooth_sum_controls=rows,
           positive_ternary_margin=3**3 < 2**5,
           multiplier_five_reverses_margin=5**3 > 2**5)
(OUT/'smooth_results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2),flush=True)
