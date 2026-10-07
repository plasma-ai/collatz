---
name: theory/g2_divergence/b2/L35_periodic_itinerary_rigidity
desc: |
  L35 (periodic itinerary rigidity): in every Level-M mixed-offset
  system, an orbit with eventually periodic refined itinerary is
  eventually periodic -- divergence needs an aperiodic itinerary.
  Contrast: class A admits a divergent constant-itinerary ghost
  (L34), so the separating input is exactly 2-adic affine
  integrality, the first arithmetic entry beyond the statistical
  axioms. Proved; map: Level-M shortcut systems.
tags: []
sources:
  - https://arxiv.org/pdf/math/0309224
id: L35
statement: |
  Let T_b be a Level-M system with modulus 2^j (j >= 1) and odd
  offsets b(r), as defined on L33 (only well-definedness (WD) is
  required; the nondegeneracy hypothesis (Nd) is NOT needed here).
  For n in N call rho_m(n) := T_b^m(n) mod 2^j (m = 0, 1, 2, ...)
  the refined itinerary of n; for j = 1 this is exactly the parity
  itinerary. Then: (i) if rho_m(n) is eventually periodic, the
  orbit (T_b^m(n))_m is eventually periodic (in particular bounded,
  and it enters a cycle). (ii) (Divergence needs aperiodicity.) A
  divergent T_b-orbit (T_b^m(n) -> infinity) has aperiodic refined
  itinerary; for j = 1 systems -- including the genuine shortcut
  Collatz map and the 3n-1 system -- a divergent orbit must have an
  aperiodic parity sequence. (iii) (The boundary.) The property
  "some divergent orbit has eventually periodic itinerary" is
  SATISFIABLE in class A (witness: the ghost-ray member of L34,
  whose divergent ghost has constant itinerary 1^infinity) but
  UNSATISFIABLE in every Level-M member. Since every Level-M member
  with (Nd) -- automatic for j = 1 -- lies in A (Lemma M, L33) and
  carries the derived statistics of L32, the separating input is
  not statistical: what (i)'s proof uses, and all it uses, is that
  orbit values are integers, the branch maps are affine with odd
  multiplier 3 and odd additive offsets, and every step divides
  exactly by 2 -- the package 2-adic affine integrality. [map:
  Level-M mixed-offset systems in shortcut normalization; the
  class-A contrast member is abstract]
status: proved
tier: 0
depends_on:
  - L32
  - L33
  - L34
created: 2026-07-23T21:00:00Z
updated: 2026-10-07T22:39:57Z
---

# theory/g2_divergence/b2/L35_periodic_itinerary_rigidity

[[theory/g2_divergence/b2/_index|..]]

[[theory/g2_divergence/b2/L35_periodic_itinerary_rigidity/_proof|_proof]]: Proof of L35: a repeated refined-itinerary block composes to one
fixed affine map (3^a x + R)/2^p; the case 3^a < 2^p contracts to
a bounded (hence eventually periodic) orbit, the case 3^a > 2^p
is killed by the 2-adic valuation dropping by p per block unless
the orbit sits at the odd-denominator fixed point, and
3^a = 2^p is impossible by parity.

[[theory/g2_divergence/b2/L35_periodic_itinerary_rigidity/evidence/_index|evidence/]]: Machine evidence for L35: block affine composition checked along
every realized word on three Level-M systems, the 3^a = 2^p
parity exclusion, the exact per-block v2-drop at a rigidity
fixed point, recovery of all known short cycles of T and T_minus
from periodic words, and a 3118-orbit escape hunt on all three
systems.

***

**Significance.** This claim locates the exact boundary between what
the class-A axioms see and what arithmetic supplies: inside Level M,
periodic-itinerary divergence is impossible; inside class A at large,
it is realized (the ghost ray of L34). The separating resource is named
precisely in (iii) -- 2-adic affine integrality -- and that naming is
the claim's constraint-atlas entry: any no-divergence proof for the
genuine map must consume at least the arithmetic that makes
periodic-itinerary divergence impossible, because Terras/Korec-grade
statistics demonstrably do not (they hold across class A by
[[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]], ghost included).
The rigidity mechanism itself -- the 2-adic valuation drop along a
repeated affine block -- is the template for every "itinerary forces
orbit" argument in the area.

**What the proof consumes.** Parts (i)/(ii) use only the Level-M
definitions of [[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/_index|L33]]
(with (WD) alone -- no nondegeneracy): a repeated block of the refined
itinerary composes to one fixed affine map F(x) = (3^a x + R)/2^p, and
the dichotomy 3^a < 2^p (contraction to a bounded orbit) versus
3^a > 2^p (2-adic rigidity: v2(y_t - c) would drop by p per block,
impossible for integers unless the orbit sits at the fixed point)
closes both cases; 3^a = 2^p is impossible by parity. Part (iii)
additionally consumes the ghost-ray witness of
[[theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|L34]] and L32's
statistics -- it is the
contrast statement, not new dynamics.

**Context and novelty scope.** For the genuine 3n+1 map alone, (ii) is
classical in substance: it is the integer shadow of the standard 2-adic
conjugacy fact that periodic parity sequences correspond to rational
2-adic points, and the cycles-from-periodic-words telescoping is the
standard cycle-equation algebra. The contribution here is the
packaging: (a) uniformity over ALL Level-M systems -- any modulus, any
odd offsets, no nondegeneracy -- proved from scratch with no imported
conjugacy theory; and (b) the contrast corollary (iii) against the
class-A witness, which turns folklore into a precise boundary
statement.

**Honesty.** (ii) says divergent orbits have aperiodic itineraries; it
does NOT say aperiodic-itinerary divergence is impossible in Level M.
Whether ANY Level-M system has a provably divergent orbit is open --
the door `doors/q1_level_m_divergent_orbit/` -- and by (iii) any such
construction must be aperiodic by design. Likewise nothing here bounds
the density of the bad set inside Level M; that sign-sensitive open
question is the door `doors/q5_level_m_density_bad_set/`. No claim
about the charter map C is made; everything is shortcut-form, and any
load-bearing use by another convention should restate and reprove in
its own terms.

**How to verify.** [_proof.md](_proof.md) is the complete argument.
`evidence/main.py` exercises the machinery: block-composition identity
F = (3^a x + R)/2^p checked against direct iteration on all three test
systems, the exact v2-drop per block at a rigidity-case fixed point,
recovery of every short cycle of T and T_minus from periodic words via
the fixed-point formula (with the case dichotomy classified), and an
escape hunt -- thousands of orbits on both signs and a mixed j = 2
system all stabilize, no divergent orbit with eventually periodic
itinerary exists in the tested range.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L35 as the rigidity boundary of its statistics no-go: 2-adic affine
integrality named as the input separating Level M from the class-A
ghost]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md). The two open
doors (Q1, Q5) are the claim's live frontier: Q5 is sign-sensitive by
design, and a no on Q1 must consume 2-adic affine integrality or more,
by (iii). The claim is recorded by its author (tier 0). This card
describes a fresh-context refutation review -- the filed (i)/(ii)/(iii)
audited as a faithful expansion of the row of record (the satisfiability
phrasing MORE careful than the row's compression; the historic
dependency repair carried in depends_on), all four proof steps
re-derived as a hostile reviewer (the block composition F(x) = (3^a x +
R)/2^p with integer R and denominator exactly 2^p; the contraction
case's limsup bound plus bounded-integer-orbit pigeonhole; the rigidity
case's 2-adic kill -- D = 3^a - 2^p odd, the orbit forced onto c = -R/D
which is then a positive integer; the parity exclusion of 3^a = 2^p
including a = 0), part (iii)'s consumption of L34(b)/Lemma M/L32 checked
legitimate and acyclic, both evidence modes green with the implicit
negative controls reviewed, and two original attacks on the untested
region (a fresh adversarial j = 3 system with mixed odd offsets (5, -1,
7, 3): 625 realized rigidity-case blocks with zero violations of the
2-adic dwell bound, and an independent escape hunt on the fresh system,
all orbits n <= 3000 entering cycles) -- that failed to refute the
claim; a follow-up pass confirmed the evidence's teeth by mutation (a
composition-accumulator mutant with the wrong 2-power in R exits nonzero
against direct iteration). No precision findings of substance. No record
of that review (revision, scope, verdict, grade) is retained under
`evidence/verify/`, so it confers no tier.

## Roadmap

The delivered rigidity dichotomy, the named boundary, and the described
scrutiny are folded into the standing prose. The verification record
and the doors:

- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader. The review
  described in Standing has none.
- [ ] Q1: does any Level-M system have a provably divergent orbit (necessarily
  aperiodic-itinerary)? --
  [[research/g2_divergence/b2/periodic_itinerary_rigidity_l35/doors/q1_level_m_divergent_orbit/_index|q1_level_m_divergent_orbit]].
- [ ] Q5: does any Level-M system have a provably positive-density bad set? --
  [[research/g2_divergence/b2/periodic_itinerary_rigidity_l35/doors/q5_level_m_density_bad_set/_index|q5_level_m_density_bad_set]].

**Next:**

1. Push Q1 -- either direction pays: a divergent construction is a
   statistics-compatible arithmetic divergence model; a provable no
   for an offset family is a no-divergence mechanism beyond
   statistics and a template against the genuine map.
2. Push Q5 via its sign-sensitivity: any "Level M implies d(B) = 0"
   attempt must consume the +1 offset, since it fails for b = -1 if
   the 3n-1 density conjecture is right.

## Research

Approaches and exploratory work concerning L35 are collected in
[[research/g2_divergence/b2/periodic_itinerary_rigidity_l35/_index|its research collection]].
