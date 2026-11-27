"""Exact finite examples; the universal argument is in the owning proof."""


def run(check):

    def mv(v, A):
        return tuple(
            (sum((v[i] * A[i][j] for i in range(len(v)))) for j in range(len(v)))
        )

    def val(v, beta):
        return sum((a * b for a, b in zip(v, beta)))

    F = ((1, 1, 0), (0, 1, 0), (0, 0, 0))
    T = ((1, 1, 1), (0, 1, 0), (0, 0, 1))
    G = (
        (0, 0, 0, 1, 1, 0),
        (0, 0, 0, 0, 1, 0),
        (0, 0, 0, 0, 0, 1),
        (0, 0, 0, 1, 1, 0),
        (0, 0, 0, 0, 1, 0),
        (0, 0, 0, 0, 0, 1),
    )
    H = (
        (1, 1, 1, 0, 0, 0),
        (0, 1, 0, 0, 0, 0),
        (0, 0, 1, 0, 0, 0),
        (1, 1, 1, 0, 0, 0),
        (0, 1, 0, 0, 0, 0),
        (0, 0, 0, 0, 0, 0),
    )
    models = {
        "P1": (F, T, (1, 0, 1), (0, 1, 1)),
        "Q1": (G, H, (1, 0, 1, 0, 0, 0), (0, 1, 1, 0, 1, 1)),
    }

    def c(n):
        return (3 * n + 1) // 2 if n & 1 else n // 2

    def path(a, b):
        out = [a]
        for _ in range(10000):
            if out[-1] == b:
                return out
            check(out[-1] != 1, "requested target is not before termination")
            out.append(c(out[-1]))
        raise RuntimeError("finite path search exceeded stated bound")

    report = {}
    for name, (A0, A1, alpha, beta) in models.items():

        def state(n):
            row = alpha
            for bit in bin(n)[3:]:
                row = mv(row, A1 if bit == "1" else A0)
            return row

        def joint(m):
            return tuple((state(n) for n in (m, 3 * m, 3 * m + 1, 3 * m + 2)))

        def update(q, bit):
            a, b, d, e = q
            return (
                (mv(a, A0), mv(b, A0), mv(b, A1), mv(d, A0))
                if bit == 0
                else (mv(a, A1), mv(d, A1), mv(e, A0), mv(e, A1))
            )

        failures = {"even": None, "odd": None}
        for m in range(1, 4097):
            q = joint(m)
            check(update(q, 0) == joint(2 * m), "actual even joint update")
            check(update(q, 1) == joint(2 * m + 1), "actual odd joint update")
            slacks = {
                "even": val(mv(q[0], A0), beta) - val(q[0], beta),
                "odd": val(mv(q[0], A1), beta) - val(q[3], beta),
            }
            for kind, s in slacks.items():
                if s < 0 and failures[kind] is None:
                    failures[kind] = {"m": m, "joint_rows": q, "slack": s}
        controls = []
        for a, b in ((3, 5), (27, 445), (41, 167)):
            p = path(a, b)
            controls.append(
                {
                    "start": a,
                    "end": b,
                    "path": p,
                    "start_row": state(a),
                    "end_row": state(b),
                    "start_value": val(state(a), beta),
                    "end_value": val(state(b), beta),
                }
            )
        report[name] = {
            "A0": A0,
            "A1": A1,
            "initial": alpha,
            "readout": beta,
            "initial_four_rows": joint(1),
            "first_failures": failures,
            "controls": controls,
        }
    check(report["P1"]["first_failures"]["even"]["m"] == 3, "P1 halving counterexample")
    check(report["P1"]["first_failures"]["odd"] is None, "P1 odd half succeeds")
    check(report["Q1"]["first_failures"]["even"] is None, "Q1 even half succeeds")
    check(report["Q1"]["first_failures"]["odd"]["m"] == 2, "Q1 first odd failure 5->8")
