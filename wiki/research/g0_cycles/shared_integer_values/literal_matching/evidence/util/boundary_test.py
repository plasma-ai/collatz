"""Try the short two-sided carry certificate, with exact cap witnesses."""
from fractions import Fraction
from pathlib import Path
import json
from bit_transport import cap, rational_cycle, trajectory

def data(e):
    c = 0
    s = 0
    for v in e:
        c = 3 * c + (1 << s)
        s += v
    d = (1 << s) - 3 ** len(e)
    return (c, d)

def ceil_log(x, base):
    v, n = (1, 0)
    while v < x:
        v *= base
        n += 1
    return n

def crt(a, m, b, n):
    return a + m * ((b - a) * pow(m, -1, n) % n)

def construct(k, total, seed):
    bar = sum((3 ** (k - 1 - j) * (1 << (total * j + k - 1) // k) for j in range(k)))
    d = (1 << total) - 3 ** k
    bound = Fraction(bar, d)
    b = ceil_log(bound, 2) + ceil_log(k, 2) + 2
    h = ceil_log(bound, 3)
    e, ys, end = trajectory(3, 1, seed, k)
    s = 0
    prefix = []
    for j, v in enumerate(e, 1):
        s += v
        if s * k > total * j + k - 1:
            break
        prefix.append(v)
    first_fail = len(prefix) + 1
    back = []
    z = seed
    for _ in range(h):
        if not z % 3:
            raise AssertionError('Failed obligation: z % 3')
        v = 2 if z % 3 == 1 else 3
        while ((1 << v) * z - 1) // 3 % 3 == 0:
            v += 2
        before = ((1 << v) * z - 1) // 3
        if not (3 * before + 1 == (1 << v) * z and before > 1 and before % 2):
            raise AssertionError('Failed obligation: 3 * before + 1 == (1 << v) * z and before > 1 and before % 2')
        back.append(v)
        z = before
    suffix = list(reversed(back))
    length = k - len(prefix) - len(suffix)
    twos = total - sum(prefix) - sum(suffix) - length
    if not 0 <= twos <= length:
        raise AssertionError('Failed obligation: 0 <= twos <= length')
    middle = [1] * (length - twos) + [2] * twos
    w = prefix + middle + suffix
    if not (len(w) == k and sum(w) == total and cap(w)):
        raise AssertionError('Failed obligation: len(w) == k and sum(w) == total and cap(w)')
    c, d = data(w)
    fixed = Fraction(c, d)
    if not seed < fixed:
        raise AssertionError('Failed obligation: seed < fixed')
    vals = rational_cycle(w)
    if not min(vals) > 1:
        raise AssertionError('Failed obligation: min(vals) > 1')
    r2 = c * pow(d, -1, 1 << b) % (1 << b)
    r3 = c * pow(d, -1, 3 ** h) % 3 ** h
    combined = crt(r2, 1 << b, r3, 3 ** h)
    if not (r2 == seed and r3 == seed and (combined == seed)):
        raise AssertionError('Failed obligation: r2 == seed and r3 == seed and (combined == seed)')
    full = c * pow(d, -1, 1 << total + 1) % (1 << total + 1)
    if not full > fixed:
        raise AssertionError('Failed obligation: full > fixed')
    if not (d > 1 and c % d):
        raise AssertionError('Failed obligation: d > 1 and c % d')
    trueword, _, actual_end = trajectory(3, 1, seed, k)
    first_mismatch = next((i + 1 for i, (a, bv) in enumerate(zip(w, trueword)) if a != bv))
    first_bit = next((q for q in range(b + 1, total + 2) if c * pow(d, -1, 1 << q) % (1 << q) > fixed))
    return dict(K=k, E=total, seed=seed, bound=str(bound), bound_approx=float(bound), b=b, h=h, prefix=prefix, middle_ones=length - twos, middle_twos=twos, suffix=suffix, first_cap_failure_of_actual=first_fail, first_changed_exponent=first_mismatch, first_rejecting_bit=first_bit, fixed=str(fixed), fixed_approx=float(fixed), min_value=str(min(vals)), lowbit=r2, three_adic=r3, crt=combined, actual_end=actual_end, Delta=str((c - d * full) // (1 << total + 1)), q=str(fixed.denominator))

def main():
    out = []
    for k, e in [(306, 485), (971, 1539)]:
        for seed in [41, 71]:
            row = construct(k, e, seed)
            out.append(row)
            print({x: row[x] for x in ['K', 'E', 'seed', 'bound_approx', 'b', 'h', 'fixed_approx', 'first_changed_exponent', 'first_rejecting_bit', 'crt']})
    if not out:
        raise AssertionError('Failed obligation: out')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out, indent=2) + '\n')
if __name__ == '__main__':
    main()
