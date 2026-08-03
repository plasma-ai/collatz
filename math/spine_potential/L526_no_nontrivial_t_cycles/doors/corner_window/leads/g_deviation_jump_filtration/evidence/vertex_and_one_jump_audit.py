#!/usr/bin/env python3
"""Independent algebra/boundary audit for the 121.3 one-jump rows.

This script imports nothing from main.py.  It checks the claimed head/tail
extractions for arbitrary jump increments on seven cells, probes the two sides
of the split against a 500-step exact-integer proxy carrying the proof's worst
upper bounds, and demonstrates that a one-coefficient corruption is detected.

Usage: python adversarial.py [OUTPUT_DIR]
"""
from __future__ import annotations

import json
import math
from pathlib import Path
import sys

checks: list[dict[str, object]] = []
failures = 0


def check(name: str, cond: bool, detail: object = "") -> None:
    global failures
    ok = bool(cond)
    failures += int(not ok)
    checks.append({"name": name, "ok": ok, "detail": str(detail)})
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" +
          (f" :: {detail}" if detail != "" else ""))


# (name, a, b, ell, head extraction divisor, tail extraction divisor)
cfgs = [
    ("beta", 3, 2, 1, 2, 6),
    ("00", 15, 8, 2, 8, 12),
    ("10", 9, 4, 2, 4, 36),
    ("fourth", 39, 16, 3, 16, 24),
]


def H(name: str, alpha: int, j: int, delta: int) -> int:
    rows = {
        "beta": 3*2**alpha*3**j-(1+delta)*3**(j+1)+delta*2**(alpha+j+1),
        "00": 15*2**(alpha-1)*3**j-(1+delta)*3**(j+2)+delta*2**(alpha+j+2),
        "10": 9*2**alpha*3**j-(1+delta)*3**(j+2)+delta*2**(alpha+j+2),
        "fourth": 39*2**(alpha-1)*3**j-(1+delta)*3**(j+3)+delta*2**(alpha+j+3),
    }
    return rows[name]


def Q(name: str, alpha: int, n: int, delta: int) -> int:
    rows = {
        "beta": 2**(alpha+n)+delta*3**n-(1+delta)*2**n,
        "00": 5*2**(alpha+n)+6*delta*3**n-6*(1+delta)*2**n,
        "10": 2**(alpha+n)+delta*3**n-(1+delta)*2**n,
        "fourth": 13*2**(alpha+n)+18*delta*3**n-18*(1+delta)*2**n,
    }
    return rows[name]


cells = [(8, 5), (13, 8), (18, 11), (21, 13), (23, 14), (27, 17), (46, 29)]
deltas = [1, 2, 3, 7, 15, 31, 127]
rows = bad_head = bad_tail = bad_zero = 0
corrupt_fires = 0
for A, K in cells:
    D = 2**A - 3**K
    alpha = A - K
    assert D > 1 and math.gcd(D, 6) == 1
    for name, a, b, ell, dh, dt in cfgs:
        L = K - ell
        if L <= 1:
            continue
        for j in sorted({1, max(1, L//2), L-1}):
            if not 1 <= j < L:
                continue
            n = L-j
            for delta in deltas:
                raw = a*3**L-b*(1+delta)*2**L+b*delta*2**j*3**n
                h, q = H(name, alpha, j, delta), Q(name, alpha, n, delta)
                hd = raw*3**(j+ell)-2**(K-ell)*dh*h
                qd = raw*3**ell-2**(K-ell-n)*dt*q
                bad_head += int(hd % D != 0)
                bad_tail += int(qd % D != 0)
                bad_zero += int(not ((raw % D == 0) == (h % D == 0) == (q % D == 0)))
                rows += 1
                if name == "fourth":
                    q_bad = 13*2**(alpha+n)+17*delta*3**n-17*(1+delta)*2**n
                    corrupt_fires += int((raw*3**ell-2**(K-ell-n)*dt*q_bad) % D != 0)

check("independent arbitrary-delta head extraction has zero mismatches",
      bad_head == 0, f"rows={rows} bad={bad_head}")
check("independent arbitrary-delta tail extraction has zero mismatches",
      bad_tail == 0, f"rows={rows} bad={bad_tail}")
check("head/tail/raw divisibility equivalence holds in every audit row",
      bad_zero == 0, f"rows={rows} bad={bad_zero}")
check("CONTROL changing the fourth tail coefficient 18->17 breaks the identity",
      corrupt_fires > 0, f"fires={corrupt_fires}")


# Exact-integer proxy for the proof's endpoint inequalities.  It is not an
# extrapolation to the corner; it attacks the algebraic constants at the first
# comfortable K above the theorem's K>415 threshold.  Dmin is exactly the
# lower bound used in the proof, not a floating approximation to a determinant.
KP = 500
AP = 793
AL = AP-KP                         # 293, so K/2<alpha<3K/5
DMIN = 2**(AP-74)
proxy_rows: list[dict[str, object]] = []
proxy_ok = True
for name, a, b, ell, dh, dt in cfgs:
    L = KP-ell
    # Head: use a strict integer just below the proof's larger bound
    # 14*2^(3j/5), hence at least as adversarial as the actual alpha/K bound.
    j = KP//2
    delta_h = 14*2**((3*j)//5)-1
    h = H(name, AL, j, delta_h)
    ok_h = 0 < h < DMIN
    # Tail: use the proof's deliberately crude global delta<14*2^alpha,
    # not the much smaller actual bound at this j.
    n = (KP-ell)-(KP//2+1)
    delta_q = 14*2**AL-1
    q = Q(name, AL, n, delta_q)
    ok_q = 0 < q < DMIN
    proxy_ok &= ok_h and ok_q
    proxy_rows.append({"name": name, "head_j": j, "head_bits": h.bit_length(),
                       "tail_n": n, "tail_bits": q.bit_length(),
                       "Dmin_bits": DMIN.bit_length(),
                       "head_ok": ok_h, "tail_ok": ok_q})

check("head/tail split endpoints survive exact worst-bound proxy arithmetic",
      proxy_ok, proxy_rows)
check("proxy satisfies exactly the slope/threshold hypotheses used by the proof",
      2*AL > KP and 5*AL < 3*KP and KP > 415 and KP > 5*83,
      f"(A,K,alpha)=({AP},{KP},{AL})")

out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("output")
out.mkdir(parents=True, exist_ok=True)
report = {"stamp": "121.3", "rows": rows, "proxy": proxy_rows,
          "checks": checks, "failures": failures,
          "status": "pass" if failures == 0 else "fail"}
(out/"adversarial-report.json").write_text(json.dumps(report, indent=2, sort_keys=True)+"\n")
print(f"report={out/'adversarial-report.json'}")
print(f"checks={len(checks)} failures={failures}")
print(f"status={'pass' if failures == 0 else 'fail'}")
raise SystemExit(0 if failures == 0 else 1)
