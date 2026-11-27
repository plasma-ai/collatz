"""Exact first test of two actual paired-return operations.

All sources are finite convergent controls. A valid rational composition is
not called an ordinary descent unless its final original is a positive integer.
Run through the evidence entry point.
"""

from collections import Counter, defaultdict
from fractions import Fraction as F
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent


def val(x, prime):
    x = F(x)
    if not x:
        return 10**9
    out = 0
    a, b = (abs(x.numerator), x.denominator)
    while a % prime == 0:
        a //= prime
        out += 1
    while b % prime == 0:
        b //= prime
        out -= 1
    return out


def T(x):
    x = F(x)
    if not x.denominator % 2:
        raise AssertionError('failed: x.denominator % 2')
    return (3 * x + 1) / 2 if x.numerator % 2 else x / 2


def iterate(x, steps):
    for _ in range(steps):
        x = T(x)
    return x


def history(n):
    h = (n - 1) // 2
    x, y, sx, sy, B = (3 * h + 2, h, 0, 0, 0)
    rows, buckets = ([], defaultdict(list))
    floor = True
    for t in range(10000):
        a = 1 + sx - sy
        c = 3 ** max(-a, 0) * (x + 1) - 3 ** max(a, 0) * (y + 1)
        floor = floor and x >= n
        rows.append(dict(t=t, x=x, y=y, s=sy, B=B, a=a, c=c, original_floor=floor))
        if c:
            buckets[a, c].append(t)
        if x == 1 or y == 1:
            break
        ex, ey = (x % 2, y % 2)
        if ey:
            B = 3 * B + 2**t
        sx += ex
        sy += ey
        x, y = (int(T(x)), int(T(y)))
    else:
        raise AssertionError('control did not terminate')
    loops = []
    for times in buckets.values():
        for i, t in enumerate(times):
            for u in times[i + 1 :]:
                row, end = (rows[t], rows[u])
                L, r = (u - t, end['s'] - row['s'])
                if not r:
                    continue
                D = 2**L - 3**r
                C = 2**L * end['y'] - 3**r * row['y']
                kappa = F(D * row['B'] - 2**t * C, D * 3 ** row['s'])
                V = val(h + kappa, 2)
                if not V >= u:
                    raise AssertionError('failed: V >= u')
                loops.append(
                    dict(
                        t=t,
                        L=L,
                        r=r,
                        s=row['s'],
                        a=row['a'],
                        c=row['c'],
                        D=D,
                        C=C,
                        kappa=kappa,
                        V=V,
                        v3k=val(kappa, 3),
                        floor=end['original_floor'],
                    )
                )
    return (h, rows, loops)


def operation(z, loop, direction):
    beta = F(3 ** loop['r'], 2 ** loop['L'])
    slope = beta if direction == 'delete' else 1 / beta
    return slope * (z + loop['kappa']) - loop['kappa']


def verify_operation(z, zz, loop, direction):
    t, L = (loop['t'], loop['L'])
    left, right = (t, t + L) if direction == 'delete' else (t + L, t)
    for source, new in [(z, zz), (3 * z + 2, 3 * zz + 2)]:
        if not iterate(new, left) == iterate(source, right):
            raise AssertionError('failed: iterate(new, left) == iterate(source, right)')


def serial(x):
    if isinstance(x, F):
        return str(x)
    raise TypeError(type(x))


def main():
    sources = [27, 703, 5535, 17023, 23547, 357917631]
    output = {
        'sources': [],
        'ordinary_descent_witnesses': [],
        'integral_examples': [],
        'invalid_cancellation_examples': [],
        'resonance_examples': [],
        'positive_rational_descent_examples': [],
    }
    for n in sources:
        h, rows, loops = history(n)
        counts = Counter()
        all_single_integral = []
        for i, first in enumerate(loops):
            for d1 in ['insert', 'delete']:
                z = operation(h, first, d1)
                if not z.denominator % 2:
                    raise AssertionError('failed: z.denominator % 2')
                if z.denominator == 1:
                    all_single_integral.append((i, d1, int(z)))
                for j, second in enumerate(loops):
                    if i == j:
                        continue
                    for d2 in ['insert', 'delete']:
                        counts['pairs'] += 1
                        if first['v3k'] < 0 and second['v3k'] < 0:
                            beta2_v = second['r'] if d2 == 'delete' else -second['r']
                            off2_v = second['v3k'] + (
                                0 if d2 == 'delete' else -second['r']
                            )
                            term1_v = val(z, 3) + beta2_v
                            if term1_v != off2_v and min(term1_v, off2_v) < 0:
                                counts['excluded_unequal_ternary'] += 1
                                continue
                        counts['ternary_resonance'] += 1
                        domain = second['t'] + (second['L'] if d2 == 'delete' else 0)
                        valid = val(z - h, 2) >= domain
                        zz = operation(z, second, d2)
                        if valid:
                            if not zz.denominator % 2:
                                raise AssertionError('failed: zz.denominator % 2')
                            counts['valid_resonance'] += 1
                        if len(output['resonance_examples']) < 5:
                            output['resonance_examples'].append(
                                dict(
                                    n=n,
                                    i=i,
                                    j=j,
                                    first=first,
                                    second=second,
                                    d1=d1,
                                    d2=d2,
                                    z=z,
                                    zz=zz,
                                    valid=valid,
                                    required_bits=domain,
                                    preserved_bits=val(z - h, 2),
                                )
                            )
                        if zz.denominator == 1:
                            counts['integral'] += 1
                            counts[
                                'integral_identity'
                                if zz == h
                                else 'integral_nonidentity'
                            ] += 1
                            if len(output['integral_examples']) < 8:
                                output['integral_examples'].append(
                                    dict(
                                        n=n,
                                        first=first,
                                        second=second,
                                        d1=d1,
                                        d2=d2,
                                        z=z,
                                        zz=zz,
                                        valid=valid,
                                    )
                                )
                            if valid:
                                counts['valid_integral'] += 1
                            if 0 <= zz < h:
                                counts['smaller_integral'] += 1
                                witness = dict(
                                    n=n,
                                    first=first,
                                    second=second,
                                    d1=d1,
                                    d2=d2,
                                    z=z,
                                    zz=zz,
                                    valid=valid,
                                    required_bits=domain,
                                    preserved_bits=val(z - h, 2),
                                )
                                if valid:
                                    verify_operation(F(h), z, first, d1)
                                    verify_operation(z, zz, second, d2)
                                    counts['valid_smaller_integral'] += 1
                                    if len(output['ordinary_descent_witnesses']) < 20:
                                        output['ordinary_descent_witnesses'].append(
                                            witness
                                        )
                                elif len(output['invalid_cancellation_examples']) < 5:
                                    output['invalid_cancellation_examples'].append(
                                        witness
                                    )
                        elif valid and 0 <= zz < h:
                            counts['valid_smaller_nonintegral'] += 1
                            if len(output['positive_rational_descent_examples']) < 5:
                                verify_operation(F(h), z, first, d1)
                                verify_operation(z, zz, second, d2)
                                output['positive_rational_descent_examples'].append(
                                    dict(
                                        n=n,
                                        first=first,
                                        second=second,
                                        d1=d1,
                                        d2=d2,
                                        z=z,
                                        zz=zz,
                                        denominator=zz.denominator,
                                    )
                                )
        row = dict(
            n=n,
            steps=len(rows) - 1,
            loops=len(loops),
            counts=dict(counts),
            singles=all_single_integral,
            single_negative_valuation=sum((w['v3k'] < 0 for w in loops)),
            floor_loops=sum((w['floor'] for w in loops)),
        )
        output['sources'].append(row)
        print(json.dumps(row), flush=True)
    return output


if __name__ == '__main__':
    main()
