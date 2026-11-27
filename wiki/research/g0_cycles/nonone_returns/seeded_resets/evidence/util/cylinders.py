"""Exact left-cylinder cover forcing a right grammar exit.

For Y=(2**e*(17X-C)-103)/17, X odd, the initial right phase is T.
Jump the initial pure R2 segment using binary precision. Every subsequent
step is literal native arithmetic modulo the remaining power of two.
No failure or depth guard is reported as a completed cover.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "evidence"))
import json

from outputs import output_path
from util.order_grammar import GO

H = (73, 101, 143, 103)
PURE = (1, 1, 2, 2)
NEXT = (1, 2, 3, 0)


def nu(n):
    if not n:
        raise RuntimeError("valuation zero")
    return (n & -n).bit_length() - 1


def right_stop(e, C, r, k, details=False, q0=3):
    z = (17 * r - C) % 2**k
    if not z:
        return None
    v = nu(z)
    N = e + v
    n = (N - 1) // 6
    t, B, q = (4 * n, 6 * n, q0)
    while N - B > PURE[q]:
        B += PURE[q]
        t += 1
        q = NEXT[q]
    P = e + k - B
    V = pow(3, t, 2**P) * (z // 2**v) * 2 ** (N - B) % 2**P
    initial_pure_rows = t
    tail = []
    while True:
        x = (V - H[q]) * pow(17, -1, 2**P) % 2**P
        numerator = (3 * x + 1) % 2**P
        a = nu(numerator) if numerator else P
        if a >= 3 and P >= 3:
            return (
                {
                    "rows": t,
                    "phase": q,
                    "forbidden_exponent_at_least": a,
                    "precision": P,
                    "pure_rows": initial_pure_rows,
                    "tail": tail,
                }
                if details
                else t
            )
        if not numerator:
            return None
        if (q, a) not in GO:
            return (
                {
                    "rows": t,
                    "phase": q,
                    "forbidden_exponent_at_least": a,
                    "precision": P,
                    "pure_rows": initial_pure_rows,
                    "tail": tail,
                }
                if details
                else t
            )
        if P <= a:
            return None
        qp = GO[q, a]
        kick = 17 + 2**a * H[qp] - 3 * H[q]
        numerator = 3 * V + kick
        if numerator % 2**a:
            raise RuntimeError("nonintegral shifted row")
        P -= a
        V = numerator // 2**a % 2**P
        q = qp
        t += 1
        tail.append(a)


def cover(e, C, p, max_depth=20, cap=200000, retain=False, q0=3):
    todo = [("", 0, 0, 1, p)]
    leaves = []
    unresolved = []
    nodes = 0
    while todo:
        w, A, rho, r, phase = todo.pop()
        nodes += 1
        if nodes > cap:
            raise RuntimeError(("cover node guard", e, C, p))
        result = right_stop(e, C, r, A + 1, retain, q0=q0)
        if result is not None:
            leaves.append({"word": w, "A": A, "r": r, "stop": result})
            continue
        if len(w) >= max_depth:
            unresolved.append({"word": w, "A": A, "r": r})
            continue
        for a in (1, 2):
            if (phase, a) not in GO:
                continue
            AA = A + a
            rrho = 3 * rho + 2**A
            rr = (
                (2**AA - rrho)
                * pow(3 ** (len(w) + 1), -1, 2 ** (AA + 1))
                % 2 ** (AA + 1)
            )
            if rr % 2 ** (A + 1) != r:
                raise RuntimeError("inconsistent exact cylinder")
            todo.append((w + str(a), AA, rrho, rr, GO[phase, a]))
    bound = max([len(z["word"]) for z in leaves] + [0])
    bound = max(
        bound, max([z["stop"]["rows"] if retain else z["stop"] for z in leaves] + [0])
    )
    out = {
        "e": e,
        "C": C,
        "p": p,
        "q": q0,
        "complete": not unresolved,
        "nodes": nodes,
        "leaves": len(leaves),
        "max_left_rows": max([len(z["word"]) for z in leaves] + [0]),
        "accepted_pair_rows_bound": bound,
        "unresolved": len(unresolved),
    }
    if retain:
        out["certificate"] = leaves
        out["unresolved_cylinders"] = unresolved
    return out


def main():
    cases = []
    for C, base, phases in [
        (1, 4, (1, 2)),
        (4, 10, (1, 2)),
        (19, 11, (2,)),
        (2, 11, (0, 3)),
    ]:
        for r in range(100):
            for p in phases:
                cases.append(cover(base + 8 * r, C, p))
    exceptional = []
    for j in range(15):
        for odd in (1, 3, 5):
            m = odd * 2**j
            for p in (0, 3):
                exceptional.append(cover(24 * m + 3, 2, p, max_depth=40))
    if len(cases) != 700 or len(exceptional) != 90:
        raise AssertionError("complete declared cylinder domains")
    if not all(z["complete"] for z in cases + exceptional):
        raise AssertionError("incomplete cylinder cover in a declared closed domain")
    out = {"cases": cases, "exceptional": exceptional}
    output_path("cylinders.json").write_text(json.dumps(out, indent=2) + "\n")
    for C in (1, 2, 4, 19):
        rows = [z for z in cases if z["C"] == C]
        print(
            json.dumps(
                {
                    "C": C,
                    "cases": len(rows),
                    "complete": sum(z["complete"] for z in rows),
                    "max_left_rows": max(z["max_left_rows"] for z in rows),
                    "max_nodes": max(z["nodes"] for z in rows),
                }
            ),
            flush=True,
        )
    print(
        json.dumps(
            {
                "exceptional": len(exceptional),
                "complete": sum(z["complete"] for z in exceptional),
                "largest": max(exceptional, key=lambda z: z["nodes"]),
                "incomplete": [z for z in exceptional if not z["complete"]],
            }
        ),
        flush=True,
    )


if __name__ == "__main__":
    main()
