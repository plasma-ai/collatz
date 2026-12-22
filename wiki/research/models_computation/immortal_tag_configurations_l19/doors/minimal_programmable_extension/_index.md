---
name: research/models_computation/immortal_tag_configurations_l19/doors/minimal_programmable_extension
desc: |
  Open door: the exact boundary between the 3n+1 instance and the
  Conway-programmable generalized family. What is the smallest
  extension of the exact Syracuse map that Conway-style constructions
  can program, and what obstruction separates the extensions below
  it? Bar (a): the object posed with both sides exact -- smallest
  programmed extension, obstruction below, first probe green. Bar
  (b): honest closure -- the published boundary shown already tight
  against every extension axis the pose names.
tags: []
sources: []
status: open
created: 2026-07-30T03:20:00Z
updated: 2026-12-17T20:40:35Z
---

# research/models_computation/immortal_tag_configurations_l19/doors/minimal_programmable_extension

[[research/models_computation/immortal_tag_configurations_l19/doors/_index|..]]

***

**The question.** The generalized Collatz family is Conway-programmable
(register-machine simulation, Conway 1972; \(\Pi^0_2\)-completeness,
Kurtz--Simon 2007), while the exact \(3n+1\) instance sits below every known
construction -- this claim's tag costume (L17/L19) simulates the instance, but
no known construction programs anything through the instance. Pose the boundary itself as the object: what is
the SMALLEST extension of the exact \(3n+1\)/Syracuse map -- extra affine
branches, moduli, register couplings, the extension axes enumerated with the
resource each spends -- that Conway-style constructions CAN program, and what
exact obstruction separates the extensions below it?

**The bar.** Two ways to close, and only these two.

- **(a)** The minimal-gap object posed with both sides exact, filed per anatomy
  on this ladder: a smallest-known extension programmed (an explicit
  construction, machine-checkable at toy scale), and an impossibility or
  obstruction statement for the extensions below it -- the mechanism named; the
  bridge obligation itemized (what any "the instance is hard because the family
  is" transfer would need -- the gap is exactly what blocks it); the first probe
  run and green in exact arithmetic, evidence per the corpus contract
  (`evidence/main.py`, exit 0 = green).
- **(b)** Honest closure: the published boundary (Conway 1972, Kurtz--Simon
  2007, De Mol 2008, the small-machine simulations) shown already tight against
  every extension axis the pose names, filed as an obstruction record with its
  anchors cited.

Either is a full-strength outcome. A survey alone, or a re-derivation of a
published construction, is neither.

**Status: open.** The lead
[[research/models_computation/immortal_tag_configurations_l19/leads/minimal_gap_object/_index|minimal_gap_object]]
carries the first pass at bar (a): the axis card, the itemized bridge, a green
first probe, and three fences. An independent verifier ruled it refuted as
originally stated (ruling of 2026-07-30); the lead is a tier-0 candidate
repair.

[[theory/models_computation/L14001_small_universal_maps/_index|L14001]] now supplies the construction
below 396 at tier 0. A fixed total map at each of 10, 12, 14, 15, 18, 35 and 36 has
c.e.-complete reachability of 1. Stopping before the reset gives
universal computation with output decoding. At 10 both decision
questions stay undecidable on [[theory/models_computation/L14001_small_universal_maps/derivation/reset10/powers|powers of 2 and powers of 5]]
separately. At 12 one map
works on [[theory/models_computation/L14001_small_universal_maps/derivation/reset12/powers|powers of 2 and powers of 3]] for the two
decision questions. The
[[theory/models_computation/L14001_small_universal_maps/derivation/reset14/_index|reset at 14]] uses a rotating binary program and one
transfer loop. Both this map and the
[[theory/models_computation/L14001_small_universal_maps/derivation/reset15/_index|reset at 15]]
strictly increase every input outside the reset class. In each case
the only cycle is 1. The
[[theory/models_computation/L14001_small_universal_maps/derivation/reach_one|reset at 18]]
shares row 15 between two controls to reserve row 1 for halting.
The modulus 36 map also works at 396 by subdividing each class
into eleven classes. At 15, 18, 22 and 28, tables with positive
slopes give co-c.e.-complete divergence. The
[[theory/models_computation/L14001_small_universal_maps/derivation/inverse_pair|cyclic map at 15]]
has infinitely many halt cycles. Exactly the powers of 15 reach 1.
In the cyclic versions at 18 the first visit to \(131\bmod162\) or \(115\bmod162\), according
to the table, exposes the output. At 22 the test is \(235\bmod242\).
These constructions use several scalar steps for one instruction.
For the full sets of seeds of the reset maps at 10, 12 and 14, the
[[theory/models_computation/L14001_small_universal_maps/derivation/reset14/separation|separation argument]] forces divisibility by 10,
6 and 14 respectively. The remaining question is which smaller extensions
are impossible when one can change the encoding freely.

Inside the lead's fixed step-exact offset discipline the below-side
obstruction is exact at tier 0: one branch prime is impossible,
modulo-\(Q\) state-label compression is precisely bisimulation reduction
with the former DEC exception closed, and the least coupled modulus
\(m=6Q\) is exactly \(6\,b(P)\), six times the simulated machine's
bisimulation class count. The door remains open outside that discipline, and
the closure is exactly as wide as its grade: at orbit-only correctness the
modulus bound is false outright (a six-configuration witness at modulus 6
against \(6b(P)=12\)), so an exact below-side one grade down must be
re-derived from scratch — and orbit-grade single-completion entry, Fence 1's
named gap, is settled **enterable at toy grade** on the lead (an explicit
modulus-3 GCF reproducing a designated finite orbit), with the
unbounded-universal orbit-grade case open. One can still ask about
\(\mathrm{GCF}(3)\) reachability and about varying the phase of a
counter encoding. The older comparison with 396 remains useful
within the restricted compiler. Ivanov's 278-state weakly universal
two-counter machine quotients to exactly 270 bisimulation classes, so this
route puts it at \(6\cdot270=1620>396\) (tier 0, conditional on the exact
floor; comparison-currency qualifier on the lead), and the residual is
two-sided at candidate-proof grade — a strict beat needs a compatible
universal machine with \(b(P)\in[6,65]\) (\(m\in[36,390]\), 66 ties), the
floor \(b(P)\ge6\) carried by the lead's five-class decidability theorem.

**Settled programmed instances leave the boundary where it was.** With
the Riemann hypothesis a theorem of
[[../library/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the
Lean proof the corpus accepts on its public verification record]], the
programmable family holds explicit settled members. The corpus's own
composition, not independently reviewed, of
[[../library/matiyasevich_2020_riemann_hypothesis_computer_science/_index|Matiyasevich's
register machine for the hypothesis]] with
[[../library/conway_1987_fractran/_index|Conway's translation of register
machines into fraction lists]] gives an unprinted partial generalized
Collatz map whose orbit from one start never halts, if that machine
implements its program;
[[research/models_computation/immortal_tag_configurations_l19/leads/hardness_frontier_register/_index|the
hardness_frontier_register]] records it with the published Turing-machine
encodings and their standing. Such a map is no extension of the exact
Syracuse map along any axis the pose names: it has no additive constant,
is undefined on every class prime to its modulus, while the instance
carries its \(+1\) on its own unit class, the odd numbers, and it is not
of relatively prime type. Its non-halting
is proved from the hypothesis through the encoded arithmetic, never from
the map. It is one fixed program, not a universal construction, so it is
no candidate for a smaller universal construction, and it decides one
orbit, not a class, so it is no decidability fence. Neither closing
condition of the door moves.

**Why this door hangs on L19.** L19 fixes the instance fence on the tag side:
the immortal configurations, and the corollary that a global termination
certificate for De Mol's system is dead and must be relativized. This door is
the same fence on the arithmetic side -- what the instance's own coefficient
tuple does and does not let a compiler spend. The area index's ISLAND-23 record
is the third face of it.
