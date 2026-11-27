"""Check the exposed boundary factorization and the signed cyclic controls."""

from checks import require
import json
import sys
from pathlib import Path
from flint import fmpq as Q, fmpq_mat, ctx

ctx.threads = 1
sys.set_int_max_str_digits(0)
HERE = Path(__file__).resolve().parents[1] / "output"


def structure():
    records = []
    for row in json.loads((HERE / "strong_modular.json").read_text()):
        if "missing_through" in row:
            continue
        ds, m, starts = (row["depths"], row["m"], row["starts"])
        S = [0]
        for d in ds[1:]:
            S.append(S[-1] + d)
        patterns = [[S[s - i] - S[s] + i * ds[s] for i in range(m + 1)] for s in starts]
        require(
            all((p == patterns[0] for p in patterns)),
            "all((p == patterns[0] for p in patterns))",
        )
        E = patterns[0]
        q = Q(2, 3)
        for s in starts:
            for i in range(m + 1):
                require(
                    S[s - i] == S[s] - i * ds[s] + E[i],
                    "S[s - i] == S[s] - i * ds[s] + E[i]",
                )
        determinant_checked = False
        if m <= 4 and row["N"] <= 4:
            nodes = [q ** (-ds[s]) / 2 for s in starts[:m]]
            units = [2**s * q ** S[s] for s in starts[:m]]
            cols = [q ** E[i] for i in range(m)]
            matrix = fmpq_mat(
                [
                    [Q(2) ** (s - i) * q ** S[s - i] for i in range(m)]
                    for s in starts[:m]
                ]
            )
            predicted = Q(1)
            for x in units + cols:
                predicted *= x
            for i in range(m):
                for j in range(i + 1, m):
                    predicted *= nodes[j] - nodes[i]
            require(matrix.det() == predicted, "matrix.det() == predicted")
            determinant_checked = True
        result = dict(
            m=m,
            N=row["N"],
            starts=starts,
            E=E,
            depth_nodes=[ds[s] for s in starts],
            determinant_checked=determinant_checked,
        )
        records.append(result)
        print("structure", result, flush=True)
    return records


def controls():
    output = []
    for a, eta, d, g in ((3, 1, 1, 1), (3, -1, 2, 1), (5, 1, 2, 3)):
        bank = 1
        require(
            a**d * bank + eta * (2**g - 1) == 2 ** (d + g) * bank,
            "a ** d * bank + eta * (2 ** g - 1) == 2 ** (d + g) * bank",
        )
        seed = Q(2**d * bank - eta, a - 2)
        require(seed.q == 1 and seed > 0, "seed.q == 1 and seed > 0")
        r = Q(2 ** (d + g), a**d)
        F = 1 / (1 - r)
        require(
            F == Q(-(a**d) * bank, eta * (2**g - 1)),
            "F == Q(-a ** d * bank, eta * (2 ** g - 1))",
        )
        m = 3
        moment = [r**k for k in range(12)]
        C = fmpq_mat(
            [[moment[s - i] for i in range(m + 1)] for s in range(m + 1, 2 * m + 1)]
        )
        _, rank = C.rref()
        require(rank == 1, "rank == 1")
        den = 1 - r
        require(den * F - 1 == 0, "den * F - 1 == 0")
        if a == 5:
            require(2**d * bank % 3 == 1, "2 ** d * bank % 3 == 1")
        output.append(
            dict(
                a=a,
                eta=eta,
                d=d,
                g=g,
                seed=str(seed),
                bank=bank,
                source_series=str(F),
                contact_rank=rank,
            )
        )
    u = [629, -963, 295, 195]
    tolls = [1, 3, 7, 1]
    depths = [3, 1, 1, 1]
    banks = [
        (Q(1, 8), Q(1, 8)),
        (Q(27, 32), Q(35, 32)),
        (Q(81, 256), Q(201, 256)),
        (Q(243, 4096), Q(2395, 4096)),
    ]
    require(
        sum((x * y for x, y in zip(u, tolls))) == 0,
        "sum((x * y for x, y in zip(u, tolls))) == 0",
    )
    pair = [
        sum((u[j] * 3 ** (depths[j] - 1) * banks[j][i] for j in range(4)))
        for i in range(2)
    ]
    require(pair == [Q(9, 4096), Q(-63, 4096)], "pair == [Q(9, 4096), Q(-63, 4096)]")
    require(pair[0] * 7 + pair[1] == 0, "pair[0] * 7 + pair[1] == 0")
    require(
        [8 * pair[0], pair[1] - pair[0]] == [Q(9, 512), Q(-9, 512)],
        "[8 * pair[0], pair[1] - pair[0]] == [Q(9, 512), Q(-9, 512)]",
    )
    return dict(cycles=output, seed_seven=list(map(str, pair)))


if __name__ == "__main__":
    result = dict(structure=structure(), controls=controls())
    (HERE / "structure_controls.json").write_text(json.dumps(result))
    print("controls", result["controls"], flush=True)
