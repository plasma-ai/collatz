"""First tests of real shadow, correction walks, and ordered annular cycles."""

from __future__ import annotations

from fractions import Fraction as F

from util.native import require
from util.return_certificates import step, stern_brocot, trace


def native_word(word, a=3, c=1):
    A, K = (0, 0)
    for i, b in enumerate(word):
        if b:
            A = a * A + c * (1 << i)
            K += 1
    modulus = 1 << len(word)
    r = -A * pow(a**K, -1, modulus) % modulus
    x0 = r + modulus
    x = x0
    xs = [x]
    for b in word:
        require(x % 2 == b, 'x % 2 == b')
        x = (a * x + c) // 2 if b else x // 2
        require(x > 0, 'x > 0')
        xs.append(x)
    return (x0, xs)


def shadow():
    word, isolated = ([], [])
    for j in range(1, 13):
        word += [1] * (4 * j) + [0]
        isolated.append((j, len(word)))
        word += [1] + [0] * j
    k = 0
    for n, b in enumerate(word, 1):
        k += b
        require(3 ** (10 * k) >= 2 ** (11 * n), '3 ** (10 * k) >= 2 ** (11 * n)')
    rows = []
    for a, c in [(3, 1), (3, -1), (5, 1)]:
        x0, xs = native_word(word, a, c)
        eps = [F(0)] * (len(word) + 1)
        eps[-1] = F(c, a - 2)
        for i in range(len(word) - 1, -1, -1):
            eps[i] = (2 * eps[i + 1] + c) / a if word[i] else 2 * eps[i + 1]
        theta, P = (x0 + eps[0], F(1))
        for i, b in enumerate(word):
            require(xs[i] + eps[i] == theta * P, 'xs[i] + eps[i] == theta * P')
            require(
                eps[i + 1] == ((a * eps[i] - c) / 2 if b else eps[i] / 2),
                'eps[i + 1] == ((a * eps[i] - c) / 2 if b else eps[i] / 2)',
            )
            P *= F(a if b else 1, 2)
        require(xs[-1] + eps[-1] == theta * P, 'xs[-1] + eps[-1] == theta * P')
        rows.append(
            dict(
                a=a,
                c=c,
                initial_bits=x0.bit_length(),
                length=len(word),
                isolated_odd_errors=[
                    dict(
                        block=j,
                        error=str(eps[i]),
                        lower_bound=str(F(c * ((1 << j + 1) + a - 2), a * (a - 2))),
                    )
                    for j, i in isolated
                ],
            )
        )
    require(
        F(rows[0]['isolated_odd_errors'][-1]['error']) == F(8193, 3),
        "F(rows[0]['isolated_odd_errors'][-1]['error']) == F(8193, 3)",
    )
    for j, row in enumerate(rows[0]['isolated_odd_errors'], 1):
        require(
            F(row['error']) >= F((1 << j + 1) + 1, 3),
            "F(row['error']) >= F((1 << j + 1) + 1, 3)",
        )
    return dict(
        convention='finite native prefixes; infinite word is not claimed to be a positive-integer itinerary',
        exponent_lower_bound='1/10 at every prefix',
        controls=rows,
    )


def all_positive_corrections():
    rows = []
    candidates = [
        (b, p) for b, p in stern_brocot(15602) if p >= 5 and 1 << p + b < 3**p
    ]
    for b, p in candidates:
        if p not in (7, 12, 41, 306, 359, 665, 14936, 15601):
            continue
        P3 = 3**p
        powers, word, s = (1, [], 0)
        for j in range(1, p + 1):
            powers *= 3
            ns = powers.bit_length() - 1
            word.append(ns - s)
            s = ns
        residue, coeff, inv_two_power = (0, 1, 1)
        for e in word:
            inv_two_power = inv_two_power * pow(1 << e, -1, P3) % P3
            if e == 2:
                residue = (residue - coeff * inv_two_power) % P3
            coeff *= 3
        require(residue, 'residue')
        ds = trace(residue, word)
        require(len(ds) == p + 1, 'len(ds) == p + 1')
        t, W = (F(1), F(0))
        for i, e in enumerate(word):
            delta = 3 * ds[i + 1] - (1 << e) * ds[i]
            require(delta == int(e == 2), 'delta == int(e == 2)')
            t *= F(3, 1 << e)
            W += delta * t
        require(3 * (ds[-1] * t - ds[0]) == W, 'W == 3 * (ds[-1] * t - ds[0])')
        require(F(b) <= W < 2 * b, 'F(b) <= W < 2 * b')
        rows.append(
            dict(
                p=p,
                b=b,
                input_bits=residue.bit_length(),
                correction_per_step=float(W / p),
                relative_displacement=float(F(ds[-1] - ds[0], ds[0])),
                real_return=False,
            )
        )
    return rows


def annulus_cycles(m):
    require(m % 2 == 0, 'm % 2 == 0')
    cut = 3 * m // 2
    done, cycles, best = (set(), [], 0)
    for start in range(m, 2 * m):
        if start in done:
            continue
        seen, path, d = ({}, [], start)
        while d is not None and d not in done and (d not in seen):
            require(m <= d < 2 * m, 'm <= d < 2 * m')
            seen[d] = len(path)
            path.append(d)
            d = step(d, 2 if d < cut else 1)
        if d in seen:
            cycles.append(path[seen[d] :])
        best = max(best, len(path))
        done.update(path)
    return (cycles, best)


def annuli():
    found = []
    max_chain = (0, 0)
    for m in range(2, 1025, 2):
        cycles, best = annulus_cycles(m)
        max_chain = max(max_chain, (best, m))
        if cycles:
            found.append(dict(m=m, cycles=cycles))
    require(
        found == [dict(m=2, cycles=[[2, 3]])], 'found == [dict(m=2, cycles=[[2, 3]])]'
    )
    require(step(15, 1) == 10, 'step(15, 1) == 10')
    require(step(15 // 2, 1) is None, 'step(15 // 2, 1) is None')
    carry_cases = 0
    for m in range(2, 66, 2):
        for q in range(m, 2 * m):
            for r in (0, 1):
                d = 2 * q + r
                letter = 2 if d < 3 * m else 1
                actual = step(d, letter)
                if q < 3 * m // 2:
                    z = (8 * q + 4 * r + 1) // 3
                    quotient, bit = (z // 2, z % 2)
                    expected = 2 * quotient + bit
                    correction = quotient - step(q, 2)
                    predicted = (
                        1 if (q % 3, r) == (1, 1) else -1 if (q % 3, r) == (2, 0) else 0
                    )
                    require(correction == predicted, 'correction == predicted')
                elif (2 * q + r) % 3:
                    expected = None
                else:
                    expected = 2 * ((2 * q + r) // 3)
                require(actual == expected, 'actual == expected')
                carry_cases += 1
    return dict(
        maximum_minimum=1024,
        cycles=found,
        longest_explored_chain=max_chain,
        exact_two_lane_cases=carry_cases,
        failed_halving=dict(
            large_cut_minimum=8,
            edge=[15, 10],
            small_cut_minimum=4,
            projected_edge=[7, 5],
        ),
        scope='first test of all cuts; no all-scale conclusion',
    )


def long_return():
    p3, s, w = (1, 0, [])
    for i in range(400):
        p3 *= 3
        ns = p3.bit_length() - 1
        w.append(ns - s)
        s = ns
    k = 12
    seen = {}
    witness = None
    for j in range(len(w) - k + 1):
        f = tuple(w[j : j + k])
        if f in seen and j - seen[f] > k:
            start, end = (seen[f], j)
            driver = w[start:end]
            p = len(driver)
            total = sum(driver)
            denominator = 3**p - 2**total
            sign = 1 if denominator > 0 else -1
            numerator, prefix = (0, 0)
            for i, e in enumerate(driver, 1):
                prefix += e
                if e == 2:
                    numerator += sign * 3 ** (i - 1) * 2 ** (total - prefix)
            d = F(numerator, denominator)
            ds = [d]
            for e in driver:
                residue = d.numerator * pow(d.denominator, -1, 3) % 3
                delta = 0 if e == 1 else (0, -1, 1)[residue]
                require(
                    residue == 0 if e == 1 else delta == sign,
                    'residue == 0 if e == 1 else delta == sign',
                )
                d = ((1 << e) * d + delta) / 3
                require(d > 0, 'd > 0')
                ds.append(d)
            require(ds[-1] == ds[0], 'ds[-1] == ds[0]')
            if len(set(ds[:-1])) == p:
                witness = dict(
                    k=k,
                    first_occurrence=start,
                    next_occurrence=end,
                    gap=p,
                    future=''.join('AB'[e - 1] for e in f),
                    driver=''.join('AB'[e - 1] for e in driver),
                    rational_start=str(ds[0]),
                    all_states_distinct_before_return=True,
                )
                break
        seen[f] = j
    require(witness is not None, 'witness is not None')
    return witness


def rational_periodic_points():
    ds = [F(4, 7)]
    for _ in range(2):
        d = ds[-1]
        residue = d.numerator * pow(d.denominator, -1, 3) % 3
        delta = (0, -1, 1)[residue]
        ds.append((4 * d + delta) / 3)
    require(ds == [F(4, 7), F(3, 7), F(4, 7)], 'ds == [F(4, 7), F(3, 7), F(4, 7)]')
    return dict(
        driver='B',
        period=2,
        states=list(map(str, ds)),
        scope='native rational residue extension in Z_3; not the real floor map',
    )


def run():
    report = {}
    for name, fn in [
        ('shadow', shadow),
        ('linear_correction', all_positive_corrections),
        ('annuli', annuli),
        ('long_return', long_return),
        ('rational_periodic_points', rational_periodic_points),
    ]:
        report[name] = fn()
    return report
