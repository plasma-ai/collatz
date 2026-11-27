"""Complete positive integer realizers of the nonunit-slope counterprefix."""

from common import c, fast_lattice, require


def realized(gaps, n, a=3, eta=1):
    w = []
    for e in gaps:
        w += [0] * e + [1]
    b = 0
    s = 0
    for t, bit in enumerate(w):
        if bit:
            b = a * b + eta * 2**t
            s += 1
    seed = -b * pow(a**s, -1, 2 ** len(w)) % 2 ** len(w)
    if not seed:
        seed += 2 ** len(w)
    x = seed
    for bit in w:
        require(x > 0 and x % 2 == bit, 'x > 0 and x % 2 == bit')
        x = (a * x + eta) // 2 if bit else x // 2
    f, J = c.word_source(w, len(gaps) - 1, eta)
    actual, _, _ = c.orbit_source(seed, len(gaps) - 1, a, eta)
    require(f == actual, 'f == actual')
    _, _, Q, S = fast_lattice(f, n, a)
    Y = (a - 2) * seed + eta
    require(
        all(
            (
                (Y * u + v) % 2 ** (2 * n + J[n - 1]) == 0
                for u, v in [[S[0], S[1]], [0, S[2]]]
            )
        ),
        'all(((Y * u + v) % 2 ** (2 * n + J[n - 1]) == 0 for u, v in [[S[0], S[1]], [0, S[2]]]))',
    )
    return dict(
        gaps=gaps,
        n=n,
        seed=str(seed),
        Y=str(Y),
        S=S,
        source=f[: 2 * n],
        J=J[n - 1],
        a=a,
        eta=eta,
    )
