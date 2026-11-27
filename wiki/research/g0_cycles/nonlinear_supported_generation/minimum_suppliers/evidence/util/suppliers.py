"""Exact checks of restricted suppliers and controls; explicit failures exit nonzero."""

from storage import output_path
from fractions import Fraction as Q
import json
from pathlib import Path
from finite_cover import carry, det, make_engine, valuation2


def affine(w, d=1):
    return (Q(3 ** len(w), 2 ** sum(w)), Q(d * carry(w), 2 ** sum(w)))


def apply(h, x):
    return h[0] * x + h[1]


def compose(f, g):
    return (f[0] * g[0], f[0] * g[1] + f[1])


def cycle(w, d=1, mult=3):
    c, a = (0, 0)
    for e in w:
        c = mult * c + 2**a
        a += e
    x = Q(d * c, 2**a - mult ** len(w))
    xs = []
    for e in w:
        xs.append(x)
        x = (mult * x + d) / 2**e
    if not x == xs[0]:
        raise RuntimeError('Requirement failed: x == xs[0]')
    return xs


def least_native(d, stop):
    """Certify every odd start below stop either descends or is the fixed d.

    No gcd filter, size cutoff or length cutoff is used for accepting a row.
    A limit produces an explicit failure instead of silently skipping a start.
    """
    rows = []
    for x0 in range(1, stop, 2):
        if x0 == d:
            rows.append(dict(start=x0, fixed=True))
            continue
        x = x0
        seen = {x0}
        for steps in range(1, 100001):
            y = 3 * x + d
            x = y // 2 ** valuation2(y)
            if x < x0:
                rows.append(dict(start=x0, steps=steps, end=x))
                break
            if not x != x0:
                raise RuntimeError(('smaller cycle', d, x0))
            if x in seen:
                rows.append(dict(start=x0, steps=steps, repeat=x))
                break
            seen.add(x)
        else:
            raise AssertionError(('unresolved start', d, x0))
    return rows


def main():
    H = (Q(121, 384), Q(7, 384))
    tgts = ['11214', '111313', '1111151', '11113131', '111121411', '1111222211']
    for t, vs in enumerate(tgts, 1):
        u, v = ((2,) * 4 + (1,) * t, tuple(map(int, vs)))
        if not (len(v), sum(v)) == (len(u), sum(u)):
            raise RuntimeError(
                'Requirement failed: (len(v), sum(v)) == (len(u), sum(u))'
            )
        if not compose(affine(v), H) == compose(H, affine(u)):
            raise RuntimeError(
                'Requirement failed: compose(affine(v), H) == compose(H, affine(u))'
            )
    P4 = affine((2,) * 4)
    if not (P4[0] - H[0], P4[1] - H[1]) == (Q(1, 768), Q(511, 768)):
        raise RuntimeError(
            'Requirement failed: (P4[0] - H[0], P4[1] - H[1]) == (Q(1, 768), Q(511, 768))'
        )
    H = (Q(11, 18), Q(-13, 18))
    inv22 = (Q(16, 9), Q(-7, 9))
    M = compose(compose(affine((1, 1)), H), inv22)
    if not apply(M, 1) == 1:
        raise RuntimeError('Requirement failed: apply(M, 1) == 1')
    if not compose(affine((3,)), M) == compose(H, affine((1,))):
        raise RuntimeError(
            'Requirement failed: compose(affine((3,)), M) == compose(H, affine((1,)))'
        )
    if not compose(affine((1, 2)), H) == compose(H, affine((2, 1))):
        raise RuntimeError(
            'Requirement failed: compose(affine((1, 2)), H) == compose(H, affine((2, 1)))'
        )
    if not compose(H, affine((1,))) == (Q(11, 12), Q(-5, 12)):
        raise RuntimeError(
            'Requirement failed: compose(H, affine((1,))) == (Q(11, 12), Q(-5, 12))'
        )
    for a in range(2, 101):
        if not compose(affine((1, 1) + (2,) * (a - 2) + (3,)), H) == compose(
            H, affine((2,) * a + (1,))
        ):
            raise RuntimeError(
                'Requirement failed: compose(affine((1, 1) + (2,) * (a - 2) + (3,)), H) == compose(H, affine((2,) * a + (1,)))'
            )
    H73 = (Q(73, 216), Q(-161, 216))
    inv222 = (Q(64, 27), Q(-37, 27))
    M73 = compose(compose(affine((1, 1, 1)), H73), inv222)
    if not apply(M73, 1) == 1:
        raise RuntimeError('Requirement failed: apply(M73, 1) == 1')
    if not compose(affine((1, 4)), M73) == compose(H73, affine((1, 1))):
        raise RuntimeError(
            'Requirement failed: compose(affine((1, 4)), M73) == compose(H73, affine((1, 1)))'
        )
    if not compose(H73, affine((1, 1))) == (Q(73, 96), Q(-31, 96)):
        raise RuntimeError(
            'Requirement failed: compose(H73, affine((1, 1))) == (Q(73, 96), Q(-31, 96))'
        )
    for a in range(3, 101):
        if not compose(affine((1, 1, 1) + (2,) * (a - 3) + (1, 4)), H73) == compose(
            H73, affine((2,) * a + (1, 1))
        ):
            raise RuntimeError(
                'Requirement failed: compose(affine((1, 1, 1) + (2,) * (a - 3) + (1, 4)), H73) == compose(H73, affine((2,) * a + (1, 1)))'
            )
    controls = []
    for mult, d, ws in [
        (3, -1, '12'),
        (3, -1, '1112114'),
        (3, 1, '12'),
        (3, 1, '1112114'),
        (5, 1, '115'),
        (5, 1, '133'),
        (3, 1, '2'),
    ]:
        w = tuple(map(int, ws))
        xs = cycle(w, d, mult)
        if not all((x.denominator == 1 and x.numerator % 2 for x in xs)):
            raise RuntimeError(
                'Requirement failed: all((x.denominator == 1 and x.numerator % 2 for x in xs))'
            )
        controls.append(
            dict(multiplier=mult, offset=d, word=list(w), states=list(map(str, xs)))
        )
    if not apply((Q(11, 18), Q(13, 18)), 7) == 5:
        raise RuntimeError('Requirement failed: apply((Q(11, 18), Q(13, 18)), 7) == 5')
    q1, q2 = (Q(carry((2, 1)), det((2, 1))), Q(carry((2, 2, 1)), det((2, 2, 1))))
    if not (q1, q2, q2 - q1) == (Q(-7), Q(37, 5), Q(72, 5)):
        raise RuntimeError(
            'Requirement failed: (q1, q2, q2 - q1) == (Q(-7), Q(37, 5), Q(72, 5))'
        )
    L, blocks, slopes, states, nexts, brute = make_engine(
        Q(11, 18), 1, 2, 2, 1, 2, 5, 2, 3
    )
    for i, j, M in states:
        lam, mu = (Q(slopes[i, j], L), Q(M, L))
        for q in (q1, q2):
            y = lam * q + mu
            if not (y.numerator % 2 and y.denominator % 2):
                raise RuntimeError(
                    'Requirement failed: y.numerator % 2 and y.denominator % 2'
                )
    for st in states[:: max(1, len(states) // 40)]:
        for bi in range(len(blocks)):
            if not set(nexts(st, bi, True)) == brute(st, bi):
                raise RuntimeError(
                    'Requirement failed: set(nexts(st, bi, True)) == brute(st, bi)'
                )
    w53 = tuple(map(int, '12221111223131123'))
    xs = cycle(w53, 53)
    if not (
        min(xs) == 103 and all((x.denominator == 1 and x.numerator % 2 for x in xs))
    ):
        raise RuntimeError(
            'Requirement failed: min(xs) == 103 and all((x.denominator == 1 and x.numerator % 2 for x in xs))'
        )
    lower = least_native(53, 103)
    if not Q(103, 53) < 3:
        raise RuntimeError('Requirement failed: Q(103, 53) < 3')
    if not det((2, 1)) < 0:
        raise RuntimeError('Requirement failed: det((2, 1)) < 0')
    result = dict(
        controls=controls,
        native53=dict(word=list(w53), states=list(map(str, xs)), lower_starts=lower),
        universal_filter_fixedpoints=list(map(str, (q1, q2))),
        all_checks_passed=True,
    )
    output_path('suppliers.json').write_text(json.dumps(result, indent=2) + '\n')
    print(
        'Exact restricted suppliers, controls, 2-adic filter, decoder cross-check, and native53 minimality: PASS'
    )
    print(
        'Native53 maximum lower-start descent length',
        max((row.get('steps', 0) for row in lower)),
    )
    return result


if __name__ == '__main__':
    main()
