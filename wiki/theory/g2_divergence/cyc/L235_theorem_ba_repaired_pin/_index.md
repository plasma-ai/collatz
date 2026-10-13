---
name: theory/g2_divergence/cyc/L235_theorem_ba_repaired_pin
desc: |
  L235 (Theorem BA repaired pin): all-upper-block exclusion for
  3n+1 cycles, parametric in the verified floor X -- an m-min cycle
  in the band 91 <= m <= 515619 above X with every min-to-min block
  form upper forces K >= m*q_{n*(X,m)}. Fires at (92, 2^71-1), does
  not fire at m = 93 (ratio 0.7852). Content: the strong
  best-approximation theorem (proved self-contained) and the
  degenerate CF-head convention. Word-class exclusion only. Proved;
  map: shortcut C.
tags: []
sources: []
id: L235
statement: |
  Map convention: shortcut map C(n) = (3n+1)/2 for odd n, n/2 for
  even n. A nontrivial cycle with m local minima n_1, ..., n_m
  decomposes into m min-to-min blocks, block b consisting of
  k_b >= 1 odd steps followed by l_b >= 1 pure halvings; write
  K = Sum_b k_b, A = Sum_b (k_b + l_b), delta = log2 3 with
  continued-fraction convergents p_n/q_n (q_0 = q_1 = 1) and pair
  sums s_n = q_n + q_{n+1}, and block form
  Lambda_b = (k_b + l_b) ln 2 - k_b ln 3 (block b is upper iff
  Lambda_b > 0). Parametric pin: let X >= 1 be a verified floor
  (every element of a nontrivial cycle exceeds X) and suppose a
  nontrivial 3n+1 cycle has m local minima with 91 <= m <= 515619,
  x_min > X, and every block form upper. Then
  K >= m * q_{n*(X,m)}, where n*(X,m) is the least n >= 0 with
  s_n > X ln 2 / m. In particular, if q_{n*(X,m)} >=
  1.4784 delta^m, no such cycle exists (contradiction with the band
  ceiling K < 1.4784 m delta^m). Headline instance: at
  (m, X_0) = (92, 2^71 - 1), n*(X_0, 92) = 37 with
  q_37 = 4640282259296926456, so all-upper forces
  K >= 92 q_37 = 426905967855317233952 ~ 4.2691e20
  > K_ceil(92) = 1.4784 * 92 * delta^92 in
  [3.4302597e20, 3.4302598e20]: no 3n+1 cycle with 92 minima above
  X_0 has all min-to-min block forms on the upper side. At
  (93, X_0) the mechanism does NOT fire:
  93 q_37 ~ 4.3155e20 < K_ceil(93) ~ 5.4959e20 (ratio 0.7852).
  Word-class exclusion only: no wedge cell (m, K, x_min) is
  removed. External inputs (literature, named in _proof.md): the
  verified floor X_0 (Barina lineage), SdW v1.44 (2010) Lemma 4 +
  Corollary 5, SdW v1.44 (2010) Theorem 3(d) band ceiling.
  [map: shortcut C]
status: proved
tier: 0
depends_on: []
created: 2026-07-23T22:30:00Z
updated: 2026-10-07T22:41:42Z
---

# theory/g2_divergence/cyc/L235_theorem_ba_repaired_pin

[[theory/g2_divergence/cyc/_index|..]]

[[theory/g2_divergence/cyc/L235_theorem_ba_repaired_pin/_proof|_proof]]: Complete self-contained proof: notation and the min-to-min block
decomposition, the two repairs (best-approximation strength,
degenerate CF head), the continued-fraction layer proved on-page
(residue identity, pair-sum bound, Theorem BA), the literature
pins restated with exact citations, the six-step chaining, the
certified headline arithmetic at (92, 2^71-1), and the kill-test
record.

[[theory/g2_divergence/cyc/L235_theorem_ba_repaired_pin/evidence/_index|evidence/]]: Machine evidence for L235: certified CF of delta from fresh
series enclosures, Theorem BA batteries (exact on sqrt(2),
enclosure-certified on delta), the headline firing comparison at
(92, 2^71-1) with the m = 93 non-firing ratio, the band-head fire
set {91, 92}, and the twin kill-test walked exactly.

***

**Significance.** This is the corpus's first sign-plus-word-consuming
exclusion mechanism on the cycle face: it consumes the SIGN side of the
cycle equation (every block form upper, plus the analytic anchor
0 < Lambda < m/x_min) together with WORD structure (the min-to-min block
decomposition), and converts a verified floor X into a per-block
convergent-denominator ladder rung K >= m q_{n*(X,m)}. At the floor
X_0 = 2^71 - 1 it closes the all-upper corner of word space at
m = 92 -- the least open minima count, since m <= 91 is excluded
unconditionally by Hercher, "There are no Collatz m-cycles with
m <= 91" (Theorem 23, "There is no m-cycle with m <= 91";
arXiv:2201.00406v3; J. Integer Seq. 26 (2023), art. 23.3.5;
[[../library/hercher_2023_no_mcycles_91/_index|the cycles shelf holds the Hercher 2023
paper this band-start exclusion is consumed from at printed
strength]]). How the firing threshold moves with the floor -- including
the exact per-m firing floors X_fire(m) and the cascade at the
corner-closing price floor -- is the firing map of
[[theory/g2_divergence/cyc/L237_exact_firing_map/_index|L237]] (this claim is
the mechanism whose firing it charts). The corner-cell descendant at
(K, A) = (q_43, p_43)
-- where the same best-approximation engine yields an unconditional
both-signs duty consuming this page's Theorem BA and CF layer -- is
[[theory/g2_divergence/cyc/L236_corner_both_signs_duty/_index|L236]]. The
corner reduction theorem
[[theory/g2_divergence/cyc/L239_corner_reduction_theorem/_index|L239]] also
consumes this page's CF layer (the certified ladder locating
(q_43, p_43), side alternation, and the consecutive-convergent
identity) as the arithmetic base of its transcendence-free
reduction.

**The two repairs are the content.** The underlying route consumed a
best-approximation inequality in the STRONG range (all q < q_{n+1}), while the
classical pin it cited covers only the weak range (q <= q_n) -- for k_b strictly
between q_n and q_{n+1} the weak form says nothing, and the argument genuinely
needs the strong form there. _proof.md section 2 states the repair and section 3
proves the strong best-approximation theorem (Theorem BA) self-contained, so no
unpinned external dependency remains; the recorded starting point for any
future audit of that repair is the
[[research/g2_divergence/cyc/theorem_ba_repaired_pin_l235/doors/attack_theorem_ba_repair/_index|attack_theorem_ba_repair]]
door, dormant. Second, delta's continued-fraction head is degenerate
(q_0 = q_1 = 1), so "the n with q_n <= k_b < q_{n+1}" is ill-posed at the head;
the convention n(b) := max{n : q_n <= k_b} (then n(b) >= 1 and k_b < q_{n(b)+1}
automatically) is used throughout.

**Honesty: word-class exclusion only.** Zero wedge cells are removed: wedge
witnesses are compatible with sign-mixed block words, and this pin says nothing
about them. The cancellation escape stands -- two blocks with
Lambda_1 ~ -Lambda_2 can jointly carry the approximation depth while each stays
far from any convergent, so the per-block chaining cannot extend past the
all-upper hypothesis (the
[[research/g2_divergence/cyc/theorem_ba_repaired_pin_l235/doors/sign_mixed_cancellation/_index|sign_mixed_cancellation]]
door is walled by exactly this escape). The floor and band hypotheses are
load-bearing, not decorative: the 3n-1 twin realizes all-lower single-block
cycles (its 1- and 5-cycles) at trivial floor, where the mirrored version of
this pin is vacuous two independent ways (trivial floor gives rung q_0 = 1,
bound K >= m, satisfied; m in {1, 2} is outside the band) -- a floor-blind or
band-blind version of the claim would be false.

**External inputs (literature pins, restated in _proof.md sec 4).**
C2-floor: x_min > X; at the headline X_0 = 2^71 - 1 the provenance is
the Barina convergence-verification lineage (D. Barina, J.
Supercomputing 77 (2021) 2681-2688 published 2^68,
[[../library/barina_2020_convergence_verification/_index|the Barina
convergence-verification paper this floor lineage starts from is carded
on the cycles shelf]]; the 2^71
floor is D. Barina, J. Supercomputing 81 (2025), art. 810, Section 6 and
Table 10: every positive integer below 2^71 converges, as of 2025-01-15,
[[../library/barina_2025_improved_verification_limit/_index|the shelf's
2025 card holding that published coverage]] -- the floor is a PARAMETER
of the lemma and each instance states its floor).
C4: 0 < Lambda <
Sum_i 1/x_i < m/x_min (Simons-de Weger, version 1.44 (Aug 2010) of
"Theoretical and computational bounds for m-cycles of the
3n+1-problem" -- the Acta Arith. 117.1 (2005) lineage -- Lemma 4 +
Corollary 5). C7: K < 1.4784 m delta^m on the band
91 <= m <= 515619 (SdW v1.44 (2010), Theorem 3(d); 1.4784 is the
printed band constant, attained at m = 91; the 2005 printing's
corresponding band differs because its floor era proved m <= 68). The
continued-fraction facts the proof
uses (the strong best-approximation theorem, the pair-sum lower bound
|q_n delta - p_n| > 1/s_n, and side alternation) are all PROVED on-page
in _proof.md -- only the analytic inputs above remain external.

**How to verify.** [_proof.md](_proof.md) is the complete argument:
notation, the two repairs, Theorem BA and the two classical CF lemmas
with self-contained proofs, the six-step chaining, and the headline
arithmetic. `evidence/main.py` certifies every constant fresh from
exact-rational enclosures (certified continued fraction of delta from a
proved series enclosure of ln 2 and ln 3; no floats in any decided
comparison): the convergent ladder through q_44, the head convention,
strict increase of s_n, n*(X_0, 92) = 37, the headline comparison
92 q_37 > K_ceil(92) with the registry bracket, the m = 93 non-firing
ratio bracket [0.7851, 0.7853], a Theorem BA battery (exact on sqrt(2)
by integer squaring, enclosure-certified on delta), instance
verification of the two CF lemmas at every computed index, the twin
kill-test (all three realized 3n-1 cycles walked exactly: Lambda < 0 by
integer power comparison, m outside the band, the 17-cycle sign-mixed),
and the fire set {91, 92} across the band head m = 91..140 at X_0.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L235 as the cycle face's first sign-plus-word-consuming exclusion: the
convergent-denominator ladder that converts a verified floor into an
all-upper word-class kill at the band head]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md). The statement is
faithful to what the mechanism actually delivers: an exclusion of the
all-upper WORD CLASS at (m, X) pairs where the ladder rung clears the
band ceiling, nothing more. The m >= 93 rows are open at the floor
X_0; their exact prices are the firing table of
[[theory/g2_divergence/cyc/L237_exact_firing_map/_index|L237]] (first rung
X_fire(93) = 3682196883689853745429 ~ 1.56 X_0).

Author-recorded (tier 0). This card describes a fresh-context refutation
review -- the statement matched to the row of record in every
load-bearing element (parametric floor, C7 band, rung inequality, the
headline (92, 2^71 - 1) with q_37 and the K_ceil(92) bracket, the m = 93
non-firing ratio), both declared repairs (the strong best-approximation
theorem proved on-page as Theorem BA, the degenerate CF-head convention)
verified in the page's own prose, and the on-page pair-sum bound
(Lemma CF1) recognized as a declared strengthening that retires an
external pin; every load-bearing step re-derived hostilely (Lemma CF1's
residue identity, the denominator-product induction, and pair-sum
bracket; all four sign cases of Theorem BA, the opposite-sign case
genuinely consuming residue alternation; the six-step chaining
including the ceil-vs-nearest step and the min-to-min block shape);
both evidence modes green with loud-fail interval design, real
negative controls, and three mutation probes convicting red and fast;
the doors and the word-class-exclusion-only scope audited against the
old kill-test record; and an original second route sharing no series
or code with the filed evidence (ln 2 by Mercator, own CF extraction
and interval logic) reproducing the certified quotient ladder, the
headline firing, the m = 93 non-firing, and the fire set {91, 92} on
m = 91..140, plus two regions the filed evidence never exercises --
the floor-dimension bracket (Fire(2^69, 92) false, Fire(2^70, 92)
true) and a Theorem BA battery at depth n = 9..13 with zero
violations -- that failed to refute the claim. The review's one
precision finding (the C7/C4 pins cited the 2005 printing where the
consumed band figures are the v1.44 (2010) text's) is folded on this
page and in [_proof.md](_proof.md) as they stand. The review's
harness is retained verbatim under
[[theory/g2_divergence/cyc/L235_theorem_ba_repaired_pin/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, without a report or grade (no examined paths, date,
verdict or grader are retained), so it confers no tier. On 2026-10-07
the 2^71 floor's citation was corrected from the 2020 Barina paper,
which reports only below 2^68, to the 2025 paper that publishes it, in
the External inputs paragraph and in [_proof.md](_proof.md) section 4,
and the statement field's SdW glosses were corrected from the 2005
printing to v1.44 (2010), whose text prints the consumed band and
constant; the statement's mathematics is unchanged.

## Roadmap

Nothing mathematical is open on this page; the mechanism delivers
exactly the stated word-class exclusion, and its successor questions
live on their own claims (the per-m firing prices are
[[theory/g2_divergence/cyc/L237_exact_firing_map/_index|L237]]'s firing map).
Open:

- [ ] Tier 1 needs a retained report under `evidence/verify/` of an
  independent fresh-context refutation review (paths examined, UTC date,
  verdict) with a grade by a separate grader; the retained reviewer
  harness under `evidence/verify/` is a leg, not a report.

## Research

Approaches and exploratory work concerning L235 are collected in
[[research/g2_divergence/cyc/theorem_ba_repaired_pin_l235/_index|its research collection]].
