#!/usr/bin/env python3
"""CONVERGE 137.2 -- NEW WORK: a PROOF of the gap-criterion converse.

`zero_read_depth_persistence` clause 2 records the converse of its read-free
criterion as **computational evidence, explicitly not a theorem**: over six audit
rungs all 80 gap->=7 parameters of Q = {q : 2^w <= q < 2^(w+1)}, w = 11, read
somewhere, but "a gap >= 7 makes an endpoint tape-eligible, but whether the carry
dips there is rung-dependent", no single rung catches more than 66 of the 80, and
exactly two minimal 4-rung covers exist.

THEOREM C (this pass).  Let w >= 1, let q in [2^w, 2^(w+1)), let A >= w, and put
the designated state m = q * 2^(A-w), so R = m - 2^A = (q - 2^w) 2^(A-w).  Let D
be odd with D > 2^w.  Put

    X0 = [D (q - 2^w)]_{2^w}   in [0, 2^w).

Then for every bit index b with 0 <= b <= w-1 such that

    (i)   bit_b(q) = 1,
    (ii)  no set bit of q lies in [b-v, b-1]   (tape eligibility at b),
    (iii) u := q mod 2^b  >=  1                (b is not q's lowest set bit),
    (iv)  s := A - w + b  >=  v                (the readability clip),

the endpoint s of m IS A READ.  Explicitly

    B_s = (D u - X0) / 2^b,   which is an integer, odd, and < D / 2^v.

Consequently, on the family Q, at every rung with D > 2^w, EVERY parameter whose
set-bit gaps include one of length >= 7 ending BELOW the top bit reads -- with no
rung dependence at all.  The only rung-dependent case is a gap >= 7 ending AT
the top bit w, whose endpoint is s = A; there B_s = floor(D(q-2^w)/2^w) = k of
Lemma K, whose parity and size are genuinely not forced.

PROOF.  Write q - u = 2^w + g where g = (the set bits of q in [b, w-1]), whose
lowest set bit is exactly b by (i).  Since X0 = D(q - 2^w) - 2^w * (integer),

    D u - X0 = D u - D(q - 2^w) + 2^w * (integer)
             = -D (q - u - 2^w) + 2^w * (integer)
             = -D g + 2^w * (integer),

so v_2(D u - X0) = v_2(g) = b, because D is odd, v_2(g) = b, and b <= w-1 < w.
Hence (D u - X0) / 2^b is an odd integer.  It is positive: u >= 1 and D > 2^w >
X0 give D u - X0 > 0.  It is the right residue: multiplying by 2^b returns
D u - X0 == -X0 (mod D), and B_s = [-X0 2^(-b)]_D by Lemma K (the base is
b_0 = [-2^(A-w) X0]_D, so B_s = [b_0 2^(-s)]_D = [-X0 2^(-b)]_D).  It is
< D: D u - X0 < D 2^b.  Finally the dip inequality: tape eligibility (ii)
forces every set bit of q below b to lie below b - v, so u = q mod 2^b < 2^(b-v),
whence 2^v u < 2^b and

    2^v B_s = (2^v D u - 2^v X0) / 2^b < (D 2^b - 2^v X0) / 2^b <= D.

With (iv) the tape block at [s-v, s] is 0^v 1 by (i) and (ii).  So s is a read. []

REMARK.  The same computation at b = q's lowest set bit gives u = 0 and
B_s = D - X0/2^b, which is > D - 2^(w-b) and therefore NOT a dip once
D > 2^(w-b) + D/2^v -- this is clause 1's read-free direction for the family,
recovered from the same identity.  The two directions of the criterion are the
u = 0 and u >= 1 cases of one formula.
"""

from __future__ import annotations

import sys
from itertools import combinations


FAILURES: list[str] = []
CHECKS = 0
V = 6
RUNGS = ((65, 41), (46, 29), (27, 17), (19, 12), (13, 8), (12, 7))


def check(name: str, ok: bool, shown: object) -> None:
    global CHECKS
    CHECKS += 1
    if not ok:
        FAILURES.append(name)
    print(f"[{'ok' if ok else 'FAIL'}] {name}: {shown}")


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
            if s >= v and Bs[s] % 2 == 1 and (Bs[s] << v) < D and tape_ok(m, s, v)]


def theorem_c_endpoints(q: int, w: int, A: int, v: int = V) -> list[int]:
    """The endpoints THEOREM C forces to be reads (b <= w-1, u >= 1)."""
    bits = [j for j in range(w) if (q >> j) & 1]
    out = []
    for b in bits:
        if any(b - v <= j <= b - 1 for j in bits):
            continue                      # tape ineligible
        if (q % (1 << b)) < 1:
            continue                      # lowest set bit: the u = 0 case
        s = A - w + b
        if s < v:
            continue                      # readability clip
        out.append(s)
    return out


# ============================================ THEOREM C, verified exhaustively

def part_c() -> None:
    print("\n=== THEOREM C: exhaustive verification over many (w, q, A, D) ===")
    bad_formula = bad_read = bad_odd = bad_dip = 0
    forced = 0
    for w in range(5, 12):
        base = 1 << w
        ds = ([base + 1 + 2 * i for i in range(60)]          # just above 2^w
              + [base * 3 + 2 * i + 1 for i in range(20)]     # a few times 2^w
              + [10 ** 6 + 2 * i + 1 for i in range(10)]      # far above
              + [abs((1 << 19) - 3 ** 12), abs((1 << 27) - 3 ** 17),
                 abs(3 ** 53 - (1 << 84))])                   # real conductors
        for A in range(w, w + 7):
            for D in ds:
                if D <= (1 << w) or D % 2 == 0:
                    continue              # the theorem's hypothesis
                for q in range(1 << w, 1 << (w + 1)):
                    m = q << (A - w)
                    R = m - (1 << A)
                    if R <= 0:
                        continue
                    X0 = (D * (q - (1 << w))) % (1 << w)
                    Bs = carry_orbit(m, A, D)
                    rd = set(reads_of(m, A, D))
                    for s in theorem_c_endpoints(q, w, A):
                        b = s - (A - w)
                        u = q % (1 << b)
                        forced += 1
                        num = D * u - X0
                        if num <= 0 or num % (1 << b) != 0:
                            bad_formula += 1
                            continue
                        pred = num >> b
                        if pred != Bs[s]:
                            bad_formula += 1
                        if pred % 2 != 1:
                            bad_odd += 1
                        if (pred << V) >= D:
                            bad_dip += 1
                        if s not in rd:
                            bad_read += 1
    check("C1 B_s = (D u - X0)/2^b exactly, at every endpoint THEOREM C names",
          bad_formula == 0, f"{forced} forced endpoints swept, {bad_formula} mismatches")
    check("C2 that value is ODD", bad_odd == 0, f"{bad_odd} even values")
    check("C3 that value satisfies the dip inequality 2^v B_s < D",
          bad_dip == 0, f"{bad_dip} violations")
    check("C4 every endpoint THEOREM C names IS a read (by direct simulation)",
          bad_read == 0, f"{bad_read} non-reads among {forced} forced endpoints")
    # the D <= 2^w hypothesis is necessary
    fails_below = 0
    tested_below = 0
    for w in (11,):
        for A in range(12, 20):
            for D in range(3, (1 << w) + 1, 2):
                for q in range(1 << w, 1 << (w + 1)):
                    m = q << (A - w)
                    rd = set(reads_of(m, A, D))
                    for s in theorem_c_endpoints(q, w, A):
                        tested_below += 1
                        if s not in rd:
                            fails_below += 1
    check("C5 the hypothesis D > 2^w is NECESSARY: below it the conclusion fails",
          fails_below > 0,
          f"{fails_below} failures out of {tested_below} forced endpoints at D <= 2^11")


# ==================================== the corpus family, fully accounted for

def part_account() -> None:
    print("\n=== The corpus family, fully accounted for by THEOREM C ===")
    w = 11
    def gaps_ok(q):
        bits = [j for j in range(12) if (q >> j) & 1]
        return all(b - a <= 6 for a, b in zip(bits, bits[1:]))
    gap_bad = [q for q in range(1 << w, 1 << (w + 1)) if not gaps_ok(q)]
    # split: gap >= 7 ending below the top bit, vs only at the top bit
    below = []
    toponly = []
    for q in gap_bad:
        bits = [j for j in range(12) if (q >> j) & 1]
        has_below = any(b - a >= 7 and b <= w - 1 for a, b in zip(bits, bits[1:]))
        (below if has_below else toponly).append(q)
    check("A1 the 80 gap->=7 parameters split as 49 with a sub-top gap and 31 "
          "with the gap only at the top bit",
          (len(below), len(toponly)) == (49, 31),
          f"{len(below)} sub-top / {len(toponly)} top-only")
    per_rung_top: dict[tuple[int, int], set[int]] = {}
    for A, K in RUNGS:
        D = abs((1 << A) - 3 ** K)
        forced_ok = all(set(theorem_c_endpoints(q, w, A))
                        <= set(reads_of(q << (A - w), A, D)) for q in below)
        all_below_read = all(reads_of(q << (A - w), A, D) for q in below)
        top_caught = {q for q in toponly if reads_of(q << (A - w), A, D)}
        per_rung_top[(A, K)] = top_caught
        print(f"  ({A:2d},{K:2d}) D={D:<19d} D>2^11: {str(D > (1 << w)):5s} "
              f"THEOREM C forced-all-read: {str(forced_ok):5s} "
              f"sub-top parameters reading: {sum(bool(reads_of(q << (A-w), A, D)) for q in below):2d}/49 "
              f"top-only reading: {len(top_caught):2d}/31")
        if D > (1 << w):
            check(f"A2 ({A},{K}) [D > 2^11] all 49 sub-top parameters read, as "
                  f"THEOREM C forces", forced_ok and all_below_read, "")
    # the pooling is entirely a top-endpoint phenomenon
    union_top = set().union(*per_rung_top.values())
    check("A3 the six rungs jointly catch all 31 top-only parameters",
          union_top == set(toponly), f"{len(union_top)}/31")
    covers3 = [c for c in combinations(per_rung_top, 3)
               if set().union(*(per_rung_top[k] for k in c)) == set(toponly)]
    covers4 = [c for c in combinations(per_rung_top, 4)
               if set().union(*(per_rung_top[k] for k in c)) == set(toponly)]
    check("A4 the corpus's pooling datum -- no 3-rung cover, exactly two minimal "
          "4-rung covers -- is entirely a TOP-ENDPOINT phenomenon: the same two "
          "covers arise from the 31 top-only parameters alone",
          len(covers3) == 0 and len(covers4) == 2,
          f"3-covers {len(covers3)}, 4-covers {[tuple(c) for c in covers4]}")
    check("A5 (12,7) is in neither of those covers, as the corpus records",
          all((12, 7) not in c for c in covers4), [tuple(c) for c in covers4])
    # the two exceptional rungs are exactly the two with D < 2^11
    excs = [(A, K) for A, K in RUNGS
            if abs((1 << A) - 3 ** K) <= (1 << w)]
    short = [(A, K) for A, K in RUNGS
             if sum(bool(reads_of(q << (A - 11), A, abs((1 << A) - 3 ** K)))
                    for q in below) < 49]
    check("A6 the rungs where a sub-top parameter FAILS to read are exactly the "
          "rungs with D <= 2^11, i.e. exactly where THEOREM C's hypothesis fails",
          set(excs) == set(short), f"D<=2^11: {excs}; short of 49: {short}")


# ================================== the u = 0 case recovers clause 1's direction

def part_u0() -> None:
    print("\n=== The u = 0 case recovers clause 1's read-free direction ===")
    w = 11
    bad = tested = 0
    for A in range(12, 22):
        for D in range(3, 4000, 2):
            if D <= (1 << w):
                continue
            for q in range(1 << w, 1 << (w + 1)):
                bits = [j for j in range(w) if (q >> j) & 1]
                if not bits:
                    continue
                b = bits[0]                       # q's lowest set bit
                s = A - w + b
                if s < V:
                    continue
                m = q << (A - w)
                X0 = (D * (q - (1 << w))) % (1 << w)
                Bs = carry_orbit(m, A, D)
                tested += 1
                # u = 0 case: B_s = D - X0/2^b   (X0 divisible by 2^b)
                if X0 % (1 << b) != 0:
                    bad += 1
                    continue
                pred = (D - (X0 >> b)) % D
                if pred != Bs[s]:
                    bad += 1
    check("U1 at q's lowest set bit, B_s = [D - X0/2^b]_D (the u = 0 branch of "
          "the same identity)", bad == 0, f"{tested} cells, {bad} mismatches")


def main() -> int:
    for name in (sys.argv[1:] or ["c", "account", "u0"]):
        {"c": part_c, "account": part_account, "u0": part_u0}[name]()
    print(f"\nVERDICT: {'PASS' if not FAILURES else 'FAIL'} "
          f"({CHECKS} checks, {len(FAILURES)} failures)")
    if FAILURES:
        print("FAILED: " + ", ".join(FAILURES))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
