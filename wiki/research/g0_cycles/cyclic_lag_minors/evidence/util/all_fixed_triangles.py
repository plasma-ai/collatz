"""All row triples, quadratic fixed-divisor normalization, lags 1..3.

For degree <=2 the prime-to-six fixed divisor equals the prime-to-six
coefficient content, because the only factorial loss divides 2. The cut
is always the least numbered row. No alternate cuts are claimed covered.
"""

from fractions import Fraction as F
from math import gcd
from itertools import combinations
import json
from arithmetic import cycle
from minor_windows import L2171
from fixed_divisors import affine, fast_core, fixed_divisor


def odd(n):
    n = abs(n)
    return n // (n & -n) if n else 0


def run(w, name, lags=(1, 2, 3), mult=3, offset=1):
    _, _, x = cycle(w, mult, offset)
    q = x[0].denominator
    n = [int(t * q) for t in x]
    K = len(w)
    for lag in lags:
        sh = n[lag:] + n[:lag]
        count = nz = changed = success = 0
        largest = 1
        best = None
        for r in range(K - 2):
            ab = affine(w, r, K - 1 - r + lag, mult, offset)
            E = ab[-1][2]
            uv = [(a << E - e, b << E - e) for a, b, e in ab]
            uv0, uvl = (uv[0], uv[lag])
            coeff = [
                (
                    uv[i][0] - uv0[0],
                    uv[i][1] - uv0[1],
                    uv[i + lag][0] - uvl[0],
                    uv[i + lag][1] - uvl[1],
                )
                for i in range(K - r)
            ]
            for s, t in combinations(range(r + 1, K), 2):
                count += 1
                det = (n[s] - n[r]) * (sh[t] - sh[r]) - (n[t] - n[r]) * (sh[s] - sh[r])
                if not det:
                    continue
                nz += 1
                a, b, c, d = coeff[s - r]
                aa, bb, cc, dd = coeff[t - r]
                A = a * cc - aa * c
                C = b * dd - bb * d
                content = gcd(odd(A), odd(C))
                if content != 1:
                    B = a * dd + b * cc - aa * d - bb * c
                    content = gcd(content, odd(B))
                div = fast_core(content)
                if not div > 0:
                    raise RuntimeError("exact evidence obligation failed")
                largest = max(largest, div)
                changed += div > 1
                raw = fast_core(det)
                success += raw < q * q * div
                if best is None or raw * best[1] < best[0] * div:
                    best = (raw, div, (r, s, t))
                if q == 1:
                    if not raw >= div:
                        raise RuntimeError("exact evidence obligation failed")
            if r in (0, 50, 100, 150, 200, 250):
                print(
                    json.dumps(
                        dict(
                            name=name,
                            lag=lag,
                            through_row=r,
                            count=count,
                            improved=changed,
                            success=success,
                            best_norm=float(F(best[0], q * q * best[1]))
                            if best
                            else None,
                        )
                    ),
                    flush=True,
                )
        raw, div, rows = best
        tested, *_ = fixed_divisor(w, list(rows), [(), (0,), (lag,)], mult, offset)
        if not tested == div:
            raise RuntimeError("exact evidence obligation failed")
        print(
            json.dumps(
                dict(
                    name=name,
                    lag=lag,
                    complete=True,
                    count=count,
                    nonzero=nz,
                    improved=changed,
                    success=success,
                    largest_divisor=largest,
                    rows=rows,
                    divisor=div,
                    raw_norm=str(F(raw, q * q)),
                    normalized_norm=str(F(raw, q * q * div)),
                    best_norm=float(F(raw, q * q * div)),
                )
            ),
            flush=True,
        )


if __name__ == "__main__":
    run([1, 1, 3], "19/5", lags=(1, 2))
    run([1, 1, 1, 2, 1, 1, 4], "minus17", mult=3, offset=-1)
    run([1, 1, 5], "five13", lags=(1, 2), mult=5, offset=1)
    run(L2171, "L2171")
