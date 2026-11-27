"""Exact finite examples; the universal argument is in the owning proof."""


def run(check):
    from itertools import product

    def occurrences(w, p):
        return sum((w[i : i + len(p)] == p for i in range(len(w) - len(p) + 1)))

    def V(w):
        N = len(w)
        return (
            2 * w.count("1") - N,
            4 * occurrences(w, "01") - N,
            8 * occurrences(w, "001") - N,
        )

    p = "00010111"
    pp = p + p[:2]
    check(
        {q: occurrences(pp, q) for q in map("".join, product("01", repeat=3))}
        == {q: 1 for q in map("".join, product("01", repeat=3))},
        "cyclic block counts",
    )
    rows = []
    for k in (1, 2, 10, 100, 1000):
        val = V(p * k)
        check(val == (0, 0, 0), "bounded zero-rate vector")
        rows.append({"length": 8 * k, "V": val})
    words = ["".join(w) for N in range(6) for w in product("01", repeat=N)]
    worst = [0, 0, 0]
    for u in words:
        vu = V(u)
        for v in words:
            vv = V(v)
            vuv = V(u + v)
            diff = tuple((vuv[i] - vu[i] - vv[i] for i in range(3)))
            for i in range(3):
                worst[i] = max(worst[i], abs(diff[i]))
            check(
                diff[0] == 0 and 0 <= diff[1] <= 4 and (0 <= diff[2] <= 16),
                "bounded defect",
            )
    check(worst[1] > 0 and worst[2] > 0, "the examples are not additive")
    report = {"bounded_words": rows, "maximum_observed_coordinate_defect": worst}
