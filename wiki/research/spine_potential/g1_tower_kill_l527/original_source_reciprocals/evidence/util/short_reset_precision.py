"""Finite parity and complete-prefix controls for the short-reset interface.

These checks do not establish an infinite-orbit cofinal selector.
"""

from .checking import require
from .fixtures import base_fixtures, lower_fixtures
from .lower_moments import evaluate, primitive, vq
from .quadratic_prefixes import expand_form


def run():
    rows = []
    for f in lower_fixtures(base_fixtures()):
        forms = [primitive([b, 3**s])[0] for b, s in zip(f["B"], f["S"])]
        for i in range(1, len(forms) - 1):
            u, v = forms[i : i + 2]
            N, K = (f["N"][i], f["K"][i])
            require(
                all((x % 2 for x in u + v)),
                "all four primitive prefix coefficients odd",
            )
            for B in range(-8, 9):
                raw = expand_form(u, v, B * B + 2, B, 1)
                g, t = primitive(raw)
                nu = vq(evaluate(g, f["M"]))
                require(
                    vq(t) == B % 2, "exact binary content in determinant-two family"
                )
                require(
                    nu == 2 * N + (1 if B % 2 == 0 else -1),
                    "exact primitive source precision",
                )
                if K < N:
                    require(
                        nu >= N + K,
                        "every B reaches high source on a short original reset",
                    )
                if K > N + 1:
                    require(
                        nu < N + K,
                        "every B misses high source on a long original reset",
                    )
            D, Ai = (f["D"][i], f["A"][i])
            wi = vq(3 ** f["S"][i] // u[1], 3)
            va = vq(Ai, 3)
            if va < D:
                R = 3 ** (D + wi - va)
                C = Ai // 3**va
                require(
                    v[1] == R * u[1] and v[0] == R * u[0] + 2**N * C,
                    "good reset exact triangular prefix basis",
                )
                for z in range(-4, 5):
                    via_old = expand_form(u, v, (z - R) ** 2 + 2, z - R, 1)
                    via_short = expand_form(u, [2**N * C, 0], z * z + 2, z, 1)
                    require(
                        via_old == via_short,
                        "complete original polynomial after signed cancellation",
                    )
            rows.append(
                dict(
                    fixture=f["name"],
                    pair=i,
                    N=N,
                    K=K,
                    odd_B_precision=2 * N - 1,
                    even_B_precision=2 * N + 1,
                    high_for_all_B=K < N,
                )
            )
    unit = base_fixtures()[0]
    require(unit["B"] == [0, 1, 2443, 16159595], "retained Unit prefix constants")
    return rows
