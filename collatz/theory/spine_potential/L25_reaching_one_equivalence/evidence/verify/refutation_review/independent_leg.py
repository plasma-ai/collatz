#!/usr/bin/env python3
"""Reviewer's independent leg for L25 (fresh-context review, Claude Fable 5.1).

Route, chosen to differ structurally from evidence/main.py:

* main.py checks three per-n reach-1 verdicts and the fusing identities
  by re-iterating T. This leg builds the explicit C-, T- and Syr-orbit
  LISTS down to the first 1 and checks the proof's structural content:

  1. Inclusions used by (ii)=>(i) and (iii)=>(ii):
       set(T-orbit(n)) is a subset of set(C-orbit(n));
       set(Syr-orbit(odd(n))) is a subset of set(T-orbit(n)).
  2. The explicit index map of (ii)=>(i): T^j(n) = C^{i_j}(n) with
       i_0 = 0, i_{j+1} = i_j + 1 if C^{i_j}(n) even else i_j + 2,
     checked term by term against the C-orbit list.
  3. Step-count arithmetic implied by the proof's segment structure:
       kT(n) = v2(n) + sum_{m in Syr-orbit(odd n) before 1} v(m)
       kC(n) = kT(n) + #{j < kT(n) : T^j(n) odd}
     where kX is the first index with X^k = 1. This fails if 1 were
     ever hit strictly inside a halving segment, i.e. it tests the
     micro-claim v(m) <= k through a different observable.
  4. Micro-claim directly through the minimal T step count: for odd n
     with kT(n) >= 1, v(n) <= kT(n); and the guard: at n = 1 the
     k = 0 instance fails (v(1) = 2 > 0) while every k >= 1 with
     T^k(1) = 1 has k >= 2 = v(1).
  5. Even-n normalization: odd(T(n)) = odd(n) for even n, and
     odd(n) = T^{v2(n)}(n).
  6. Syr keeps odd Z_{>=1} invariant (Syr(odd) is odd and >= 1), and
     Syr(1) = 1.

  Valuations use the bit trick (m & -m).bit_length() - 1 rather than a
  division loop; orbit lists are built once per n and compared as
  Python sets. A horizon exhaustion is reported as UNKNOWN and fails
  the leg loudly; it is never counted as agreement.

Exact integer arithmetic only. Exit 0 iff all pass.
Usage: python3 independent_leg.py [BOUND]   (default 1000000)
"""

import sys

HORIZON = 100000


def v2(m):
    """Exact 2-adic valuation of m >= 1 via the lowest set bit."""
    return (m & -m).bit_length() - 1


def c_step(n):
    return n >> 1 if n & 1 == 0 else 3 * n + 1


def t_step(n):
    return n >> 1 if n & 1 == 0 else (3 * n + 1) >> 1


def syr_step(n):
    assert n & 1 == 1
    m = 3 * n + 1
    return m >> v2(m)


def odd_part(n):
    return n >> v2(n)


def orbit_to_one(n, step):
    """List [n, step(n), ..., 1] ending at the FIRST 1, or None."""
    out = [n]
    x = n
    for _ in range(HORIZON):
        if x == 1:
            return out
        x = step(x)
        out.append(x)
    return None


def main():
    bound = int(sys.argv[1]) if len(sys.argv) > 1 else 1000000
    unknown = 0
    fails = []

    # Guard at n = 1 (micro-claim boundary), checked once.
    v1 = v2(3 * 1 + 1)
    if not (v1 == 2 and v1 > 0):
        fails.append("guard: v(1) != 2")
    # every k >= 1 with T^k(1) = 1 has k >= 2 = v(1): T-orbit of 1 is 1,2,1,2,...
    x = 1
    for k in range(1, 50):
        x = t_step(x)
        if x == 1 and k < v1:
            fails.append(f"guard: T^{k}(1) = 1 with k < v(1)")
    if syr_step(1) != 1:
        fails.append("Syr(1) != 1")

    for n in range(1, bound + 1):
        co = orbit_to_one(n, c_step)
        to = orbit_to_one(n, t_step)
        so = orbit_to_one(odd_part(n), syr_step)
        if co is None or to is None or so is None:
            unknown += 1
            continue
        cs, ts = set(co), set(to)
        # 1. inclusions
        if not ts <= cs:
            fails.append(f"T-orbit not subset of C-orbit at {n}")
        if not set(so) <= ts:
            fails.append(f"Syr-orbit(odd n) not subset of T-orbit at {n}")
        # 2. explicit index map T^j(n) = C^{i_j}(n)
        i = 0
        for j, tj in enumerate(to):
            if i >= len(co) or co[i] != tj:
                fails.append(f"index map: T^{j}({n}) != C^{i}({n})")
                break
            if tj == 1:
                break
            i += 1 if (co[i] & 1 == 0) else 2
        # 3. step-count arithmetic
        kT = len(to) - 1
        kC = len(co) - 1
        odd_terms = sum(1 for j in range(kT) if to[j] & 1)
        if kC != kT + odd_terms:
            fails.append(f"kC != kT + #odd T-terms at {n}")
        syr_sum = v2(n) + sum(v2(3 * m + 1) for m in so[:-1])
        if kT != syr_sum:
            fails.append(f"kT != v2(n) + sum v(m) at {n}")
        # 4. micro-claim via minimal step count
        if n & 1 and kT >= 1 and v2(3 * n + 1) > kT:
            fails.append(f"micro-claim: v(n) > kT at odd {n}")
        # 5. even normalization
        if n & 1 == 0:
            if odd_part(t_step(n)) != odd_part(n):
                fails.append(f"odd(T(n)) != odd(n) at even {n}")
        if to[v2(n)] != odd_part(n):
            fails.append(f"T^v2(n)(n) != odd(n) at {n}")
        # 6. Syr invariance along the orbit
        for m in so:
            if m & 1 == 0 or m < 1:
                fails.append(f"Syr-orbit leaves odd Z>=1 at {n}: {m}")
                break
        if fails:
            break

    for f in fails[:10]:
        print("FAIL:", f)
    if unknown:
        print(f"UNKNOWN (horizon {HORIZON} exhausted): {unknown} starts")
    ok = not fails and unknown == 0
    print(f"independent leg: {'PASS' if ok else 'FAIL'} for n <= {bound}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
