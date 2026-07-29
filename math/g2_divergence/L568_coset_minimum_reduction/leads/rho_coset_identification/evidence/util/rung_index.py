#!/usr/bin/env python3
"""The <2>-index I at the L568 rungs, from fresh factorizations.

Two items the rung-domain probe had to leave NOT VERIFIED both reduce to one
number per rung, I = phi(D)/ord_D(2), the count of <2>-cosets of units mod D:

  * is (UT)'s hover membership VACUOUS at that rung (I = 1 means <2> is the whole
    unit group, so `rho |D_prev| = +-3^b 2^x (mod D)` holds for every rho)?
  * which branch of the coverage dichotomy (DICH) does the rung sit in, i.e. is
    N_3 = K * sum_{m<=3} C(K,m) 2^m at least I, or below it?

Computing I needs D's factorisation, which the earlier probe did not have.  This
driver supplies it: deterministic Miller-Rabin plus Pollard rho-Brent, then
phi(D) from the factorisation and ord_D(2) from phi's divisors (by the CRT-free
route: ord is the least e | phi with 2^e = 1).

Pollard rho uses a FIXED seed sequence, so the run is deterministic.  Exit 0 iff
every factorisation verifies by remultiplication and every ord divides phi.
"""

from __future__ import annotations

import argparse
import json
import math
import sys

from pathlib import Path

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

RUNGS = [(3, 2), (5, 3), (8, 5), (19, 12), (27, 17), (46, 29),
         (65, 41), (84, 53), (149, 94)]

SMALL_PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for p in SMALL_PRIMES:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in SMALL_PRIMES:          # deterministic for n < 3.3e24; strong beyond
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho_brent(n: int) -> int:
    """One nontrivial factor of composite odd n; fixed parameters, deterministic."""
    if n % 2 == 0:
        return 2
    for c in range(1, 200):
        y, m, g, r, q = 2, 128, 1, 1, 1
        x = ys = y
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = math.gcd(q, n)
                k += m
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = math.gcd(abs(x - ys), n)
        if g != n:
            return g
    raise AssertionError(f"rho-Brent failed on {n}")


def factorise(n: int, budget_digits: int = 26) -> dict[int, int] | None:
    """Full factorisation, or None if a composite cofactor exceeds the budget."""
    out: dict[int, int] = {}
    for p in SMALL_PRIMES:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
    stack = [n] if n > 1 else []
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_prime(m):
            out[m] = out.get(m, 0) + 1
            continue
        if len(str(m)) > budget_digits:
            return None
        f = rho_brent(m)
        stack.extend([f, m // f])
    return out


def divisors(fac: dict[int, int]) -> list[int]:
    out = [1]
    for p, e in fac.items():
        out = [d * p**k for d in out for k in range(e + 1)]
    return sorted(out)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--budget-digits", type=int, default=26)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()

    rows = []
    print(f"{'rung':>11} {'D digits':>9} {'factored':>9} {'I':>22} "
          f"{'I==1?':>6} {'N_3':>12} {'DICH branch':>12}")
    for a, k in RUNGS:
        d = abs(2**a - 3**k)
        n3 = k * sum(math.comb(k, m) * 2**m for m in range(min(3, k) + 1))
        if d <= 1:
            print(f"{str((a,k)):>11} {len(str(d)):>9} {'n/a':>9} "
                  f"{'n/a (degenerate)':>22}")
            rows.append({"rung": [a, k], "D": str(d), "skipped": "D<=1"})
            continue
        fac = factorise(d, args.budget_digits)
        if fac is None:
            print(f"{str((a,k)):>11} {len(str(d)):>9} {'NO':>9} "
                  f"{'NOT VERIFIED':>22} {'':>6} {n3:>12} {'unknown':>12}")
            rows.append({"rung": [a, k], "D": str(d), "N_3": n3,
                         "factored": False, "I": None,
                         "reason": "composite cofactor above the digit budget"})
            continue
        check = 1
        for p, e in fac.items():
            check *= p**e
        assert check == d, (d, fac)
        phi = 1
        for p, e in fac.items():
            phi *= (p - 1) * p ** (e - 1)
        ord2 = next(e for e in divisors(factorise(phi, 40) or {})
                    if pow(2, e, d) == 1)
        assert phi % ord2 == 0
        index = phi // ord2
        branch = "(a) N_3>=I" if n3 >= index else "(b) N_3<I"
        print(f"{str((a,k)):>11} {len(str(d)):>9} {'yes':>9} {index:>22} "
              f"{str(index == 1):>6} {n3:>12} {branch:>12}")
        rows.append({"rung": [a, k], "D": str(d),
                     "factors": {str(p): e for p, e in sorted(fac.items())},
                     "phi": str(phi), "ord2": str(ord2), "I": str(index),
                     "hover_vacuous": index == 1, "N_3": n3,
                     "dich_branch": branch, "factored": True})

    print()
    got = [r for r in rows if r.get("factored")]
    print(f"rungs with I settled exactly: {len(got)}/{len(RUNGS)}")
    vac = [r for r in got if r["hover_vacuous"]]
    print(f"  of those, hover membership VACUOUS (I = 1): "
          f"{[tuple(r['rung']) for r in vac]}")
    print(f"  of those, (UT) carries content (I > 1): "
          f"{[tuple(r['rung']) for r in got if not r['hover_vacuous']]}")
    b = [r for r in got if r["dich_branch"].startswith("(b)")]
    print(f"  in DICH branch (b) (supply too small to be surjective, so bounded-")
    print(f"  depth coverage would need an untested concentration claim): "
          f"{[tuple(r['rung']) for r in b]}")
    missing = [tuple(r['rung']) for r in rows if r.get("factored") is False]
    if missing:
        print(f"  still NOT VERIFIED (unfactored modulus): {missing}")

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps({"rows": rows}, indent=2, sort_keys=True) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
