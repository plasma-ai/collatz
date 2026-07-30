#!/usr/bin/env python3
"""CONVERGE new work — the per-rung ceiling law, derived rather than measured.

The lead records the ceiling law as a CONJECTURE with two exact data points, and
this iteration's ATTACK adds a third.  This script establishes three things
instead, all by exact rational/integer arithmetic (no floats anywhere):

LEMMA A (shifted form, d = 0).  Let D = 3^q - 2^p > 0, let M = L* - 1 be the
  shifted window length, and let b* be the largest integer with D*2^b < 2^M
  (i.e. b* = floor(M - log2 D)).  If c_phi < 2^(b*), the exact largest firing b0
  for the Theorem-A cell (M, phi, 0) is exactly b*.
  Proof.  Fire at b means 2^M > D*2^b + c.  (i) At b*: D < 2^(M-b*) and both are
  integers, so 2^(M-b*) - D >= 1 and hence 2^M - D*2^(b*) >= 2^(b*) > c: fire.
  (ii) At b*+1: D*2^(b*+1) >= 2^M by maximality of b*, and c >= 0: no fire.  []

LEMMA A' (a priori, phase-free).  c_phi <= q*3^q for every phase of the lower
  Christoffel word of slope q/p with p/q < log2 3.  Proof.  The i-th one sits at
  position j_i <= i*p/q, so its term 3^(q-i) 2^(j_i) <= 3^(q-i) 2^(i p/q)
  <= 3^(q-i) 3^i = 3^q (using 2^(p/q) <= 3, i.e. supercriticality), and there are
  q terms.  []  Combined with Lemma A: since b* > p' - 3 + log2 q' and
  log2(q 3^q) < p + 1 + log2 q, the hypothesis c_phi < 2^(b*) holds at EVERY
  phase whenever p' - p >= 4 + log2(q/q') -- which every rung k >= 4 satisfies,
  because p' - p >= p_(k-1) >= 19.  So the shifted-form law is unconditional on
  the whole ladder, given only the plateau datum.

LEMMA B (prefix form, d = 1).  Let b* be the largest integer with
  D^2*2^(2b) < 2^(L*-1) (i.e. b* = floor((L*-1)/2 - log2 D)).  Then the exact
  largest firing b0 for the Theorem-Z cell (L*, phi, 1) equals b* IF AND ONLY IF
    2*c_phi*D*2^(b*) + c_phi^2  <  2^(L*-1) - D^2*2^(2b*),
  one exact integer comparison.  Proof.  Fire at b* means
  (D*2^(b*) + c)^2 < 2^(L*-1), which expands to exactly that inequality;
  no-fire at b*+1 is automatic since (D*2^(b*+1) + c)^2 >= D^2*2^(2b*+2)
  >= 2^(L*-1) by maximality of b*.  []
  The criterion is not vacuous but it is astronomically slack: the perturbation
  is a relative 2^(-(b* + bitlen D - bitlen c)) of the leading term while the
  available gap is a factor in (1, 4), so the law can only fail at a rung where
  D^2 sits within that relative distance of a power of 2.  Measured slack at the
  three rungs: 2^-194, 2^-1041x, 2^-37xxx (printed below).

So the only conjectural ingredient left in the per-rung ceiling law is the
PLATEAU DATA (L* = p_k + p_(k+1) - 1 with d = 1 there, d = 0 through L*-1 for
the shifted form).

COROLLARY C (a D-free, CF-only exact bracket for the ceiling).  Write
  u = D/2^p = 2^delta - 1 with delta = q*L3 - p in (0,1).  Then
    shifted:  b* = largest b with u < 2^(p' - 2 - b),
    prefix:   b* = largest b with u^2 < 2^(p' - p - 2 - 2b),
  where p' = p_(k+1).  delta is bracketed by exact rationals from any exact
  bracket A < L3 < B (delta in (qA - p, qB - p)), and u by
    delta*ln2 < 2^delta - 1 <= delta*ln2 + (delta*ln2)^2   (0 < delta*ln2 <= 1),
  with ln2 itself bracketed exactly by partial sums of ln2 = sum 1/(k 2^k)
  (all terms positive; tail < 1/((n+1) 2^n)).  Nothing here evaluates 3^q or D.
  So the ceiling -- and through the lead's conversion the exclusion frontier --
  is computable at ANY rung of the ladder from the continued fraction alone,
  with no rung-sized computation, CONDITIONAL on the plateau data at that rung.
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path

# CF of log2 3, certified term by term by indep_cf.py (Stern-Brocot descent +
# interval CF).  Terms past index 11 are NOT certified there and are used only
# for the clearly-labelled projection block at the end.
CF_CERTIFIED = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2]


def convergents(terms: list[int]) -> list[tuple[int, int]]:
    h_prev, h, k_prev, k = 1, terms[0], 0, 1
    out = [(h, k)]
    for a in terms[1:]:
        h_prev, h = h, a * h + h_prev
        k_prev, k = k, a * k + k_prev
        out.append((h, k))
    return out


def ln2_bracket(n: int) -> tuple[Fraction, Fraction]:
    """Exact rational bracket for ln 2 from ln2 = sum_{k>=1} 1/(k 2^k)."""
    s = Fraction(0)
    for k in range(1, n + 1):
        s += Fraction(1, k * 2 ** k)
    tail = Fraction(1, (n + 1) * 2 ** n)      # sum_{k>n} 1/(k2^k) < 1/((n+1)2^n)
    return s, s + tail


def stern_brocot_bracket(limit: int) -> tuple[Fraction, Fraction]:
    """Exact bracket A < log2 3 < B; each step one exact power comparison."""
    lo, hi = (1, 1), (2, 1)
    assert 3 ** lo[1] > 1 << lo[0] and 3 ** hi[1] < 1 << hi[0]
    while lo[1] + hi[1] <= limit:
        med = (lo[0] + hi[0], lo[1] + hi[1])
        if 3 ** med[1] > 1 << med[0]:
            lo = med
        else:
            hi = med
    return Fraction(*lo), Fraction(*hi)


def u_bracket(p: int, q: int, a: Fraction, b: Fraction,
              l2_lo: Fraction, l2_hi: Fraction) -> tuple[Fraction, Fraction]:
    """Exact rational bracket for u = D/2^p = 2^(q L3 - p) - 1, D-free."""
    d_lo, d_hi = q * a - p, q * b - p
    if not (0 < d_lo <= d_hi < 1):
        return None                          # bracket too loose for this rung
    y_lo, y_hi = d_lo * l2_lo, d_hi * l2_hi
    assert y_hi <= 1
    return y_lo, y_hi + y_hi * y_hi          # y < e^y - 1 <= y + y^2 on (0,1]


def ceiling_from_u(p: int, p_next: int, lo: Fraction, hi: Fraction,
                   form: str) -> tuple[int, bool]:
    """Largest b satisfying the form's exact inequality; second value = pinned."""
    def holds(bound: Fraction, b: int) -> bool:
        if form == "shifted":
            return bound < Fraction(2) ** (p_next - 2 - b)
        return bound * bound < Fraction(2) ** (p_next - p - 2 - 2 * b)

    b_lo, b_hi = 0, 4 * (p_next + p) + 64
    while b_lo + 1 < b_hi:                    # bisect on the lower bracket
        mid = (b_lo + b_hi) // 2
        if holds(hi, mid):
            b_lo = mid
        else:
            b_hi = mid
    pinned = holds(hi, b_lo) and not holds(lo, b_lo + 1)
    return b_lo, pinned


def exact_ceiling(length: int, defects: int, d_big: int, c: int) -> int:
    """Reference bisection on the literal fire test (used only for the check)."""
    def fires(b0: int) -> bool:
        base = d_big * (1 << b0) + c
        nb = base.bit_length()
        if (defects + 1) * (nb - 1) >= length - defects:
            return False
        if (defects + 1) * nb <= length - defects:
            return True
        return (1 << (length - defects)) > base ** (defects + 1)

    lo, hi = 0, length + 1
    assert fires(lo)
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if fires(mid):
            lo = mid
        else:
            hi = mid
    return lo


def christoffel_rot(p: int, k: int) -> tuple[int, ...]:
    word, r = [], 0
    for _ in range(p):
        r += k
        if r >= p:
            r -= p
            word.append(1)
        else:
            word.append(0)
    return tuple(word)


def affine_c_horner(profile: tuple[int, ...], phase: int) -> int:
    p, num = len(profile), 0
    for i in range(p):
        if profile[(phase + i) % p]:
            num = 3 * num + (1 << i)
    return num


def main() -> int:
    out: dict[str, object] = {}
    convs = convergents(CF_CERTIFIED)
    a, b = stern_brocot_bracket(1000000)
    l2_lo, l2_hi = ln2_bracket(64)
    print(f"exact log2(3) bracket: {a} < L3 < {b}")
    print(f"exact ln2 bracket: {float(l2_lo):.15f} < ln2 < {float(l2_hi):.15f} "
          "(displayed as float; used exactly)")

    # the three measured cells: (rung index k, phase for prefix, phase shifted)
    cells = [(6, 19, None), (8, 569, 570), (10, 25781, 25782)]
    rows = []
    for k, ph_pref, ph_shift in cells:
        p, q = convs[k]
        p_next = convs[k + 1][0]
        l_star = p + p_next - 1
        d_big = 3 ** q - (1 << p)
        profile = christoffel_rot(p, q)
        c_pref = affine_c_horner(profile, ph_pref)
        print(f"\n=== rung k={k}: (p,q)=({p},{q}), p'={p_next}, "
              f"L*={l_star}, D bits {d_big.bit_length()} ===")

        # --- Lemma B (sharp criterion) at this rung -------------------
        b_star_pref = exact_ceiling(l_star, 1, d_big, 0)
        gap = (1 << (l_star - 1)) - d_big * d_big * (1 << (2 * b_star_pref))
        pert = 2 * c_pref * d_big * (1 << b_star_pref) + c_pref * c_pref
        sharp = pert < gap                      # necessary AND sufficient
        measured_pref = exact_ceiling(l_star, 1, d_big, c_pref)
        # a priori bound on the affine constant, uniform over phases:
        # c_phi <= q * 3^q  (i-th one of the lower Christoffel word sits at
        # position j_i <= i p / q, so 3^(q-i) 2^(j_i) <= 3^(q-i) 3^i = 3^q)
        apriori = c_pref <= q * 3 ** q
        print(f"prefix: b* (c=0) = {b_star_pref}; measured (c={c_pref.bit_length()}"
              f" bits) = {measured_pref}; equal: {b_star_pref == measured_pref}")
        print(f"  Lemma B sharp criterion  2cD2^b* + c^2 < 2^(L*-1) - D^2 2^(2b*):"
              f" {sharp}  (slack {gap.bit_length()} bits vs perturbation "
              f"{pert.bit_length()} bits)")
        print(f"  a priori c_phi <= q*3^q: {apriori}; "
              f"relative perturbation < 2^-{gap.bit_length() - pert.bit_length()}")
        assert b_star_pref == measured_pref and sharp and apriori

        # --- Corollary C at this rung (D-free, CF only) ---------------
        u_lo, u_hi = u_bracket(p, q, a, b, l2_lo, l2_hi)
        cf_pref, pinned_pref = ceiling_from_u(p, p_next, u_lo, u_hi, "prefix")
        print(f"  Corollary C (CF only, no D): prefix ceiling {cf_pref}, "
              f"pinned by the exact bracket: {pinned_pref}, "
              f"agrees with measured: {cf_pref == measured_pref}")
        assert pinned_pref and cf_pref == measured_pref

        row = {"k": k, "p": p, "q": q, "p_next": p_next, "L_star": l_star,
               "D_bits": d_big.bit_length(), "prefix_measured": measured_pref,
               "prefix_lemma_b_sharp": sharp,
               "prefix_gap_bits": gap.bit_length(),
               "prefix_pert_bits": pert.bit_length(), "prefix_cf_only": cf_pref}

        if ph_shift is not None:
            m = l_star - 1
            c_shift = affine_c_horner(profile, ph_shift)
            b_star_shift = exact_ceiling(m, 0, d_big, 0)
            h3 = c_shift < (1 << b_star_shift)
            h3a = q * 3 ** q < (1 << b_star_shift)   # a priori, phase-free
            measured_shift = exact_ceiling(m, 0, d_big, c_shift)
            print(f"shifted: b* (c=0) = {b_star_shift}; measured = "
                  f"{measured_shift}; equal: {b_star_shift == measured_shift}")
            print(f"  Lemma A hypothesis: c_phi < 2^(b*) is {h3} "
                  f"(c has {c_shift.bit_length()} bits, b* = {b_star_shift})"
                  f"  => law exact by Lemma A: {h3}")
            print(f"  a priori (phase-free) q*3^q < 2^(b*): {h3a} "
                  "=> Lemma A holds at EVERY phase of this rung")
            cf_shift, pinned_shift = ceiling_from_u(p, p_next, u_lo, u_hi,
                                                   "shifted")
            print(f"  Corollary C (CF only, no D): shifted ceiling {cf_shift}, "
                  f"pinned: {pinned_shift}, agrees: {cf_shift == measured_shift}")
            assert b_star_shift == measured_shift and h3 and h3a
            assert pinned_shift and cf_shift == measured_shift
            row |= {"shifted_measured": measured_shift,
                    "shifted_lemma_a": h3,
                    "shifted_lemma_a_apriori": h3a, "shifted_cf_only": cf_shift}
        rows.append(row)
    out["measured_rungs"] = rows

    # --- projection: the ladder's ceilings without computing any rung ---
    # CONDITIONAL, and doubly labelled: (i) on the plateau data at each rung,
    # (ii) on CF terms past index 11, which indep_cf.py does NOT certify.
    print("\n=== PROJECTION (conditional; CF terms past a11 are UNCERTIFIED) ===")
    ext = CF_CERTIFIED + [1, 1, 55, 1, 4, 3, 1, 1, 2, 1]
    aa, bb = stern_brocot_bracket(60000000)
    ec = convergents(ext)
    proj = []
    for k in range(6, len(ext) - 1, 2):
        p, q = ec[k]
        p_next = ec[k + 1][0]
        br = u_bracket(p, q, aa, bb, l2_lo, l2_hi)
        if br is None:
            print(f"  rung k={k} (p={p}): log2(3) bracket too loose to bracket "
                  "delta at all -- SKIPPED (needs a deeper Stern-Brocot descent)")
            continue
        u_lo, u_hi = br
        s, s_ok = ceiling_from_u(p, p_next, u_lo, u_hi, "shifted")
        pr, p_ok = ceiling_from_u(p, p_next, u_lo, u_hi, "prefix")
        if not (s_ok and p_ok):
            print(f"  rung k={k} (p={p}): bracket too loose to pin "
                  f"(shifted pinned {s_ok}, prefix pinned {p_ok}) -- SKIPPED")
            continue
        thr = ((1 << (s + 5)) // 3 ** 28) * 1023 // 1024 - 32
        print(f"  rung k={k}: (p,q)=({p},{q}) p'={p_next} L*={p + p_next - 1}: "
              f"prefix ceiling {pr}, shifted ceiling {s}, "
              f"stage-2 frontier 2^{thr.bit_length() - 1}")
        proj.append({"k": k, "p": p, "q": q, "p_next": p_next,
                     "prefix": pr, "shifted": s,
                     "frontier_exponent": thr.bit_length() - 1})
    out["projection_conditional"] = proj
    covered = [r for r in proj if r["p"] + r["p_next"] - 1 <= 3 ** 12]
    print(f"  (the stage-2 conversion above is valid only while "
          f"L* <= 531441 = 3^12, the stage-2 pad length; rungs covered: "
          f"{[r['k'] for r in covered]}, so k={max(r['k'] for r in covered)} is "
          "the last rung it reaches without moving to a longer pad stage)")

    Path(__file__).with_name("ceiling_law_derived.json").write_text(
        json.dumps(out, indent=1, sort_keys=True) + "\n")
    print("\nDERIVATION COMPLETE: Lemma A, Lemma B and Corollary C verified "
          "exactly at every measured rung")
    return 0


if __name__ == "__main__":
    sys.exit(main())
