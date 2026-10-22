---
name: research/g2_divergence/b2
desc: |
  The b2 family, the statistical stratum of the bad set B: orbit
  statistics -- the class-A axioms, the T-minus cycle-exclusion kill,
  periodic-itinerary rigidity, the ghost-ray divergence, the two-track
  witness, the forced-phase procedure -- and the Tao consumption map,
  axiom compliance, and grade boundary locating what almost-all results
  consume. Obstruction: class-A statistics (Ax1-Ax3) are sign-blind,
  and no input up to Tao grade (Ax1-Ax5 with Tao's conclusion) bounds B.
tags: []
sources: []
created: 2026-09-04T00:00:00Z
updated: 2026-10-19T01:01:25Z
---

# research/g2_divergence/b2

[[research/g2_divergence/_index|..]]

[[research/g2_divergence/b2/class_a_statistics_l32/_index|class_a_statistics_l32/]]: Attacks on and refinements of L32, deriving Terras-type stopping (rate
exp(-k/200)) and Korec-type dips (theta = 0.97) for every (2,3) parity
system from Ax1-Ax3 alone. The walled door spent Ax3's full C2 N^(1/2)
slack on heavy itinerary words; the proof's own counting kills it
(o(N) at fixed depth, O(N^0.85) at the proof's depth k* ~ 0.35 log2 N,
inside Ax3's depth cap k <= (1/2) log2 N). The dormant door would
sharpen the rate toward the binomial rate D(11/20 || 1/2) and lower
the dip exponent toward ~0.896 under Ax3's depth cap, short of the
Korec exponent log 3 / log 4; no consumer needs it.

[[research/g2_divergence/b2/forced_phase_procedure_l436/_index|forced_phase_procedure_l436/]]: L436's forced-phase procedure leaves open which mixed-offset Level-M
systems admit any Ax4 phase (theta, beta). The procedure forces
theta = beta q with one rational q per backward-tree point of a cycle
and rules out every phase whenever some genuine odd edge has
2q(z) - 1 != 0 with v3(2q(z) - 1) <= 0; the j = 2 menus (1, 5), a
Level-M member, and (1, 7), which fails (Nd), admit none, and
conjecturally no mixed-offset system does. The door names three
missing pieces: an infinite-tree escape argument, non-anchor cycles,
and cycle-free components.

[[research/g2_divergence/b2/ghost_ray_divergence_l34/_index|ghost_ray_divergence_l34/]]: Repair history and scope of L34's no-go: a divergent ghost ray
adjoined to the shortcut map inside class A, so Ax1-Ax3 cannot exclude
divergence. One door records why part (d) is u-dependent: u = 0^7 1^12
puts 3,689 ray points below 10^4 against a uniform allowance of 1,000,
the constant p / log(3^a 2^(-p)) being unbounded as the expansion
ratio nears 1. The other asks which stronger axiom grade kills the
ghost: it survives the Tao-grade extension and dies at the
backward-tree grade.

[[research/g2_divergence/b2/periodic_itinerary_rigidity_l35/_index|periodic_itinerary_rigidity_l35/]]: Two open questions left by L35's rigidity theorem (divergence in a
Level-M system needs an aperiodic refined itinerary): whether any
Level-M mixed-offset system has a provably divergent orbit, and
whether any has a provably positive-density bad set. Both are open in
both directions; the density question is sign-sensitive, since a proof
for the +1 offset must fail for the 3n-1 system if its density
conjecture is right.

[[research/g2_divergence/b2/tao_axiom_compliance_l435/_index|tao_axiom_compliance_l435/]]: One open gap left by L435's compliance verdicts: character-sum decay
for the inhomogeneous offset-word functionals that replace F_m^beta
under the all-unit-menu relaxation Ax4^M ([GAP-J2b]). The cited decay
result covers constant offsets only, so decay for offset words
selected by the 2-adic co-itinerary is unproved; closing it would
extend Tao's mechanism to mixed-offset Level-M systems.

[[research/g2_divergence/b2/tao_consumption_map_l434/_index|tao_consumption_map_l434/]]: The two gaps between Ax1-Ax5 and Tao's conclusion left open by L434's
consumption map: the first-passage/restart implication ([GAP-FP]),
with no class-level proof, and the character-sum decay import
([IMPORT-CS]), whose source quantifiers are pinned at Tao's
Proposition 1.17 in arXiv v7 while the class identification
and beta transfer remain open. Two literature leads bear on the
import: that Proposition 1.17 pin, which carries no digit-block
hypothesis, and Wegner's constant-offset 3x+k relation, checked on
its card as exact at distribution level with no character-sum form
or rate.

[[research/g2_divergence/b2/tao_grade_boundary_l437/_index|tao_grade_boundary_l437/]]: The remainder of L437's boundary: does the O(1)-slack tight counting
class admit any divergent member at all? Neither kill lemma covers its
two faces -- an aperiodic-itinerary divergent family spreading its
log-excess across many depth-k words, and periodic-itinerary
divergence inside a non-split O(1)-tight member at Ax5-supplied depth
k <= (1/2) log2 N. No construction or impossibility argument is on
record for either face.

[[research/g2_divergence/b2/tminus_cycle_exclusion_kill_l33/_index|tminus_cycle_exclusion_kill_l33/]]: The one recorded attack on L33's Lemma M, and why it is walled:
hunting a word-count failure at depths or levels beyond the
machine-checked range (large k, j >= 2 with exotic offset tables,
offset tables failing (Nd)). The 2^j count is an induction uniform in
k and j whose only hypothesis is nondegeneracy (Nd), and the
degenerate j = 2 control (offsets b(1) = 1, b(3) = 3, whose odd-branch
images collide mod 4) breaks exactly where (Nd) fails, so the
hypothesis is sharp rather than slack.

[[research/g2_divergence/b2/two_track_witness_l49/_index|two_track_witness_l49/]]: What remains of the uniform-O(1) discrepancy boundary after L49: does
the subclass with |count(w, N) - N 2^(-k)| <= C2 for all N, k, w admit
a divergent member with aperiodic itinerary? The positive-density
component is settled (fat bad sets exist at C2 = 2), L34's ghost ray
costs Theta(log N) discrepancy so it does not enter, and
periodic-itinerary divergence is excluded under o(log N)-tight
counting; the aperiodic divergent case has neither construction nor
impossibility argument.

***

The b2 family is the statistical stratum of the bad set: orbit statistics, the
class-A axioms and the Tao consumption map locating what almost-all results
consume. Its standing obstruction is that class-A statistics are sign-blind and
that no input up to Tao grade, Tao's conclusion included, bounds the bad set;
the live work is the grade boundary of what such inputs can feed.
