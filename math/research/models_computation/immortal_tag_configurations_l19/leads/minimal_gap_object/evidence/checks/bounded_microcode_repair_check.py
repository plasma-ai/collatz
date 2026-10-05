#!/usr/bin/env python3
"""Exact audit checks for the repaired T-prime and counting corollary.

Usage: bounded_microcode_repair_check.py [output_dir]
"""

from __future__ import annotations

import json
import math
import sys
from fractions import Fraction
from pathlib import Path


ROWS: list[dict[str, object]] = []
FAILURES: list[str] = []


def check(label: str, ok: bool, detail: str) -> None:
    ROWS.append({"label": label, "ok": ok, "detail": detail})
    print(f"[{'PASS' if ok else 'FAIL'}] {label}: {detail}")
    if not ok:
        FAILURES.append(label)


def valuation(n: int, q: int) -> int:
    v = 0
    while n % q == 0:
        n //= q
        v += 1
    return v


def prime_factors(n: int) -> list[int]:
    ans: list[int] = []
    q = 2
    while q * q <= n:
        if n % q == 0:
            ans.append(q)
            while n % q == 0:
                n //= q
        q += 1
    if n > 1:
        ans.append(n)
    return ans


def phi(n: int) -> int:
    ans = n
    for q in prime_factors(n):
        ans = ans // q * (q - 1)
    return ans


def support_split(n: int, A: int) -> tuple[int, int]:
    u = 1
    v = n
    for q in prime_factors(n):
        if A % q == 0:
            power = q ** valuation(n, q)
            u *= power
            v //= power
    return u, v


def divisibility_height(u: int, A: int) -> int:
    """Least sufficient exponent from prime valuations: u | A**h."""
    return max((((valuation(u, q) + valuation(A, q) - 1)
                 // valuation(A, q))
                for q in prime_factors(u)), default=0)


def main() -> int:
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("output")
    out.mkdir(parents=True, exist_ok=True)

    u0, A0 = 2**100, 6
    old = 0
    while A0**old < u0:
        old += 1
    h0 = divisibility_height(u0, A0)
    check("T1 logarithmic size does not imply the divisibility used in the draft",
          old == 39 and valuation(A0**old, 2) == 39 < 100 and h0 == 100,
          f"A=6,u=2^100: ceil(log_A u)={old}, v2(A^old)=39, repaired h={h0}")

    failures: list[tuple[int, int, int, int, int]] = []
    cells = 0
    for m in range(2, 31):
        for L in range(1, 4):
            modulus = m**L
            for A in range(2, 11):
                u, v = support_split(modulus, A)
                h = divisibility_height(u, A)
                period = phi(v) if v > 1 else 1
                x1 = ((h + period - 1) // period) * period
                x2 = x1 + period
                cells += 1
                if not (u * v == modulus and math.gcd(u, v) == 1
                        and pow(A, x1, modulus) == pow(A, x2, modulus)
                        and (A**x2 - A**x1) % modulus == 0):
                    failures.append((m, L, A, x1, x2))
    check("T2 valuation height repairs the general-modulus congruent-exponent set",
          not failures,
          f"{cells} exact cells for 2<=m<=30, 1<=L<=3, 2<=A<=10; "
          f"failures={failures[:1]}")

    # Logical countermodel to the discarded pointwise inversion.  On x>=0 set
    # lambda(4^k)=k, lambda(x)=x+1 otherwise.  Its sublevel count is at most 2L,
    # hence obeys the e=1 theorem bound, while lambda(4^k)/sqrt(4^k)->0.
    count_rows = []
    count_ok = True
    for cap in range(1, 26):
        ordinary = set(range(0, cap))
        sparse = {4**k for k in range(1, cap + 1)}
        sublevel = ordinary | sparse
        bound = cap * (cap + 1) // 2 + cap
        count_rows.append([cap, len(sublevel), bound])
        count_ok &= len(sublevel) <= bound
    ratios = [Fraction(k, 2**k) for k in range(1, 21)]
    check("T3 quadratic sublevel sparsity does not imply a pointwise sqrt-x bound",
          count_ok and ratios[-1] < Fraction(1, 50_000) and all(
              ratios[i + 1] < ratios[i] for i in range(1, len(ratios) - 1)),
          f"all 25 sublevel counts obey the e=1 bound; "
          f"lambda(4^20)/sqrt(4^20)={float(ratios[-1]):.8g} (report only)")

    report = {"checks": ROWS, "failures": FAILURES,
              "sublevel_rows": count_rows,
              "sparse_ratios": [[r.numerator, r.denominator] for r in ratios],
              "result": "PASS" if not FAILURES else "FAIL"}
    target = out / "bounded_microcode_repair_check.json"
    target.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    if json.loads(target.read_text()) != report:
        print("[FAIL] output read-back")
        return 1
    print("RESULT " + report["result"])
    return 0 if not FAILURES else 1


if __name__ == "__main__":
    raise SystemExit(main())
