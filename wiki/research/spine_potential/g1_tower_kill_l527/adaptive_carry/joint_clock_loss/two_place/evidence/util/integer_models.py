"""One fixed integer, both places, and all prices except the strict toll cap.

This is a control for deductions from the two-place identity alone, not
a counterexample to L3797. Its failed floor is reported explicitly.
"""

from checks import require
from paths import OUT, ROOT, SHARED
import json
import math
from fractions import Fraction
from pathlib import Path

HERE = OUT


def model(p, length=4096, h=2):
    source = m = 5
    nclock, sclock, power3 = 0, 0, 1
    rows = [(m, nclock, sclock, power3)]
    edges = []
    failed_floor = []
    for i in range(length):
        ell = (i+3).bit_length()
        k = 2*h+(ell-1).bit_length()
        nxt_n = nclock+k
        target = (1 << nxt_n)*(i+2)**p
        old_s = sclock
        while 3*power3 <= target:
            power3 *= 3
            sclock += 1
        require(power3 <= target < 3*power3, 'integer_models: power3 <= target < 3*power3')
        d = sclock-old_s
        require(h <= d <= k, 'integer_models: h <= d <= k')
        alpha_num = 3**d*m
        nxt_m = (alpha_num >> k)+1
        while math.gcd(nxt_m, 6) != 1:
            nxt_m += 1
        c = (nxt_m << k)-alpha_num
        require(0 < c < 6*(1 << k), 'integer_models: 0 < c < 6*(1 << k)')
        require(math.gcd(m*nxt_m*c, 6) == 1, 'integer_models: math.gcd(m*nxt_m*c, 6) == 1')
        require((nxt_m << nxt_n) <= 2*source*3**nxt_n, 'integer_models: (nxt_m << nxt_n) <= 2*source*3**nxt_n')
        if c**1000 > 1 << (951*k):
            failed_floor.append(i)
        edges.append((d, k, c))
        nclock, m = nxt_n, nxt_m
        rows.append((m, nclock, sclock, power3))
    sample = []
    for j in [16, 64, 256, 1024, 2048]:
        mj, nj, sj, pj = rows[j]
        mk, nk, sk, pk = rows[2*j]
        uj = Fraction(mj << nj, pj)
        uk = Fraction(mk << nk, pk)
        delta = uk-uj
        phi = delta*Fraction(pj, 1 << nj)
        require(delta > 0, 'integer_models: delta > 0')
        sample.append(dict(j=j, m=mj, K=edges[j][1],
                           drift_log2=math.log2(uj.numerator)-math.log2(uj.denominator)-math.log2(source),
                           scaled_half_tail_floor=phi.numerator//phi.denominator,
                           scaled_half_tail_exceeds_one=phi>1))
    require(failed_floor, 'integer_models: failed_floor')
    i = failed_floor[0]
    return dict(p=p, source=source, h=h, length=length,
                floor_violations=len(failed_floor),
                first_failed_floor=dict(i=i, m=rows[i][0], D=edges[i][0],
                                        K=edges[i][1], C=edges[i][2]),
                samples=sample)


if __name__ == '__main__':
    out = [model(0), model(2)]
    (HERE/'integer_model_results.json').write_text(json.dumps(out, indent=2)+'\n')
    print(json.dumps(out, indent=2))
