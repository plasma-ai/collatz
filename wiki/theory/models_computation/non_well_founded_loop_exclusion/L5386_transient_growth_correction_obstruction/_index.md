---
name: theory/models_computation/non_well_founded_loop_exclusion/L5386_transient_growth_correction_obstruction
desc: "Proper rational corrections modulo three cannot turn a transient polynomial height into strict descent on positive cycles."
tags: []
sources: []
id: L5386
statement: |
  Fix an integer D>=1 and lambda>=0, and set
  V(n)=lambda*3^(-D)*n^D if 3 divides n, and V(n)=0 otherwise.
  For U in {F,T,A,B,C}, let its numeral map be
  u_U(n)=2n,2n+1,3n,3n+1,3n+2, respectively. Put
  p_U(n)=V(u_U(n))-V(n)+q_U(n). On each residue class modulo three,
  suppose each q_U agrees with a real rational function tending to zero
  at infinity and having no pole at a positive integer in that class.
  Suppose f=p_F,t=p_T,a=p_A,b=p_B,c=p_C satisfy all six carry
  inequalities, all three leading boundaries and both weak dynamic
  inequalities stated in L5384. Define H(1)=0,
  H(2n)=H(n)+p_F(n), and H(2n+1)=H(n)+p_T(n).
  Then q_F(n)=0 whenever 3 does not divide n, and H is constant
  on the positive integers not divisible by three. In particular every
  actual shortcut-Collatz step with source at least two and not divisible
  by three has zero H decrement. Every positive integer cycle avoids
  multiples of three, so this interpretation cannot supply a strict
  dynamic step on any nonterminal positive cycle.
status: proved
tier: 0
depends_on: [L5384]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:14:25Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5386_transient_growth_correction_obstruction

[[theory/models_computation/non_well_founded_loop_exclusion/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5386_transient_growth_correction_obstruction/_proof|_proof]]: Odd unit-residue comparisons force a constant correction limit and remove every cycle-visible margin.

***

The nondecaying height V has weak Collatz descent and exact auxiliary
comparisons, but it decreases only while the integer is divisible by
three. This tests a concrete repair outside the proper rational class
of [[theory/models_computation/non_well_founded_loop_exclusion/L5384_rational_prefix_height_obstruction/_index|L5384]].
Its correction may depend on the residue modulo three and may have
either sign. Arbitrarily large lambda is allowed.

The [proof](_proof.md) adapts the binary-prefix limit argument to odd
integers congruent to five modulo six, where V vanishes at both ends
of the step. It then uses the two unit residues under doubling.
The [[research/models_computation/non_well_founded_loop_exclusion/typed_prefix_heights|construction page]]
explains why this nonzero weak algebra still misses every cycle.

## Standing

Author-recorded, tier 0, with no independent review or Lean verification.
The proof uses the explicitly stated limit and normalization arguments
of L5384, not a finite solver verdict or the earlier measure, reset and
Mahler premises. Those arguments retain their author standing.

## How to verify

Check that V has zero value on both ends of the required odd steps.
Check density of their logarithmic phases, the constant limit deduction,
and positivity of the leading dyadic-tail coefficient on the two unit
residues. Finally check that every positive cycle avoids multiples of
three and that a local strict comparison would force an actual strict
H comparison through normalization.

## Roadmap

The stated author argument has no remaining gap. This is not a
classification of all nondecaying residue costs. Corrections with other
arithmetic dependence and different growing heights are outside its scope.
