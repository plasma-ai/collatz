---
name: theory/g1_tower/L3160_repeated_reset_compression
desc: |
  A fixed-term arithmetic bound after exact repeated-reset compression,
  with a sufficient depth-concentration criterion and its precise scope.
tags: []
sources: []
id: L3160
statement: |
  For the shortcut 3x+1 map, consider an actual finite chain with one even
  step between successive maximal odd runs. At an odd-run exit write
  Y=3^d m, with m a positive odd integer. Each destination depth e sends
  Y to (3^e/2^(e+1))(Y+1). Suppose Y>72 and the destination-depth word is
  u_1^L_1 ... u_q^L_q, where each u_h is a nonempty finite word of depths
  at least 2 and each L_h is a positive integer. Write D_h for the sum of
  the depths in u_h, l_h for its length, D=sum_h L_h D_h,
  K=sum_h L_h(D_h+l_h), and S=sum_h D_h. Put alpha=log2(3).
  For every integer q>=1 and epsilon>0 there is C(q,epsilon), independent
  of the blocks, repetitions and actual integer chain, such that
  K <= (1+epsilon)log2 Y + epsilon*alpha*D
       +(q+1+epsilon)*alpha*S+C(q,epsilon).
  Consequently an infinite one-even-gap depth tape, eventually with all
  depths at least 2, has no positive-integer realizer if cofinally many
  prefixes have terminal segments whose start indices tend to infinity,
  each described by at most q repeated blocks for one fixed q, with total depth
  F_n, base-description depth S_n, and cumulative prefix depth H_n,
  satisfying liminf F_n/H_n > (alpha-1)/alpha and S_n/H_n -> 0.
  In particular the depth tape repeating each d=2,3,... exactly
  ceil(b^d) times has no positive-integer realizer for every fixed real b>1.
  The arithmetic premise is Evertse (1984), Theorem 2, in the fixed-term
  specialization recorded in L1452. No estimate of C as q grows is asserted.
status: proved
tier: 0
depends_on: [L1452]
created: 2026-10-26T05:32:07Z
updated: 2026-10-26T05:37:46Z
---

# theory/g1_tower/L3160_repeated_reset_compression

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3160_repeated_reset_compression/_proof|_proof]]: Exact affine compression, nondegenerate signed sums, and the
fixed-term arithmetic argument with one fixed integer.

[[theory/g1_tower/L3160_repeated_reset_compression/evidence/_index|evidence/]]: Exact affine compression, signed subsums, finite realizers,
repeated-block roots, and control-map diagnostics.

***

**Standing.** Author-recorded, tier 0, conditional on the published
fixed-term arithmetic premise. The complete [proof](_proof.md) and
[finite exact evidence](evidence/_index.md) have no independent review or
formal-verification warrant. The finite evidence checks algebra and controls;
it does not prove Evertse's theorem or the asymptotic deductions.

**Dependency role.** [[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452 supplies the fixed-term specialization of Evertse's inequality]]
for nondegenerate integral sums with arbitrary outside-prime coefficients.
Its published source proof is not rederived here. The specialization is the
one on page 228, display (14), of Evertse (1984); the source read standing
is inherited through L1452.

**Conventions.** Blocks are words of destination depths, not starting depths.
A power u^L repeats the entire finite word L times. Repetitions are exact.
The initial Y is the exit coordinate x+1, and is three to the run depth
times its bank. All coordinates in a finite application come from the same
actual integer orbit. In the infinite conclusion one fixed initial integer
is essential; independently chosen finite-prefix realizers do not suffice.
Discarding a finite initial segment does not affect the criterion.

**Scope.** The bound admits nonmonotone base words. It does not require H1
and is used only as a class exclusion within that problem. It asserts neither
one-even-gap structure nor compressibility for every H1 tape. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/repeated_reset_compression|whole-target sketch and its failed occurrence supplier]]
explain the remaining distance to L527.

[[theory/g1_tower/L3161_contiguous_grouping_obstruction/_index|L3161 blocks a contiguous-regrouping repair on the three-phase tape]]
even after exact denominator cancellation and primitive normalization.
This does not exclude other signed transformations or moving-start estimates.

## Roadmap

The stated fixed-term theorem and sufficient criterion are closed at author
standing. Arbitrary H1 coverage and an actual-integer growing-term estimate
remain open.
