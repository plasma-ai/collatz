"""Exact finite examples; the universal argument is in the owning proof."""


def run(check):
    from fractions import Fraction
    from pathlib import Path
    import json

    source = Path(__file__).resolve().parents[1] / "assets/counter_models.json"
    report = []
    models = json.loads(source.read_text())
    check(len(models) == 4, "four retained models")
    check(
        {tuple(map(Fraction, rec["initial"])) for rec in models}
        == {
            (Fraction(19, 2),),
            (Fraction(10),),
            (Fraction(11),),
            (Fraction(2), Fraction(8)),
        },
        "the four stated initial vectors",
    )
    for rec in models:
        case = rec
        alpha = list(map(Fraction, rec["initial"]))
        weights = [
            [[Fraction(w) for w in row] for row in mat] for mat in rec["weights"]
        ]
        ops = rec["row_operations"]
        h = rec["counters"]
        check(h in (1, 2) and len(alpha) == h, "counter dimension")
        check(len(weights) == len(ops) == 2, "two digit maps")
        check(
            all(
                len(mat) == h and all(len(row) == h + 1 for row in mat)
                for mat in weights
            ),
            "every map row has the clock and all counters",
        )
        check(
            all(
                len(row) == h and all(op in ("min", "max") for op in row) for row in ops
            ),
            "well-formed row operations",
        )
        check(rec["readout"] == "length+counter_0", "actual declared readout")
        check(len(rec["controls"]) == 3, "three required controls")
        check(
            [(seg["orbit"][0], seg["orbit"][-1]) for seg in rec["controls"]]
            == [(3, 5), (27, 445), (41, 167)],
            "the required actual orbit endpoints",
        )
        check(all((a >= 0 for a in alpha)), "initial nonnegative counters")
        check(
            ops[0][0] == "max" and weights[0][0][1] >= -1,
            "structural all-state even proof hypotheses",
        )

        def step(p, bit):
            return [
                max(
                    0,
                    (max if ops[bit][i] == "max" else min)(
                        (q + w for q, w in zip([0] + p, row))
                    ),
                )
                for i, row in enumerate(weights[bit])
            ]

        cache = {1: alpha}

        def state(n):
            if n not in cache:
                cache[n] = step(state(n // 2), n % 2)
            return cache[n]

        def W(n):
            return n.bit_length() - 1 + state(n)[0]

        def rows(m):
            return [state(n) for n in (m, 3 * m, 3 * m + 1, 3 * m + 2)]

        def compare_recorded_rows(recorded, m):
            check(len(recorded) == 4, "four actual comparison rows")
            for item, n in zip(recorded, (m, 3 * m, 3 * m + 1, 3 * m + 2)):
                check(item["length"] == n.bit_length() - 1, "actual comparison length")
                check(
                    list(map(Fraction, item["counters"])) == state(n),
                    "actual comparison counters",
                )

        compare_recorded_rows(rec["initial_four_rows"], 1)
        for n in range(1, 4097):
            check(W(n) >= n.bit_length() - 1, "properness sample")
            check(W(2 * n) >= W(n), "even comparison sample")
            if case["counters"] == 1:
                expected = max(alpha[0], n.bit_length() - 1)
            else:
                expected = Fraction(2) if n == 1 else max(9, n.bit_length() - 1)
            check(W(n) == expected, "exact retained plateau model")
        for m in range(1, 257):
            a, b, c, d = rows(m)
            check(
                rows(2 * m) == [step(a, 0), step(b, 0), step(b, 1), step(c, 0)],
                "even joint-state update",
            )
            check(
                rows(2 * m + 1) == [step(a, 1), step(c, 1), step(d, 0), step(d, 1)],
                "odd joint-state update",
            )
        for segment in rec["controls"]:
            orbit = segment["orbit"]
            for n, dest in zip(orbit, orbit[1:]):
                check(
                    dest == ((3 * n + 1) // 2 if n % 2 else n // 2),
                    "actual control orbit",
                )
                check(W(n) >= W(dest), "each fitted control comparison")
            check(
                [W(n) for n in orbit] == list(map(Fraction, segment["values"])),
                "control readouts",
            )
            compare_recorded_rows(segment["start_four_rows"], orbit[0] // 2)
        for failure in rec["failures"]:
            n, dest = (failure["n"], failure["image"])
            check(
                dest == ((3 * n + 1) // 2 if n % 2 else n // 2), "actual failure image"
            )
            slack = W(n) - W(dest)
            check(
                slack == Fraction(failure["slack"]) and slack < 0,
                "exact negative slack",
            )
            compare_recorded_rows(failure["four_rows"], n // 2)
        report.append(
            {
                "counters": case["counters"],
                "first_failure": rec["failures"][0]["n"],
                "models_checked_at": 4096,
            }
        )
    return report
