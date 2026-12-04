---
name: terras_1976_stopping_time_problem
title: "Terras (1976): A stopping time problem on the positive integers"
desc: |
  Terras (1976): the stopping time has a limiting distribution F with F(k) ->
  0 -- almost every n stops; the parity-vector engine's founding paper.
tags: []
sources: []
license: LicenseRef-CC-BY
created: 2026-07-23T19:53:05Z
updated: 2026-12-04T03:28:21Z
---

# Terras (1976): A stopping time problem on the positive integers

[[_index|..]]

[[terras_1976_stopping_time_problem/evidence/_index|evidence/]]: Retained source-fidelity records and exact review inputs for the Terras article.

[[terras_1976_stopping_time_problem/terras_1976_stopping_time_problem.pdf|terras_1976_stopping_time_problem.pdf]]: ...

[[terras_1976_stopping_time_problem/theorem_1_2|theorem_1_2]]: Terras Theorem 1.2 and Corollaries 1.3-1.4: finite shortcut-map parity
vectors distinguish exactly the residue classes modulo 2^k, and finite
parity prescriptions have natural density 2^-k. Source fidelity reviewed.

[[terras_1976_stopping_time_problem/theorems_1_11_and_1_17|theorems_1_11_and_1_17]]: Terras Theorems 1.11 and 1.17: the below-start stopping-time tail has
a natural-density limit at every positive integer k, equal to the
auxiliary coefficient-stopping tail, and tends monotonically to zero.

***

## Source

[[terras_1976_stopping_time_problem/terras_1976_stopping_time_problem.pdf|terras_1976_stopping_time_problem.pdf]] is the canonical source.

Riho Terras, *A stopping time problem on the positive integers*, Acta Arith. 30
(1976), 241-252. The held ICM/matwbn scan has seven landscape PDF sheets and no
text layer. Printed p. 241 is on the right of PDF page 1; pp. 242-251 occupy
PDF pages 2-6 in pairs; p. 252 is on the left of PDF page 7. The other halves
of the first and last sheets belong to neighboring articles. The copy's URL was
not recorded. Held as
[terras_1976_stopping_time_problem.pdf](terras_1976_stopping_time_problem.pdf).
IMPAN's article page offers the PDF "Free download under CC-BY
license", no version named (https://doi.org/10.4064/aa-30-3-241-252, read
2026-10-02).

## Digest and reading status

**Read status: claims checked, for the listed clauses only.** The author
compared the extraction with page images; [[terras_1976_stopping_time_problem/evidence/verify/source_fidelity/_index|the separate source-fidelity review]]
found no required correction in the frozen statements or reviewed application
presentation. Its verdict does not audit source proofs, consumer proofs,
consumer standing, or the inherited Corpus context assertions below. The
checked clauses are the shortcut-map and stopping-time definitions on p. 241;
the encoding notation, Theorem 1.2, Corollary 1.3 and the natural-density
clause of Corollary 1.4, equation (3), on pp. 242-243;
the coefficient and auxiliary stopping-time definitions in Theorem 1.1,
Definition 1.5 and Definition 1.10 on pp. 242-244; and the statements of
Theorems 1.11 and 1.17 on pp. 244 and 246. The statements that the
models_computation cards below credit were read clause by clause on the page
images as well, outside that review's verdict: Propositions 1.7 and 1.8 and
Theorem 1.9 on p. 244; Definitions 1.12 and 1.13 and Theorem 1.14 on p. 245;
Corollary 1.16 and the bound (12) in the proof of Theorem 1.17 on p. 246;
Table A on p. 247; Theorem 2.1 on pp. 247-248 with Table B on p. 248; Theorem
2.4 on p. 249; Corollary 2.5 and Theorem 2.6 on p. 250; Corollary 2.8,
Conjecture 2.9, Theorem 2.10 and Table C on p. 251; and the paragraph after
Table C on pp. 251-252. Four printed details bear on those cards. Definition
1.12 prints the range 1 <= i <= k - 2 where (6), the recursion (11) and Table
A need 1 <= i <= k - 1. Form (c) of Theorem 2.1 is strict, so it fails at
k = 1 (3^0/2^0 = 1), although tau(0) = 1 and Table B lists 1. That
paragraph's conclusion, tau(n) = chi(n) whenever tau(n) <= 2592, is meant for
n >= 2, since tau(1) = 2 while chi(1) is infinite (pp. 241 and 248). And it
rests on Corollary 2.8 with Table C, whose thresholds stay at most 238,672
below level 2593, and on a machine tabulation of chi(n) for
3 <= n <= 250,000 that is not reproduced here. Proof locations are recorded
with the extracts; their proofs have not been audited here.

The paper uses the shortcut map, taking one division by 2 at each step. Its
finite parity words give the exact residue coding recorded in
[[terras_1976_stopping_time_problem/theorem_1_2|Theorem 1.2 and its coding corollaries]].
The stopping-time tail has a natural-density limit for every fixed positive
integer k, and those limits tend monotonically to zero, as recorded in
[[terras_1976_stopping_time_problem/theorems_1_11_and_1_17|Theorems 1.11 and 1.17]].
Stopping means falling strictly below the starting value; it is not a time to
reach 1.

Printed pp. 241-252 were also visually searched for the run-start
specialization requested by
[[../wiki/research/g0_cycles/difference_lattice_autocorrelation_l135/leads/terras_run_start_source/_index|L135's source lead]].
No explicit identification of the all-ones word with the residue
-1 modulo 2^k, or statement of the run-start law v_2(z + 1) = k, was located.
The extract supplies the general coding statement, not a located printed
run-start specialization. The lead's in-corpus specialization and L135's rider
remain separate obligations.

## Corpus context

The paper is attributed where
[[../wiki/theory/wall/wallb/d4_d5/L205_terras_instrument/_index|L205 rebuilds exactly this
certificate family as the wallb door program's measure instrument, re-deriving
the density-1 finite-stopping-time statement constructively]] -- the q in {5, 9}
infinite-time refinement it deliberately does not assert is
[[../wiki/research/wall/wallb/d4_d5/terras_instrument_l205/doors/infinite_never_descend/_index|L205's
own open infinite_never_descend door]]. The b2 class-A layer formalizes the
counting-statistics face axiomatically:
[[../wiki/theory/g2_divergence/b2/L32_class_a_statistics/_index|L32 derives Terras-type and
Korec-type statistics from its axioms Ax1-Ax3 alone]], citing the classical
theorems as comparison only -- deliberately weaker constants, nothing consumed
from this text -- and [[../wiki/theory/g2_divergence/bx/L71_counting_grade_nogo/_index|L71
proves the Terras/Everett/Korec-grade counting inputs, as axiomatized, cannot
make the model-internal bad set null in any density notion]]. On the spine,
[[../wiki/theory/spine_potential/L93_entry_sequence_realizer/_index|L93 credits
Theorem 1.2 with Corollary 1.3 as the positive-integer (3, 1) case of its
stage-1 correspondence -- every valuation word is exactly one odd residue
class -- in an attribution-only edge, and re-derives the correspondence for
general odd (a, b) without consuming this paper]]; frame-grade and unattributed,
[[../wiki/theory/spine_potential/L37_vt_transition_structure/_index|L37's transition-class
densities tiling the odds]] restate this paper's word/residue machinery in
valuation-word vocabulary without citing this paper. The models_computation
cluster re-derives this paper's section-1 counting and section-2 stopping-time
results in exact integers, citing them for attribution or comparison with
nothing consumed:
[[../wiki/theory/models_computation/L21_fixed_level_obstruction/_index|L21's dip
law, survivor counts and descent thresholds are Theorem 2.1 with Table B, the
recursion of Theorem 1.14 and the threshold form of Proposition 1.7 and Theorem
1.9]];
[[../wiki/theory/models_computation/L22_sigma_chi_agreement/_index|L22 proves
the level-30 case of the agreement of the two stopping times that section 2
concludes through level 2592]];
[[../wiki/theory/models_computation/L47_survival_sturmian_cocycle/_index|L47's
survival cocycle extends Theorem 1.14, in excess coordinates, to every odd
multiplier, with Theorem 1.2's coding extended over Z]]; and
[[../wiki/theory/models_computation/L498_m3_survival_upper_bound/_index|L498's
endpoint relaxation is the bound (12), carried to an exact rational exponential
rate]].
[[../wiki/theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000's finite-prefix census]],
[[../wiki/theory/models_computation/pair_trace/L10429_ordered_pair_energy/_index|L10429's ordinary sources]]
and
[[../wiki/theory/models_computation/pair_trace/L7778_realizer_harmonic_transport/_index|L7778's realizer lifts]]
re-derive the bijection of Theorem 1.2 with Corollary 1.3 and cite it for
attribution only.
[[../wiki/theory/models_computation/pair_trace/L6003_first_dip_agreement_5754/_index|L6003
proves the same agreement through level 5754 at author standing]] without
citing this paper. Prospective:
[[../wiki/research/g0_cycles/difference_lattice_autocorrelation_l135/leads/terras_run_start_source/_index|the
terras_run_start_source lead pins the coding statement to this primary text for
L135's Part B run-start rider -- the coding theorem at the all-ones word, whose
printed specialization was not located]] and
[[../wiki/research/g2_divergence/b1/asymptotic_size_floor_l83/leads/ccchallenge_pipeline/_index|L83's
ccchallenge_pipeline lead cites the held scan in its source row]] -- open
leads, nothing yet consumed at warranted grade.

These source reads do not change the standing of any consumer. L205 re-derives
its mathematical inputs; L64 uses the source for the map convention's
attribution only; the comparison and prospective roles above remain qualified
as stated.

## Outside formalization

Lech Mazur's [terras_density_one](https://github.com/lechmazur/terras_density_one)
repository, which states no license, is a standalone Lean development of the
density-one consequence of Theorems 1.11 and 1.17:
`TerrasDensity.finiteStoppingTime_natDensity_one` says that the n with
T^k(n) < n for some k, T the shortcut map, have natural density one, counted
below N. It does not state the limits for each k of Theorem 1.11 or the
monotone decrease of Theorem 1.17, and its notes describe its route as the
parity-word coding of Theorem 1.2 followed by a count of the words of length
k with 3^r < 2^k, r the number of odd steps. Its statement file,
`Challenge.lean`, was read as text on 2026-11-25; the proofs were not read.
The repository's own records report, for 2026-07-05, a build, a scan for
proof placeholders, an axiom audit with only `propext`, `Classical.choice`
and `Quot.sound`, and a comparator run whose Lean kernel replay accepted the
proofs, with the nanoda checker not enabled. Its `lean-toolchain` pins
`leanprover/lean4:v4.30.0-rc2`, which lies in the range that the advisory of
2026-08-02 on a Lean 4 kernel soundness defect
(https://openwall.com/lists/oss-security/2026/08/02/1) states as affected:
all Lean 4 versions up to and including v4.31.0, with nightlies through
2026-07-27, fixed in nightly-2026-07-29. The corpus has not built, replayed
or audited the development; it is the author's check, reported here and not
counted, and the read status above is unchanged.
