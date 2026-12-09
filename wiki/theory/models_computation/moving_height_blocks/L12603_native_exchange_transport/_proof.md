---
name: theory/models_computation/moving_height_blocks/L12603_native_exchange_transport/_proof
desc: |
  L12603: Exact author argument with original-source scope and remaining limitations.
tags: []
sources: []
created: 2026-10-29T11:29:23Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/moving_height_blocks/L12603_native_exchange_transport/_proof

***

## Native membership and both first boundaries

For a word w with k ones, the affine identity
2^h T^h(x)=3^k x+C(w) gives its source congruence.
At each chronological bit the required parity fixes exactly one new
binary digit of x, since every multiplier is odd. Thus induction gives
a bijection between words and residues modulo 2^h. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Choosing the unique
representative in [2^h,2^(h+1)) realizes the stated original. The first
bit one selects odd originals.

For a one at i, write c_i=3^(k-1-nu_i)2^i. Exchanging it with a zero at
j changes the ranks of all intervening ones, giving

    i<j: C'=C-c_i+2 sum_(i<a<j,w_a=1)c_a+3^(k-nu_j)2^j;
    j<i: C'=C-c_i-(2/3)sum_(j<a<i,w_a=1)c_a+3^(k-1-nu_j)2^j.

Every divided summand is a multiple of 3. Recover x from C', then the
integer n_h=(3^k x+C')/2^h. If n_h is even, the first raw boundary has
t=k, A=h+v2(n_h). If it is odd, t=k+1, A=h+v2(3n_h+1).
Stripping those powers gives the actual y. Recompute the original
core guards and homogeneous H; only admitted sources become vertices.
The subsequent reveals start at the actual integer (3y+1)/2.

## Supplier sharing

For each positive-negative edge offer q_uv=D_u S_v/L_v.
Every used denominator is positive and the column sums are S_v.
The row sum at u is D_u rho_u. Multiply every entry in that row by
min(1,1/rho_u), taking multiplier one when rho_u=0.
Column sums can only decrease, and the resulting row sum is
D_u min(1,rho_u). This proves feasibility and the stated residual.

Total transferred supply is at most total negative supply. Hence
total demand minus total supply is at most residual demand. Residual
demand is nonnegative, proving the positive-part inequality.
At different reveal depths the capacities concern distinct increments;
no supplier is reused within one depth.

## Signed edge estimate

The edge measures mu and nu have row sums D_u and column sums S_v,
respectively, on nonisolated vertices. Therefore min(mu,nu) is feasible.
Use min(a,b)=(a+b-|a-b|)/2 to compute its residual as

    I+(A-B+sum|mu-nu|)/2.

Writing each absolute difference as
|sqrt(mu)-sqrt(nu)|(sqrt(mu)+sqrt(nu)), Cauchy-Schwarz bounds its
sum by sqrt((A+B-2J)(A+B+2J)). This gives the asserted expression.

## Scope and controls

The complete definitions and conditional consumers are in the
[[research/moving_height_block_potential/source_carry_phase/native_transport/_index|native transport construction]].
The flow algebra is map-independent; it supplies no arithmetic bound
for any map's native residual. Every admitted source is its own positive
integer, with its full original carry and exact guards. Two paired
sources are never treated as successive blocks of one original.
The native control cycles remain unpaid.
