"""Exact rational controls: numerical restrictions do not supply integrality.

For p=0 the drift diverges; for p=2 it converges but the scaled real
tail need not be small. The universal estimates are in the owning mathematical note.
Only rational banks are claimed. All inputs are constructed here.
"""

from checks import require
from paths import OUT, ROOT, SHARED
import json
import math
from fractions import Fraction
from pathlib import Path

HERE = OUT


def model(p, length=4096, h=2):
    source = 5
    z, n, s, power3 = source, 0, 0, 1
    rows = [(z, n, s, power3)]
    edges = []
    for i in range(length):
        ell = (i+3).bit_length()
        k = 2*h+(ell-1).bit_length()
        nxt_n = n+k
        target = (1 << nxt_n)*(i+2)**p
        old_s = s
        while 3*power3 <= target:
            power3 *= 3
            s += 1
        require(power3 <= target < 3*power3, 'rational_models: power3 <= target < 3*power3')
        d = s-old_s
        require(d >= h and k >= h, 'rational_models: d >= h and k >= h')
        z = 3**d*z+(1 << n)
        n = nxt_n
        rows.append((z, n, s, power3))
        edges.append((d, k, 1))
        # m_j=z/2^n, U_j=z/3^s; this is exact, without rounding banks.
        require(z >= 1 << n, 'rational_models: z >= 1 << n')
    sample = []
    for j in [16, 64, 256, 1024, 2048]:
        if 2*j > length:
            continue
        zj, nj, sj, pj = rows[j]
        zk, nk, sk, pk = rows[2*j]
        u = Fraction(zj, pj)
        delta = Fraction(zk, pk)-u
        phi = Fraction(pj, 1 << nj)*delta
        require(delta > 0, 'rational_models: delta > 0')
        sample.append(dict(j=j, K=edges[j][1],
                           bank_log2=math.log2(zj)-nj,
                           drift_log2=math.log2(zj)-math.log2(pj)-math.log2(source),
                           scaled_half_tail_log2=math.log2(phi.numerator)-math.log2(phi.denominator),
                           scaled_half_tail_exceeds_one=phi>1,
                           bank_is_integer=(zj % (1 << nj) == 0)))
    return dict(p=p, source=source, h=h, length=length, N=n, S=s,
                max_D_over_K=max(d/k for d,k,_ in edges),
                first_nonintegral=next(j for j,(z,n,_,_) in enumerate(rows) if z % (1 << n)),
                samples=sample)


if __name__ == '__main__':
    out = [model(0), model(2)]
    (HERE/'rational_model_results.json').write_text(json.dumps(out, indent=2)+'\n')
    print(json.dumps(out, indent=2))
