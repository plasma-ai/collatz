"""Exact adjacent-denominator cancellation and signed grouping checks.

All checks are finite identities. The all-orders estimates are proved in
attack.md; no asymptotic statement is inferred from this computation.
"""

from fractions import Fraction as F
from functools import reduce
from math import gcd, lcm, prod

CHECKS = 0

from util.harness import ck


def check(condition, label):
    global CHECKS
    CHECKS += 1
    ck(condition, label)


def valuation(n, p):
    n = abs(n)
    if not n:
        raise ValueError('valuation of zero')
    if p == 2:
        return (n & -n).bit_length() - 1
    answer = 0
    while n % p == 0:
        n //= p
        answer += 1
    return answer


def outside(n):
    n = abs(n)
    if not n:
        return 0
    return n // (2 ** valuation(n, 2) * 3 ** valuation(n, 3))


def vector(q):
    ds = list(range(2, q + 2))
    hs = [3**d - 2 ** (d + 1) for d in ds]
    cs = [F(3**d, h) for d, h in zip(ds, hs)]
    aa = [3 ** (3 * d) for d in ds]
    bb = [2 ** (3 * (d + 1)) for d in ds]
    delta = lcm(*hs)
    rows = [(delta * prod(aa), 9 * delta * prod(aa))]
    for j in range(q - 1):
        coefficient = delta * (cs[j + 1] - cs[j])
        check(coefficient.denominator == 1, 'integral difference coefficient')
        rows.append((0, int(coefficient) * prod(bb[: j + 1]) * prod(aa[j + 1 :])))
    rows.append((0, -int(delta * cs[-1]) * prod(bb)))
    return rows, hs, delta, 3 * sum(ds), 3 * sum(d + 1 for d in ds)


def groups(rows, cuts):
    result = []
    last = 0
    for stop in [*cuts, len(rows)]:
        result.append(tuple(sum(row[j] for row in rows[last:stop]) for j in (0, 1)))
        last = stop
    content = reduce(gcd, (abs(x) for row in result for x in row))
    return [(u // content, v // content) for u, v in result], content


def finite_exits(levels):
    """One positive seed realizes levels+1 plateaus; it changes with levels."""
    ds = [1] + [d for d in range(2, levels + 3) for _ in range(3)]
    power = carry = clock = 0
    for left, right in zip(ds, ds[1:]):
        carry = 3**left * carry + 2**clock
        power += left
        clock += right + 1
    modulus = 2 ** (clock + 1)
    bank = ((2**clock - carry) * pow(3**power, -1, modulus)) % modulus
    check(bank > 0 and bank % 2 == 1, 'positive odd realizer')
    exits = [3 * bank]
    for left, right in zip(ds, ds[1:]):
        numerator = 3**left * bank + 1
        check(valuation(numerator, 2) == right + 1, 'exact reset depth')
        bank = numerator // 2 ** (right + 1)
        exits.append(3**right * bank)
    return exits[::3]


def run():
    partition_total = 0
    for q in range(2, 13):
        rows, hs, delta, D, K = vector(q)
        exits = finite_exits(q)
        Y = exits[0]
        check(valuation(Y + 9, 2) == 12, 'initial offset exact valuation')
        check(
            sum(u * Y + v for u, v in rows) == delta * 2**K * exits[q], 'whole identity'
        )
        a = [valuation(v, 2) for u, v in rows[1:]]
        b = [valuation(v, 3) for u, v in rows[1:]]
        check(
            all(x < y for x, y in zip(a, a[1:])), 'increasing dyadic correction orders'
        )
        check(
            all(x > y for x, y in zip(b, b[1:])), 'decreasing triadic correction orders'
        )
        best = None
        for mask in range(1, 1 << q):
            cuts = [i + 1 for i in range(q) if mask >> i & 1]
            grouped, content = groups(rows, cuts)
            boundary_delta = lcm(*(hs[i - 1] for i in cuts))
            check(
                outside(content) == delta // boundary_delta,
                'exact boundary denominator',
            )
            # Every initial partial sum has the restarted-bank form.
            first = cuts[0]
            start_depth = first + 1
            start_clock = 3 * sum(d + 1 for d in range(2, start_depth))
            tail_power = 3 * sum(range(start_depth, q + 2))
            partial = sum(u * Y + v for u, v in rows[:first])
            offset = F(3**start_depth, hs[first - 1])
            restarted = (
                delta * 2**start_clock * 3**tail_power * (exits[first - 1] + offset)
            )
            check(
                restarted.denominator == 1 and partial == restarted, 'restart identity'
            )
            check(partial > 0, 'positive leading group')
            check(all(v < 0 for u, v in grouped[1:]), 'negative correction groups')
            # Exact common dyadic factor after evaluation; terminal-only
            # correction removes the entire old clock.
            vals = [u * Y + v for u, v in grouped]
            actual_min2 = min(valuation(v, 2) for v in vals)
            expected_min2 = K if first == q else start_clock + 4 * (start_depth + 1)
            check(actual_min2 == expected_min2, 'restart precision price')
            if first == 1:
                m = len(grouped) - 1
                check(
                    outside(grouped[0][0]) == boundary_delta,
                    'leading outside coefficient',
                )
                actual_gcd = reduce(gcd, (outside(v) for v in vals))
                check(outside(Y + 9) % actual_gcd == 0, 'fixed-seed gcd bound')
                cost = boundary_delta * prod(outside(v) for u, v in grouped[1:])
                actual_product = prod(outside(v // reduce(gcd, vals)) for v in vals)
                check(
                    actual_product == cost * outside(Y + 9) // actual_gcd ** (m + 1),
                    'primitive outside product',
                )
                exponent = D + 2 * q - 3 - m * (5 * q + 4)
                if exponent >= 0:
                    check(cost >= 3**exponent, 'coarse spread lower bound')
                score = F(cost, 2**K)
                if best is None or score < best[0]:
                    best = (score, cuts, cost)
            partition_total += 1
        if q in (2, 4, 6, 8, 10, 12):
            print(
                f'q={q} K={K} best_fixed_origin_cuts={best[1]} '
                f'outside_coefficient_floor_bits={best[2].bit_length() - 1}'
            )

    # The denominator separation bound used by the dense-boundary proof.
    hs = {d: 3**d - 2 ** (d + 1) for d in range(2, 82)}
    for d in hs:
        check(hs[d] >= 3 ** (d - 2), 'uniform h lower bound')
        for e in range(d + 1, 82):
            common = gcd(hs[d], hs[e])
            check((3 ** (e - d) - 2 ** (e - d)) % common == 0, 'pair denominator gcd')
            check(common < 3 ** (e - d), 'pair gcd height')
    # Mutation guard: forgetting a retained boundary loses a genuine pole.
    rows, hs, delta, D, K = vector(3)
    grouped, content = groups(rows, [1, 2])
    check(outside(content) != delta, 'retained h3=11 pole cannot be discarded')
    # These bounded-depth controls are outside the strict depth staircase.
    for multiplier, offset, depth, bank, gap in (
        (3, 1, 1, 1, 1),
        (3, -1, 2, 1, 1),
        (5, 1, 2, 1, 3),
    ):
        check(
            2 ** (depth + gap) * bank
            == multiplier**depth * bank + offset * (2**gap - 1),
            'cyclic reset control',
        )
    print(
        f'{CHECKS} exact checks passed across {partition_total} contiguous partitions; '
        'finite realizers are not one infinite integer orbit.'
    )


def moving_first_group_flexibility():
    """Same finite word, arbitrarily chosen permitted common odd gain."""
    for q, cut in ((4, 2), (6, 3), (8, 4), (10, 5)):
        rows, hs, delta, D, K = vector(q)
        grouped, content = groups(rows, [cut])
        (u, v), (zero, w) = grouped
        check(zero == 0 and w < 0, 'two-group form')
        I = outside(w)
        check(I > 1 and gcd(u, I) == 1, 'invertible leading slope')
        base = finite_exits(q)[0]
        full_clock = 3 * sum(d + 1 for d in range(2, q + 3))
        step = 3 * 2 ** (full_clock + 1)
        leading = u * base + v
        for requested in (1, I):
            t = ((requested - leading) * pow(u * step, -1, I)) % I
            y = base + step * t
            gain = gcd(outside(u * y + v), I)
            check(gain == requested, 'requested outside gcd attained')
            actual = y
            for d in range(2, q + 3):
                for _ in range(3):
                    check(valuation(actual + 1, 2) == d + 1, 'CRT lift same exact tape')
                    actual = 3**d * ((actual + 1) // 2 ** (d + 1))
            check(y % 3 == 0 and y // 3 % 2 == 1, 'positive odd initial bank')
        print(
            f'moving cut q={q} j={cut}: both gain 1 and full '
            f'{I.bit_length()}-bit carry-only factor attained on the same finite tape'
        )
    print(f'{CHECKS} exact checks including the moving-start CRT flexibility test.')
