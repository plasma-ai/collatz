"""Exact arithmetic checks for complete return cells; author evidence."""

from __future__ import annotations

import random
from fractions import Fraction as F
from math import prod

from .checks import require


def valuation(n, p):
    require(n, 'n')
    n = abs(n)
    out = 0
    while n % p == 0:
        out += 1
        n //= p
    return out


def v2(x):
    return valuation(x.numerator, 2) - valuation(x.denominator, 2)


def orbit(word, mult=3, sign=1):
    carry, total = (0, 0)
    for a in word:
        carry = mult * carry + sign * 2**total
        total += a
    den = 2**total - mult ** len(word)
    x = F(carry, den)
    states = []
    for a in word:
        states.append(x)
        require(v2(mult * x + sign) == a, 'v2(mult * x + sign) == a')
        x = (mult * x + sign) / 2**a
    require(x == states[0], 'x == states[0]')
    return (states, den, carry)


def block_data(word, states):
    peaks = [i for i, a in enumerate(word) if a >= 2]
    result = []
    for i, j in zip(peaks, peaks[1:] + [peaks[0] + len(word)]):
        v = 3 * (states[i] + 1) / 2
        vn = 3 * (states[j % len(word)] + 1) / 2
        q, s = (word[i] - 1, j - i)
        landing = (v - 1) / 2**q
        t = (landing + 1) / 2**s
        require(
            v2(v - 1) == q and v2(landing + 1) == s and (v2(t) == 0),
            'v2(v - 1) == q and v2(landing + 1) == s and (v2(t) == 0)',
        )
        require(vn == 3**s * t, 'vn == 3 ** s * t')
        require(
            2 ** (q + s) * vn == 3**s * (v + 2**q - 1),
            '2 ** (q + s) * vn == 3 ** s * (v + 2 ** q - 1)',
        )
        result.append((v, q, s, t))
    require(
        sum((s for _, _, s, _ in result)) == len(word),
        'sum((s for _, _, s, _ in result)) == len(word)',
    )
    require(
        sum((q + s for _, q, s, _ in result)) == sum(word),
        'sum((q + s for _, q, s, _ in result)) == sum(word)',
    )
    require(
        prod(((v + 2**q - 1) / v for v, q, _, _ in result))
        == F(2 ** sum(word), 3 ** len(word)),
        'prod(((v + 2 ** q - 1) / v for v, q, _, _ in result)) == F(2 ** sum(word), 3 ** len(word))',
    )
    if min(states) > 0:
        probs = [F(2**q - 1) / (v + 2**q - 1) for v, q, _, _ in result]
        exact_defect = 1 - F(3 ** len(word), 2 ** sum(word))
        require(all((0 < p < 1 for p in probs)), 'all((0 < p < 1 for p in probs))')
        require(
            exact_defect == 1 - prod((1 - p for p in probs)),
            'exact_defect == 1 - prod((1 - p for p in probs))',
        )
        require(exact_defect <= sum(probs), 'exact_defect <= sum(probs)')
        require(
            sum(probs) < sum((1 / (2**s * t) for _, _, s, t in result)),
            'sum(probs) < sum((1 / (2 ** s * t) for _, _, s, t in result))',
        )
    physical_product = prod(((3 * x + 1) / (3 * x) for x in states))
    grouped_product = prod(
        ((1 - F(1, 3**s * t)) / (1 - F(1, 2**s * t)) for _, _, s, t in result)
    )
    require(physical_product == grouped_product, 'physical_product == grouped_product')
    return result


def physical_path(start, length):
    x, states, word = (start, [], [])
    for _ in range(length):
        states.append(x)
        a = valuation(3 * x + 1, 2)
        word.append(a)
        x = (3 * x + 1) // 2**a
    return (states + [x], word)


def affine(word, mult=3, sign=1):
    """2^A x_out = 3^k x_in + C."""
    c, a = (0, 0)
    for e in word:
        c = mult * c + sign * 2**a
        a += e
    return (len(word), a, c)


def middle_residue(past, future, mult=3, sign=1):
    """Exact cylinder for an odd middle state, with arbitrary odd past start.

    Past imposes one residue modulo 3^len(past); future imposes
    one residue modulo 2^(sum(future)+1), including odd terminal parity.
    Their CRT intersection has exactly the displayed modulus.
    """
    k, a, c = affine(past, mult, sign)
    m3 = mult**k
    r3 = c * pow(2**a, -1, m3) % m3 if m3 > 1 else 0
    k, a, c = affine(future, mult, sign)
    m2 = 2 ** (a + 1)
    r2 = (2**a - c) * pow(mult**k, -1, m2) % m2
    r = r2 + m2 * ((r3 - r2) * pow(m2, -1, m3) % m3) if m3 > 1 else r2
    return (r, m2 * m3)


def in_interval_count(r, m, lo, hi):
    """Number of integers r mod m in the CLOSED rational interval."""

    def fl(x):
        return x.numerator // x.denominator

    def ce(x):
        return -fl(-x)

    return max(0, fl((hi - r) / m) - ce((lo - r) / m) + 1)


def guarded_interval(past, future, lo, hi):
    """Allowed real central values with all displayed states in [lo,hi]."""
    left, right = (lo, hi)
    for j in range(1, len(future) + 1):
        k, a, c = affine(future[:j])
        left = max(left, (2**a * lo - c) / 3**k)
        right = min(right, (2**a * hi - c) / 3**k)
    for j in range(1, len(past) + 1):
        k, a, c = affine(past[-j:])
        left = max(left, (3**k * lo + c) / 2**a)
        right = min(right, (3**k * hi + c) / 2**a)
    return (left, right)


def check_crt_paths():
    count = 0
    for start in range(1, 600, 2):
        xs, w = physical_path(start, 24)
        for j in range(6, 19):
            for past, future in [(0, 6), (3, 3), (6, 0), (2, 4), (4, 2)]:
                r, m = middle_residue(w[j - past : j], w[j : j + future])
                require((xs[j] - r) % m == 0, '(xs[j] - r) % m == 0')
                for x in (r + m, r + 2 * m):
                    y = x
                    for a in w[j : j + future]:
                        require(
                            valuation(3 * y + 1, 2) == a, 'valuation(3 * y + 1, 2) == a'
                        )
                        y = (3 * y + 1) // 2**a
                    y = x
                    for a in reversed(w[j - past : j]):
                        require((2**a * y - 1) % 3 == 0, '(2 ** a * y - 1) % 3 == 0')
                        y = (2**a * y - 1) // 3
                        require(y % 2, 'y % 2')
                count += 1
    return count


def quotient_fold_tests():
    """Keep the exact context residue and both incident quotient rows.

    Unlike a successor swap this changes coordinates of the same source;
    no folded row is asserted to be another unit-offset Collatz row.
    """
    count = 0
    carry_labels = set()
    for start in range(1, 1600, 2):
        xs, w = physical_path(start, 28)
        for length in (1, 2, 4, 8):
            modulus = 2 * 3**length
            previous = None
            for j in range(length, 28):
                r, m = middle_residue(w[j - length : j], [])
                require(m == modulus, 'm == modulus')
                z = F(xs[j] - r, m)
                require(z.denominator == 1 and z >= 0, 'z.denominator == 1 and z >= 0')
                rnext, _ = middle_residue(w[j + 1 - length : j + 1], [])
                znext = F(xs[j + 1] - rnext, m)
                carry = F(3 * r + 1 - 2 ** w[j] * rnext, m)
                require(carry.denominator == 1, 'carry.denominator == 1')
                require(1 - 2 ** w[j] <= carry <= 2, '1 - 2 ** w[j] <= carry <= 2')
                require(
                    2 ** w[j] * znext == 3 * z + carry,
                    '2 ** w[j] * znext == 3 * z + carry',
                )
                if previous is not None:
                    require(previous == (z, r), 'previous == (z, r)')
                previous = (znext, rnext)
                carry_labels.add((w[j], int(carry)))
                count += 1
    controls = []
    for mult, sign, w in [
        (3, 1, [2]),
        (3, -1, [1, 2]),
        (3, -1, [1, 1, 1, 2, 1, 1, 4]),
        (5, 1, [1, 1, 5]),
        (5, 1, [1, 3, 3]),
    ]:
        xs, _, _ = orbit(w, mult, sign)
        for length in (1, 2, 4, 8):
            modulus = 2 * mult**length
            zs = []
            for j, x in enumerate(xs):
                past = [w[(j + i) % len(w)] for i in range(-length, 0)]
                nextpast = past[1:] + [w[j]]
                r, _ = middle_residue(past, [], mult, sign)
                rn, _ = middle_residue(nextpast, [], mult, sign)
                z = (x - r) / modulus
                zn = (xs[(j + 1) % len(xs)] - rn) / modulus
                carry = F(mult * r + sign - 2 ** w[j] * rn, modulus)
                require(
                    z.denominator == zn.denominator == carry.denominator == 1,
                    'z.denominator == zn.denominator == carry.denominator == 1',
                )
                require(z >= 0 and zn >= 0, 'z >= 0 and zn >= 0')
                require(
                    2 ** w[j] * zn == mult * z + carry,
                    '2 ** w[j] * zn == mult * z + carry',
                )
                zs.append(int(z))
            controls.append([mult, sign, length, zs])
    return {
        'ordinary_incident_rows': count,
        'distinct_observed_carries': len(carry_labels),
        'comparison_folds': controls,
    }


def shifted_run_core(runs):
    """P^r_i E^t_i starts, in y=(x+5)/6; all t_i here equal 1.

    4^t_i y_next = (9/8)^r_i 3^t_i y + C_t_i.
    Rotate at a longest P run, clear the forced power 8^r_0.
    """
    at = max(range(len(runs)), key=runs.__getitem__)
    runs = runs[at:] + runs[:at]
    word = [a for r in runs for a in [1, 2] * r + [2]]
    xs, delta, rho = orbit(word)
    y = (xs[0] + 5) / 6
    core = y * delta / 8 ** runs[0]
    require(core.denominator == 1, 'core.denominator == 1')
    core = int(core)
    require(y / 8 ** runs[0] == F(core, delta), 'y / 8 ** runs[0] == F(core, delta)')
    return (word, xs, delta, rho, core, runs)


def test_controls_and_packing():
    rng = random.Random(11931)
    count = 0
    for k, a in [(5, 8), (12, 20), (41, 65), (77, 123), (306, 485), (30, 48)]:
        for _ in range(20):
            cuts = [0] + sorted(rng.sample(range(1, a), k - 1)) + [a]
            w = [y - x for x, y in zip(cuts, cuts[1:])]
            xs, _, _ = orbit(w)
            block_data(w, xs)
            count += 1
    xs, _, _ = orbit([2])
    data = block_data([2], xs)
    require(data == [(F(3), 1, 1, F(1))], 'data == [(F(3), 1, 1, F(1))]')
    require(
        max((v for v, _, _, _ in data)) == F(3, 2) * (max(xs) + 1),
        'max((v for v, _, _, _ in data)) == F(3, 2) * (max(xs) + 1)',
    )
    controls = []
    for mult, sign, w in [
        (3, -1, [1, 2]),
        (3, -1, [1, 1, 1, 2, 1, 1, 4]),
        (5, 1, [1, 1, 5]),
        (5, 1, [1, 3, 3]),
    ]:
        xs, _, _ = orbit(w, mult, sign)
        require(
            all((x.denominator == 1 and x > 0 for x in xs)),
            'all((x.denominator == 1 and x > 0 for x in xs))',
        )
        shift = F(sign, mult - 2)
        vs = [mult * (xs[j] + shift) / 2 for j, a in enumerate(w) if a >= 2]
        qs = [a - 1 for a in w if a >= 2]
        require(
            prod(((v + shift * (2**q - 1)) / v for v, q in zip(vs, qs)))
            == F(2 ** sum(w), mult ** len(w)),
            'prod(((v + shift * (2 ** q - 1)) / v for v, q in zip(vs, qs))) == F(2 ** sum(w), mult ** len(w))',
        )
        controls.append([mult, sign, list(map(str, xs))])
    pts = {}
    for v in range(3, 60000, 6):
        q = valuation(v - 1, 2)
        ell = (v - 1) // 2**q
        s = valuation(ell + 1, 2)
        t = (ell + 1) // 2**s
        vn = 3**s * t
        require(
            2 ** (q + s) * vn == 3**s * (v + 2**q - 1),
            '2 ** (q + s) * vn == 3 ** s * (v + 2 ** q - 1)',
        )
        require(
            F(2**q) < 2 * F(3, 2) ** s * v / vn, 'F(2 ** q) < 2 * F(3, 2) ** s * v / vn'
        )
        require(t % 2 and t >= 1, 't % 2 and t >= 1')
        pts.setdefault(vn, s)
    vv = max(pts)
    for j, s in enumerate(sorted(pts.values(), reverse=True), 1):
        require((2 * j - 1) * 3**s <= vv, '(2 * j - 1) * 3 ** s <= vv')
    return (count, len(pts), controls)
