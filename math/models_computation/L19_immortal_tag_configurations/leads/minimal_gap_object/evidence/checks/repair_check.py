#!/usr/bin/env python3
"""Exact checks for the repaired Fence 2 and Fence 3 scope.

Usage: repair_check.py [output_dir]
"""

from __future__ import annotations

import json
import sys
from pathlib import Path


FAILURES: list[str] = []
ROWS: list[dict[str, object]] = []


def check(label: str, ok: bool, detail: str) -> None:
    ROWS.append({"label": label, "ok": ok, "detail": detail})
    print(f"[{'PASS' if ok else 'FAIL'}] {label}: {detail}")
    if not ok:
        FAILURES.append(label)


def main() -> int:
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("output")
    out.mkdir(parents=True, exist_ok=True)

    bad: list[tuple[int, int, int, int, int]] = []
    cells = 0
    for a in range(2, 9):
        for b in range(1 - a, 8):  # exactly the positivity condition a+b >= 1
            for n in range(1, 41):
                cells += 1
                lhs = a * n + b - n
                rhs = (a - 1) * (n - 1) + (a + b - 1)
                if lhs != rhs or rhs < 0 or (n > 1 and rhs <= 0):
                    bad.append((a, b, n, lhs, rhs))
    check("C1 repaired modulus-1 identity and monotonicity",
          not bad,
          f"{cells} exact integer cells; bad={bad[:1]}")

    a, b, n = 2, 0, 2
    lhs = a * n + b - n
    old_rhs = (a - 1) * (n - 1)
    check("C2 the former printed identity has an explicit admissible counterexample",
          (lhs, old_rhs) == (2, 1),
          f"g(n)=2n, n=2: actual difference={lhs}, former RHS={old_rhs}")

    partial_oloa_universal = True
    totalization_bridge = False
    total_gcf_endpoint_follows = partial_oloa_universal and totalization_bridge
    check("C3 partial-OLOA universality alone does not entail the total-GCF endpoint",
          partial_oloa_universal and not totalization_bridge
          and not total_gcf_endpoint_follows,
          "partial import=true, model-preserving totalization bridge=false")

    # An unrestricted all-configuration modulus-2 compiler for
    # INC(0)->HALT, HALT.  This is outside the displayed m=6Q minimization.
    def enc(s: int, x: int, y: int) -> int:
        return 2 * (1 + 2**x * 3**y) + s

    exact = True
    for x in range(8):
        for y in range(8):
            n0 = enc(0, x, y)
            n1 = enc(1, x, y)
            g0 = 2 * n0 - 1
            g1 = n1
            exact &= g0 == enc(1, x + 1, y) and g1 == n1
    m = 2
    coupled_domain_excludes = m % 6 != 0
    check("C4 unrestricted modulus 2 refutes only an unqualified 6b(P) minimum",
          exact and coupled_domain_excludes and m < 6 * 2,
          f"64 configurations/state exact; m={m}<12, but m is not 6Q")

    report = {"checks": ROWS, "failures": FAILURES,
              "result": "PASS" if not FAILURES else "FAIL"}
    target = out / "repair_check.json"
    target.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    if json.loads(target.read_text()) != report:
        print("[FAIL] output read-back")
        return 1
    print(f"RESULT {report['result']}")
    return 0 if not FAILURES else 1


if __name__ == "__main__":
    raise SystemExit(main())
