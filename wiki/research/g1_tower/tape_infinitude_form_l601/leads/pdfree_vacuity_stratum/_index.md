---
name: research/g1_tower/tape_infinitude_form_l601/leads/pdfree_vacuity_stratum
desc: |
  The durable materiality witness for L601's implication-form H1
  convention: the injective family w_b = product_m 1^(16*4^m+b_m)0
  is pd-free, satisfies DIV*, and therefore gives a continuum-sized
  stratum inside the exact DIV*-and-H1 hypothesis class. The distinct
  family product_m 1^(6^m)0^(6*6^m) separates the natural-realizer
  H1-implies-DIV* theorem from the false arbitrary-word reading.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-08-01T00:00:00Z
updated: 2026-10-07T20:48:06Z
---

# research/g1_tower/tape_infinitude_form_l601/leads/pdfree_vacuity_stratum

[[research/g1_tower/tape_infinitude_form_l601/leads/_index|..]]

[[research/g1_tower/tape_infinitude_form_l601/leads/pdfree_vacuity_stratum/evidence/_index|evidence/]]: Exact-integer finite checks for the pd-free family: separation at
every enumerated block/code pair, zero-spacing and density bounds,
the 3^16 > 2^17 growth certificate, injective run-length decoding,
six family-(11) endpoint contractions, and a growth-base mutation
that must fail.

***

**Candidate proof awaiting adversarial audit, tier 0 (author-recorded).** The
quantified construction and proof below have not had a non-author pass. The executable
checks are computational evidence over their stated finite range. No tier
above 0 is asserted, and nothing here proves L527.

## The pd-free DIV* family

For every `b : N -> {0,1}`, set

    L_m = 16 * 4^m + b_m,
    w_b = 1^(L_0) 0 1^(L_1) 0 1^(L_2) 0 ... .                 (10)

Here `d_w(k)` is the number of consecutive ones beginning at `k` (and is zero
when `w_k=0`). A word-position `k` is pd exactly when

    3 d_w(k+j) <= 3 d_w(k) + 2j     for every j >= 0.         (PD)

### No position is pd

Fix any position `k` in block `m`, including its terminal zero, and let `j`
reach the start of the next ones-run. Then

    d_w(k) <= L_m,
    j <= L_m + 1,
    d_w(k+j) = L_(m+1).

Since `L_m <= 16*4^m+1` and `L_(m+1) >= 64*4^m`,

    3 d_w(k+j) >= 192*4^m
                 > 80*4^m+7
                 >= 3 d_w(k) + 2j.

Thus `(PD)` fails at this `j`. This holds for every `k`, so `w_b` has no pd
positions. L601's literal implication-form `WordH1` therefore holds vacuously
with `K=0` for every threshold.

### Every member satisfies DIV*

Consecutive zeros are separated by `L_(m+1)+1 >= 17` positions, and the first
zero occurs no earlier than position 16. Hence among the first
`N=17q+r`, `0 <= r < 17`, there are at most `q` zeros and therefore at least
`16q+r` ones. For L601's `P_N=3^{O_N}/2^N`,

    P_N >= (3^16/2^17)^q (3/2)^r >= (3^16/2^17)^q,

and

    3^16 = 43,046,721 > 131,072 = 2^17.

Thus `P_N -> infinity`. Since L601's exact cylinder scale is
`D_N=P_N(1+S_N)` with `S_N>=0`, `D_N -> infinity`; this is `DivStar(w_b)`.
The Lean pin uses the slightly weaker uniform bound
`P_N >= 2^(-16)(3^16/2^17)^(floor(N/17))`, which avoids any remainder-case
normalization and has the same conclusion.

### The family is injective

The maximal ones-runs are exactly the displayed blocks, so their lengths
recover

    b_m = L_m - 16*4^m.

Equivalently, if two codes first differ at `m`, their earlier block starts
coincide and the word with `b_m=0` has a zero where the word with `b_m=1`
still has a one. Therefore `b -> w_b` is injective. Since `{0,1}^N` has
cardinality continuum, (10) is a continuum-sized pd-free stratum in the exact
`DivStar and WordH1` hypothesis class.

The additive Lean module
`lean/Collatz/G1Tower/L601_TapeInfinitudeForm/PdFreeStratum.lean` proves
`wB_not_pd`, `wB_wordH1`, `wB_divStar`, and `wB_injective` without a new axiom.

The companion lead
[[research/g1_tower/tape_infinitude_form_l601/leads/convention_inertness/_index|convention_inertness]]
proves this stratum harmless: no eventually-pd-free word is realized, so
TIF\*'s conclusion holds on all of it unconditionally
(`wB_not_hasFiniteBinarySupport`, `VacuityHarmless.lean`), and the
implication-form convention cannot move TIF\*'s truth value.

## Why the natural-realizer qualification is load-bearing

A second family is

    u = product_(m>=0) 1^(6^m) 0^(6*6^m).                    (11)

At every position in stage `m`, the next ones-run gives the strict pd failure
`3*6^(m+1) = 18*6^m > 17*6^m`, so `WordH1(u)` is vacuous. At the end of a full
stage, however, its scale contracts. One `1` sends the exact cylinder scale
`D` to `(3D+1)/2`, while one `0` sends it to `D/2`. If `E_m` is the scale at
the end of stage `m`, iterating those two affine maps gives

    E_m <= (3/128)^(6^m) (E_(m-1)+1).

Starting with `E_(-1)=1`, induction gives `E_m<=1`, and hence

    E_m <= 2 (3/128)^(6^m) -> 0.

Thus the scale has a subsequence tending to zero and cannot tend to infinity:
`u` is not DIV*. The card's theorem is therefore correctly `H1 implies DIV*`
on natural realizers. Removing DIV* from the unrestricted TIF* statement is
instead justified by finite-support localization: a word falsifying TIF*'s
conclusion has a natural seed.

## Sign-site and scope

The construction uses no transfer instrument and makes no exclusion claim, so
there is no two-completion pinch to price. Its relation to the sign-site is only
that `DivStar` is L601's plus-lane cylinder scale, whose carry contains the
literal odd-step `+1`; the proof above needs only its nonnegativity
`S_N >= 0`. On the `3x-1` twin that sign reverses and this lower comparison is
not asserted.

The evidence enumerates finitely many blocks and prefixes. It checks the exact
integer inequalities used above and a mutation, but cannot prove any infinite
quantifier; the displayed argument and Lean kernel pins carry those claims.
