---
name: theory/wall/strips/L320_pinch_width_classification
desc: |
  L320 (width classification of the pinch language): via the exact
  gamma-reduction, the strip word language stratifies by width = 2B:
  branching iff width > log2(3) (at log2(3) only at countably many
  phases); below log2(3) FINITE for every phase; at log2(3) exactly
  the mechanical/Sturmian stratum; above, every position extends
  forever with entropy
  h(B) >= (2B - log2(3))/log2(3) for rational B in (log2(3)/2, 1].
  Sign-blind by design; no kill on either sign by itself. Proved;
  map: the signed shortcut twins T_s.
tags: []
sources: []
id: L320
statement: |
  Map convention: for s in {+1, -1} let T_s act on positive integers
  by T_s(x) = (3x + s)/2 for odd x, x/2 for even x (the shared tools
  package fixes the definitions). Words are parity words w_k with
  O_k = #{j < k : w_j = 1}; L3 = log2 3; delta_k = O_k L3 - k. The
  B-strip at phase c is the set of words with delta_k in
  [c - B, c + B] for all k, decided exactly for rational B = p/q and
  c = 0 by the integer comparison 2^{qk-p} <= 3^{q O_k} <= 2^{qk+p};
  width := 2B. GAMMA-REDUCTION (setting): for an infinite in-strip
  word let gamma_i = delta at the i-th post-odd time and
  beta = L3 - 1; then gamma_{i+1} = gamma_i + beta - e_i with
  e_i in Z_{>=0} the interior even-run length, gamma_i ranges in a
  window I of length width - beta, any such sequence conversely
  yields an in-strip word, and gamma_i mod 1 = gamma_1 + (i-1) beta
  (mod 1) is path-independent: the strip language is exactly the
  symbolic dynamics of choosing representatives of one
  beta-rotation orbit inside I. WIDTH CLASSIFICATION, for every
  phase:
  (a) BRANCHING exists if width > L3 and never if width < L3, by
  the single integer certificate 3^q <= 2^{2p} (B = p/q); at
  width = L3 (B irrational) only at the countably many phases whose
  one-point two-child window c - B + 1 is met.
  (b) WIDTH < L3: the language is FINITE — no infinite word exists
  for any phase, so the sub-L3 shell of the pinch is closed at the
  word level, for integers, 2-adics, and both signs.
  (c) WIDTH = L3: the boundary stratum is exactly the mechanical
  (Sturmian) words of slope 1/L3 — per phase a representative always
  exists and is a.e. unique, giving one infinite word at all but
  countably many phases and two (the lower and upper mechanical
  words) at the others.
  (d) WIDTH > L3: every position extends forever, and for rational
  B in (L3/2, 1] the language has positive entropy with the exact
  near-threshold rate h(B) >= (2B - L3)/L3 > 0 (Weyl
  equidistribution of choice times). The scope on the entropy bound
  is load-bearing: outside (L3/2, 1] the formula is false (at B = 2
  it gives 1.524, above the trivial ceiling 1 and the exact DP value
  h(2) = 0.750); every-position-extends-forever is scope-free.
status: proved
tier: 0
depends_on: []
created: 2026-07-24T06:50:00Z
updated: 2026-10-07T20:11:46Z
---

# theory/wall/strips/L320_pinch_width_classification

[[theory/wall/strips/_index|..]]

[[theory/wall/strips/L320_pinch_width_classification/_proof|_proof]]: Proof of L320: the gamma-reduction by direct computation of step
increments; branching collapsed to 3^q <= 2^{2p}; below-L3
finiteness by unique representatives against Kronecker density;
the width-L3 stratum identified with the slope-1/L3 mechanical
words at window length 1; positive entropy above by continuation
and the Weyl choice-arc count, on the load-bearing (L3/2, 1]
scope.

[[theory/wall/strips/L320_pinch_width_classification/evidence/_index|evidence/]]: Machine evidence for L320: exact integer certificates around the
width-L3 threshold, forced-run and DP-census deaths below it,
exact word counts and entropy slopes on scope with the
out-of-scope failure exhibited at B = 2, the mechanical boundary
word realized at width L3, and negative controls. Kept whole: its
ledger-side sections re-verify L321 as a side effect. ~0.2 s;
exit 0 = green.

***

**Significance.** The exact stratification of the near-critical
(pinch) word terrain by strip width: empty below width L3
(clause (b) closes the sub-L3 shell at the word level, both signs,
integers and 2-adics — the pinch cannot be tightened below width L3
by any argument), a single zero-entropy mechanical/Sturmian stratum
at width exactly L3 (clause (c)), and positive entropy with an exact
near-threshold rate above (clause (d)). The classification is
word-level and sign-blind BY DESIGN: the language is shared with the
3n-1 twin, and the sign enters only when a value dressing attaches —
which is [[theory/wall/strips/L321_twin_strip_finiteness/_index|L321]]'s
theorem, not this page's. Its consumer in this corpus is the fence
sentence
[[theory/g2_divergence/z/L362_zk_fence_sentence/_index|L362]], whose
corollary consumes clause (c) to NAME the killed class: the width-L3
boundary stratum is exactly the two-sided mechanical family. The
known 3n-1 cycle words are not in any strip (the C5 word (110)^inf
drifts +2 L3 - 3 = +0.16993... per period), so no strip statement
meets the twin-cycle witnesses.

**Conventions.** The signed shortcut twins T_s as in the statement;
strip membership, branching, and every committed inequality are
exact integer comparisons (L3 appears in displays only). Width is
2B throughout; the centered case is phase c = 0, and the
classification quantifies over all phases. Irrationality of beta
(equivalently of L3) is certified by parity (3^a = 2^b is
impossible). Classical imports, flagged: Kronecker density of the
irrational rotation orbit (clause (b)) and Weyl equidistribution
(clause (d)); mechanical/Sturmian words in clause (c) are consumed
by their standard definition.

**Scope.** A classification of the WORD language only: no orbit of
either sign is killed or bounded by this page — below-L3 emptiness
is emptiness of all realizations at once, and the width-L3 stratum
is named, not excluded (its tail-level exclusion for integral
orbits is L362's content, under L362's own scope). The entropy
bound in (d) is asserted only for rational B in (L3/2, 1]; the
measured finite-length DP slopes match the bound to 3-4 decimals
there (0.00550 vs 0.00554 at B = 51/64, 0.26200 vs 0.26186 at
B = 1; the reading just below the bound at B = 51/64 is
finite-length error, not a violation) and only >= is claimed. One earlier one-line compression of this row dropped
the (L3/2, 1] scope; the statement above restores it, and the
evidence exhibits the out-of-scope failure at B = 2 explicitly.

**Area frame.** [[theory/wall/_index|The wall chapter frames the width
classification as the strips face's word-level chart: a sign-blind
stratification that kills nothing by itself — the wall consumes
this lane through L321]].

**Standing.** Proved (see [_proof.md](_proof.md)): the gamma-reduction
by direct computation of the step increments, (a) by collapsing the
two-children condition to one integer certificate, (b) by
uniqueness-when-existence of representatives in a window of length
< 1 against Kronecker density, (c) by existence and a.e. uniqueness
at window length exactly 1, (d) by continuation-from-everywhere plus
the choice-arc count under Weyl. Filed thin at tier 0 by its
filing author, adopting the wall's own closeout reservations rather than
contradicting them: the classification alone kills nothing on
either sign; the wall chapter consumes the strips lane only through
[[theory/wall/strips/L321_twin_strip_finiteness/_index|L321]] (whose card
carries the width stratification as context, not claim weight); and
[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/_index|L329]]
explicitly consumes NOTHING from this lane — its
r2_via_l320_strip_languages door is walled by a normalization audit
(block-dwell words are not strip words), and that consumption guard
stays in force. It is filed nonetheless because
[[theory/g2_divergence/z/L362_zk_fence_sentence/_index|L362]] consumes
clause (c) by name, and a named supplier belongs in the corpus.
Machine evidence green (~0.2 s, exact integers in every verdict
path): an independent reimplementation covering all four clauses
with negative controls; its ledger-side sections re-verify L321's
caps as a side effect (shared strip machinery — the leg is kept
whole rather than split; disclosed in the evidence index). On
2026-10-07 the statement's clause (a) was corrected from "BRANCHING
exists iff width >= L3" to branching if width > L3, never below,
and at width = L3 only at countably many phases, since there the
two-child window is the one point c - B + 1, never met at c = 0
(it would need 3^{2O+1} = 2^{2k+2}; proof section 2). On 2026-10-07
the statement's clause (c) was corrected from "giving one infinite
word" to one word at all but countably many phases and two (the
lower and upper mechanical words) at the others, as the endpoint
index of the length-1 window admits both representatives (proof
section 4). On 2026-10-07 proof section 2 gained the phase-general
real-window argument and the reachability of a branch state above
L3, which it had proved only as window nonemptiness at phase 0. On
2026-10-07 proof section 4 was corrected from a unique word per
phase to at most one ambiguous index per phase, giving two words
at the countably many exceptional phases.

## Roadmap

- [x] Proved: the gamma-reduction and all four width clauses — the
  branching certificate, sub-L3 finiteness, the mechanical width-L3
  stratum, positive entropy on the load-bearing (L3/2, 1] scope —
  canonical proof on [_proof.md](_proof.md).
- [x] Machine evidence green (~0.2 s, exact integers in every verdict
  path, negative controls, the out-of-scope failure at B = 2
  exhibited); its ledger-side sections re-verify L321's caps as a
  side effect.
- [x] The once-dropped (L3/2, 1] entropy scope is restored in the
  statement.
- [ ] Tier 0, author-recorded, while
  [[theory/g2_divergence/z/L362_zk_fence_sentence/_index|L362]] consumes
  clause (c) by name — the load-bearing consumption that makes
  independent verification due.

**Next:**
1. Independent fresh-context adversarial verification (the tier-1
   pass): the objective trigger is already met by L362's consumption
   of clause (c).
