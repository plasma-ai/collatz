#!/usr/bin/env python3
"""CONVERGE leg 1 — independent verification of the (R-a) rung identification.

Structurally disjoint from BOTH attack legs: neither the log-CF tail recurrence
(attack leg A `cf_log2_3`) nor any table of partial quotients is used.  Instead:

  1. Two exact integer power comparisons pin a rational interval around
     L3 = log2(3):  3^q > 2^p  <=>  p/q < L3, and 3^q < 2^p  <=>  p/q > L3.
  2. The continued fraction of an OPEN INTERVAL is run: while both endpoints
     have the same floor a, every x strictly inside has that same a, and the
     Gauss map sends (lo, hi) to (1/(hi-a), 1/(lo-a)).  Every partial quotient
     it emits is therefore a partial quotient of L3 itself -- proved, not
     tabulated.
  3. Convergents come from the standard recurrence, and EVERY convergent's
     side (supercritical 3^q > 2^p, or subcritical) is settled by its own exact
     power comparison -- never inferred from index parity.
  4. Euclid's algorithm on the two claimed convergents cross-checks the same
     partial quotients from a third direction.

Exact integers only.  Stdlib only.  Prints every number it verifies.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

COMMITTED_CF = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23]
COMMITTED_CONVERGENTS = [(1, 1), (2, 1), (3, 2), (8, 5), (19, 12), (65, 41),
                         (84, 53), (485, 306), (1054, 665), (24727, 15601)]


def supercritical(p: int, q: int) -> bool:
    """True iff 3^q > 2^p, i.e. p/q < log2(3).  Exact integer comparison."""
    return 3 ** q > 1 << p


def cf_of_rational(n: int, d: int) -> list[int]:
    """Euclid: the canonical continued fraction of n/d."""
    terms = []
    while d:
        a, r = divmod(n, d)
        terms.append(a)
        n, d = d, r
    return terms


def cf_of_open_interval(lo: tuple[int, int], hi: tuple[int, int],
                        max_terms: int) -> list[int]:
    """Partial quotients shared by every x with lo < x < hi (exact rationals)."""
    ln, ld = lo
    hn, hd = hi
    terms: list[int] = []
    for _ in range(max_terms):
        a_lo, r_lo = divmod(ln, ld)
        a_hi, r_hi = divmod(hn, hd)
        if a_lo != a_hi:
            break
        terms.append(a_lo)
        if r_lo == 0 or r_hi == 0:      # an endpoint became integral: stop
            break
        ln, ld, hn, hd = hd, r_hi, ld, r_lo
    return terms


def convergents(terms: list[int]) -> list[tuple[int, int]]:
    h_prev, h, k_prev, k = 1, terms[0], 0, 1
    out = [(h, k)]
    for a in terms[1:]:
        h_prev, h = h, a * h + h_prev
        k_prev, k = k, a * k + k_prev
        out.append((h, k))
    return out


def main() -> int:
    out: dict[str, object] = {}

    # ---- step 1: Stern-Brocot descent to an exact tight bracket --------
    # No fraction is guessed: start from (1/1, 2/1) -- both sides settled by
    # exact power comparison -- and repeatedly test the mediant, replacing the
    # endpoint it displaces.  Every bracket in the descent is certified by one
    # exact integer comparison, so the final bracket is a theorem, not a table.
    lo_cand, hi_cand = (1, 1), (2, 1)
    assert supercritical(*lo_cand) and not supercritical(*hi_cand)
    steps = 0
    while lo_cand[1] + hi_cand[1] <= 1000000:
        med = (lo_cand[0] + hi_cand[0], lo_cand[1] + hi_cand[1])
        if supercritical(*med):
            lo_cand = med
        else:
            hi_cand = med
        steps += 1
    print(f"Stern-Brocot descent: {steps} mediant tests, each one exact "
          "power comparison")
    print(f"final bracket: {lo_cand[0]}/{lo_cand[1]} < log2(3) < "
          f"{hi_cand[0]}/{hi_cand[1]}")
    print(f"  lower side: 3^{lo_cand[1]} > 2^{lo_cand[0]} is "
          f"{supercritical(*lo_cand)}")
    print(f"  upper side: 3^{hi_cand[1]} < 2^{hi_cand[0]} is "
          f"{not supercritical(*hi_cand)}")
    out["bracket_lower"] = list(lo_cand)
    out["bracket_upper"] = list(hi_cand)
    out["mediant_tests"] = steps

    # ---- step 2: CF of the open interval = CF prefix of log2 3 --------
    terms = cf_of_open_interval((lo_cand[0], lo_cand[1]),
                                (hi_cand[0], hi_cand[1]), 20)
    print(f"interval-CF certified partial quotients ({len(terms)}): {terms}")
    out["cf_terms_certified"] = terms
    assert len(terms) >= 12, f"interval too loose: only {len(terms)} terms"
    assert terms[:10] == COMMITTED_CF, "committed CF prefix NOT reproduced"
    print(f"committed prefix reproduced: {terms[:10]} == {COMMITTED_CF}")
    print(f"next two partial quotients a10, a11 = {terms[10]}, {terms[11]}")

    # ---- step 3: convergents and their exactly-decided sides ----------
    convs = convergents(terms[:12])
    assert convs[:10] == COMMITTED_CONVERGENTS, "committed convergents differ"
    print(f"convergents 0..11: {convs}")
    out["convergents"] = [list(c) for c in convs]
    sides = []
    for i, (p, q) in enumerate(convs):
        s = supercritical(p, q)
        sides.append(s)
        print(f"  h{i}/k{i} = {p}/{q}: supercritical (3^q > 2^p) = {s}")
    out["supercritical_flags"] = sides
    sc = [convs[i] for i, s in enumerate(sides) if s]
    print(f"supercritical convergents in order: {sc}")
    out["supercritical_convergents"] = [list(c) for c in sc]
    assert sc[:5] == [(1, 1), (3, 2), (19, 12), (84, 53), (1054, 665)], \
        "L261's supercritical rung list not reproduced"
    assert sc[5] == (50508, 31867), "next supercritical rung mismatch"
    print("NEXT SUPERCRITICAL RUNG AFTER (1054,665) = "
          f"{sc[5]} (verified, not inferred from parity)")

    # ---- step 4: Euclid cross-check on the two claimed convergents ----
    for (p, q), expect in ((convs[10], COMMITTED_CF + [terms[10]]),
                           (convs[11], COMMITTED_CF + terms[10:12])):
        got = cf_of_rational(p, q)
        print(f"Euclid CF({p}/{q}) = {got}")
        assert got == expect, f"Euclid CF mismatch for {p}/{q}"

    # ---- D and the predicted plateau end ------------------------------
    p11, q11 = convs[10]
    p12, q12 = convs[11]
    d_big = 3 ** q11 - (1 << p11)
    print(f"D = 3^{q11} - 2^{p11}; D > 0 = {d_big > 0}; "
          f"D.bit_length() = {d_big.bit_length()}")
    assert d_big > 0
    l_star_pred = p11 + p12 - 1
    print(f"predicted plateau end L* = p_k + p_(k+1) - 1 = {p11} + {p12} - 1 "
          f"= {l_star_pred}")
    out["rung"] = [p11, q11]
    out["flank"] = [p12, q12]
    out["D_bit_length"] = d_big.bit_length()
    out["L_star_predicted"] = l_star_pred

    # cross-check D against the attack's checkpointed hex, byte for byte
    d_hex = Path(__file__).resolve().parents[2] / "attack/checkpoints/D.hex"
    if d_hex.exists():
        same = int(d_hex.read_text().strip(), 16) == d_big
        print(f"attack checkpoints/D.hex equals this D exactly: {same}")
        out["attack_D_hex_matches"] = same
        assert same

    Path(__file__).with_name("indep_cf.json").write_text(
        json.dumps(out, indent=1, sort_keys=True) + "\n")
    print("LEG 1 PASSED: rung, flank, D and L* prediction independently "
          "certified")
    return 0


if __name__ == "__main__":
    sys.exit(main())
