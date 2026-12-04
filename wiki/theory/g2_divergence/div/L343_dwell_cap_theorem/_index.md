---
name: theory/g2_divergence/div/L343_dwell_cap_theorem
desc: |
  L343 (dwell-cap theorem + (H) closure): dwell_j(x) <= 2 L*(j) - 1
  for every odd x in B_j, or the run is eventually periodic -- by
  suffix composition against the run-count law. On distinct-values
  orbits: per-run dwell O(j), hover ledger <= L*(j)^2, the
  hover-kill criterion fires (K1 < 15, K2 < 9), the (H) residual of
  the DIV face closes, spray (S) the sole remaining residual. Plus
  the sign-blindness mechanism kill for spectral dwell certificates.
  Proved; map: T / Syracuse odd points.
tags: []
sources: []
id: L343
statement: |
  Setting as in L329 and L335: T(x) = (3x+1)/2 for odd x, x/2 for
  even x; j >= 2, B_j = [2^j, 2^{j+1}); runs, dwell, internal words,
  E_min(L) = (L-1) + floor((L-1)/2), and L*(j) = min{L : E_min(L)
  >= j+1} per L329; for odd x in B_j the block dwell dwell_j(x) (the
  number of odd points, x included, the T-orbit of x produces in B_j
  before first leaving it) and the counting law
  N_j(L) := #{odd x in B_j : dwell_j(x) >= L} <= 2^{j-E_min(L)} + L
  with hover linearization N_j(L*(j)) <= L*(j) per L335(c)+(d),
  re-proved self-contained here (_proof.md Lemmas 1-7, with
  infinite-dwell points included in the count). (a) THE DWELL-CAP
  THEOREM: for every j >= 2 and every odd x in B_j,
  dwell_j(x) <= 2 L*(j) - 1, OR dwell_j(x) is infinite and the
  T-orbit of x enters a cycle whose odd points all lie in B_j (an
  in-block cycle). Proof by SUFFIX COMPOSITION: a finite run of
  dwell m >= 2 L*(j) has pairwise-distinct points (a repeat would
  make it periodic, hence never-leaving), and each of its first
  m - L*(j) + 1 >= L*(j) + 1 points x_i has dwell_j(x_i) = m - i >=
  L*(j) -- every suffix of a long run is itself a hover candidate at
  the same block -- contradicting N_j(L*(j)) <= L*(j). The infinite
  branch is G0-shaped for the charter map on positives (an inhabited
  case would be a nontrivial in-block T-cycle) and is never met on
  orbits with pairwise distinct values. (b) COROLLARIES on
  distinct-values (hence all divergent) positive T-orbits: every
  j-run has dwell <= 2 L*(j) - 1 <= (4/3)(j+1) + 4 -- per-run dwell
  D_j = O(j); the per-block hover-dwell ledger obeys
  sum_{hover runs in B_j} dwell <= L*(j)^2; L335's (f) hover-kill
  criterion FIRES with D_j = 2 L*(j) - 1:
  K1 = sum_{j>=2} L*(j)(2 L*(j) - 1) 2^{-j} = 1385/98 ≈ 14.1327
  < 15, and the direct hover mass
  K2 = sum_{j>=2} L*(j)^2 2^{-j} = 787/98 = 8.0306... (truncated) < 9
  (the exact rational values by L*'s period-3 pattern, _proof.md; the
  caps independently certified by exact partial sums plus a
  geometric-tail certificate) -- THE (H) RESIDUAL OF
  THE G2'-DIV FACE IS CLOSED on distinct-values orbits.
  (c) SINGLE-RESIDUAL REDUCTION: total run mass obeys
  sum_runs dwell 2^{-j(run)} <= sum_{j>=2} (2 L*(j) - 1) R_j 2^{-j}
  (R_j = entry count into B_j), so by the run-mass identity L330(a)
  the reciprocal-sum floor follows from
  sum_j j R_j 2^{-j} < infinity alone -- the hover hypothesis of the
  floor program is discharged, and the spray residual (S) is the
  SOLE remaining residual of the DIV face (kill(DIV) remains
  sufficient-only for the face; DIV is half of G2'). (d) MECHANISM
  KILL (sign-blindness of spectral dwell certificates): the width-E
  carry tables of 3n+1 and 3n-1 are exactly negation-conjugate
  (r -> (2^E - r) mod 2^E carries letters and successor sets;
  one-line: v_2(3(2^E - r) - 1) = v_2(3r + 1) whenever the common
  valuation is < E), the coupled carry x rotation automata of the
  two maps are isomorphic with literally equal path counts, and the
  product language is all-Sturmian at every fixed width -- while the
  twin's hover band contains an infinite-dwell in-block cycle
  ({5, 7} in B_2). No spectral certificate of this machine class can
  bound dwell.
status: proved
tier: 0
depends_on:
  - L325
  - L329
  - L330
  - L335
created: 2026-07-24T11:39:02Z
updated: 2026-12-04T02:10:50Z
---

# theory/g2_divergence/div/L343_dwell_cap_theorem

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L343_dwell_cap_theorem/_proof|_proof]]: The dwell-cap theorem proved by suffix composition: seven short
self-contained lemmas re-derive the run-count law in pointwise
form (infinite-dwell points included), and the theorem composes
the law with orbit determinism. Corollaries A-D cash the cap into
the (H) closure (K1 = 1385/98 < 15, K2 = 787/98 < 9, exact) and
the single-residual reduction; a final section proves the carry
negation-conjugacy behind the mechanism kill.

[[theory/g2_divergence/div/L343_dwell_cap_theorem/evidence/_index|evidence/]]: Machine evidence for L343: exhaustive block dwell censuses for
both 3n+1 and 3n-1 with in-block cycle detection (the cap on
every finite dwell, the counting law with infinite-dwell points
included, the linearization, the cycle inventory), exact
partial-sum-plus-tail certificates for K1 < 15 and K2 < 9 with
the closed-form rationals bracketed, Terras completeness, the
carry negation-conjugacy with transition-level isomorphism and
equal path counts, and reference-orbit run caps. Exit 0 = green.

***

**Significance.** This is the claim that closed the hover channel of the DIV
face. Before it, the corpus's hover machinery was conditional:
[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/_index|L330]](e) made the
hover channel's death contingent on a per-run dwell cap 2^{beta j} with
beta < 18/25 (capacity to an exponent below 18/25),
and [[theory/g2_divergence/div/L335_circle_pinning_run_count_law/_index|L335]](f)
widened the sufficient cap to anything one polylog below capacity -- but no cap
of any shape was proved. Clause (a) supplies a cap far inside every criterion: 2
L*(j) - 1, LINEAR in j (capacity is 2^j). The proof is one page and spends no
new arithmetic: the run-count law N_j(L*) <= L*(j) (L335(c)+(d), re-proved
self-contained in [_proof.md](_proof.md), in the block-and-run setting of
[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/_index|L329]], whose vocabulary
every clause is stated in) is composed with itself through orbit determinism --
every suffix of a long run is itself a hover candidate at the same block, so a
run of dwell 2L* would exhibit L* + 1 hover candidates where the block has room
for L*. Clauses (b)-(c) cash the cap: the hover mass of every distinct-values
orbit is finite (K2 < 9), the (H) residual of the DIV face closes, and the
face's floor program reduces to the single spray question -- log-weighted
entry-count convergence, carried live as the
[[research/g2_divergence/div/divclose_equivalence_package_l325/doors/spray_chain_pinning/_index|spray_chain_pinning]]
door on [[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]].
Clause (d) records the negative that motivated the positive: the carry-automaton
route to a spectral dwell exponent is structurally sign-blind (it certifies the
same bound for the 3n-1 twin, whose hover band contains the infinite-dwell cycle
{5, 7}), so no certificate of that machine class can bound dwell. The cap had to
come -- and came -- from the residue side.

**How to verify.** [_proof.md](_proof.md) is self-contained at one
page plus seven short lemmas (the L335(c)/(d) chain re-derived in
exactly the pointwise form the composition needs, infinite-dwell
points included in the counting law). `evidence/main.py` checks the
theorem exhaustively per block for both 3n+1 and 3n-1 (the cap on
every finite dwell, the counting law at every L, the linearization,
the cycle inventory -- no in-block 3n+1 cycles in range, the twin's
{5, 7} found exactly), certifies K1 < 15 and K2 < 9 by exact
partial sums with a per-constant geometric-tail certificate, and
verifies the negation-conjugacy of the carry tables with the
transition-level isomorphism behind (d)'s path-count equality.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L343 as the claim that closed the hover channel of its DIV face: the
linear dwell cap by suffix composition, reducing the floor program to
the single spray question]].

**Current standing.** Author-recorded (tier 0): this card describes
an independent fresh-context adversarial verification that ran on
the whole displayed row, which survived it, and a pass grade by the
commissioning manager (the description below); the reviewer's
report and a grade shown distinct from the author are not retained,
so the description confers no tier. The statement's
(b)/(c) scope is exactly distinct-values orbits (every divergent
orbit has pairwise distinct values, so the corollaries cover all
divergent orbits); nothing here decides G0-shaped questions -- the
infinite branch of (a) is precisely a nontrivial in-block cycle,
which for the charter map on positives is the cycle face's
territory. Known scope pins, recorded honestly: the cap is
in-block; its O(j)-strength CROSS-RUN transplant (a chain analog
across same-block runs) is obstructed by the cross-run clause of
[[theory/g2_divergence/L539_chain_suffix_visit_cap/_index|L539]]
(an open row, quoted with no proof in this tree), so consumers attacking the
spray residual should not assume a suffix-composition shortcut
across runs. The twin-verbatim transposition ("same proof, sign
flipped, for 3n-1") is NOT part of this claim and was refuted as a
proof claim: the twin's block circle map is 2-to-1 on an overlap
window of width exactly 1/4 at every j, so the transposed
injectivity lemma fails. The twin cap itself nevertheless holds at
FULL strength -- the same 2 L*(j) - 1, every j >= 2, with the
inhabited periodic branch ({5, 7} in B_2) -- proved by replacing
the failed injectivity with a chain-avoidance lemma (the backward
chain of the twin cut stays outside the fold window through law
depth, at a Diophantine price):
[[theory/g2_divergence/div/L413_twin_dwell_cap/_index|L413]] carries the
restored twin instrument and its exact sign geometry. The cap's
constant is not
claimed sharp: census truth for 3n+1 in scanned range is max dwell
< L*(j); 2 L*(j) - 1 is within a factor of two of the apparent
ceiling, and no consumer needs the sharpening.

**What this claim does NOT assert.** The DIV face is not closed:
the spray residual (S) -- entry counts, dwell-1 runs invisible to
word pinning -- survives untouched, and (c) states the exact
reduction to it. kill(DIV) remains sufficient-only for the face,
and DIV is half of G2'. The mechanism kill (d) is scoped to
fixed-width carry strips coupled to j-uniform rotation lanes with
path-count/spectral certificates; it does not kill width-growing
exact machines, and it says nothing about residue-vs-arc sharpening
routes.

**Standing addendum (verification pass).**  The commissioning
manager graded the contract-complete report of the isolated
fresh-context verifier (label `verify_l343`) against the whole
displayed row -- the self-contained counting-law re-proof,
clauses (a)--(d), every constant, fence, consequence sentence,
and the reproducibility note -- frozen on 2026-07-27.  The verifier's
strongest attack went at the definition everything composes
through, reading "before first leaving it" over the full T-orbit
rather than over its odd points: on that reading dwell_j would
collapse and the suffix composition would break at the first
valuation-2 run.  The attack failed because four independent
surfaces fix the odd-point reading, L329's run definition among
them, and every derivation goes through once it is anchored.  Its
census leg then swept 524,286 odd points per map over blocks
j = 2..19 with no finite dwell above 2 L*(j) - 1, and re-derived
1385/98 and 787/98 exactly by a period-3 residue split sharing no
code with this card's evidence.  The verdict is
**refutation-failed**; the dependency audit passes, the consumed
rows L325(a), L330(a) and L335(f) all standing at tier 1 at that pin
with L329 supplying definitions only; and the commissioner grades
the report **pass**.  What is retained of that pass is the
disposition note and the adopted independent harness at
[[theory/g2_divergence/div/L343_dwell_cap_theorem/evidence/verify/_index|evidence/verify]],
with the four reviewed pages preserved as a frozen-subject snapshot
under `evidence/assets/frozen_subject/`.  The reviewer's
report itself is not retained, and the grader is named only by the
commissioning role while the reviewed card reads "Recorded by its
author in this corpus" with no author role, so the grader's
distinctness from the author is neither shown nor excluded; the
description therefore confers no tier, and the row is
author-recorded at tier 0.  L325, L329, L330 and L335 read tier 1 in
the live ledger on the refutation reviews filed under their
`evidence/verify/` (L325 and L330 on `refutation_review_3/`, L329 on
`refutation_review_2/`, L335 on `refutation_review_4/`); the four are
consumed at the standing on their own cards. Two proof-page overstatements
the verifier isolated are repaired in
[[theory/g2_divergence/div/L343_dwell_cap_theorem/_proof|_proof]] rather
than carried: the infinite-branch equivalence is stated in the
direction the argument proves, and letter-word realization carries
its valuation-sum side condition.  Neither touches a displayed
clause.

## Roadmap

- [x] An independent fresh-context adversarial verification ran on
  the whole row, which survived it; the paragraph above describes
  it, and `evidence/verify/` holds its disposition note and adopted
  harness.
- [ ] Tier 1: an independent fresh-context refutation review under
  the verification contract, with its report (subject date, paths,
  scope, verdict, independence section, parts (a)-(e)) and a
  distinct grader's grade retained under `evidence/verify/`; the
  described pass left neither its report nor a grade shown distinct
  from the author.
- [ ] The evidence page gives the rerun line as bare `python3 main.py` from
  the evidence folder. `main.py` imports the shared `tools` package, so that
  line runs only where the repository environment is active. Giving it as
  `uv run --no-sync python <path to main.py>` from the repository root, as
  L325's evidence page does, would close this.

**Next:**

1. Six in-tree consumers stand proved at tier 0 -- L341, L393, L413,
   L535, L540, L565 cite this row -- and each still carries its
   own verification burden; a dependency audit of this row in any of
   them reads it at tier 0. The
   remaining citing rows either read tier 0 as well on described
   fresh-context passes whose reports are not retained (L533, L534,
   L547, the corset chain), or are
   refuted (L416, L417) with no burden left to carry.
2. Attack the spray residual where it lives: the
   [[research/g2_divergence/div/divclose_equivalence_package_l325/doors/spray_chain_pinning/_index|spray_chain_pinning]]
   door on L325, consuming clause (c)'s reduction -- without assuming a
   cross-run suffix-composition shortcut (obstructed per the recorded scope
   pin).

## Research

Approaches and exploratory work concerning L343 are collected in
[[research/g2_divergence/div/dwell_cap_theorem_l343/_index|its research collection]].
