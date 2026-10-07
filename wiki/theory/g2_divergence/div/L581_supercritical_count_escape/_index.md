---
name: theory/g2_divergence/div/L581_supercritical_count_escape
desc: |
  L581 (supercritical count escape): on every divergent positive
  T-orbit whose tail is cofinally W-tame, the supercritical count
  nu -- and with it the strict supercritical mass S -- escapes to
  infinity along the (W+1)-tame times. Clause (ii) of the
  windowed_minimum_bound door bar, carried by proof; divergence
  consumed exactly once, through L326(iii). The DIV-face kill
  reduces to the H2 cap (clause iii) alone. Map: T, tail-window
  coordinates.
tags: []
sources: []
id: L581
statement: |
  Setting: positive shortcut orbit T(x) = (3x+1)/2 (x odd), x/2
  (x even); tail at r >= 0; w_j = x_{r+j} mod 2;
  O(N) = #{j < N : w_j = 1}; A(N) = 3^{O(N)}/2^N;
  T_W = {N >= 1 : A(N) <= 2^W};
  S(N) = (A(N)/3) sum_{j<N, w_j=1, A(j)<A(N)} 1/A(j) (the
  supercritical mass); nu(N) = #{j < N : w_j = 1, A(j) < A(N)}
  (the supercritical count);
  Psi^{sc}_{r,W}(M) = max({S(N) : N <= M, N in T_W} union {0})
  (the strict supercritical candidate). CLAIM: if the orbit is not
  eventually periodic (for positive integer orbits, equivalently
  divergent: a finite liminf revisits a value and closes a cycle)
  and T_W is infinite (cofinal W-tameness), then
  limsup_{N in T_{W+1}} nu(N) = infinity, hence
  limsup_{N in T_{W+1}} S(N) = infinity (each supercritical term
  exceeds 1/3) and Psi^{sc}_{r,W+1}(M) -> infinity. Divergence is
  consumed exactly once, through L326(iii) (unbounded odd-point
  ratio on distinct-value orbits); every other step is elementary
  word/orbit arithmetic. COROLLARY (realizability of the critical
  mechanical word): the mechanical word w from
  e(n) = max{j : 3^j <= 2^n} (multipliers in (1/3,3)) fires the
  same conclusion with BOUNDED ratio through its record highs over
  the POSITIVE-TIME inventory N >= 1. The inventory bound is
  load-bearing: with beta = 1/log2 3 and {.} the fractional part,
  A(N) = 3^{-{N beta}} lies in (1/3,1) for every N >= 1 while
  A(0) = 1, so the all-time inventory has no positive record;
  irrational rotation supplies infinitely many positive-time
  records, at each of which every earlier odd j is supercritical
  with nu(N) = floor(N beta) -> infinity and ratio < 3. (The
  computed schedule is the shift of w to its first '11', shift 3 --
  a finite computation warranting no infinite assertion by itself.)
  And w is not realizable as an infinite positive integer orbit:
  every fixed entering value is excluded at some prefix length by
  L583's Theorem C (tier 0, cited; all-scale values-form exclusion;
  B_safe >= h'-2 unbounded along the rung ladder), the tail
  sentence being L362's. [map: T, shortcut clock; tail-window
  coordinates; the width increment W -> W+1 is load-bearing in
  case 1b and not claimed optimal]
status: proved
tier: 0
depends_on:
  - L325
  - L326
  - L362
  - L583
created: 2026-07-29T17:20:00Z
updated: 2026-10-07T16:46:07Z
---

# theory/g2_divergence/div/L581_supercritical_count_escape

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L581_supercritical_count_escape/_proof|_proof]]: Proof of L581: the even-run lemma, the band-crossing lemma, and
the exhaustive three-case analysis on the odd tame multiplier
sequence, with L326(iii) consumed exactly once (null-limit case)
and the realizability corollary for the critical mechanical word.

[[theory/g2_divergence/div/L581_supercritical_count_escape/evidence/_index|evidence/]]: Machine evidence for L581: the S/R/Gamma skeleton and count/ratio
bracket exhaustively on all 4096 length-12 parity words with least
positive realizers, the crossing lemma with a narrow-band mutation
control, the even-run and odd-step lemmas, the L325(c)
factorization bridge, the mechanical schedule regenerated
independently (multiplier band, bounded ratio, record-high S
growth in exact Fractions), and the capped (100)^inf stream
exhibit. Exact int/Fraction arithmetic; exit 0 = green.

***

**Significance.** Clause (ii) of the
[[research/g2_divergence/coset_minimum_reduction_l568/doors/windowed_minimum_bound/_index|windowed_minimum_bound]]
door bar, carried by proof rather than by candidate design: on every
divergent, cofinally-tame germ the strict supercritical candidate fires one
width up. Through the face freeze on
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]]'s ladder this
reduces the DIV face {Div and CT and H2} to its 2-adic half alone -- the H2
cap on S along the tame times (the SC_HIRC obligation): if that cap holds on
the escaping-germ family, the face is empty. The proof's shape is the
door's design law in action: cases 1a/1b/2a are pure word arithmetic, and
the single step that consumes the orbit -- the null-limit case, where
[[theory/g2_divergence/div/L326_mod3_sieved_packing_cap/_index|L326]](iii)'s
unbounded ratio forces band-crossings -- is exactly the value-growth
consumption the bar demands of clause (ii). The corollary closes the
realizability question the critical mechanical countermodel leaves open:
that word fences proofs, not orbits.

**What this claim does NOT assert.** No H2 cap: clause (iii) (SC_HIRC --
H2 bounds S along the pd/tame subsequence) is untouched and remains the
door's single remaining obligation; the face is not killed and L528 is not
advanced at the ledger level. Width optimality (whether width W itself
suffices) is open. No novelty is claimed for the ingredients -- the
multiplier walk, the crossing observation, and the record-time device are
elementary, and [[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]]/L326
own the factorization and the unbounded-ratio theorem; what is claimed is
the composition. The twin is out of scope by construction (the strict
candidate reads the +1 carry, which changes sign on T_-; L326 is a +1-side
row); the creature's hypothesis fails (eventually periodic); the
constant-stride ghost is not a T-orbit and A, S, nu are undefined on it.

**Standing.** Proved (see [_proof.md](_proof.md)); recorded by its author,
tier 0. On 2026-10-07 the Roadmap's account of the corollary's citation
was corrected from the refuted L584 to its remint L583, which the
statement cites; the statement is unchanged. The CLAIM sentence carries
landed kernel content: the six plain-namespace modules at
`lean/Collatz/G2Divergence/L581_SupercriticalCountEscape/` (`Content.lean`,
`Clause326iii.lean`, `GlobalCap.lean`, `GlobalCapDischarge.lean`,
`GlobalCapSharp.lean`, `SharpHeadroom.lean`) prove the three filed
conclusions as `Collatz.l581_pi_supercritical_count_escape` under the four
filed premises plus the single exposed L326 hypothesis `L581RatioEscape`,
render L326's global cap as `Collatz.L581GlobalCap` and prove it outright
for positive shortcut orbits (`Collatz.l581_globalCap_of_orbit`), so that
`Collatz.l581_pi_supercritical_count_escape_of_orbit` states the CLAIM
sentence with exactly its four filed premises; the area module
`lean/Collatz/G2Divergence/L581OrbitInstance.lean`, built on the interface
module `OrbitDivergence.lean` (divergence of an actual orbit is
unboundedness), instantiates it on actual divergent positive orbits of
`collatzT` as `Collatz.l581_pi_supercritical_count_escape_actualOrbit`,
leaving only the cofinal-tameness input. The `lean:` cell stays empty
because the fragment is not the claim's own statement/claim/refutation
triple (the corpus law's `lean:` rule): the mechanical-word COROLLARY and
its L583/L362 dependencies are outside the kernel scope, so this is a
partial kernel warrant and the row keeps its evidence-earned tier. The
statement-correspondence records
[[theory/g2_divergence/div/L581_supercritical_count_escape/evidence/verify/kernel_correspondence|kernel_correspondence]]
and
[[theory/g2_divergence/div/L581_supercritical_count_escape/evidence/verify/l326_global_cap_correspondence|l326_global_cap_correspondence]]
under `evidence/verify/` await their non-author fidelity audit. A
dependency card the batch report retained there read for this claim, L325,
changed after it: on 2026-09-05 the Significance and 'Scope and later
progress' paragraphs of its card body were rewritten to record that L683
supplies the reciprocal-sum floor and that L325(e) composes with it to
exclude the tame face; L325's statement, proof, evidence and tier were
unchanged by that rewrite, and that report read the earlier text.

## Roadmap

- [x] Independent fresh-context adversarial verification ran (the
  batch fresh-context verification reporting on 2026-07-30, its report
  retained as
  [[theory/g2_divergence/div/L581_supercritical_count_escape/evidence/verify/report|the
  retained verification report under evidence/verify/]]):
  refuted-as-stated — the corollary's record-high sentence omitted its
  load-bearing inventory (for the unshifted word A(0) = 1 while
  A(N) = 3^{-{N beta}} < 1 for every N >= 1, so the all-time inventory
  has no positive record) while the evidence computed a shifted phase
  not named on the card; the evidence advertised exact arithmetic but
  decided its B3 growth predicate on floats and labeled a finite
  4096-letter computation unbounded; the proof's S(N) > nu(N)/3 failed
  on the empty sum; and the corollary consumes L584, which was
  refuted-as-stated in the same review. Repaired in place — the
  corollary names the positive-time inventory N >= 1 and the shift-3
  schedule, the proof carries the rotation argument for infinitely
  many positive-time records and states S(N) >= nu(N)/3 (strict when
  nu(N) > 0), B3 decides on exact Fractions and claims only finite
  growth, and the corollary cites
  [[theory/g2_divergence/z/L583_canonical_word_values_form_all_scale/_index|L583]],
  the remint of L584's surviving core (proved, tier 0 — its Theorem C
  with B_safe >= h' - 2 survived that review's independent attacks;
  L584 itself reads refuted in the live ledger and is not consumed).
  The main cofinally-tame escape theorem — the even-run and crossing
  lemmas, the three-case analysis, the L325(c) bridge and the
  L326(iii) interface — survived; the verdict is not a counterexample
  to it. The REPAIRED statement's independent re-verification has not
  run; the row stays tier 0.
- **The consumer chain:** the door's clause-(ii) row cites this claim; the
  next pose at the door is clause (iii) (SC_HIRC at width W+1), fenced by
  the critical-word countermodel (any proof must consume a fixed integer
  realizer at unbounded precision) and shaped by the tame-skeleton fence
  (S at tame N reads only W-tame indices).
- **Width optimality** (does W suffice?) -- open, cosmetic for the face.

## Research

Approaches and exploratory work concerning L581 are collected in
[[research/g2_divergence/div/supercritical_count_escape_l581/_index|its research collection]].
