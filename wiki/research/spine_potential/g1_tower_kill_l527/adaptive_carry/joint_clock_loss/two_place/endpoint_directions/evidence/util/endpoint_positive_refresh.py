"""Signed refresh counterexample and exact positive-integer toll removals."""
from checks import require
from fractions import Fraction as F
from itertools import product
import json
import math
from endpoint_centers import LOCAL, H, price, val

def signed_counterexample():
    q = [F(0), F(1, 2), F(0)]
    eps = [q[i + 1] - (243 * q[i] - 13) / 256 for i in range(2)]
    require(eps == [F(141, 256), F(-217, 512)], 'endpoint_positive_refresh: eps == [F(141, 256), F(-217, 512)]')
    E = [13 + 256 * q[i + 1] - 243 * q[i] for i in range(2)]
    require(E == [F(141), F(-217, 2)], 'endpoint_positive_refresh: E == [F(141), F(-217, 2)]')
    require(243 * E[0] + 256 * E[1] == 65536 - 59049 == 6487, 'endpoint_positive_refresh: 243 * E[0] + 256 * E[1] == 65536 - 59049 == 6487')
    p = price(1, 1, 16, 10, F(0), F(0))
    require(int(p['paid']) == 12974, "endpoint_positive_refresh: int(p['paid']) == 12974")
    require(H(eps[0]) * H(eps[1]) == 1 << 17, 'endpoint_positive_refresh: H(eps[0]) * H(eps[1]) == 1 << 17')
    require(int(p['paid']) < H(eps[0]) * H(eps[1]), "endpoint_positive_refresh: int(p['paid']) < H(eps[0]) * H(eps[1])")
    positive_rational = []
    for R in [9, 16, 32, 128]:
        mid = F(1, 1 << R)
        corr = [mid + F(13, 256), F(13, 256) - F(243, 256) * mid]
        tolls = [13 + 256 * mid, 13 - 243 * mid]
        require(all((z > 0 for z in tolls)), 'endpoint_positive_refresh: all((z > 0 for z in tolls))')
        require(H(corr[0]) == 1 << R and H(corr[1]) == 1 << R + 8, 'endpoint_positive_refresh: H(corr[0]) == 1 << R and H(corr[1]) == 1 << R + 8')
        require(243 * tolls[0] + 256 * tolls[1] == 6487, 'endpoint_positive_refresh: 243 * tolls[0] + 256 * tolls[1] == 6487')
        positive_rational.append(dict(R=R, correction_height_bits=2 * R + 8))
    return dict(centers=[str(x) for x in q], corrections=[str(x) for x in eps], corrected_tolls=[str(x) for x in E], price=p, correction_height_product=1 << 17, positive_rational_family=positive_rational)

def integer_removals(n):
    edges = [(5, 8, 13)] * n
    N, S = (8 * n, 5 * n)
    best = None
    checked = 0
    zero = 0
    for Es in product(range(14), repeat=n):
        removed = 0
        first = None
        for i, E in enumerate(Es):
            alpha = 13 - E
            removed = 243 * removed + (1 << 8 * i) * alpha
            if first is None and alpha:
                first = (i, alpha)
        q = F(-removed, 1 << N)
        if first is not None:
            i, alpha = first
            r = 8 * i + val(alpha, 2)
            require(val(removed, 2) == r, 'endpoint_positive_refresh: val(removed, 2) == r')
            require(q.denominator == 1 << N - r, 'endpoint_positive_refresh: q.denominator == 1 << N - r')
        else:
            require(q == 0, 'endpoint_positive_refresh: q == 0')
        p = price(1, 1, N, S, F(0), q)
        if p is None:
            require(not any(Es), 'endpoint_positive_refresh: not any(Es)')
            zero += 1
            continue
        checked += 1
        if best is None or int(p['paid']) < int(best['price']['paid']):
            best = dict(corrected_tolls=list(Es), q=str(q), price=p)
    print('positive integer removals', n, 'checked', checked, 'best J', best['price']['J'], 'N', N, 'tolls', best['corrected_tolls'], flush=True)
    return dict(n=n, N=N, S=S, checked=checked, zero_residuals=zero, best=best)

def main():
    result = dict(signed=signed_counterexample(), positive=[integer_removals(n) for n in [1, 2, 4]])
    (LOCAL / 'endpoint_positive_refresh.json').write_text(json.dumps(result, indent=2) + '\n')
if __name__ == '__main__':
    main()
