---
name: theory/models_computation/L5530_literal_rounding_residual
desc: "Congruence rounding compiled into four literal coordinates, with explicit coefficient cost and an exact integer-cycle collision guard."
tags: []
sources: []
id: L5530
statement: |
  Let w=(e_0,...,e_{K-1}) be a positive-exponent cyclic 3x+1 word
  with D=2^(sum e_i)-3^K>0, and x_i=rho_i/D its rational rotations.
  Adjoin q_s=(x_s+1)/2^k for each maximal block 1^(k-1),ell+1.
  For any coordinate a, let t>=0 be least with M=3^t>a/2, and let
  r be its unique odd representative in [1,2M) modulo M, computed
  using the full numerator and D inverse modulo M. Then z=(a-r)/M
  has magnitude less than two and has a literal integer coefficient
  vector on at most four coordinates with even coefficient sum.
  If a=x_j, the preceding t letters give M*x_(j-t)=2^E*x_j-S.
  For t>0 choose the centered inverse u of 2^E modulo M and set
  v=(1-u*2^E)/M, C=(u*S-r)/M. Then z=u*x_(j-t)+v*x_j+C;
  at t=0 use u=0,v=1,C=-r. For a=q_s replace E by E+k and
  S by S+2^E. Replacing C by any unit edge at h bounds coefficient
  mass by abs(u)+abs(v)+(3+2^e_h)*abs(C). The residual is zero
  if and only if every rotation is an integer. Otherwise L5460
  gives a nonzero odd-sum residual of magnitude less than one.
  If every rotation exceeds one, choose a maximum rotation X and
  an exponent-one unit edge: the even mass is at most 3*6^t+11,
  hence at most 3*(3*X/2)^(log_3 6)+11, and the odd mass adds at
  most five. No numerator-conductor gcd or reduced denominator
  is used. Uniform noncollision on nonterminal positive primitive
  words is equivalent to excluding nonterminal positive integer cycles.
status: proved
tier: 0
depends_on: [L5460]
created: 2026-10-26T21:06:12Z
updated: 2026-10-26T21:06:12Z
---

# theory/models_computation/L5530_literal_rounding_residual

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5530_literal_rounding_residual/_proof|_proof]]: Full-conductor rounding, backward recurrence compilation, the height bound, and equivalence of collision with an integer cycle.

***

The [proof](_proof.md) makes the cost of a conditional residual explicit.
It supplies no nonzero residual on an integer cycle: every coordinate of
such a cycle rounds to itself. Consequently the final noncollision
condition is the full cycle-exclusion problem, not a weaker intermediate
assertion.

**Dependency role.**
[[theory/models_computation/L5460_unit_shift_odd_residual/_index|L5460 converts the nonzero even residual to an odd residual with the stated additional cost]].
The construction and its coefficient bound are elementary.

**Standing.** Author-recorded proof, tier 0. No independent review or Lean
proof is claimed. The
[[research/models_computation/constructive_cycle_residuals/evidence/_index|exact calibrations]]
check the literal identities, the finite one-block range, a small complete
word cell, a large explicit witness, and the native integer controls.
They do not establish uniform noncollision. L1118 is a contextual
comparison: its qualified auxiliary completeness result also separates
construction from strictness. None of its source premises is consumed here.

## Roadmap

The stated conditional construction is proved. The
[[research/models_computation/constructive_cycle_residuals/_index|cycle-exclusion sketch]]
retains the open noncollision condition and the exact limits of the tested
repairs.
