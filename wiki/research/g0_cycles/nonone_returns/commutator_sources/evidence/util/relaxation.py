"""Monotone numerator intervals plus two conductor admissions are insufficient.

This is a counterexample to the relaxation only. The displayed numerator
pair cannot be realized by native paired words from the displayed inputs.
"""

from pathlib import Path
import json

from .arithmetic import need, rho, word

HERE = Path(__file__).resolve().parents[1] / 'output'


def native_prefix(x, count):
    out = []
    for _ in range(count):
        t = 3 * x + 1
        e = (t & -t).bit_length() - 1
        out.append(e)
        x = t >> e
    return out


def main():
    hi = [0] * 8 + [2] * 15
    lo = list(reversed(hi))
    w = word(hi)
    k, a = len(w), sum(w)
    u, v = 1 << a, 3**k
    delta, sigma = u - v, u + v
    rmin, rmax = rho(word(lo)), rho(w)
    X, Y = 73, 199
    ra, rb = u * Y - v * X, u * X - v * Y
    need((k, a) == (76, 122) and delta > 0, 'positive equal half counts')
    need(rmin <= rb < ra <= rmax, 'both sharp monotone numerator intervals')
    need(
        ra % 126 == rb % 126 == rmin % 126 == rmax % 126,
        'all elementary-move congruences',
    )
    need(
        X % 18 == Y % 18 == 1 and (Y - X) % 4 == 2,
        'ordinary boundary inputs and possible starting gap',
    )
    need(
        (ra + rb) == delta * (X + Y) and ra - rb == sigma * (Y - X),
        'both conductors admitted by the same positive inputs',
    )
    need(
        (v * ra + u * rb) == (u * u - v * v) * X
        and (v * rb + u * ra) == (u * u - v * v) * Y,
        'full source fixed-point algebra',
    )
    px, py = native_prefix(X, 5), native_prefix(Y, 5)
    need(
        px[:2] == [2, 1] and py == [1, 1, 2, 2, 3],
        'actual native words refute the relaxed realization',
    )

    # The algebraic transport is not peculiar to the Collatz multiplier.
    def general_rho(labels, multiplier, forcing):
        r = total = 0
        for e in word(labels):
            r = multiplier * r + forcing * (1 << total)
            total += e
        return r

    for m in (3, 5):
        for f in (-1, 1):
            constants = (
                2 * f * m * m * (m + 4),
                2 * f * m**3 * (m + 4),
                4 * f * m * m * (m + 4),
                4 * f * m**3 * (m + 4),
            )
            for (left, right), expected in zip(
                ((0, 1), (0, 2), (1, 1), (1, 2)), constants
            ):
                actual = general_rho([left, right], m, f) - general_rho(
                    [left + 1, right - 1], m, f
                )
                need(
                    actual == expected, 'signed multiplier-dependent transfer constant'
                )
    controls = []
    for m, f, initial, exponents in (
        (3, -1, 5, [1, 2]),
        (3, -1, 17, [1, 1, 1, 2, 1, 1, 4]),
        (5, 1, 13, [1, 1, 5]),
        (5, 1, 17, [1, 3, 3]),
    ):
        x = initial
        for e in exponents:
            t = m * x + f
            need(t % (1 << e) == 0 and (t >> e) % 2 == 1, 'exact control valuations')
            x = t >> e
        need(x == initial, 'positive control cycle survives')
        controls.append(dict(multiplier=m, forcing=f, initial=initial))
    out = dict(
        k=k,
        a=a,
        X=X,
        Y=Y,
        min_rho=rmin,
        max_rho=rmax,
        rho_alpha=ra,
        rho_beta=rb,
        native_X_prefix=px,
        native_Y_prefix=py,
        actual_source=False,
        controls=controls,
    )
    (HERE / 'relaxation.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(out))


if __name__ == '__main__':
    main()
