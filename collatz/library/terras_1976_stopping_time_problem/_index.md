---
name: library/terras_1976_stopping_time_problem
desc: |
  Terras (1976): the stopping time has a limiting distribution F with F(k) ->
  0 -- almost every n stops; the parity-vector engine's founding paper.
tags: []
sources: []
created: 2026-07-23T19:53:05Z
updated: 2026-09-05T00:54:50Z
---

# library/terras_1976_stopping_time_problem

[[library/_index|..]]

[[library/terras_1976_stopping_time_problem/terras_1976_stopping_time_problem.pdf|terras_1976_stopping_time_problem.pdf]]: ...

***

## Source

[[library/terras_1976_stopping_time_problem/terras_1976_stopping_time_problem.pdf|terras_1976_stopping_time_problem.pdf]] is the canonical source.

## Digest and reading status

Riho Terras, *A stopping time problem on the positive integers*, Acta Arith. 30
(1976) 241-252 (ICM/matwbn digitized scan via EuDML doc 205476; two journal
pages per sheet, no text layer). Works with the shortcut map T = (3^X(n)
n + X(n))/2, introduced here -- the map convention is pinned from this primary
text. Proves the stopping time chi(n) possesses a well-defined limiting
distribution F(k) = lim (1/m) mu{n <= m : chi(n) >= k} with F(k) -> 0: almost
all n in natural density have finite stopping time, via the coefficient stopping
time and the uniform distribution of parity vectors over residue classes mod
2^k. The founding text of the density family. Consumed where
[[theory/wall/wallb/d4_d5/L205_terras_instrument/_index|L205 rebuilds exactly this
certificate family as the wallb door program's measure instrument, re-deriving
the density-1 finite-stopping-time statement constructively]] -- the q in {5, 9}
infinite-time refinement it deliberately does not assert is
[[research/wall/wallb/d4_d5/terras_instrument_l205/doors/infinite_never_descend/_index|L205's
own open infinite_never_descend door]]. The b2 class-A layer formalizes the
counting-statistics face axiomatically:
[[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32 derives Terras-type and
Korec-type statistics from its axioms Ax1-Ax3 alone]], citing the classical
theorems as comparison only -- deliberately weaker constants, nothing consumed
from this text -- and [[theory/g2_divergence/bx/L71_counting_grade_nogo/_index|L71
proves the Terras/Everett/Korec-grade counting inputs, as axiomatized, cannot
make the bad set null in any density notion]]. Frame-grade and unattributed on
the spine: [[theory/spine_potential/L93_entry_sequence_realizer/_index|L93's stage-1
correspondence -- every valuation word is exactly one odd residue class]] and
[[theory/spine_potential/L37_vt_transition_structure/_index|L37's transition-class
densities tiling the odds]] restate this paper's word/residue machinery in
valuation-word vocabulary, never naming Terras. The coefficient stopping time is
housed at [[theory/models_computation/L22_sigma_chi_agreement/_index|L22's sigma-chi
agreement claim]]. Prospective:
[[research/g0_cycles/difference_lattice_autocorrelation_l135/leads/terras_run_start_source/_index|the
terras_run_start_source lead names this primary text the decisive read for
L135's Part B run-start rider -- the coding theorem at the all-ones word]] and
[[research/g2_divergence/b1/asymptotic_size_floor_l83/leads/ccchallenge_pipeline/_index|L83's
ccchallenge_pipeline lead cites the held scan in its source row]] -- open
leads, nothing yet consumed at warranted grade.

Read status: unread — no statement consumed at warranted grade: L205 and L64 cite the scan for attribution only (L205 re-derives the density-1 finite-stopping-time statement itself; L64 takes only the T-convention namesake), L32 cites the theorem as comparison only, and the limiting-distribution theorem, the coefficient stopping time and the parity-vector coding theorem have not been read against the scan (no text layer); L135's terras_run_start_source lead names that read — the coding-theorem clause pinned by page and display — as its upgrade condition still to be run.
