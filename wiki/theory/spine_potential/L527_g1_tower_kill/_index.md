---
name: theory/spine_potential/L527_g1_tower_kill
desc: |
  L527 (G1 tower kill): no divergent positive T-orbit has its
  checkpoint depths v2(x_k + 1) tending to infinity along pd times
  -- the cascade/tower horn of divergence, stated on the repaired
  H1 form. One of the three fronts of the L315 decomposition. Open;
  map: T.
tags: []
sources: []
id: L527
statement: |
  With D3(x) = max_{k >= 0} (3 v2(T^k(x)+1) - 2k) (an attained
  max), a point x PRESENT-DOMINATED (pd) iff D3(x) = 3 v2(x+1)
  (the defining max is attained at k = 0), and the checkpoint depth
  of x being v2(x+1): no divergent positive T-orbit has its
  checkpoint depths tending to infinity along pd times -- for no
  n >= 1 with a divergent T-orbit does every depth bound V admit an
  index K past which every pd time k >= K has v2(T^k(n)+1) > V.
  [map: T]
status: open
lean: Collatz.L527.statement
depends_on: [L529]
created: 2026-07-23T20:35:00Z
updated: 2026-12-05T03:44:34Z
---

# theory/spine_potential/L527_g1_tower_kill

[[theory/spine_potential/_index|..]]

***

**Significance.** The G1 front of the program: divergence, if it happens
at all, must realize one of two classically exhaustive shapes along its
pd checkpoints -- depths tending to infinity (H1, the cascade/tower
shape) or a bounded-depth subsequence (H2, the top-density shape). This
claim kills the tower shape; its partner
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]] kills the
other. The horns partition classically -- H1 is literally not-H2, a pure
quantifier fact kernel-proved as `Collatz.L527.h1_iff_not_h2` -- so the
two kills jointly cover divergence
([[theory/spine_potential/L529_no_divergent_orbit/_index|L529]]), which is how
they enter the [[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315]]
decomposition.

**The pd machinery.** The discounted depth supremum D3 is well-defined
and attained: every term is bounded by log2((x+1)^3) through the
(x+1)-clock growth bound and the certificate 3^3 < 2^5 (the stopping-rule
finiteness lemma), so the sup over the integers is an honest max. These
facts are kernel-proved inside the statement module itself
(`Collatz.L527.d3Term_le_bound`, `d3_isGreatest`), so an auditor of the
statement never needs a proof file to rely on the definitions. pd times
recur beyond every index on every orbit (`exists_isPd_iterate_ge`, in
this claim's auxiliary proof file), which is what makes the horn a
non-vacuous quantification. On the integer slice the statement's
"divergent" qualifier is free — H1 alone forces `x_N → ∞`, so L527 is
equivalently "no positive integer T-orbit satisfies H1"
([[theory/g1_tower/L601_tape_infinitude_form/_index|L601]]'s card note carries
the proof).

**The repaired horn (do not weaken).** The statement is pinned on depths
TENDING to infinity along pd times, not merely UNBOUNDED: the weak form
overlaps H2 instead of partitioning against it (the depth stream
2, 3, 2, 4, 2, 5, ... realizes both), and the dichotomy Prop pinned on
the weak horn is a classical tautology provable with no orbit input at
all -- a G1 kill formalized against it would register false progress.
The retired weak horn, the retired dichotomy Prop, and the
kernel-checked tautology that forced the repair are preserved verbatim
in this claim's `Proof.lean` under the `H1DefectExhibit` namespace,
consumed by nothing.

**Standing.** Open. The Lean statement shell is the declaration named in
the `lean:` field; it passes the axiom audit, and no tier rides a
statement shell. The mathematics of this front lives in the
[[theory/g1_tower/_index|g1_tower area chapter]] -- the tower-descent corpus
this shell names as its target.

**Area frame.** [[theory/spine_potential/_index|The spine_potential chapter
frames this claim as the decomposition's tower front (G1): a kill
shell open by design, stated on the repaired tending horn, whose
mathematics lives in the tower-descent corpus it names]].

## Roadmap

- [x] Statement shell kernel-held on the repaired (tending) horn:
  `Collatz.L527.statement` passes the axiom audit; D3 attainment and
  the pd machinery are kernel-proved in the statement module
  (`Collatz.L527.d3Term_le_bound`, `d3_isGreatest`), pd recurrence in
  the auxiliary proof file; no tier rides a statement shell.
- [x] The weak-horn defect is repaired and preserved: the retired
  horn, the retired dichotomy Prop, and the kernel-checked tautology
  live under `H1DefectExhibit`, consumed by nothing; the
  do-not-weaken warning is load-bearing.
- [x] Walled:
  [[research/spine_potential/g1_tower_kill_l527/doors/kesten_timetable_discrepancy/_index|kesten_timetable_discrepancy]].
- [x] The reduction is a claim: the
  [[research/spine_potential/g1_tower_kill_l527/routes/anchor_clearance_reduction/_index|anchor_clearance_reduction]]
  route's content is stated and proved as
  [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]] — H1 iff the
  clearance tends to infinity along pd anchors; the rank-1 door's demand law
  is stated on the clearance, never the depths.
- [x] The clearance cap and the first demand fragment are claims:
  [[theory/g1_tower/L578_clearance_financing_cap/_index|L578]] (the clearance
  financing cap: Q <= 5d at pd anchors and, on a divergent tail, the even-step
  bound `E < (3/5)(log2 x_e + 1)`, the quantity in which the rank-1 door's
  demand is measured) and
  [[theory/g1_tower/L579_bounded_recycling_exclusion/_index|L579]] (the
  bounded-recycling exclusion, fence-free; the first fragment of the demand
  law).
- [ ] Primary end-to-end sketch:
  [[research/spine_potential/g1_tower_kill_l527/routes/clearance_rate_path/_index|clearance_rate_path]]
  — held through L315, the reduction L577, the cap L578, and the demand
  fragments L579 and L580; its gaps, in order, are g1 (the divergent-side
  demand rate law) and g2 (the recycling composition). It restates the G1
  branch of L529's cross-horn sketch in clearance coordinates.
- [ ]
  [[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|break_ledger_rate]]
  (rank 1): the divergent-side demand rate law, the g1 area's named missing
  object — a lower bound on the financing cost of clearance along canonical
  next-pd witness windows that composes with L578's caps and L579's bank
  telescope into the H1 contradiction, must break when H1 is weakened to
  unbounded clearance (the H2-overlap check), and is run against four
  mandatory schedules. The door records that the bar's even-step and
  bank-churn cost forms are refuted, per window and accumulated; the
  surviving shapes are a per-orbit ineffective quantifier or a
  tail-consuming instrument. Proving it closes gap g1.
- [ ]
  [[research/spine_potential/g1_tower_kill_l527/doors/recycling_funnel/_index|recycling_funnel]]
  (rank 2): the composed no-bounded-recycling law — a tower orbit cannot
  sustain itself by recycling — open at the composition of the sqrt-height
  cost law with the proved collar leg, the fiber-threading residual its
  primary object; L579 closes its consecutive-stretch corner fence-free.
  Closing the composition discharges gap g2.
- [x] Walled:
  [[research/spine_potential/g1_tower_kill_l527/leads/cut_criterion_wall/_index|cut_criterion_wall]]
  — type-(19) two-completion cut criteria are unsatisfiable on positive orbits
  (the vanishing quantity is the archimedean deficit times the funding mass,
  and the `+1` forbids it); the criterion's reach is the density-deficient
  regime L63(iii) already excludes.
- [ ] Dormant:
  [[research/spine_potential/g1_tower_kill_l527/doors/unexplored_leads_tower/_index|unexplored_leads_tower]],
  [[research/spine_potential/g1_tower_kill_l527/doors/unexplored_leads_collapse_class/_index|unexplored_leads_collapse_class]],
  [[research/spine_potential/g1_tower_kill_l527/doors/unexplored_leads_realization/_index|unexplored_leads_realization]].
- [ ] Reported, not derived:
  [[research/spine_potential/g1_tower_kill_l527/log_depth_case/excluded_word_classes|Report 9 of a page of reports states an inequality on sequences of successive present-dominated anchors from which this claim would follow]]:
  an upper bound for the loss with a coefficient below `alpha/5` on
  the sum of the clearances `Q_i`. A second reader judged the matching
  lower bound and the implication correct as written; the upper bound
  is not proved.

L577 reads tier 0 (author-recorded: the independent grade of its review is
void); L579 reads tier 1 on the record
filed under its `evidence/verify/refutation_review/`; L578 reads tier 0
(author-recorded: no report or grade of the pass it went through is retained
under its `evidence/verify/`). L428 is open; the divergent-side composition is
a mathematical obligation.

**Next:**

1. Attack gap g1 — the demand rate law at its stated bar — through the
   sparse-recurrence extension of L579 (its named growth-control obstruction)
   or the adaptive-coset anti-correlation posed on the `g ≡ 1` face (coprime
   consecutive mantissas, depths growing); either would establish the rate
   law on its branch.
2. Close the recycling funnel's composition, starting at its
   fiber-threading residual; L579's sparse-recurrence complement is the
   shared frontier with gap g1.

## Research

Approaches and exploratory work concerning L527 are collected in
[[research/spine_potential/g1_tower_kill_l527/_index|its research collection]].
