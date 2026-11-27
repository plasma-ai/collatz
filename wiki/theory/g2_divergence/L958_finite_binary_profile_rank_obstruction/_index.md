---
name: theory/g2_divergence/L958_finite_binary_profile_rank_obstruction
desc: |
  Every finite binary-window profile, even with an arbitrary fixed
  low residue and arbitrary nonlinear readout, admits an expanding
  profile cycle made of actual positive depth-two segments. It cannot
  support a coercive weak bound or a strict well-founded rank.
tags: []
sources: []
id: L958
statement: |
  Fix K,s>=1. For a positive integer n, read its canonical binary word
  least significant bit first, initializing q to its first bit and
  updating q to (2q+b) mod 2^K after each later bit b. Let P_K(n)
  record that first bit, every transition count (q,b), and the final
  state. There is no real-valued function R(n)=F(P_K(n),n mod 2^s)
  with R(n) tending to plus infinity as n tends to infinity and
  R(T(n))<=R(n) for every n>=2 with v_2(n+1)<=2. There is also no
  function of the same profile and residue into a well-founded strict
  order that strictly decreases on every such step. This holds with
  no regularity, sign, dimension, or coefficient restriction on F.
  It follows by constructing a finite cycle of positive 110 segments,
  each an actual three-step orbit segment, whose endpoint profiles
  match the next input profiles after adding copies of the all-one
  window loop, with positive net loop gain. The matched integers need
  not be equal. Consequently the result is a rank-class obstruction,
  not a divergent positive orbit or a bounded-depth exclusion. It
  applies to every larger depth cap as well. [map: shortcut T]
status: proved
tier: 0
lean: Collatz.L958.claim
depends_on: [L957]
created: 2026-10-21T11:55:37Z
updated: 2026-11-05T19:35:16Z
---

# theory/g2_divergence/L958_finite_binary_profile_rank_obstruction

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L958_finite_binary_profile_rank_obstruction/_proof|_proof]]: A positive leading-prefix cycle and a finite quotient of the carry
circulation lattice produce integer flows. A common circulation
realizes them as positive words, and an all-one loop pumps their
matching profiles without inventing a Collatz orbit.

[[theory/g2_divergence/L958_finite_binary_profile_rank_obstruction/evidence/_index|evidence/]]: Positive multiplication-by-nine edge counts reconstruct a complete
depth-two profile cycle with a fixed low residue. Actual integers,
boundary guards and inserted all-one loops are replayed without a solver.

***

**Dependency role.**
[[theory/g2_divergence/L957_odd_multiplier_circulation_lattice/_index|L957
supplies finite index, integral input surjectivity and the common
positive circulation for the multiplication-by-nine carry graph]].
Its author-tier standing is inherited.

The [[theory/g2_divergence/L958_finite_binary_profile_rank_obstruction/_proof|proof]]
retains exact finite positive words throughout each actual segment.
Only a function of the specified profile identifies the end of one
segment with the start of another. This distinction is the obstruction:
the actual Collatz map does not permit that identification.

In particular, every finite maximum of signed additive binary-window
costs is covered, at any finite memory and with any finite number of
components. A binary-length baseline makes it coercive and therefore
cannot repair the obstruction. Arbitrary dependence on a fixed low
residue does not repair it either. The conditional implication in L924
remains valid; this claim rules out its coefficient premise at `B>=2`.

Order-sensitive products of word maps, quantities using unbounded
positional information, and bounds required only on a proved restricted
whole-future language lie outside the statement. A finite alphabet by
itself does not make a rank a function of these transition counts.

## Standing

Proved, tier 0: author-recorded by Plasma AI. The declaration named in
the `lean:` field, `Collatz.L958.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide). No `Fidelity.lean` pins are retained and no
independent whole-statement fidelity audit is retained, so the tier
stays as recorded (tier 0). No independent review,
positive divergent orbit, depth-two nondivergence theorem or all-depth
SAT exclusion is asserted. The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/_index|SAT
sketch]] retains the positive integer target and its remaining
order-sensitive construction.

## Roadmap

The obstruction has no remaining proof gap. The next SAT mechanism
must preserve information beyond finite window counts, or prove a
whole-future restriction excluding the profile identifications used
here. Merely increasing the window or the number of signed components
does not reopen this class.
