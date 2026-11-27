"""Exact first-left-one interface for C=2, q=T, e=24m+3.

The tested ordinary seed supplies the first j twos and following one.
The subsequent right prefix is native independently of left survival.
No claim is made that these arbitrary left inputs survive to that right cut.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "evidence"))
import json

from cylinders import GO
from outputs import output_path


def req(test, message):
    if not test:
        raise RuntimeError(message)


def nu(n):
    req(n > 0, "positive valuation input")
    return (n & -n).bit_length() - 1


def case(m, j, v):
    e = 24 * m + 3
    L = (3 * 2**e - 143) // 17
    X = 1 + 2 ** (2 * j + 1) * v
    req(v % 6 == 3, "odd left residual compatible with ordinary past")
    xs = (4 * X - 1) // 3
    ys = 2**e * xs + L
    req(nu(3 * xs + 1) == 2 and nu(3 * ys + 1) == 2, "native first seed row")
    Y = (3 * ys + 1) // 4
    req((3 * xs + 1) // 4 == X and 17 * Y == 2**e * (17 * X - 2) - 103, "entry formula")
    xx = X
    for _ in range(j):
        req(nu(3 * xx + 1) == 2, "left all-two prefix")
        xx = (3 * xx + 1) // 4
    req(
        nu(3 * xx + 1) == 1 and (3 * xx + 1) // 2 == 2 + 3 ** (j + 1) * v,
        "first left one",
    )
    g = 3 ** (16 * m + 1)
    critical = 2 * g * X - (4 * g + 73) // 17
    q = 3
    pure = (1, 1, 2, 2)
    nextp = (1, 2, 3, 0)
    for _ in range(16 * m + 1):
        b = pure[q]
        req(nu(3 * Y + 1) == b, "literal pure right prefix")
        Y = (3 * Y + 1) // 2**b
        q = nextp[q]
    req(q == 0 and Y == critical, "actual right critical boundary")
    A = 90 * (3 ** (16 * m) - 1) // 17
    s = 7 + nu(m)
    req(A % 2**s == 0 and nu(A) == s, "LTE parameter valuation")
    req(Y - 1 == A + 2 ** (2 * j + 2) * g * v, "coupled first-one interface")
    r = 2 * j + 2
    if r != s:
        u = min(r, s)
        req(nu(Y - 1) == u, "uncancelled valuation")
        if u % 2 == 0 or u % 4 == 3:
            accepted = 0
            while nu(3 * Y + 1) == 2:
                req((q, 2) in GO, "paired right two")
                Y = (3 * Y + 1) // 4
                q = GO[q, 2]
                accepted += 1
            req((q, nu(3 * Y + 1)) not in GO, "forced right grammar exit")
            req(accepted <= s // 2, "short bad-residue tail")
    return {
        "m": m,
        "j": j,
        "s": s,
        "kind": "cancellation"
        if r == s
        else "remaining_odd_gate"
        if min(r, s) % 4 == 1
        else "forced_exit",
    }


def main():
    rows = [case(m, j, v) for m in range(1, 25) for j in range(13) for v in (3, 9, 21)]
    counts = {
        k: sum(r["kind"] == k for r in rows)
        for k in ("cancellation", "remaining_odd_gate", "forced_exit")
    }
    out = {"ordinary_cases": len(rows), "counts": counts, "examples": rows[:10]}
    output_path("first_one.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out))


if __name__ == "__main__":
    main()
