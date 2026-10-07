---
name: theory/g2_divergence/b2
desc: |
  The class-A statistics no-go suite: the class-A axioms and their
  Tao-grade extension, the T-minus kill, itinerary rigidity, and the
  witnesses showing that axiom-grade statistics exclude neither
  cycles nor divergence and bound no model bad set.
tags: []
sources: []
created: 2026-07-23T20:36:25Z
updated: 2026-10-07T20:19:43Z
---

# theory/g2_divergence/b2

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32_class_a_statistics/]]: L32 (class-A statistics): the class A of abstract (2,3) parity
systems -- Ax1 integer-like counting, Ax2 two-branch geometry, Ax3
itinerary equidistribution with N^(1/2) slack -- and, derived from
the axioms alone, Terras-type density-1 finite stopping time at
rate exp(-k/200) and Korec-type almost-everywhere dip below
s^0.97. Proved; map: abstract (shortcut normalization).

[[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/_index|L33_tminus_cycle_exclusion_kill/]]: L33 (T-minus cycle-exclusion kill): Lemma M -- every mixed-offset
arithmetic system of Level M (with nondegeneracy) lies in class A
with the tight no-loss form of Ax3 -- and the 3n-1 system is a
member with three disjoint cycles and an infinite non-reaching-1
set, so no consequence of Ax1-Ax3 excludes nontrivial cycles or
forces a unique attractor. Proved; map: Level-M shortcut systems;
T and T-minus are members.

[[theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|L34_ghost_ray_divergence/]]: L34 (ghost-ray divergence): the witness S* -- genuine shortcut T
plus one abstract ghost ray with sizes d_{i+1} = ceil(3 d_i / 2) --
is a class-A member with (C0, C1, C2) = (10, 1, 12) whose ghost
orbits diverge with constant itinerary 1^k. So Ax1-Ax3 and all
their consequences are consistent with a nonempty divergent set.
Robustness (d) holds with u-DEPENDENT constants only (uniformity
refuted; counterexample u = 0^7 1^12). Proved; map: shortcut T on
the N-part, abstract ghost ray.

[[theory/g2_divergence/b2/L35_periodic_itinerary_rigidity/_index|L35_periodic_itinerary_rigidity/]]: L35 (periodic itinerary rigidity): in every Level-M mixed-offset
system, an orbit with eventually periodic refined itinerary is
eventually periodic -- divergence needs an aperiodic itinerary.
Contrast: class A admits a divergent constant-itinerary ghost
(L34), so the separating input is exactly 2-adic affine
integrality, the first arithmetic entry beyond the statistical
axioms. Proved; map: Level-M shortcut systems.

[[theory/g2_divergence/b2/L433_tao_grade_axioms/_index|L433_tao_grade_axioms/]]: L433 (Tao-grade axioms): the Tao-grade extension A+ of the class-A
interface -- Ax4 (exact 3-adic phase theta : X -> Z_3, unit offset
beta) and Ax5 (joint itinerary x 3-adic-residue equidistribution at
N^(1/2) slack) -- with the derived structure: the composition and
stabilization algebra, universal offset functionals F_m^beta with
beta-scaling and non-unit collapse, Syracuse-gap totality,
log-density well-definedness, and unit support mod 3. Proved; map:
abstract (shortcut normalization).

[[theory/g2_divergence/b2/L434_tao_consumption_map/_index|L434_tao_consumption_map/]]: L434 (Tao consumption map): the object-by-object matching of Tao
2022's almost-bounded-values mechanism to the axioms Ax1-Ax5 of
L433, with the proved centerpiece T1 (the k-step odd-anchored
phase law converges in TV to the class Syracuse variable, explicit
error) and the machine-checked correction that TV to uniform does
NOT decay (>= 1/3 forever). TaoCC is NOT derived: the exact gap is
[GAP-FP] + [IMPORT-CS]. Proved; map: abstract (shortcut
normalization).

[[theory/g2_divergence/b2/L435_tao_axiom_compliance/_index|L435_tao_axiom_compliance/]]: L435 (Tao-axiom compliance): the per-member verdict table for the
Tao-grade axioms Ax4/Ax5 of L433 -- genuine T, T_minus, and every
j = 1 Level-M member with offset prime to 3 satisfy both as
THEOREMS with tight constants (CRT); T_3 provably admits NO unit
phase; j >= 2 mixed offsets fail Ax4 (two instances killed
unconditionally per L436), with the all-unit-menu relaxation Ax4^M
a theorem and [GAP-J2b] open; S* and S_W comply in full, the ghost
concentrating in one box per depth. Proved.

[[theory/g2_divergence/b2/L436_forced_phase_procedure/_index|L436_forced_phase_procedure/]]: L436 (forced-phase procedure): a sound decision procedure for Ax4
compliance of Level-M members -- cycles pin the 3-adic phase,
backward trees propagate it with no freedom, and a single genuine
odd edge with v3(2 q(z) - 1) <= 0 refutes Ax4 for every (theta,
beta) simultaneously -- run to completion on the two j = 2
mixed-offset instances (1,5) and (1,7): NEITHER admits any Ax4
phase, by unconditional finite certificates. Proved; map: Level-M
abstract members.

[[theory/g2_divergence/b2/L437_tao_grade_boundary/_index|L437_tao_grade_boundary/]]: L437 (Tao-grade boundary, cluster capstone): S* satisfies the full
Ax1-Ax5 set AND the Tao conclusion TaoCC itself, so Tao-grade
inputs -- axioms plus conclusion -- cannot exclude ghost-ray
divergence (general ray-absorption lemma); S_W and every S_W(m)
reach the same full grade, so no density bound on the model bad
set is forced. Kill: Tight(h, K) counting with h = o(log N)
excludes periodic-itinerary divergence -- finer input than
Tao's argument consumes. Proved; map: model members.

[[theory/g2_divergence/b2/L49_two_track_witness/_index|L49_two_track_witness/]]: L49 (two-track witness): explicit class-A members built by
conjugating two copies of the genuine shortcut map onto a
partition of Z+ -- S_W at (1, 4, 2) with bad-set lower density
>= 1/5 and uniform O(1) itinerary discrepancy, the Ax-P variant
S_W' at (1, 6, 8), and the family S_W(m) at (1, 11m, 2) with
lower density >= 1 - 1/(2m). Meta-corollary: Ax1-Ax3 (+Ax-P)
prove NO nontrivial density bound on the bad set. Proved; map:
model members of class A (shortcut-form; kind-3 bad sets).

***

The b2 family works the statistical face of divergence and fences
it: the class-A axioms yield Terras- and Korec-type statistics
(L32); the T-minus kill (L33) shows the statistical channel is
sign-blind, since the 3n-1 system is a member, so those statistics
cannot exclude nontrivial cycles; periodic-itinerary rigidity (L35)
holds in every Level-M member but fails in class A, so its
separating input is 2-adic affine integrality, not statistics; and
the witnesses (L34, L49) with the Tao-grade extension (L433-L437)
show that no consequence of Ax1-Ax5, nor TaoCC itself, excludes
ghost-ray divergence or bounds the density of the model bad set.
Strictly finer per-box counting, Tight(h, K) with h = o(log N),
excludes periodic-itinerary divergence (L437).
