"""Scope checks and exact first tests of the two repaired constructions."""

from __future__ import annotations

from fractions import Fraction

from .selection_probe import christoffel, data, is_balanced, numerators, orbit, require


def step(x: int | Fraction, s: int = 1, m: int = 3) -> Fraction:
    """Evaluate the native shortcut on an odd-denominator rational."""
    x = Fraction(x)
    require(x.denominator % 2 == 1, '2-adic integral input')
    return (m * x + s) / 2 if x.numerator % 2 else x / 2


def normal_form() -> dict[str, object]:
    """Check matched-block transport and the necessary output-parity condition."""
    cases = 0
    for s, start in [(1, 1), (5, 19), (5, 23), (7, 5), (13, 319), (2617, 10339)]:
        source = orbit(s, start)
        for i, n in enumerate(source):
            for length in range(9):
                w = tuple(source[(i + t) % len(source)] % 2 for t in range(length))
                for delta in range(-16, 17):
                    y = Fraction(n + delta)
                    valid = True
                    odds = 0
                    for t, e in enumerate(w):
                        if y.denominator != 1 or y.numerator % 2 != e:
                            valid = False
                            break
                        require(
                            y
                            == source[(i + t) % len(source)]
                            + Fraction(3**odds * delta, 2**t),
                            'prefix difference',
                        )
                        y = step(y, s)
                        odds += e
                    require(valid == (delta % 2**length == 0), 'dyadic equivalence')
                    cases += 1
        anchors = {1: s, 0: 2 * s}
        for i, y in enumerate(source):
            e = y % 2
            f = source[(i + 1) % len(source)] % 2
            delta = y - anchors[e]
            gap = step(anchors[e], s) - anchors[f]
            rhs = Fraction((1 + 2 * e) * delta, 2) + gap
            require(
                delta % 2 == 0 and rhs == source[(i + 1) % len(source)] - anchors[f],
                'terminal-reference normal form',
            )
    lhs = step(Fraction(3 + 5, 2))
    rhs = (step(3) + step(5)) / 2
    require(lhs != rhs, 'row mean needs output parity')
    native_lhs = step(Fraction(19 + 49, 2), 5)
    native_rhs = (step(19, 5) + step(49, 5)) / 2
    require(native_lhs != native_rhs, 'same-cycle native parity counterexample')
    return {
        'checked': cases,
        'mean_without_parity': [str(lhs), str(rhs)],
        'native_mean_without_parity': [str(native_lhs), str(native_rhs)],
        'terminal_reference': 'gaps are s,0,0,-s for 11,10,01,00',
    }


def bounded_width_repair() -> dict[str, object]:
    """Construct the exact high-minimum nonbalanced width-below-four witness."""
    p, k = (27, 17)
    w = christoffel(p, k)
    for i in range(p - 1):
        if w[i] == w[i + 1]:
            continue
        v = (*w[:i], w[i + 1], w[i], *w[i + 2 :])
        d, ns = numerators(v)
        if min(ns) > 25 * d and max(ns) < 4 * min(ns) and (not is_balanced(v)):
            from math import gcd

            g = gcd(ns[0], d)
            labels = [n // g for n in ns]
            j = labels.index(min(labels))
            labels = labels[j:] + labels[:j]
            require(
                orbit(d // g, labels[0]) == labels, 'literal high-min width witness'
            )
            return {
                's': d // g,
                'labels': labels,
                'p': p,
                'k': k,
                'min_over_s': str(Fraction(min(ns), d)),
                'max_over_min': str(Fraction(max(ns), min(ns))),
                'word': ''.join(str(n % 2) for n in labels),
            }
    raise ArithmeticError('no bounded-width witness')


def negative_mean() -> dict[str, object]:
    """Check the literal positive unit mean path and its nonzero closing defect."""
    s, z, start = (1, -17, 4079)
    w = tuple(int(c) for c in '11110111000')
    x = start
    y = (x + z) // 2
    xs, ys, zs = ([], [], [])
    for e in w:
        require(x % 2 == z % 2 == y % 2 == e, 'negative-mean matching parity')
        require(y > 0 and y < x, 'positive smaller row')
        xs.append(x)
        ys.append(y)
        zs.append(z)
        x, z, y = (int(step(a)) for a in (x, z, y))
        require(2 * y == x + z, 'unit mean commutation')
    require(z == -17, 'negative anchor closes')
    require(y != ys[0] and x != start, 'local mean does not create closure')
    offset_tests = []
    a, _n, q = data(w)
    d = q - a
    for s in (1, 5, 7, 71, 2617):
        x0 = s * -17 % q + 2 * q
        x = x0
        for e in w:
            require(x % 2 == e, 'scaled negative template prefix')
            x = int(step(x, s))
        require((x - x0) % abs(d) == 0, 'negative factor transfers at every offset')
        offset_tests.append([s, x0, x])
    return {
        'source': xs,
        'output': ys,
        'negative': zs,
        'source_endpoint': int(step(xs[-1])),
        'output_endpoint': int(step(ys[-1])),
        'offset_tests': offset_tests,
    }
