"""Fast reducer regression, exact descent, and signed scalar-cycle controls."""

from checks import require
import json
from math import gcd, lcm, log2
from free_images import OUT, Q, fmpq_mat, dot, shortest, parts_for
from transport import metric


def descend_coeff(bs, n):
    old = []
    for i, (_, signed, x, y) in enumerate(parts_for("tm", 0)):
        c = (-1 if signed else 1) * x * y
        even = bs[2 * i * (n + 1) : (2 * i + 1) * (n + 1)]
        odd = bs[(2 * i + 1) * (n + 1) : (2 * i + 2) * (n + 1)]
        delta = [o / c - e for e, o in zip(even, odd)]
        require(sum(delta) == 0, "sum(delta) == 0")
        D = [-sum(delta[: k + 1]) for k in range(n)]
        E = [even[k] - (D[k] if k < n else Q(0)) for k in range(n + 1)]
        old.extend((E[k // 2] if k % 2 == 0 else D[k // 2] for k in range(2 * n + 1)))
    return old


def main():
    count = 0
    for name in [
        "p2_0_2",
        "p2_0_4",
        "p2_0_8",
        "tm_0_1",
        "tm_0_2",
        "tm_0_3",
        "tm_1_1",
        "folded_2_2",
        "folded_3_3",
    ]:
        data = json.loads((OUT / f"{name}.json").read_text())
        T, _ = metric(data)
        den = lcm(*(int(x.q) for row in T for x in row))
        Ti = [[int(x * den) for x in row] for row in T]
        H = data["H"]
        f = data["forms"][0]
        a, b = (int(f["A"]), int(f["B"]))
        rho = -b * pow(a, -1, 1 << H) % (1 << H)
        z, cost, cert = shortest(Ti, rho, H)
        prior = data["forms"][1]
        require(
            Q(cost, den) == Q(prior["paid_cost"]),
            "Q(cost, den) == Q(prior['paid_cost'])",
        )
        require(
            list(z) == [int(prior["A"]), int(prior["B"])],
            "list(z) == [int(prior['A']), int(prior['B'])]",
        )
        require(
            gcd(*z) == 1 and z[0] % 3 == 0 and z[1] % 3,
            "gcd(*z) == 1 and z[0] % 3 == 0 and z[1] % 3",
        )
        count += 1
    newer = json.loads((OUT / "tm_1_1.json").read_text())
    older = json.loads((OUT / "folded_2_2.json").read_text())
    _, Tnew = metric(newer)
    Tweight, Told = metric(older)
    for j in (0, 1):
        require(
            descend_coeff([row[j] for row in Tnew], 1) == [row[j] for row in Told],
            "descend_coeff([row[j] for row in Tnew], 1) == [row[j] for row in Told]",
        )
    H = newer["H"]
    f = newer["forms"][0]
    rho = -int(f["B"]) * pow(int(f["A"]), -1, 1 << H) % (1 << H)
    den = lcm(*(int(x.q) for row in Tweight for x in row))
    Ti = [[int(x * den) for x in row] for row in Tweight]
    pair, charge, cert = shortest(Ti, rho, H)
    surplus = H - log2(int(charge)) + log2(den)
    print("fast reducer agrees on", count, "saved complete minima", flush=True)
    print(
        "exact complete dissection lift identity; same-H descended optimum",
        surplus,
        flush=True,
    )
    controls = []
    for a, eta, d, g, M in [(3, 1, 1, 1, 1), (3, -1, 2, 1, 5), (5, 1, 2, 3, 1)]:
        require((a - 2) * M + eta == 2**d, "(a - 2) * M + eta == 2 ** d")
        require(
            2 ** (g + d) == a**d + eta * (2**g - 1),
            "2 ** (g + d) == a ** d + eta * (2 ** g - 1)",
        )
        r = Q(2 ** (g + d), a**d)
        for L in (1, 2, 3):
            m = 4
            head = m + L - 1
            rows = [
                [
                    sum(
                        (
                            r ** (t - i)
                            for t in range(head + 1 + j * L, head + 1 + (j + 1) * L)
                        )
                    )
                    for i in range(m + 1)
                ]
                for j in range(m - 1)
            ]
            _, rank = fmpq_mat(rows).rref()
            require(rank == 1, "rank == 1")
            controls.append(dict(a=a, eta=eta, d=d, g=g, seed=M, L=L, rank=rank))
    (OUT / "checks.json").write_text(
        json.dumps(
            dict(
                reducer_cases=count,
                same_horizon_descent_surplus=surplus,
                same_horizon_pair=list(map(str, pair)),
                same_horizon_charge=str(Q(charge, den)),
                controls=controls,
            )
        )
    )
    print("signed constant-depth controls", len(controls), flush=True)


if __name__ == "__main__":
    main()
