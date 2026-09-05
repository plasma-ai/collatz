#!/usr/bin/env python3
"""CONVERGE 137.2 -- NEW WORK: the all-endpoint generalisation of C1.

The attack's C1 classifies reads at the LOWEST endpoint h = v2(R) only.  This
script states and tests the general-endpoint classification, of which C1 is the
u = 0 case, plus the structural consequences.  Definitions are those of
tmp/attack/THEOREM.md section 1 (which are in turn the corpus definitions on
endpoint_height_reach); nothing is imported from the attack's drivers.

Statements under test (see ../NEW_RESULTS.md for the proofs):

  LEMMA K.  With k = floor(D R / 2^A), the whole carry orbit is one coset
  orbit of k:  k in [0, D)  and  B_s = [2^(A-s) k]_D  for every s >= 0.

  THEOREM G (general-endpoint head formula).  Let v <= s <= A-1 and suppose m
  is tape-eligible at s (bit_s(m) = 1, bits s-v..s-1 zero).  Write
  R = 2^s sigma + u with sigma = floor(R/2^s) odd and u = R mod 2^s, so the
  tape condition is exactly u < 2^(s-v).  Put L = 2^(A-s),
  x = [D sigma]_L, and eps = floor((2^s x + D u) / 2^A).  Then
        B_s = [L eps - x]_D,
  and m reads at s iff B_s is odd and 2^v B_s < D.  For u = 0 (i.e. s = h) we
  get eps = 0 and B_s = [-x]_D, which is exactly C1.

  COROLLARY P (endpoint-uniform parity).  For s <= A-1, L = 2^(A-s) is even,
  so writing B_s = L eps - x + j' D with j' the unique integer landing B_s in
  [0,D):  B_s odd iff j' even.  The parity law of C1 is endpoint-uniform, not
  special to the lowest endpoint.

  THEOREM I (exact interval decomposition of the per-endpoint read count).
  Fix v <= s <= A-1.  Put
        Y   = {y : 1 <= y < D, y odd, 2^v y < D}          (the dip set)
        K_s = {k in [0,D) : [2^(A-s) k]_D in Y}           (so |K_s| = |Y|)
        T_s = {R in (0,2^A) : bit_s(R)=1, bits s-v..s-1 of R zero}
        I_k = [ceil(2^A k / D), ceil(2^A (k+1) / D))      (the R-interval on
                                                           which k is constant)
  Then the number of height-A states reading at endpoint s is exactly
        N_s = sum over k in K_s of |T_s intersect I_k|,
  T_s is a union of 2^(A-s-1) intervals of length 2^(s-v) spaced 2^(s+1)
  apart, and every I_k has length floor(2^A/D) or ceil(2^A/D).

  OBSERVATION R (the resonance).  T_s's blocks have length 2^(s-v) and spacing
  2^(s+1); the I_k have length about 2^A/D.  Near-criticality is exactly
  2^A/D > 2^(v+1) - 1, i.e. the I_k are just long enough to span one T_s
  spacing-unit scaled by 2^(-s).  The near-critical band 2^(v+1) < 2^A/D <
  2^(v+3) observed at the S-unit rungs is precisely the scale at which neither
  side dominates.
"""

from __future__ import annotations

import sys


FAILURES: list[str] = []
CHECKS = 0
V = 6


def check(name: str, ok: bool, shown: object) -> None:
    global CHECKS
    CHECKS += 1
    if not ok:
        FAILURES.append(name)
    print(f"[{'ok' if ok else 'FAIL'}] {name}: {shown}")


# ------------------------------------------------------ definitions (verbatim)

def val2(n: int) -> int:
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def base_of(m: int, A: int, D: int) -> int:
    return (-((D * (m - (1 << A))) % (1 << A))) % D


def carry_orbit(m: int, A: int, D: int) -> list[int]:
    B = base_of(m, A, D)
    out = [B]
    for _ in range(A + 1):
        B = (B + D) // 2 if B % 2 else B // 2
        out.append(B)
    return out


def tape_ok(m: int, s: int, v: int = V) -> bool:
    if s < v or not (m >> s) & 1:
        return False
    return all(not ((m >> t) & 1) for t in range(s - v, s))


def reads_of(m: int, A: int, D: int, v: int = V) -> list[int]:
    Bs = carry_orbit(m, A, D)
    return [s for s in range(A + 1)
            if s >= v and Bs[s] % 2 == 1 and (Bs[s] << v) < D
            and tape_ok(m, s, v)]


# =============================================================== LEMMA K

def part_k() -> None:
    print("\n=== LEMMA K: the carry orbit is one coset orbit of k = floor(DR/2^A) ===")
    bad_range = bad_orbit = 0
    total = 0
    for A in range(2, 13):
        for D in range(3, 130, 2):
            for R in range(1, 1 << A):
                m = (1 << A) + R
                k = (D * R) // (1 << A)
                total += 1
                if not 0 <= k < D:
                    bad_range += 1
                Bs = carry_orbit(m, A, D)
                for s in range(A + 1):
                    if Bs[s] != (pow(2, A - s, D) * k) % D if s <= A else False:
                        bad_orbit += 1
                        break
    check("K1 k = floor(DR/2^A) lies in [0, D)", bad_range == 0,
          f"{total} states, {bad_range} out of range")
    check("K2 B_s = [2^(A-s) k]_D for every 0 <= s <= A", bad_orbit == 0,
          f"{total} states x (A+1) endpoints, {bad_orbit} mismatching states")
    # b = [2^A k]_D specifically
    bad_b = sum(1 for A in range(2, 12) for D in range(3, 200, 2)
                for R in range(1, 1 << A)
                if base_of((1 << A) + R, A, D)
                != (pow(2, A, D) * ((D * R) // (1 << A))) % D)
    check("K3 the normalised base is b = [2^A * floor(DR/2^A)]_D", bad_b == 0,
          f"{bad_b} mismatches")


# =============================================================== THEOREM G

def head_general(A: int, D: int, R: int, s: int) -> tuple[int, int, int]:
    """(x, eps, B_s) of THEOREM G at a tape-eligible endpoint s <= A-1."""
    L = 1 << (A - s)
    sigma = R >> s
    u = R & ((1 << s) - 1)
    x = (D * sigma) % L
    eps = ((1 << s) * x + D * u) // (1 << A)
    return x, eps, (L * eps - x) % D


def part_g() -> None:
    print("\n=== THEOREM G: general-endpoint head formula ===")
    bad_head = bad_read = bad_c1 = bad_parity = 0
    eligible = 0
    eps_seen: dict[int, int] = {}
    for A in range(V + 1, 15):
        for D in range(3, 200, 2):
            for R in range(1, 1 << A):
                m = (1 << A) + R
                Bs = carry_orbit(m, A, D)
                rd = reads_of(m, A, D)
                for s in range(V, A):
                    if not tape_ok(m, s):
                        continue
                    eligible += 1
                    x, eps, pred = head_general(A, D, R, s)
                    eps_seen[eps] = eps_seen.get(eps, 0) + 1
                    if pred != Bs[s]:
                        bad_head += 1
                    if (pred % 2 == 1 and (pred << V) < D) != (s in rd):
                        bad_read += 1
                    # C1 is the u = 0 case
                    if R & ((1 << s) - 1) == 0:
                        if eps != 0 or pred != (-x) % D:
                            bad_c1 += 1
                    # Corollary P: parity law, endpoint-uniform
                    L = 1 << (A - s)
                    jp = (pred - L * eps + x) // D
                    if (pred % 2 == 1) != (jp % 2 == 0):
                        bad_parity += 1
    check("G1 B_s = [L*eps - x]_D at every tape-eligible endpoint",
          bad_head == 0, f"{eligible} eligible endpoints swept, {bad_head} mismatches")
    check("G2 read at s iff B_s odd and 2^v B_s < D (via the formula)",
          bad_read == 0, f"{bad_read} mismatches")
    check("G3 C1 is exactly the u = 0 case (eps = 0, B = [-x]_D)",
          bad_c1 == 0, f"{bad_c1} violations")
    check("G4 COROLLARY P: B_s odd iff the quotient j' is even, at EVERY endpoint",
          bad_parity == 0, f"{bad_parity} violations")
    check("G5 eps genuinely takes nonzero values (the formula is not C1 in disguise)",
          len(eps_seen) > 1 and eps_seen.get(1, 0) > 0,
          f"eps histogram over eligible endpoints: {dict(sorted(eps_seen.items()))}")


# =============================================================== THEOREM I

def part_i() -> None:
    print("\n=== THEOREM I: exact interval decomposition of the per-endpoint count ===")
    bad_decomp = bad_ksize = bad_ilen = bad_tblocks = 0
    cells = 0
    for A in range(V + 1, 13):
        for D in range(3, 90, 2):
            Y = {y for y in range(1, D, 2) if (y << V) < D}
            for s in range(V, A):
                cells += 1
                # brute-force count
                brute = sum(1 for R in range(1, 1 << A)
                            if tape_ok((1 << A) + R, s)
                            and s in reads_of((1 << A) + R, A, D))
                # decomposition
                inv = pow(2, A - s, D)
                Ks = [k for k in range(D) if (inv * k) % D in Y]
                if len(Ks) != len(Y):
                    bad_ksize += 1
                Ts = set()
                blocks = 0
                lo = 1 << s
                while lo < (1 << A):
                    blocks += 1
                    for R in range(lo, min(lo + (1 << (s - V)), 1 << A)):
                        Ts.add(R)
                    lo += 1 << (s + 1)
                if blocks != (1 << (A - s - 1)):
                    bad_tblocks += 1
                decomp = 0
                for k in Ks:
                    ilo = -((-(1 << A) * k) // D)          # ceil(2^A k / D)
                    ihi = -((-(1 << A) * (k + 1)) // D)
                    if not (ihi - ilo) in ((1 << A) // D, (1 << A) // D + 1):
                        bad_ilen += 1
                    decomp += sum(1 for R in range(max(ilo, 1), min(ihi, 1 << A))
                                  if R in Ts)
                if decomp != brute:
                    bad_decomp += 1
                    if bad_decomp <= 3:
                        print(f"  decomposition mismatch A={A} D={D} s={s}"
                              f" brute={brute} decomp={decomp}")
    check("I1 N_s = sum over K_s of |T_s cap I_k|, exactly", bad_decomp == 0,
          f"{cells} (A,D,s) cells, {bad_decomp} mismatches")
    check("I2 |K_s| = |Y| for every endpoint s", bad_ksize == 0, f"{bad_ksize} violations")
    check("I3 every I_k has length floor(2^A/D) or ceil(2^A/D)", bad_ilen == 0,
          f"{bad_ilen} violations")
    check("I4 T_s is 2^(A-s-1) blocks of length 2^(s-v) spaced 2^(s+1) apart",
          bad_tblocks == 0, f"{bad_tblocks} violations")


# =========================================== all-endpoint vs lowest-endpoint

def part_gap() -> None:
    print("\n=== GAP: what the lowest-endpoint-only classification misses ===")
    print("  A   D  |  lowest-endpoint reads  any-endpoint reads   ratio   2^A/D")
    rows = []
    for A, D in ((13, 3), (14, 63), (13, 127), (13, 255), (14, 255), (15, 255),
                 (16, 127), (16, 129), (17, 511), (18, 1025)):
        low = any_ = 0
        for R in range(1, 1 << A):
            m = (1 << A) + R
            rd = reads_of(m, A, D)
            if rd:
                any_ += 1
            if val2(R) in rd:
                low += 1
        near = 127 * D < (1 << A)
        rows.append((A, D, low, any_, (1 << A) // D, near))
        print(f"  {A:2d} {D:4d} |  {low:9d}            {any_:9d}      "
              f"{any_/max(low,1):6.2f}   {(1<<A)//D:5d}   "
              f"{'NEAR-CRITICAL' if near else ''}")
    check("GAP1 any-endpoint reads strictly exceed lowest-endpoint reads "
          "wherever the latter is nonzero",
          all(a > l for _A, _D, l, a, _r, _n in rows if l > 0),
          f"{sum(1 for r in rows if r[2] > 0)} rows with a nonzero lowest count")
    check("GAP2 a lowest-endpoint read requires near-criticality (C1), and ANY "
          "read requires D > 2^v -- both necessary conditions hold on the table",
          all(n for A, D, l, a, r, n in rows if l > 0)
          and all(D > (1 << V) for A, D, l, a, r, n in rows if a > 0),
          [(r[0], r[1], r[2], r[3], r[5]) for r in rows])
    check("GAP2b above the clause-1 threshold the lowest count is 0 while the "
          "any-endpoint count is NOT -- reads survive at non-lowest endpoints",
          any(l == 0 < a for A, D, l, a, r, n in rows if not n),
          [(r[0], r[1], r[2], r[3], r[5]) for r in rows if not r[5]])
    check("GAP3 near-criticality is an inequality between D and 2^A only -- "
          "every row above uses a NON-S-unit D and behaves identically",
          all(abs((1 << r[0]) - 3 ** k) != r[1]
              for r in rows for k in range(1, 12)),
          "none of the tabulated D is an S-unit conductor |2^A - 3^K| at its own A")


def main() -> int:
    for name in (sys.argv[1:] or ["k", "g", "i", "gap"]):
        {"k": part_k, "g": part_g, "i": part_i, "gap": part_gap}[name]()
    print(f"\nVERDICT: {'PASS' if not FAILURES else 'FAIL'} "
          f"({CHECKS} checks, {len(FAILURES)} failures)")
    if FAILURES:
        print("FAILED: " + ", ".join(FAILURES))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
