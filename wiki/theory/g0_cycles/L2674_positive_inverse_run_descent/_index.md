---
name: theory/g0_cycles/L2674_positive_inverse_run_descent
desc: "Whole one-run shifts have an exact full-valuation admission test and a source-conditioned strict-maximum bound."
tags: []
sources: []
id: L2674
statement: |
  Let 3x_i+b=2^e_i*x_(i+1) be one positive odd integer cycle, with
  b>0 odd, positive exponent word e of primitive period K, K<A=sum(e)<2K,
  D=2^A-3^K>0, maximum M, and a cyclic anchor e_0>=2. Select any
  nonempty collection of maximal runs of ones. Put s_i=1 on their
  positions and zero elsewhere, h_i=-s_i, and v_i=e_i+h_(i+1)-h_i.
  Then v is a positive literal word of the same length and sum. With
  W_i=2^S_i, Y acting by cyclic forward shift with Y^K=2^A,
  B=(Y-3)^(-1), and a_i=b[B(Ws)]_i/(2W_i), its unique rational
  3x+b cycle is positive and has y_i=2^s_i*(x_i-a_i), with all a_i>0.
  It has maximum below M exactly when a_i>x_i-M/2 at each selected
  position. In particular this holds if every selected run (p,r) has
  terminal source value x_((p+r) mod K)<(3M+2b)/4. The target is an odd
  integer cycle exactly when the sum of
  q_(p,r)=2^(S_p-1)*3^(K-p-r)*(3^r-2^r) over selected runs is zero
  modulo D/gcd(D,b), with all prime powers retained. If both the
  integrality and strict-maximum conditions hold, its original primitive
  rank (primitive odd period, maximum) is strictly smaller. No nonempty
  admitted selection is asserted to exist for every source.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T14:01:42Z
---

# theory/g0_cycles/L2674_positive_inverse_run_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2674_positive_inverse_run_descent/_proof|_proof]]: The complete positive cyclic inverse gives literal run shifts, exact rank inequalities and the full scalar admission modulus.

***

**Standing.** Author-recorded proof, tier 0, with exact finite checks.
No independent review or Lean warrant is claimed. The complete argument
is in [_proof.md](_proof.md). Indices are zero-based and cyclic; S_0=0.

The rank bound uses the actual cofactor of one integer source. It applies
to runs of different lengths and allows letters larger than two outside
them. It gives neither a universal target selector nor membership in a
virtual-source coefficient ideal.

[[theory/g0_cycles/L2675_complementary_run_rank/_index|Complementary admitted shifts can both increase maximum]],
so their linear averaging identity does not replace the displayed
coordinate inequalities. The
[[research/g0_cycles/trace_integrality/joint_run_shifts/_index|joint-run construction]]
combines this rank law with full polynomial certificates at two specified
sources and states the remaining ordinary-source existence problem.
The [[research/g0_cycles/trace_integrality/joint_run_shifts/evidence/_index|exact replay contract]]
checks independent cofactor and numerator constructions, literal rows,
all finite profiles, and the named controls.

## Roadmap

The conditional theorem is complete at author standing. For an arbitrary
least ordinary source, an admitted nonempty selection in a proved rank
region, or a different source-derived descent, remains open.
