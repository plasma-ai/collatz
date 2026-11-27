"""Exact first tests of a uniform positive-polynomial certificate ceiling.

The proof is in report.md. All optimization outputs are independently
certified by exact floor-sum counts; Euclidean candidates are only hints.
No word, lattice direction, binary gcd or original source is replaced.
"""
from checks import OUT, ASSETS, require
from pathlib import Path
from fractions import Fraction
import itertools
import json
import math
import sys
HERE = Path(__file__).resolve().parent
from normalized_hankel import uniform_valuation
from positive_compression import selected, matrix
from module_scale import schedules
sys.set_int_max_str_digits(0)

def v2(x):
    require(x, 'positive_certificate_ceiling: x')
    return (abs(x) & -abs(x)).bit_length() - 1

def floor_sum(n, m, a, b):
    """Sum floor((a*i+b)/m) for 0 <= i < n, by Euclidean reciprocity."""
    ans = 0
    while True:
        da, a = divmod(a, m)
        db, b = divmod(b, m)
        ans += da * n * (n - 1) // 2 + db * n
        ymax = a * n + b
        if ymax < m:
            return ans
        n, b = divmod(ymax, m)
        m, a = (a, m)

def triangle(q, rho, H, A=None):
    n = H - 1 if A is None else min(A, H - 1)
    return floor_sum(n, q, rho - 1, rho - 1 + H) - floor_sum(n, q, rho, rho)

def square(q, rho, T, S=None):
    n = T if S is None else min(S, T)
    return floor_sum(n, q, rho, rho - 1) - floor_sum(n, q, rho, rho - T - 1)

def sail_hints(r, q):
    pairs = [(q, 0), (r, 1), (0, q)]
    x, bx, y, by = (q, 0, r, 1)
    while y:
        div = x // y
        if bx >= 0 and by < 0:
            t0 = (x - bx) // (y - by)
            for t in {0, 1, div - 1, div, max(0, min(div, t0)), max(0, min(div, t0 + 1))}:
                if 0 <= t <= div:
                    p, s = (x - t * y, bx - t * by)
                    if p > 0 and s > 0:
                        require((p - r * s) % q == 0, 'positive_certificate_ceiling: (p - r * s) % q == 0')
                        pairs.append((p, s))
        x, y, bx, by = (y, x - div * y, by, bx - div * by)
        if x > 0 and bx > 0:
            pairs.append((x, bx))
    return [p for p in pairs if min(p) > 0]

def min_affine(q, rho):
    b, a = min(sail_hints(-rho % q, q), key=sum)
    hi = a + b
    if triangle(q, rho, hi - 1):
        lo = 2
        while lo < hi:
            mid = (lo + hi) // 2
            if triangle(q, rho, mid):
                hi = mid
            else:
                lo = mid + 1
        left, right = (1, hi - 1)
        while left < right:
            mid = (left + right) // 2
            if triangle(q, rho, hi, mid):
                right = mid
            else:
                left = mid + 1
        a, b = (left, hi - left)
    require(a > 0 and b > 0 and ((a * rho + b) % q == 0), 'positive_certificate_ceiling: a > 0 and b > 0 and ((a * rho + b) % q == 0)')
    require(triangle(q, rho, hi - 1) == 0 and triangle(q, rho, hi) > 0, 'positive_certificate_ceiling: triangle(q, rho, hi - 1) == 0 and triangle(q, rho, hi) > 0')
    g = math.gcd(a, b)
    require(g == 1 << v2(g), 'positive_certificate_ceiling: g == 1 << v2(g)')
    K = q.bit_length() - 1
    nu = min(v2(a // g * rho + b // g), K + v2(a // g))
    H = (a + b) // g
    require(Fraction(1 << nu, H) == Fraction(q, hi), 'positive_certificate_ceiling: Fraction(1 << nu, H) == Fraction(q, hi)')
    return (hi, (a, b), (a // g, b // g), nu, H)

def min_witness(q, rho):
    p, s = min(sail_hints(rho, q), key=max)
    hi = max(p, s)
    if square(q, rho, hi - 1):
        lo = 1
        while lo < hi:
            mid = (lo + hi) // 2
            if square(q, rho, mid):
                hi = mid
            else:
                lo = mid + 1
        left, right = (1, hi)
        while left < right:
            mid = (left + right) // 2
            if square(q, rho, hi, mid):
                right = mid
            else:
                left = mid + 1
        s, p = (left, rho * left % q)
    require(p > 0 and s > 0 and ((p - rho * s) % q == 0), 'positive_certificate_ceiling: p > 0 and s > 0 and ((p - rho * s) % q == 0)')
    require(square(q, rho, hi - 1) == 0 and square(q, rho, hi) > 0, 'positive_certificate_ceiling: square(q, rho, hi - 1) == 0 and square(q, rho, hi) > 0')
    return (hi, (p, s))

def price_class(K, rho):
    q = 1 << K
    h, ab, pp, nu, H = min_affine(q, rho)
    t, ps = min_witness(q, rho)
    require(q <= h * t < 2 * q, 'positive_certificate_ceiling: q <= h * t < 2 * q')
    return dict(K=K, rho=str(rho), h=str(h), affine_raw=list(map(str, ab)), affine_primitive=list(map(str, pp)), affine_nu=nu, affine_H=str(H), affine_margin=K - math.log2(h), t=str(t), witness=list(map(str, ps)), transfer_ratio=str(Fraction(h * t, q)))

def check_polynomial(P, K, rho, h, t, ps):
    e = len(P) - 1
    H = sum(P)
    nu, _ = uniform_valuation(P, rho, K)
    p, s = ps
    value = sum((c * p ** i * s ** (e - i) for i, c in enumerate(P)))
    fv = v2(math.factorial(e))
    require(value > 0 and v2(value) + fv >= nu, 'positive_certificate_ceiling: value > 0 and v2(value) + fv >= nu')
    require(value <= H * t ** e, 'positive_certificate_ceiling: value <= H * t ** e')
    require(1 << nu <= H * t ** e * (1 << fv), 'positive_certificate_ceiling: 1 << nu <= H * t ** e * (1 << fv)')
    require((1 << nu) * h ** e < H * ((1 << K) * 4) ** e, 'positive_certificate_ceiling: (1 << nu) * h ** e < H * ((1 << K) * 4) ** e')
    return nu

def compositions(total, length):
    if length == 1:
        yield (total,)
    else:
        for a in range(total + 1):
            for tail in compositions(total - a, length - 1):
                yield ((a,) + tail)

def main():
    out = {}
    for n, m, a, b in itertools.product(range(7), range(1, 8), range(-3, 10), range(-4, 9)):
        require(floor_sum(n, m, a, b) == sum(((a * i + b) // m for i in range(n))), 'positive_certificate_ceiling: floor_sum(n, m, a, b) == sum(((a * i + b) // m for i in range(n)))')
    count = 0
    worst = (Fraction(0), None)
    for K in range(1, 12):
        q = 1 << K
        for rho in range(1, q, 2):
            h, ab, _, _, _ = min_affine(q, rho)
            t, ps = min_witness(q, rho)
            hb = min((a + -a * rho % q for a in range(1, q) if -a * rho % q))
            tb = min((max(s, s * rho % q) for s in range(1, q)))
            require(h == hb and t == tb and (q <= h * t < 2 * q), 'positive_certificate_ceiling: h == hb and t == tb and (q <= h * t < 2 * q)')
            ratio = Fraction(h * t, q)
            if ratio > worst[0]:
                worst = (ratio, dict(K=K, rho=rho, h=h, ab=ab, t=t, ps=ps))
            count += 1
    out['lattice_cases'] = count
    out['max_transfer_ratio'] = [str(worst[0]), worst[1]]
    print('LATTICE', count, out['max_transfer_ratio'], flush=True)
    count = 0
    best = (-1e+99, None)
    for K in range(1, 7):
        q = 1 << K
        for rho in range(1, q, 2):
            h, _, _, _, _ = min_affine(q, rho)
            t, ps = min_witness(q, rho)
            for e in range(1, 5):
                for H in range(1, 13):
                    for P in compositions(H, e + 1):
                        if not P[-1] or math.gcd(*P) != 1:
                            continue
                        nu = check_polynomial(P, K, rho, h, t, ps)
                        gain = (nu - math.log2(H)) / e - (K - math.log2(h))
                        if gain > best[0]:
                            best = (gain, dict(K=K, rho=rho, P=P, H=H, nu=nu, e=e, h=h, t=t, ps=ps))
                        count += 1
    out['polynomial_cases'] = count
    out['largest_small_polynomial_gain'] = best
    print('POLYNOMIAL', count, best, flush=True)
    old = json.loads((OUT / 'isotropic_choices.json').read_text())
    out['retained_winners'] = []
    for item in old:
        if item['n'] != 6:
            continue
        K, rho = (item['K'], int(item['rho']))
        result = price_class(K, rho)
        P = list(map(int, item['best']['best']['coefficients']))
        check_polynomial(P, K, rho, int(result['h']), int(result['t']), tuple(map(int, result['witness'])))
        result.update(schedule=item['schedule'], P=list(map(str, P)), compression_margin=item['best']['best']['margin_per_degree'])
        out['retained_winners'].append(result)
        print('WINNER', item['schedule'], result['affine_margin'], result['compression_margin'], flush=True)
    out['rational_controls'] = []
    for p, s in ((1, 1), (7, 1), (7, 5), (1, 3), (-1, 3)):
        for K in (8, 16, 32, 64, 128, 256):
            q = 1 << K
            rho = p * pow(s, -1, q) % q
            row = price_class(K, rho)
            row.update(numerator=p, denominator=s)
            if p > 0:
                require(q <= int(row['h']) * max(p, s), "positive_certificate_ceiling: q <= int(row['h']) * max(p, s)")
            row['signed_linear_margin'] = K - math.log2(abs(p) + s)
            out['rational_controls'].append(row)
        print('RATIONAL', p, s, out['rational_controls'][-1]['affine_margin'], out['rational_controls'][-1]['signed_linear_margin'], flush=True)
    (OUT / 'positive_certificate_ceiling.json').write_text(json.dumps(out, indent=1) + '\n')
if __name__ == '__main__':
    main()
