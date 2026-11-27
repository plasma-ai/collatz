---
name: theory/g0_cycles/L2173_sharp_row_propagation
desc: >-
  L2173: equal-exponent row differences span all coordinates after at most J transports; positive rational cycles attain this depth.
tags: []
sources: []
id: L2173
statement: >-
  Let e_0,...,e_(K-1) be positive integers, E their sum, J their number of
  distinct values, and 3/2<E/K<2. On Q^K with cyclic coordinate vectors u_i,
  let F u_i=2^(e_i)u_(i+1), M=F-3I, H=span{u_i-u_j:e_i=e_j}, and Z=MH. Then
  span{F^t Z:0<=t<=J}=Q^K. The bound is sharp for every J>=3 on primitive
  positive unit-offset rational cycles with word 1^N,2,...,J, where N is the
  largest nonnegative integer such that 2^(N+2+...+J)>3^(N+J-1). Their
  transported ranks are min(K,N-1+t). For any hypothetical nontrivial positive
  odd integer unit-offset cycle, J(J-1)<3K/2. No incompatible integer division
  is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T19:44:25Z
---

# theory/g0_cycles/L2173_sharp_row_propagation

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2173_sharp_row_propagation/_proof|_proof]]: Complete author-recorded argument with its hypotheses and limitations.

[[theory/g0_cycles/L2173_sharp_row_propagation/evidence/_index|evidence/]]: Exact propagation ranks, a sharp rational family, and literal affine integer controls.

***

The [proof](_proof.md) uses the actual cyclic successor and an
eigenvector on the graph of consecutive exponent labels. A simple cycle
of distinct positive integer labels cannot have mean in (3/2,2).
This supplies uniform linear propagation without a bounded spread or
fixed maximum exponent.

**Standing.** The theorem and the sharp family are author-recorded,
tier 0. There is no independent review or formal proof. The rational
examples are not claimed to be nonintegral for every J.

**Arithmetic limitation.** For actual rows 3y_i+c=2^(e_i)y_(i+1),
every propagated seed is M F^t h and evaluates to c sum(F^t h).
These remain integer combinations of original rows. Full rational
rank does not force an incompatible primitive division. The
[[research/g0_cycles/shared_integer_values/arithmetic_selection|arithmetic
selection argument]] identifies the remaining denominator condition.
The forced bounded-coefficient zeros of
[[theory/g0_cycles/L2172_balanced_collision_rank/_index|L2172]] are a
different input; they are not used to prove this spanning theorem.

**Controls.** Positive unit forcing and odd y>=3 give
3<2^(E/K)<=10/3<2^(7/4), placing the target in the theorem's interval.
The spanning statement also holds for many rational and offset controls.
The integer offset-five, offset-17 and offset-59 cycles reach full rank
without an incompatible division, as does the 3x-1 cycle through 17.
The trivial cycle is at the excluded endpoint E/K=2. The 5x+1 controls
use F-5I and are checked separately, without invoking the theorem's
mean-exponent interval.

**Evidence.** Run `uv run --no-sync python wiki/theory/g0_cycles/L2173_sharp_row_propagation/evidence/main.py`.
It checks 8045 small exponent compositions, exact small control ranks
and primitive divisions, the sharp family for J=3,...,12, and modular
rank lower bounds on the literal 306-state
[[theory/g0_cycles/L2171_bounded_combination_hybrid_obstruction/_index|L2171
comparison fixture]]. Integer and rational arithmetic are used;
modular ranks are explicitly lower bounds on rational ranks. The
infinite theorem rests on the proof, not this finite coverage.

## Roadmap

Uniform linear propagation is settled at author standing. Turning it
into integer-cycle exclusion requires a new arithmetic restriction;
increasing the spanning depth alone is insufficient.
