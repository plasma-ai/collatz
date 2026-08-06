---
name: spine_potential/L527_g1_tower_kill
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
  divergent orbit does every depth bound V admit an index K past
  which every pd time k >= K has v2(T^k(n)+1) > V. [map: T]
status: open
lean: Collatz.L527.statement
depends_on: [L529]
created: 2026-07-23T20:35:00Z
updated: 2026-07-29T18:00:07Z
---

# spine_potential/L527_g1_tower_kill

[[spine_potential/_index|..]]

[[spine_potential/L527_g1_tower_kill/doors/_index|doors/]]: The tower front's
ranked ways in: the break-ledger rate law (the area's named missing object --
the divergent-side demand a cascade cannot pay) and the recycling funnel (the
composed no-bounded-recycling law with its fiber-threading residual).

[[spine_potential/L527_g1_tower_kill/leads/_index|leads/]]: The kill shell's lead folder: durable graded observations on the
tower horn — the cut-criterion wall (type-(19) two-completion cut
criteria are unsatisfiable on positive orbits; their reach is the
density-deficient regime the corpus already excludes). Tier-0 by
construction; one directory per idea.

[[spine_potential/L527_g1_tower_kill/routes/_index|routes/]]: Routes of L527: the anchor-clearance reduction -- H1 restated
exactly on the anchor stream L379's THEOREM U governs, with the
pd predicate positional and the clearance carrying a one-block
recursion, so the rank-1 rate law and the hop identity share one
coordinate system -- and the record-financing map, the numbered
path from held rows to the kill with its gap narrowed to one
induced hop (the first-attainer financing law, split into lower
and upper laws).

***

**Significance.** The G1 front of the campaign: divergence, if it happens
at all, must realize one of two classically exhaustive shapes along its
pd checkpoints -- depths tending to infinity (H1, the cascade/tower
shape) or a bounded-depth subsequence (H2, the top-density shape). This
claim kills the tower shape; its partner
[[spine_potential/L528_g2_prime_top_density_kill/_index|L528]] kills the
other. The horns partition classically -- H1 is literally not-H2, a pure
quantifier fact kernel-proved as `Collatz.L527.h1_iff_not_h2` -- so the
two kills jointly cover divergence
([[spine_potential/L529_no_divergent_orbit/_index|L529]]), which is how
they enter the [[spine_potential/L315_reaching_one_iff_kills/_index|L315]]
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
([[g1_tower/L601_tape_infinitude_form/_index|L601]]'s card note carries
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
[[g1_tower/_index|g1_tower area chapter]] -- the tower-descent corpus
this shell names as its target.

**Area frame.** [[spine_potential/_index|The spine_potential chapter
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
  [[spine_potential/L527_g1_tower_kill/doors/kesten_timetable_discrepancy/_index|kesten_timetable_discrepancy]].
- [x] The reduction realized as a claim of record: the
  [[spine_potential/L527_g1_tower_kill/routes/anchor_clearance_reduction/_index|anchor_clearance_reduction]]
  route's content is minted as
  [[g1_tower/L577_anchor_clearance_reduction/_index|L577]] (tier read live) —
  H1 iff the clearance tends to infinity along pd anchors; the rank-1 door's
  demand law is stated on the clearance, never the depths.
- [x] The financing price board and the first demand fragment are claims:
  [[g1_tower/L578_clearance_financing_cap/_index|L578]] (the even-step budget
  `E < (3/5)(log2 x_e + 1)` is the door bar's currency) and
  [[g1_tower/L579_bounded_recycling_exclusion/_index|L579]] (the
  bounded-recycling exclusion, fence-free; the rank-1 door's fragment F-1).
- [ ] Map of record:
  [[spine_potential/L527_g1_tower_kill/routes/clearance_rate_path/_index|clearance_rate_path]]
  — held through the reduction, the price board, and the demand fragments;
  ordered gaps g1 (the demand rate law) and g2 (the recycling composition);
  adopts the G1 leg of L529's cross-horn live board.
- [ ]
  [[spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/_index|break_ledger_rate]]
  (rank 1): the divergent-side rate law, the g1 area's named missing object —
  bar FIXED in the door's prose (clearance currency along canonical next-pd
  witness windows, denominated in even steps and bank churn, never window
  length; mechanical H2-overlap check; three-schedule sanity harness).
- [ ]
  [[spine_potential/L527_g1_tower_kill/doors/recycling_funnel/_index|recycling_funnel]]
  (rank 2): the composed no-bounded-recycling law, open at the composition with
  the fiber-threading residual primary; L579 closes its consecutive-stretch
  corner fence-free.
- [x] Walled lane recorded:
  [[spine_potential/L527_g1_tower_kill/leads/cut_criterion_wall/_index|cut_criterion_wall]]
  — type-(19) two-completion cut criteria are unsatisfiable on positive orbits
  (the vanishing quantity is the archimedean deficit times the funding mass,
  and the `+1` forbids it); the criterion's reach is the density-deficient
  regime L63(iii) already excludes.
- [ ] Dormant backlog:
  [[spine_potential/L527_g1_tower_kill/doors/unexplored_leads_tower/_index|unexplored_leads_tower]],
  [[spine_potential/L527_g1_tower_kill/doors/unexplored_leads_collapse_class/_index|unexplored_leads_collapse_class]],
  [[spine_potential/L527_g1_tower_kill/doors/unexplored_leads_realization/_index|unexplored_leads_realization]].

**Next:**

1. Prosecute the map's gap g1 — the demand rate law against the door's fixed
   bar: the sparse-recurrence extension of L579 (its named growth-control
   obstruction), or the adaptive-coset anti-correlation posed on the
   `g ≡ 1` face (coprime consecutive mantissas, depths growing).
2. The pooled verify pass on the held prefix (L577, L578, L579, the
   repaired L428 — staged at the commission's trigger).
3. Close the recycling funnel's composition, starting at its
   fiber-threading residual; L579's sparse-recurrence complement is the
   shared frontier with gap g1.
