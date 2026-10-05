#!/usr/bin/env python3
"""Exact sample of the BANK clause on a g = 1 scheduled word.

Usage:
    python bank_clause.py [OUTPUT_JSON]

The sample uses u = 1^4 0 1^5 0.  It independently finds a terminating
power-of-two completion by baby-step/giant-step in (Z/3^O Z)^*, replays the
plus-lane prefix, and checks the pd/clearance/bank claims.  Stdlib only;
the output JSON defaults to the system temp directory.
"""

from __future__ import annotations

import json
import math
import sys
import tempfile
from pathlib import Path


checks: list[dict[str, object]] = []


def check(name: str, ok: bool, detail: object = "") -> None:
    checks.append({"name": name, "ok": bool(ok), "detail": detail})
    print(("PASS " if ok else "FAIL ") + name + (f" -- {detail}" if detail else ""))


def carry(word: bytes) -> tuple[int, int]:
    C = O = 0
    for k, bit in enumerate(word):
        if bit:
            C = 3 * C + (1 << k)
            O += 1
    return C, O


def discrete_log_primitive(base: int, target: int, modulus: int, order: int) -> int:
    """Baby-step/giant-step in a cyclic group of known order."""
    m = math.isqrt(order) + 1
    table: dict[int, int] = {}
    value = 1
    for j in range(m):
        table.setdefault(value, j)
        value = (value * base) % modulus
    factor = pow(pow(base, m, modulus), -1, modulus)
    gamma = target % modulus
    for i in range(m + 1):
        if gamma in table:
            h = i * m + table[gamma]
            if h < order and pow(base, h, modulus) == target % modulus:
                return h
        gamma = (gamma * factor) % modulus
    raise RuntimeError("discrete log not found")


def step(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def main() -> int:
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(
        tempfile.gettempdir()
    ) / "bank_clause_results.json"
    d0 = 4
    word = bytes([1] * d0 + [0] + [1] * (d0 + 1) + [0])
    N = len(word)
    C, O = carry(word)
    modulus = pow(3, O)
    order = 2 * pow(3, O - 1)
    h = discrete_log_primitive(2, C, modulus, order)
    check("2 is primitive on sample target", pow(2, h, modulus) == C % modulus)

    # Choose H=N+E in h mod order, large enough for a visible bank floor and
    # for the terminal anchor score to lie below the scheduled anchors.
    H = h
    while H < N + 100:
        H += order
    E = H - N
    numerator = (1 << H) - C
    check("completion numerator divisible by 3^O", numerator % modulus == 0)
    seed = numerator // modulus
    check("completion seed positive", seed > 0)

    x = seed
    states = [x]
    replay_ok = True
    for bit in word:
        replay_ok &= (x & 1) == bit
        x = step(x)
        states.append(x)
    check("completion replays plus-lane word", replay_ok)
    check("endpoint is 2^E", x == (1 << E), {"E": E})
    check("completion reaches 1", (x >> E) == 1)

    r0, r1 = 0, d0 + 1
    d1 = d0 + 1
    A0 = 3 * d0 - 2 * r0
    A1 = 3 * d1 - 2 * r1
    Aterm = 3 - 2 * (N + E)
    check("scheduled anchor scores strictly decrease", A0 > A1 > Aterm)
    Q0 = 3 * d1 - 2
    Q_direct = max(0, 3 * d1 - 2 * (r1 - d0), 3 - 2 * ((N + E) - d0))
    check("clearance is canonical next-pd reset", Q0 == Q_direct, {"Q": Q0})

    m0 = (states[r0] + 1) >> d0
    m1 = (states[r1] + 1) >> d1
    check("anchor decompositions exact", ((states[r0] + 1) == (m0 << d0)) and ((states[r1] + 1) == (m1 << d1)))
    check("THEOREM U plus carry", m1 * (1 << (d1 + 1)) == pow(3, d0) * m0 + 1)
    check("bank strictly rises", m1 > m0, {"m0_bits": m0.bit_length(), "m1_bits": m1.bit_length()})
    check("bank exceeds sample floor", m0 > 100 and m1 > 100)

    # Sign mutation: replacing +C by -C cannot use the same completion.
    check("minus-carry mutation detected", ((1 << H) + C) % modulus != 0)

    failures = [row for row in checks if not row["ok"]]
    payload = {
        "scope": "one exact terminating completion of 1^4 0 1^5 0",
        "N": N,
        "O": O,
        "C": str(C),
        "discrete_log": h,
        "E": E,
        "seed_bits": seed.bit_length(),
        "Q0": Q0,
        "m0_bits": m0.bit_length(),
        "m1_bits": m1.bit_length(),
        "checks": len(checks),
        "failures": failures,
        "result": "PASS" if not failures else "FAIL",
    }
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print(f"WROTE {out}")
    print(f"CHECKS={len(checks)} FAILURES={len(failures)}")
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
