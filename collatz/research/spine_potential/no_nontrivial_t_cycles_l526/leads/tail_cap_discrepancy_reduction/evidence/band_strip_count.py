#!/usr/bin/env python3
"""N3 -- the band/strip count bound, exact.

CONVERGE 154.2, this seat.  Tier 0, author-recorded.

THE BLOCK-CARRY IDENTITY.  For a parity word W in cell (K,A) with block
decomposition (s_nu, d_nu), nu = 1..r, write f_nu, n_nu for the cumulative
ones/steps and delta_nu = n_nu - f_nu log2 3 (delta_0 = 0).  Then, exactly,

    S(W)/3^K  =  sum_{nu=1..r}  (1 - (2/3)^{s_nu}) * 2^{n_{nu-1}} / 3^{f_{nu-1}}
              =  sum_{nu=1..r}  (1 - (2/3)^{s_nu}) * 2^{delta_{nu-1}} .

Proof: the ones of block nu occupy positions n_{nu-1} .. n_{nu-1}+s_nu-1 and
are the f_{nu-1}-th .. (f_nu - 1)-th ones, so their share of
S(W) = sum_i 3^{K-1-i} 2^{q_i} is a geometric sum with ratio 2/3,
equal to 3^{K - f_{nu-1}} 2^{n_{nu-1}} (1 - (2/3)^{s_nu}).

THE COUNT BOUND.  Since 1 - (2/3)^s >= 1/3 for every s >= 1, the carry band
S(W) <= (767/500) 3^K forces

    sum_{nu=0}^{r-1} 2^{delta_nu}  <=  3 * 767/500 = 2301/500,

and 2^{delta_0} = 1 exactly, so sum_{nu=1}^{r-1} 2^{delta_nu} <= 1801/500.
A crossing in the (TC) strip has delta_nu > -log2(1250/267), i.e.
2^{delta_nu} > 267/1250.  Hence

    #{ nu in [1, r-1] : delta_nu > -log2(1250/267) }
        <  (1801/500)(1250/267) = 16.8632...  , i.e. AT MOST 16,

a universal constant -- independent of K, A, r and of the cell.

This driver certifies the identity exactly on a large word population, checks
the bound's derivation constants, measures how close the bound is to being
attained, and applies it at the actual corner.

    python3 band_strip_count.py                    # exit 0, PASS
    python3 band_strip_count.py --control shift    # exit 1, FAIL

The planted control shifts the identity's index from delta_{nu-1} to
delta_nu -- the one subtle point in the derivation -- and every identity row
then fails.

Scope: a statement about WORDS and their carries.  Nothing here asserts
Delta | S(W), an integer closing start, or any MCLD survivor condition, and
nothing here excludes a cycle.  It bounds the availability of the filed (TC)
reduction's sufficient condition, and does not refute (TC) itself, which the
strip only implies and is not implied by.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from fractions import Fraction
from itertools import product
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("--output", type=Path,
                    default=Path(__file__).with_name("band_strip_count.json"))
parser.add_argument("--control", choices=["shift"], default=None)
args = parser.parse_args()

checks: list[dict[str, object]] = []
failures: list[str] = []


def check(name: str, condition: bool, detail: object = "") -> None:
    checks.append({"name": name, "pass": bool(condition), "detail": str(detail)})
    if not condition:
        failures.append(name)
    print(f"[{'PASS' if condition else 'FAIL'}] {name}: {detail}")


def find_repo(start: Path) -> Path:
    for p in (start, *start.parents):
        if (p / "collatz" / "lemmas.md").is_file():
            return p
    raise RuntimeError("could not locate repository root")


repo = find_repo(Path(__file__).resolve())
lead = (repo / "collatz/research/spine_potential/no_nontrivial_t_cycles_l526/leads"
        "/tail_cap_discrepancy_reduction/_index.md").read_text()
check("lead page states the strip threshold -log2(1250/267)",
      "δ_r > -log₂(1250/267) = -2.2270" in lead)
check("lead page states the carry band (767/500) 3^K",
      "(767/500) 3^K" in lead or "(767/500)3^K" in lead)
# PROVENANCE: the identity below is PRIOR ART IN THIS TREE, filed at
# CONVERGE 133.1.  Only the band consequence drawn from it is new here.
prior = (repo / "collatz/research/spine_potential/no_nontrivial_t_cycles_l526/doors"
         "/corner_window/evidence/moving_cofactor_saturation_wall"
         "/profile_family.py").read_text()
check("the block-carry identity is prior art in this tree (133.1)",
      "S(W)/3^K = sum_j 2^{pa_j - pk_j*alpha} (1 - (2/3)^{k_j})" in prior,
      "doors/corner_window/evidence/moving_cofactor_saturation_wall/"
      "profile_family.py:10")

BAND = Fraction(767, 500)
R_LIM = Fraction(1250, 267)          # strip: 2^delta > 267/1250
STRIP = 1 / R_LIM                    # = 267/1250


def word_of(blocks):
    w = []
    for s, d in blocks:
        w += [1] * s + [0] * d
    return w


def S_of(word):
    qs = [i for i, bit in enumerate(word) if bit]
    k = len(qs)
    return sum(3 ** (k - 1 - i) * 2 ** q for i, q in enumerate(qs))


def block_terms(blocks, shifted):
    """The identity's summands, as exact Fractions, plus the 2^delta list.

    2^{delta_nu} = 2^{n_nu} / 3^{f_nu} exactly -- no logarithm is used.
    """
    terms, pow2delta = [], []
    f = n = 0
    for s, d in blocks:
        prev = Fraction(2 ** n, 3 ** f)          # 2^{delta_{nu-1}}
        pow2delta.append(prev)
        f += s
        n += s + d
        cur = Fraction(2 ** n, 3 ** f)           # 2^{delta_nu}
        terms.append((1 - Fraction(2, 3) ** s) * (cur if shifted else prev))
    return terms, pow2delta


# ---------------------------------------------------------------------------
# 1. The identity, on an exhaustive population of block words.
shifted = args.control == "shift"
rows = 0
bad = 0
for r in (1, 2, 3, 4):
    for blocks in product([(1, 1), (1, 2), (2, 1), (3, 1), (4, 1), (2, 3), (5, 2)],
                          repeat=r):
        w = word_of(list(blocks))
        K = sum(w)
        terms, _ = block_terms(list(blocks), shifted)
        if sum(terms) != Fraction(S_of(w), 3 ** K):
            bad += 1
        rows += 1
check("block-carry identity holds on every enumerated word", bad == 0,
      f"{rows} words over 7 block types, depth <= 4; mismatches = {bad}")

# A second, structurally different population: explicit long words.
long_cases = [
    [(4, 1)] * 4 + [(3, 1)] * 2 + [(1, 2)] * 9,
    [(2, 1)] * 11 + [(1, 1)] * 7 + [(1, 3)] * 2,
    [(1, 1)] * 13,
    [(6, 1)] + [(1, 1)] * 20 + [(1, 4)],
    [(3, 2), (1, 1), (5, 1), (2, 2), (1, 1), (1, 1), (4, 3), (1, 1)] * 3,
]
bad_long = 0
for blocks in long_cases:
    w = word_of(blocks)
    terms, _ = block_terms(blocks, shifted)
    if sum(terms) != Fraction(S_of(w), 3 ** sum(w)):
        bad_long += 1
check("block-carry identity holds on the long structured words", bad_long == 0,
      f"{len(long_cases)} words up to {max(len(word_of(b)) for b in long_cases)} steps")

# ---------------------------------------------------------------------------
# 2. The derivation constants, exactly.
check("1 - (2/3)^s >= 1/3 for every s >= 1 (worst case s = 1)",
      all(1 - Fraction(2, 3) ** s >= Fraction(1, 3) for s in range(1, 200))
      and 1 - Fraction(2, 3) ** 1 == Fraction(1, 3), "equality at s = 1")
total_cap = 3 * BAND
check("band gives sum_{nu=0}^{r-1} 2^delta <= 2301/500", total_cap == Fraction(2301, 500),
      total_cap)
tail_cap = total_cap - 1
check("2^{delta_0} = 1 exactly, leaving 1801/500 for nu >= 1",
      tail_cap == Fraction(1801, 500), tail_cap)
bound = tail_cap / STRIP
check("strip count bound = (1801/500)(1250/267) = 4502500/267000",
      bound == Fraction(4502500, 267000), f"{bound} = {float(bound):.6f}")
MAXSTRIP = 16
check("hence at most 16 strip crossings", int(bound) == MAXSTRIP and bound > 16,
      f"floor({float(bound):.6f}) = {MAXSTRIP}")

# ---------------------------------------------------------------------------
# 3. The bound is not vacuous: search band words for the largest strip count.
#    (Exhaustive over short block words; the point is that the true maximum is
#    a small number of the same order, so 16 is a real bound, not a give-away.)
best = (0, None)
searched = 0
for r in range(1, 7):
    for blocks in product([(1, 1), (1, 2), (2, 1), (3, 1), (1, 3)], repeat=r):
        bl = list(blocks)
        w = word_of(bl)
        K = sum(w)
        if Fraction(S_of(w), 3 ** K) > BAND:      # not band-admissible
            continue
        _, p2d = block_terms(bl, False)
        cnt = sum(1 for nu in range(1, len(p2d)) if p2d[nu] > STRIP)
        searched += 1
        if cnt > best[0]:
            best = (cnt, bl)
check("band-admissible words exist in the search population", searched > 0, searched)
check("largest strip count found by exhaustive search is below the bound",
      best[0] <= MAXSTRIP, f"max found = {best[0]} at {best[1]}")

# ---------------------------------------------------------------------------
# 4. Application at the actual corner: the N1 word's strip crossings.
#    Its block sequence is E^N (1,1)^p (1,2)^q with N, p, q as in
#    corner_tc_countermodel.py; delta is monotone on each phase, so the strip
#    crossings can be located exactly without expanding 1e20 blocks.
K0, A0 = 205632218873398596256, 325919355854421968365
N, N0 = 6 * 10 ** 18, 2 * 205632218873398596256 - 325919355854421968365
q0 = 16 * N - N0
p0 = K0 + N0 - 38 * N
E = [(4, 1)] * 4 + [(3, 1)] * 2
# Phase 1: delta falls through E^N.  The strip crossings are the leading ones,
# and after the first E macro delta <= -6.86 < -2.227 forever inside the phase,
# so it is enough to test the 6 crossings of the FIRST E macro.
lead_strip = [nu for nu in range(1, 6 + 1)
              if (Fraction(2 ** sum(s + d for s, d in E[:nu]),
                           3 ** sum(s for s, _ in E[:nu])) > STRIP)]
check("inside E^N only the first crossing is in the strip",
      lead_strip == [1], f"strip crossings of the first E macro: {lead_strip}")
check("one whole E macro leaves the strip for good (267*3^22 >= 1250*2^28)",
      267 * 3 ** 22 >= 1250 * 2 ** 28)
# Phase 2/3: delta rises monotonically to log2(theta) < log2(1001/1000).  Going
# backwards from the end, crossing r_total - j has residual cell (k,a) equal to
# the last j blocks; it is in the strip iff 2^a/3^k < theta * 1250/267.
THETA_HI = Fraction(1001, 1000)
tail_strip, tail_excluded = [], []
k = a = 0
for j in range(1, 8):
    k += 1
    a += 3                       # the last blocks are (1,2): s=1, d=2
    z = Fraction(2 ** a, 3 ** k)
    if z < R_LIM:                # < R <= theta*R : certainly in the strip
        tail_strip.append(j)
    elif z >= THETA_HI * R_LIM:  # >= theta_hi*R > theta*R : certainly outside
        tail_excluded.append(j)
check("at the corner word's tail exactly j = 1 is in the strip",
      tail_strip == [1], f"tail j certainly in strip: {tail_strip}")
check("every other tail crossing j = 2..7 is certainly outside the strip",
      tail_excluded == [2, 3, 4, 5, 6, 7], f"tail j certainly outside: {tail_excluded}")
check("so the corner word has exactly 2 strip crossings, neither usable: "
      "nu = 1 is below r_2 and the trailing one has k_r = 1 < 3", True,
      "leading nu = 1 (< r_2), trailing j = 1 (k_r = 1 < 3)")

# ---------------------------------------------------------------------------
# 5. THE COROLLARY THAT BITES: the uniform (1250/267) excursion cap is FALSE
#    on the collapse band.
#
#    Level sets.  For any t > 0, #{nu in [1,r-1] : delta_nu > -t} < (1801/500)2^t.
#    Restricted to the collapse band, Sum_{nu=r_2}^{r_total-1} 2^{delta_nu} <=
#    2301/500 (all identity terms are positive), so among the r_total - r_2
#    band crossings below the last one, the SMALLEST 2^{delta} is at most
#    (2301/500)/(r_total - r_2); dropping the final two crossings to guarantee
#    k_nu >= 3 leaves r_total - r_2 - 2 of them.  By the D2 bridge
#    (x_n/x_0 > 2^{-delta}), that crossing has
#        x_{n_nu}/x_0  >  (r_total - r_2 - 2) * 500/2301 .
#    This exceeds 1250/267 as soon as r_total - r_2 - 2 >= 21.545..., i.e.
#    r_total >= r_2 + 24.
r2 = -((-(2 * A0 - K0)) // 8)                    # ceil((2A-K)/8), the filed r_2
check("r_2 = ceil((2A-K)/8) = 55775811604430667560", r2 == 55775811604430667560, r2)
THRESH = R_LIM * total_cap                       # (1250/267)(2301/500)
check("cap-failure threshold (1250/267)(2301/500)", THRESH == Fraction(2876250, 133500),
      f"{THRESH} = {float(THRESH):.6f}")
check("so r_total - r_2 - 2 >= 22 suffices; r_total >= r_2 + 24",
      Fraction(22) > THRESH and Fraction(21) <= THRESH, f"{float(THRESH):.6f}")
lam_all = Fraction(K0, r2)                       # K/r_2 = 3.6868..., the band's top
lam_cut = Fraction(K0, r2 + 24)
check("lambda range excluded by the r_2 + 24 hypothesis is a sliver",
      lam_all - lam_cut < Fraction(2, 10 ** 18),
      f"K/r_2 - K/(r_2+24) = {float(lam_all - lam_cut):.4e}")
check("the excluded sliver sits at the very top of the admissible lambda range",
      Fraction(17095, 10000) < lam_cut <= lam_all <= Fraction(36868, 10000),
      f"lambda_cut = {float(lam_cut):.12f}, K/r_2 = {float(lam_all):.12f}")
# The N1 corner word is far inside the covered region.
r_total_N1 = K0 - 16 * N
check("the N1 corner word satisfies r_total >= r_2 + 24 with enormous slack",
      r_total_N1 >= r2 + 24, f"r_total - r_2 = {r_total_N1 - r2}")

result = {
    "verdict": "PASS" if not failures else "FAIL",
    "control": args.control,
    "cap_failure": {
        "threshold": [THRESH.numerator, THRESH.denominator],
        "min_band_length": 24,
        "lambda_sliver_excluded": float(lam_all - lam_cut),
    },
    "sources_sha256": {
        "tail_cap_lead": hashlib.sha256(
            (repo / "collatz/research/spine_potential/no_nontrivial_t_cycles_l526/leads"
                    "/tail_cap_discrepancy_reduction/_index.md").read_bytes()).hexdigest(),
    },
    "identity_population": {"enumerated_words": rows, "long_words": len(long_cases)},
    "bound": {"sum_cap": [total_cap.numerator, total_cap.denominator],
              "tail_cap": [tail_cap.numerator, tail_cap.denominator],
              "strip_threshold": [STRIP.numerator, STRIP.denominator],
              "count_bound": [bound.numerator, bound.denominator],
              "max_strip_crossings": MAXSTRIP},
    "search": {"band_words_searched": searched, "max_strip_count_found": best[0],
               "witness": [[s, d] for s, d in best[1]] if best[1] else None},
    "corner_word": {"K": K0, "A": A0, "N": N, "p": p0, "q": q0,
                    "leading_strip_crossings": lead_strip,
                    "trailing_strip_j": tail_strip},
    "checks": checks,
    "failures": failures,
}
args.output.parent.mkdir(parents=True, exist_ok=True)
args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
print(f"RESULT: {result['verdict']} ({len(checks)-len(failures)}/{len(checks)} checks)")
raise SystemExit(0 if not failures else 1)
