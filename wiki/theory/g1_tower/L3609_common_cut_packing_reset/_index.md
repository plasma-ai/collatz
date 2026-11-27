---
name: theory/g1_tower/L3609_common_cut_packing_reset
desc: One common binary cut gives a paid spatial-packing reset for every vanishing rank sequence, including nonsummable weights.
tags: []
sources: []
id: L3609
statement: |
  Use the ranked spatial resource P_(w,s,p) of L3606, with w_1=1
  and w_r nonnegative, nonincreasing and tending to zero. Suppose
  positive odd B,m,A0 satisfy 2^k*m=3^o*B+A0, k>=1, o>=0 and
  0<A0<2^k. Put b=(k-bit_length(A0)-s)_+, q=w_2 and w^+_r=w_(r+1).
  At an integer endpoint A>=0 let H_A=max(0,bit_length(3^A*A0)-k),
  S_A=sum_(r=1..A)w_(r+1), and
  Lambda_A=q*(H_A-1)_+ + 1_(H_A>0)*S_A.
  For every packing Q of m with endpoint A and unpriced shifted-rank
  value V_(w^+)(Q), there is a packing of B with endpoint A+o and
  unpriced value at least b+V_(w^+)(Q)-Lambda_A.
  Thus for beta>=log2(3) and every epsilon>0 there is a finite
  C_(w,epsilon), independent of B,m,k,o,A0, with
  P_(w,s,p)(B)>=b-p*o-C_(w,epsilon)
                     +P_(w^+,s,p+beta*q+epsilon)(m).
  If S=sum_(r>=2)w_r is finite, epsilon may be zero and C=S.
status: proved
tier: 0
depends_on: [L3606]
created: 2026-10-27T01:26:52Z
updated: 2026-10-27T01:46:26Z
---

# theory/g1_tower/L3609_common_cut_packing_reset

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3609_common_cut_packing_reset/_proof|_proof]]: Spatial disjointness pays a common lower cut once; one possible borrow per phase has a sublinear weighted count.

[[theory/g1_tower/L3609_common_cut_packing_reset/evidence/_index|evidence/]]: Exact common-cut transport tests, actual pd controls, and the finite formulas for ideal ranked birth storage.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) uses spatial
disjointness to charge the deleted low bits once. Above that common cut,
at most one selected bit is lost at each distinct multiplication phase.
Finiteness of the resources is the separate premise
[[theory/g1_tower/L3606_ranked_spatial_packing/_index|L3606]].

**Role.** This makes harmonic and other nonsummable vanishing rank weights
available to the [[research/spine_potential/g1_tower_kill_l527/gap_energy/packing_capacity|whole-L527
packing argument]] with a paid reset. For w_r=2^(1-r), beta=8/5 and
p=1/100, the high price is 81/100 and the additive charge is one.
The endpoint-dependent Lambda_A retains the free range H_A=0.
It is not a bound on the accumulated signed remainder of an H1 orbit.

**How to verify.** Check the common-cut quotient and the one-borrow-bit
argument, including repeated phases and subintervals. The
[[theory/g1_tower/L3609_common_cut_packing_reset/evidence/_index|finite evidence]]
tests positive resets with geometric, harmonic and flat-head weights,
repeated blocks, pole approximants, and the actual deep pd fixture.
The [[theory/g1_tower/_index|G1 area]] supplies the target context.

## Roadmap

The reset is closed at author standing. Producing an unbounded fixed-source
lower bound remains open. [[theory/g1_tower/L3610_ideal_ranked_birth_storage/_index|L3610]]
shows why preserving each birth as a separate interval, even without any
erasure, does not by itself meet that obligation on positional H1 data.
