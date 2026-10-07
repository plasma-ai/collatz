---
name: theory/spine_potential/L143_negation_mirror_transfer
desc: |
  L143 (negation mirror transfer): no valid descent certificate
  for 3n+1 over the ingredient dialect has a check set invariant
  under the mirror substitution (cells r -> -r, valuation anchors
  c -> -c, step data b -> -b): a sign-invariant valid certificate
  would certify 3n-1 descent on Z_{>=1}, refuted by the realized
  3n-1 cycle {5, 7, 10}. Kills b-blind (word-only) certificates
  outright and forces every candidate to spend a mu-breaking
  check. Proved; map: shortcut T_{a,b}, 3n-1 falsifier
  in-statement.
tags: []
sources: []
id: L143
statement: |
  Fix the shortcut (T-form) map of odd step data (a, b), a odd,
  b odd: T_{a,b}(x) = x/2 for even x, (a x + b)/2 for odd x;
  write T = T_{3,1} (Collatz) and T' = T_{3,-1}. Fix the
  ingredient dialect ING: sentences about the (a, b) shortcut
  iteration on Z_{>=1} built from orbit values n_0, ..., n_L,
  magnitudes |n_i|, valuations v_2(n_i + c) and v_3(n_i + c) at
  integer anchors c (any level), cylinder predicates n_i = r mod
  m, the constants a and b, rational constants, ring operations,
  exact comparisons, and the window's parity word. A descent
  certificate C for (a, b) on Z_{>=1} with target 1 consists of:
  a well-ordered value set W; a finite cell partition of Z_{>=1}
  by residues mod 2^k (or a finite refinement by cylinder
  predicates); a base set given by the bare target check plus
  optionally finitely many explicit orbit checks; per cell a
  window rule (fixed length, or a parity-word-reading stopping
  rule in the sense of L38, with its firing and margin sentences
  among the checks); and per cell decrease obligations (windowed
  or amortized inequalities between W-values of a potential at
  window ends) -- a finite check set of universally quantified
  ING sentences. C is VALID when every check is true; for a >= 3
  and b >= -1 (covering (3, 1) and (3, -1)), a valid C implies
  every T_{a,b}-orbit on Z_{>=1} reaches 1, by assembly through
  the abstract schema L24 -- at general odd step data T_{a,b}
  may exit Z_{>=1} or admit non-target fixed points, so the
  assembly conclusion is asserted on that range only. The mirror
  substitution mu
  rewrites every sentence of C simultaneously by r -> (-r) mod m
  in every cylinder constant, c -> -c in every valuation anchor,
  and b -> -b in the step data, holding W, the order, margins,
  window lengths, rule text, magnitudes, and rational constants
  fixed; mu is an involution, and mu(C) is a well-formed
  certificate datum for (a, -b). C is SIGN-INVARIANT when
  mu(C) = C as a check set: mu permutes C's sentences, each image
  coinciding with a sentence of C as a numerical statement.
  THEOREM: no valid descent certificate for (3, 1) on Z_{>=1}
  over ING is sign-invariant. (A sign-invariant valid C would be
  a valid certificate for (3, -1) with the same true checks,
  forcing every T'-orbit on Z_{>=1} to reach 1 -- contradicted by
  the realized T'-cycle {5, 7, 10}.) COROLLARY 1: no valid
  certificate for (3, 1) is b-blind (base = bare target, every
  sentence assigned per cell as a function of the cell's parity
  word alone, reading only the word and word-derived counts to
  fixed finite depth).
  COROLLARY 2: a valid descent certificate over ING, if one
  exists, carries at least one check moved by mu. [map: shortcut
  T_{a,b}; 3n-1 falsifier in-statement]
status: proved
tier: 0
depends_on: [L24, L38]
created: 2026-07-23T13:30:00Z
updated: 2026-10-07T20:08:40Z
---

# theory/spine_potential/L143_negation_mirror_transfer

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L143_negation_mirror_transfer/_proof|_proof]]: Proof of L143 (negation mirror transfer): the mirror facts
(conjugacy, word correspondence with the cross-sign determinism
lemma, the realized 3n-1 falsifier), the certificate and mirror
substitution definitions, the written-out assembly of a valid
certificate through the abstract schema at arbitrary odd step
data, and the fixed-point argument with its two corollaries.

[[theory/spine_potential/L143_negation_mirror_transfer/evidence/_index|evidence/]]: Machine evidence for L143: the conjugacy identity on three
maps, the parity-word correspondence with cross-sign cell
determinism, the 3n-1 cycles and their mirror images, the
b-blind transport tables with both verdicts realized, the
falsifier orbit, mu data-level sanity, and three
mutation-falsifiability probes. Exact integer and Fraction
arithmetic; quick ~0.05 s, full ~0.2 s.

***

**Significance.** The outer fence of the family line: where
[[theory/spine_potential/L142_syracuse_wedge_price/_index|L142]] prices what
non-descending spans may spend, this page says what a descent
certificate must SEE. The negation mirror s(x) = -x conjugates the
3n+1 shortcut map to the 3n-1 shortcut map exactly on all of Z, parity
words included; the classical reading (3n-1 on Z_{>=1} is 3n+1 on the
negatives) is orbit-level folklore. This page turns it into a
machinery-level fixed-point theorem: the mirror substitution mu acts
on CHECK SETS, and a valid certificate whose check set mu fixes would
certify 3n-1 descent with the very same true sentences -- killed by
the realized 3n-1 cycle {5, 7, 10}. The corollaries are the usable
directions. Every b-blind obligation family -- pure (e, p) counting,
drift-style word budgets, any word-function potential -- is dead
without further search (Corollary 1). Every live candidate must
record WHICH check mu moves (Corollary 2), and a check can move only
through two channels: b-sign dependence of an obligation or window
sentence after orbit expansion, or explicit-orbit base checks beyond
the bare target. The cousin filter's 3n-1 leg is thereby upgraded
from an empirical per-candidate test to a theorem with an exact
firing condition (mu-fixedness); the 5n+1 leg stays empirical,
priced separately by
[[theory/spine_potential/L142_syracuse_wedge_price/_index|L142]] (iii).

**Conventions.** ING anchors are two-sided integers; where an orbit
value collides with an anchor, v_2(0) = +infinity with comparisons
defined (the convention is mu-symmetric, so it bears no weight in the
transfer). A certificate's parity-word-reading stopping rules are
consumed in the sense of
[[theory/spine_potential/L38_schema_v2_reduction/_index|L38's schema-v2
symbol-reading rule class, which supplies the firing and margin
sentences the check set carries]]. Window stopping rules may be
presented as reading
valuation-symbol streams rather than T-form parity words; the two
codings interconvert (a Syracuse block of valuation v is the T-parity
factor 1 0^{v-1}), and this page reads T-form parity words throughout.

**Scope.** Descent conclusions on Z_{>=1} with target 1 only; nothing here bears
on cycles-only, divergence-only, or rigidity-side statements. Whole certificates
over ING only: ingredients outside ING (characters of abelian hulls; base
anchors other than integer translates inside v_2/v_3) are outside this page, and
components of mixed certificates are not killed -- a hybrid with one mu-breaking
component is beyond the theorem's reach (see the
[[research/spine_potential/negation_mirror_transfer_l143/doors/component_level_blindness/_index|component_level_blindness]]
door). The theorem is about validity, not truth of the conjecture: it prunes
certificate space and asserts nothing about orbits of T beyond what
[[theory/spine_potential/L24_windowed_descent_schema/_index|L24]] already asserts.
Versus [[theory/spine_potential/L62_t_gauge_capstone/_index|L62]] (the t-gauge
capstone): that claim kills symbol-reading t-gauge certificates realized on
positives with no symmetry hypothesis but for a specific potential family, with
named residual gaps; this page is the outer fence -- any potential in ING, any
rule class including those residual gaps, but only for sign-invariant check
sets. Neither subsumes the other; jointly, a candidate living in the residual
gaps must also break mu. Citing this page for "the break must be the value
floor" is a misquote: the theorem proves NECESSITY of a mu-breaking check, never
its location (see the
[[research/spine_potential/negation_mirror_transfer_l143/doors/locate_the_break/_index|locate_the_break]]
door).

**Standing.** Proved (see
[[theory/spine_potential/L143_negation_mirror_transfer/_proof|_proof]]).
Machine evidence green in quick and full modes: the conjugacy
identity on three maps, the parity-word correspondence (pointwise and
cell-exhaustive, both signs of representative), the 3n-1 cycles and
their mirror images, the b-blind transport tables with both verdicts
realized, the falsifier orbit, the mu data-level sanity checks, and
three mutation-falsifiability probes. Author-recorded at tier 0. An
independent fresh-context refutation review -- the conjugacy
identity re-swept across five step data with cross-sign cell
determinism to k <= 12; the parity-word correspondence checked
pointwise and on mirror cell pairs; a falsifier census over all
seeds up to 20000 finding no T'-cycle on Z_{>=1} beyond the three of
the proof's Fact C/E; an assembly-domain battery exercising the out-of-range
controls (the (3, -3) exit from Z_{>=1} and its non-target fixed
point); anchor, cylinder, and v_2(0)-collision transfer probes; the
coding interconversion with its all-odd asymmetry; a self-designed
certificate-transfer battery covering the mu machinery on odd and
mixed moduli, a three-family b-blind transport rebuild to k <= 12,
the finite-depth cell-closure fact with its unbounded-horizon
boundary witness, a genuinely b-reading split control, and the
Example run end-to-end with a direction witness; and three external
evidence mutations caught -- is described here as having failed to
refute the claim; no report, grade or verification record of that
review is retained in this repository, so it warrants no tier, and the
claim stands as author-recorded until a record is filed under
`evidence/verify/`. The statement's assembly clause is scoped to the
range the assembly lemma proves,
the b-blind letter carries its fixed-finite-depth reading scope, the
evidence's conjugacy leg determines each affine branch from two
points rather than restating coefficients, and its b-reading control
reads the step-data sign as a genuine dialect sentence. On 2026-10-07
the statement's map tag was corrected from "[map: Syr; ...]" to
"[map: shortcut T_{a,b}; ...]", with the desc to match: the statement
fixes the shortcut (T-form) maps T_{a,b} and the Conventions read
T-form parity words throughout, not the Syracuse map. No Lean
declaration exists for this claim in this tree.

**Area frame.** [[theory/spine_potential/_index|The spine_potential chapter
frames this claim as the family line's outer fence: the mirror
fixed-point theorem ruling what a descent certificate over the
ingredient dialect must see]].

## Roadmap

- [x] The theorem and both corollaries proved on
  [[theory/spine_potential/L143_negation_mirror_transfer/_proof|_proof]].
  No Lean declaration exists for this claim in this tree.
- [ ] Tier 1: needs a record filed under `evidence/verify/` -- the subject
  revision and paths, an independent fresh-context reviewer's report with
  its restatement, attacks and verdict, and a grade by a grader distinct
  from author and reviewer; the review this card describes left none.
- [x] Machine evidence green in quick and full modes: conjugacy on
  three maps, the parity-word correspondence, the falsifier census,
  the b-blind transport tables with both verdicts realized, mutation
  probes.
- [x] Walled:
  [[research/spine_potential/negation_mirror_transfer_l143/doors/refute_mirror_transfer/_index|refute_mirror_transfer]]
  (the refutation program, run to ground against _proof.md's written-out joints
  and the six-leg independent re-computation).
- [ ] Dormant program:
  [[research/spine_potential/negation_mirror_transfer_l143/doors/component_level_blindness/_index|component_level_blindness]]
  -- the two loci beyond the whole-certificate argument's reach (component-wise
  sign-absence inside mirror-breaking certificates; non-descent conclusions with
  no realized falsifier).
- [ ] Dormant program:
  [[research/spine_potential/negation_mirror_transfer_l143/doors/locate_the_break/_index|locate_the_break]]
  -- the theorem proves necessity of a mu-breaking check, never its location;
  the value-floor localization is observational, not lemma-grade.

**Next:**

1. Make one localization lemma-grade on the locate-the-break program:
   for a named obligation family (e.g. word-plus-magnitude sentences),
   prove its mu-break must live in a named channel.
2. Build the component calculus of the blindness program's first
   locus, paired with the coboundary-annihilation claim L66
   (certificate-side blindness here, component-wise blindness there).

## Research

Approaches and exploratory work concerning L143 are collected in
[[research/spine_potential/negation_mirror_transfer_l143/_index|its research collection]].
