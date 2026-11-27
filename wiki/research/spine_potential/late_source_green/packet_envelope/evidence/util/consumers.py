"""Exact first tests of the distinct-prefix consumer and relaxed max budget."""
from fractions import Fraction as Q
import json
from ownership import source, forward, step, sign, diagnostic, path


def pair_mul(a, b):
    return (a[0]*b[0]+6*a[1]*b[1], a[0]*b[1]+a[1]*b[0])


def pair_pow(a, n):
    z = (1, 0)
    while n:
        if n & 1:
            z = pair_mul(z, a)
        a = pair_mul(a, a)
        n //= 2
    return z


def fresh_survival(n, j):
    x, t, o, p = n, 0, 0, source(n)
    for _ in range(j):
        for _ in range(max(1, x.bit_length()-1)):
            p = forward(p, x)
            o += x & 1
            t += 1
            x = step(x)
    k = max(1, x.bit_length()-1)
    alive = total = 0
    actual = None
    for z0 in range(2**k, 2**(k+1)):
        z, q = z0, p
        ok = True
        for _ in range(k+1):
            if sign(q[0]*(z+1)**5-q[2], q[1]*(z+1)**5) < 0:
                ok = False
                break
            q = forward(q, z)
            z = step(z)
        alive += ok
        total += 1
        if z0 == x:
            actual = ok
    return dict(source=n, renewal=j, state=x, time=t, odd=o,
                band=k, fresh_alive=alive, fresh_total=total,
                actual_survives=actual,
                scope="resampled states at the same incoming price; not the actual evolved population")


def run():
    if not (3 ** 5 < 2 ** 8):
        raise AssertionError('3 ** 5 < 2 ** 8')
    if not (32 * 81 < 100 * 27):
        raise AssertionError('32 * 81 < 100 * 27')
    if not (5 ** 5 * 19 ** 4 < 4 ** 5 * 9 ** 4 * 64):
        raise AssertionError('5 ** 5 * 19 ** 4 < 4 ** 5 * 9 ** 4 * 64')
    for x in range(1, 10000):
        if not ((3 * x + 1) ** 2 <= 9 * x * (x + 1)):
            raise AssertionError('(3 * x + 1) ** 2 <= 9 * x * (x + 1)')
        if not ((3 * x) ** 6 * (x + 1) - (3 * x + 1) ** 6 * (x - 1) == 243 * x ** 5 + 675 * x ** 4 + 405 * x ** 3 + 117 * x * x + 17 * x + 1):
            raise AssertionError('(3 * x) ** 6 * (x + 1) - (3 * x + 1) ** 6 * (x - 1) == 243 * x ** 5 + 675 * x ** 4 + 405 * x ** 3 + 117 * x * x + 17 * x + 1')
    if not (Q(11, 8) - Q(1, 20) * Q(8, 5) ** 7 == Q(102571, 3125000)):
        raise AssertionError('Q(11, 8) - Q(1, 20) * Q(8, 5) ** 7 == Q(102571, 3125000)')
    if not (sum((Q(8, 5) ** j for j in range(7))) < 44):
        raise AssertionError('sum((Q(8, 5) ** j for j in range(7))) < 44')
    if not (3 ** 11 < 12 ** 5):
        raise AssertionError('3 ** 11 < 12 ** 5')
    inputs = {1, 2, 3, 7, 13, 20, 27, 31, 433, 703, 2047, 7527,
              63728127, 193750432677795965819}
    for j in (3, 5, 9, 22, 55, 128):
        inputs |= {2**j-1, (3**j-1)//2}
    original = sorted(inputs)
    for m in original:
        b, r = m+1, 0
        while b % 3 == 0:
            b //= 3
            r += 1
        inputs.add(2**r*b-1)
    rows = []
    for n in sorted(inputs):
        x, t, o = n, 0, 0
        p = source(n)
        if p is None:
            continue
        seen = set()
        maxlog = -1e100
        maxx = 0
        while x not in seen:
            if not (t < 20000 and x.bit_length() < 1024):
                raise AssertionError('t < 20000 and x.bit_length() < 1024')
            seen.add(x)
            # E_t=x/(n*lambda_t), and E_t^2<=t+1 on distinct prefixes.
            if not (x * x * 2 ** (2 * t) <= n * n * 3 ** (2 * o) * (t + 1)):
                raise AssertionError('x * x * 2 ** (2 * t) <= n * n * 3 ** (2 * o) * (t + 1)')
            # Distinct odd values give the stronger E_t^6 <= 6(t+1).
            if not (x ** 6 * 2 ** (6 * t) <= 6 * n ** 6 * 3 ** (6 * o) * (t + 1)):
                raise AssertionError('x ** 6 * 2 ** (6 * t) <= 6 * n ** 6 * 3 ** (6 * o) * (t + 1)')
            # Proposed relaxed ceiling: val <= (x+1)^(9/80), checked
            # exactly by its 80th power. This is a finite first test only.
            a, b = pair_pow(p[:2], 20)
            if not (sign(a - p[2] ** 20 * (x + 1) ** 9, b) < 0):
                raise AssertionError('sign(a - p[2] ** 20 * (x + 1) ** 9, b) < 0')
            import math
            score = diagnostic(p)["log2_value"]-Q(9,80)*math.log2(x+1)
            if score > maxlog:
                maxlog, maxx = score, x
            p = forward(p, x)
            o += x & 1
            t += 1
            x = step(x)
        if not (x in (1, 2)):
            raise AssertionError('x in (1, 2)')
        rows.append(dict(source=n, distinct_terms=t, maximum_state=maxx,
                         max_log2_normalized=float(maxlog)))
    print(json.dumps(dict(test="subcritical_growth_panel", rows=rows,
                         positive_cycle_lambda="3/4; complete later terms decrease",
                         scope="finite complete source controls; no global bound")), flush=True)
    for j in (2, 3, 4, 5, 6, 7):
        print(json.dumps(dict(test="fresh_population", **fresh_survival(31,j))), flush=True)
    # Native minus defeats every finite endpoint ceiling at the 5,7,10 cycle.
    x, prod = 5, Q(1)
    for _ in range(3):
        prod *= Q(3 if x & 1 else 1, 2)
        x = (3*x-1)//2 if x & 1 else x//2
    if not (x == 5 and prod == Q(9, 8)):
        raise AssertionError('x == 5 and prod == Q(9, 8)')
    # Native-five mean and source-tail losses are unchanged.
    if not (Q(5, 2) > Q(5, 4) ** 4 and Q(1, 2) > Q(4, 5) ** 4):
        raise AssertionError('Q(5, 2) > Q(5, 4) ** 4 and Q(1, 2) > Q(4, 5) ** 4')
    if not (Q(5, 4) + Q(4, 5) > 2 and Q(5, 4) > 1):
        raise AssertionError('Q(5, 4) + Q(4, 5) > 2 and Q(5, 4) > 1')
    print(json.dumps(dict(test="native_controls", minus_cycle="9/8",
                         five_quarter_mean="greater than one", five_tail="(5/4)^(1/4)>1")))
