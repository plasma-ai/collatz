"""A fixed-source, full-pd, height-controlled tape with a full return lattice."""

from tail_paths import require
from math import gcd
import scale_dissipation as p
from moment_lifts import energy

PREFIX = [1, 1, 2] * 3 + [3, 5, 6, 9, 13, 17, 25, 37, 53, 77]


def tape(N):
    return (PREFIX + [4 * (j + 5) ** 2 + 1 for j in range(max(0, N - len(PREFIX)))])[:N]


def depth(x):
    return (x + 1 & -(x + 1)).bit_length() - 1


def starts(xs):
    ds = [depth(x) for x in xs]
    require(max(ds) <= 2, 'max(ds) <= 2')
    return [
        t
        for t in range(len(xs) - 2)
        if all((ds[t + h] <= ds[t] + 2 * h // 3 for h in [1, 2]))
    ]


def lattice_index(vectors):
    g = 0
    for h, d in vectors:
        for k, e in vectors:
            g = gcd(g, abs(h * e - k * d))
    return g


def run():
    xs = tape(1026)
    K = len(PREFIX)
    require(K == 19 and xs[0] == 1, 'K == 19 and xs[0] == 1')
    require(
        all((2 * (y + 1) <= 3 * (x + 1) for x, y in zip(xs, xs[1:]))),
        'all((2 * (y + 1) <= 3 * (x + 1) for x, y in zip(xs, xs[1:])))',
    )
    good = starts(xs)
    require(
        all((t in good for t in [0, 1, 3, 4, 6, 7])),
        'all((t in good for t in [0, 1, 3, 4, 6, 7]))',
    )
    require(
        all((t in good for t in range(K, len(xs) - 2))),
        'all((t in good for t in range(K, len(xs) - 2)))',
    )
    failures = [t for t in range(len(xs) - 1) if p.step(xs[t]) != xs[t + 1]]
    require(failures[0] == 0, 'failures[0] == 0')
    features, _, _ = p.current_features(xs[:6], good, 0)
    vectors = sorted({v for f in features for v in f if v[0] > 0})
    require(
        (1, 0) in vectors and (1, 1) in vectors,
        '(1, 0) in vectors and (1, 1) in vectors',
    )
    require(lattice_index(vectors) == 1, 'lattice_index(vectors) == 1')
    tests = []
    for N in [32, 64, 128, 256, 512]:
        for mode, ys in [
            ('original', xs[:N]),
            ('full_successor', [p.step(x) for x in xs[:N]]),
        ]:
            E, P = energy(ys)
            require(E <= (K + 2) * N * N, 'E <= (K + 2) * N * N')
            ac = p.autocorrelation(ys, N - 1)
            max_count = max((v for (h, d), v in ac.items() if h > 0))
            require(max_count <= K + 1, 'max_count <= K + 1')
            tests.append(
                dict(
                    N=N,
                    mode=mode,
                    E=E,
                    pairs=P,
                    max_positive_lag_count=max_count,
                    energy_upper=(K + 2) * N * N,
                )
            )
    actual = []
    for n, N, r in [(27, 64, 4), (27, 80, 3), (1, 16, 2), (2**16, 32, 2)]:
        ys, ps = p.complete_case(n, N + 1)
        ff, _, _ = p.current_features(ys[:N], ps, r)
        vv = sorted({v for f in ff for v in f if v[0] > 0})
        actual.append(dict(n=n, N=N, r=r, generators=vv, index=lattice_index(vv)))
    out = dict(
        prefix=PREFIX,
        quadratic_tail='x_(19+j)=4*(j+5)^2+1',
        n=1,
        K=K,
        maximum_depth=2,
        full_pd_tail_depth=1,
        first_forcing_failure=[0, 1, 2, 1],
        first_full_lattice_cut=6,
        lattice_generators=vectors,
        lattice_index=1,
        tests=tests,
        actual_source_lattices=actual,
        symbolic_mass_lower='M_N and M(Q_N) >= log(1+N)/21',
        inequality_failure_cut='N=4^200 suffices to refute (A), even with arbitrary trigonometric trials',
    )
    return out
