"""Exact block comparison and dissection descent for saved auxiliary lifts."""

from checks import require
import json
from math import lcm, log2
from flint import fmpz
from free_images import OUT, Q, fmpq_mat, dot, add, mul, apply, parts_for


def metric(data):
    forms = data["forms"]
    points = [[Q(f["A"]), Q(f["B"])] for f in forms]
    require(all((p[0] > 0 for p in points)), "all((p[0] > 0 for p in points))")
    inverse = fmpq_mat(points).inv()
    coeff = [[Q(x) for x in row["coefficients"]] for row in forms]
    T = [
        [sum((coeff[j][k] * inverse[i, j] for j in range(2))) for i in range(2)]
        for k in range(len(coeff[0]))
    ]
    W = [Q(w) for w in data["weights"]]
    for f, cs in zip(forms, coeff):
        require(
            list(apply(T, [int(f["A"]), int(f["B"])])) == cs,
            "list(apply(T, [int(f['A']), int(f['B'])])) == cs",
        )
    return ([[w * x for x in row] for w, row in zip(W, T)], T)


def chart(T, data):
    H = data["H"]
    a, b = map(int, (data["forms"][0]["A"], data["forms"][0]["B"]))
    rho = -b * pow(a, -1, 1 << H) % (1 << H)
    z1, z2 = ((1, -rho), (0, 1 << H))
    den = lcm(*(int(x.q) for row in T for x in row))
    Ti = [[fmpz(int(x * den)) for x in row] for row in T]
    v1, v2 = (apply(Ti, z1), apply(Ti, z2))
    q1, q2, cross = (dot(v1, v1), dot(v2, v2), dot(v1, v2))
    steps = 0
    while True:
        if q2 < q1:
            q1, q2, z1, z2 = (q2, q1, z2, z1)
        c = int((2 * cross + q1) // (2 * q1))
        if not c:
            break
        q2 = q2 - 2 * c * cross + c * c * q1
        cross = cross - c * q1
        z2 = add(z2, z1, -c)
        steps += 1
    if z1[0] % 2 == 0:
        z1, z2 = (z2, z1)
    if z2[0] % 2:
        z2 = add(z2, z1, -1)
    require(z1[0] % 2 and z2[0] % 2 == 0, "z1[0] % 2 and z2[0] % 2 == 0")
    require(
        abs(z1[0] * z2[1] - z1[1] * z2[0]) == 1 << H,
        "abs(z1[0] * z2[1] - z1[1] * z2[0]) == 1 << H",
    )
    G = [[dot(row, z1) / (1 << H), dot(row, z2) / (1 << H)] for row in T]
    return (G, dict(chart_rows=[list(map(str, z1)), list(map(str, z2))], steps=steps))


def ratio(first, second):
    choices = []
    for i, (x, y) in enumerate(first):
        if x or y:
            v = (-y, x)
            before = sum((abs(dot(row, v)) for row in first))
            after = sum((abs(dot(row, v)) for row in second))
            choices.append((after / before, i))
    return max(choices)


def descent(data):
    require(
        data["family"] == "tm" and data["level"] == 1,
        "data['family'] == 'tm' and data['level'] == 1",
    )
    n = data["n"]
    oldparts = parts_for("tm", 0)
    results = []
    for form in data["forms"]:
        bs = [Q(x) for x in form["coefficients"]]
        old = []
        for i, (_, signed, x, y) in enumerate(oldparts):
            c = (-1 if signed else 1) * x * y
            even = bs[2 * i * (n + 1) : (2 * i + 1) * (n + 1)]
            odd = bs[(2 * i + 1) * (n + 1) : (2 * i + 2) * (n + 1)]
            delta = [o / c - e for e, o in zip(even, odd)]
            require(sum(delta) == 0, "sum(delta) == 0")
            D = [-sum(delta[: k + 1]) for k in range(n)]
            E = [even[k] - (D[k] if k < n else Q(0)) for k in range(n + 1)]
            B = [E[k // 2] if k % 2 == 0 else D[k // 2] for k in range(2 * n + 1)]
            require(
                all((E[k] + (D[k] if k < n else 0) == even[k] for k in range(n + 1))),
                "all((E[k] + (D[k] if k < n else 0) == even[k] for k in range(n + 1)))",
            )
            require(
                all(
                    (
                        c * (E[k] + (D[k - 1] if k else 0)) == odd[k]
                        for k in range(n + 1)
                    )
                ),
                "all((c * (E[k] + (D[k - 1] if k else 0)) == odd[k] for k in range(n + 1)))",
            )
            old.append(B)
        limit = 2 * (data["order"] + 2)
        moments = [
            [
                (Q(-1) if s and k.bit_count() % 2 else Q(1)) * x ** (k * k) * y**k
                for k in range(limit + 1)
            ]
            for _, s, x, y in oldparts
        ]
        product = [
            sum(
                (
                    old[i][k] * moments[i][j - k]
                    for i in range(6)
                    for k in range(min(j, 2 * n) + 1)
                )
            )
            for j in range(limit + 1)
        ]
        require(
            all(
                (
                    product[2 * j] + product[2 * j + 1] == 0
                    for j in range(n + 1, data["order"])
                )
            ),
            "all((product[2 * j] + product[2 * j + 1] == 0 for j in range(n + 1, data['order'])))",
        )
        U = sum(old[0]) / oldparts[0][0]
        V = -sum(product[: 2 * n + 2])
        require(
            (-81 * U, -81 * U + 16 * V) == (Q(form["A"]), Q(form["B"])),
            "(-81 * U, -81 * U + 16 * V) == (Q(form['A']), Q(form['B']))",
        )
        head = 2 * n + 1
        charge = sum(
            (
                abs(old[i][k])
                * (
                    (Q(162) / abs(oldparts[0][0]) if i == 0 else 0)
                    + 16 * sum((abs(t) for t in moments[i][: head - k + 1]))
                )
                for i in range(6)
                for k in range(2 * n + 1)
            )
        )
        oldcharge = Q(form["paid_cost"])
        results.append(
            dict(
                kind=form["kind"],
                old_coefficients=[list(map(str, p)) for p in old],
                descended_charge=str(charge),
                charge_ratio=str(charge / oldcharge),
                descended_surplus=data["H"] - log2(int(charge.p)) + log2(int(charge.q)),
                individually_nonzero_contacts=sum(
                    (bool(product[j]) for j in range(2 * n + 2, 2 * data["order"]))
                ),
            )
        )
    return results


def main():
    keys = [
        ("p2", 0, 2),
        ("p2", 0, 4),
        ("p2", 0, 8),
        ("tm", 0, 1),
        ("tm", 0, 2),
        ("tm", 0, 3),
        ("tm", 1, 1),
    ]
    metrics = {}
    cases = {}
    for key in keys:
        name = "_".join(map(str, key))
        d = json.loads((OUT / f"{name}.json").read_text())
        T, _ = metric(d)
        G, cert = chart(T, d)
        metrics[name] = G
        cases[name] = dict(
            H=d["H"], normalized_metric=[[str(x) for x in r] for r in G], **cert
        )
    comparisons = []
    for a, b in [
        ("p2_0_2", "p2_0_4"),
        ("p2_0_4", "p2_0_8"),
        ("tm_0_1", "tm_0_2"),
        ("tm_0_2", "tm_0_3"),
        ("tm_0_2", "tm_1_1"),
        ("tm_0_3", "tm_1_1"),
    ]:
        C, which = ratio(metrics[a], metrics[b])
        logC = log2(int(C.p)) - log2(int(C.q))
        comparisons.append(
            dict(
                first=a,
                second=b,
                dilation=str(C),
                log2_dilation=logC,
                maximizing_row=which,
            )
        )
        print("transport", a, b, "log2(C)", round(logC, 3), flush=True)
    d = json.loads((OUT / "tm_1_1.json").read_text())
    desc = descent(d)
    for v in desc:
        c = Q(v["charge_ratio"])
        print(
            "descent",
            v["kind"],
            "charge ratio",
            float(c),
            "paid surplus",
            round(v["descended_surplus"], 3),
            "nonzero individual contacts",
            v["individually_nonzero_contacts"],
            flush=True,
        )
    (OUT / "transport.json").write_text(
        json.dumps(dict(cases=cases, comparisons=comparisons, descent=desc))
    )


if __name__ == "__main__":
    main()
