#!/usr/bin/env python3
"""Independent verifier for the folding-fence certificate.  Checks:
(1) exhibit q = 2^17 - 1 by a pure-integer halving-recurrence recount
(no modular inversion) -- V_1 = V_2 = 2047 = 2^Delta - 1; (2) exhibit
q = 2^22 - 1: V_1 recounted by the forced-bit membership of
a = -rho q^{-1} mod 2^S (an independent formulation), the fold
mechanism ord_q(2) | S with (f + S) == f (mod ord) for every forced
position (so the second-block conditions coincide with the first and
V_2 = V_1 = 16383 = 2^Delta - 1), and the factor-local condition counts
2, 6, 6, 8 at local orders 2, 11, 11, 22; (3) the census figures --
75 primitive supercritical patterns at L <= 8 with M > 1, zero
full-fold hits -- by independent re-enumeration; (4) the fourteen-row
audit: each order certificate (power check and prime-divisor
minimality) and |F_2 mod ord_q(2)| = 2L.  Exits nonzero on mismatch."""

from __future__ import annotations

import json
import math
import sys

import numpy as np


def check(label: str, cond: bool) -> None:
    print(f"{'PASS' if cond else 'FAIL'}  {label}")
    if not cond:
        raise SystemExit(1)


def forced_positions(pattern: str) -> tuple[list[int], int, int, int]:
    p = tuple(int(c) for c in pattern)
    length, delta = len(p), sum(p)
    s = length + delta
    f1, acc = [], 0
    for d in p:
        acc += 1 + d
        f1.append(acc - 1)
    return f1, length, delta, s


def recurrence_counts(q: int, f1: list[int], s: int) -> tuple[int, int]:
    f2 = f1 + [f + s for f in f1]
    set1, set2 = set(f1), set(f2)
    fmax = max(f2)
    v1 = v2 = 0
    for rho in range(1, q):
        cur = rho
        ok1 = ok2 = True
        for t in range(fmax + 1):
            x = cur & 1
            if x:
                if t in set1:
                    ok1 = False
                if t in set2:
                    ok2 = False
                    break
            cur = (cur + q * x) >> 1
        if ok1:
            v1 += 1
        if ok2:
            v2 += 1
    return v1, v2


def prime_factors(n: int) -> list[int]:
    out, d = [], 2
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        out.append(n)
    return out


def main() -> int:
    cert = json.loads(open(sys.argv[1]).read())
    ex1, ex2 = cert["exhibits"]

    # (1) exhibit 2^17 - 1, full independent recount
    f1, _, delta, s = forced_positions(ex1["pattern"])
    v1, v2 = recurrence_counts(ex1["q"], f1, s)
    check(f"exhibit {ex1['q']}: recurrence V1={v1} V2={v2} == 2047 == cert",
          v1 == v2 == 2047 == ex1["V1"] == ex1["V2"]
          == 2**delta - 1)

    # (2) exhibit 2^22 - 1
    f1, length, delta, s = forced_positions(ex2["pattern"])
    q = ex2["q"]
    uinv = pow(-q, -1, 1 << s)
    rho = np.arange(1, q, dtype=np.int64)
    a1 = (uinv * rho) % (1 << s)
    ok = np.ones(rho.size, dtype=bool)
    for f in f1:
        ok &= (a1 >> f) & 1 == 0
    v1_dual = int(ok.sum())
    check(f"exhibit {q}: V1 by forced-bit dual = {v1_dual} == 16383 == cert",
          v1_dual == 16383 == ex2["V1"] == 2**delta - 1)
    ord_q = ex2["ord_q_2"]
    check(f"exhibit {q}: ord certificate (2^{ord_q} == 1, minimal, ord | S)",
          pow(2, ord_q, q) == 1
          and all(pow(2, ord_q // p, q) != 1 for p in prime_factors(ord_q))
          and s % ord_q == 0)
    check(f"exhibit {q}: fold mechanism (f + S == f mod ord, all positions)",
          all((f + s) % ord_q == f % ord_q for f in f1))
    check(f"exhibit {q}: V2 == V1 under the fold (cert)",
          ex2["V2"] == ex2["V1"])
    local = {(d["prime"], d["ord"], d["local_conditions"])
             for d in ex2["factor_local"]}
    f2 = f1 + [f + s for f in f1]
    expect = set()
    for p in (3, 23, 89, 683):
        op = 1
        while pow(2, op, p) != 1:
            op += 1
        expect.add((p, op, len({f % op for f in f2})))
    check(f"exhibit {q}: factor-local counts == recomputed "
          f"{sorted(d[2] for d in expect)} at orders "
          f"{sorted(d[1] for d in expect)}",
          local == expect
          and sorted(d[2] for d in expect) == [2, 6, 6, 8]
          and sorted(d[1] for d in expect) == [2, 11, 11, 22])

    # (3) census re-enumeration
    count, hits = 0, []
    for length in range(1, 9):
        for mask in range(2**length):
            p = tuple(2 if (mask >> i) & 1 else 1 for i in range(length))
            if any(length % d == 0 and p == p[:d] * (length // d)
                   for d in range(1, length)):
                continue
            delta_p = sum(p)
            s_p = length + delta_p
            f_val = 3**delta_p - 2**s_p
            if f_val <= 0:
                continue
            c = acc = 0
            for d in p:
                acc += 1 + d
                c = 3**d * c + 2**acc
            m = f_val // math.gcd(c, f_val)
            if m <= 1:
                continue
            count += 1
            op = 1
            while pow(2, op, m) != 1:
                op += 1
            if math.gcd(2**s_p - 1, 3**delta_p - 1) % m == 0 or s_p % op == 0:
                hits.append("".join(map(str, p)))
    check(f"census: {count} patterns == 75 == cert, zero full-fold hits",
          count == 75 == cert["census"]["patterns"]
          and not hits and not cert["census"]["full_fold_hits"])

    # (4) fourteen-row audit
    for row in cert["audit"]:
        f1, length, _, s = forced_positions(row["pattern"])
        q, ord_q = row["q"], row["ord_q_2"]
        f2 = f1 + [f + s for f in f1]
        check(f"audit q={q} r={row['r']}: order certificate + no-fold "
              f"|F2 mod {ord_q}| = {2 * length}",
              pow(2, ord_q, q) == 1
              and all(pow(2, ord_q // p, q) != 1
                      for p in prime_factors(ord_q))
              and len({f % ord_q for f in f2}) == 2 * length
              and row["no_fold"] and row["order_pow_check"]
              and row["order_minimal"])
    print("ALL CHECKS PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
