---
name: theory/models_computation/L5670_synchronized_carry_height_alternative
desc: "Carry-class conjugacy on its positive-tail domain and a sharp one-extra-digit height alternative."
tags: []
sources: []
id: L5670
statement: |
  Let w=(e_i) be a nonempty cyclic word of positive integers with
  D=2^(sum e_i)-3^K>0, rho_i=sum_(j=0)^(K-1) 3^(K-1-j)2^(e_i+...+e_(i+j-1)),
  x_i=rho_i/D, y_i=(x_i-1)/2, Y_i(t)=y_i mod 3^t in [0,3^t),
  r_i(t)=2Y_i(t)+1, z_i(t)=(y_i-Y_i(t))/3^t, and
  k_i(t)=(2^e_i r_(i+1)(t)-3r_i(t)-1)/(2*3^t).
  With Mz=(3z_i-2^e_i z_(i+1))_i and W_j=3^(K-1-j)2^(e_0+...+e_(j-1)),
  Phi(k)=sum_j W_j k_j induces Z^K/MZ^K isomorphic to Z/D, with
  Phi(Mz)=-D z_0 and 3Phi(Fk)=Phi(k)+D d_0 for the digit update
  F(k)=(k-Md)/3, d=M^(-1)k mod 3. On integer carry rows in the box
  -2<=k_i<2^e_i with (M^(-1)k)_i>-1, a zero row is reachable exactly
  when the class vanishes. For the prescribed row k_i(0)=2^(e_i-1)-2,
  this is equivalent to D dividing rho_0 and to all x_i being integers.
  If T is least with 2*3^T>max_i x_i, then min_i z_i(T+1)>=0 if and
  only if k(T)=0, equivalently all x_i are integers. T cannot replace
  T+1: the primitive word U U V U U V U, U=(1,2,2), V=(1,2,2,2),
  has T=1 and all z_i(1)>0, but a negative tail at time 2.
  For H=2*3^T and Q=3^(T+1), an integer e>=1 and odd r,s in [1,H) satisfying
  2^e s=3r+1 mod 2Q and admitting r<=x<H, s<=(3x+1)/2^e<H
  necessarily satisfy the exact integer edge 2^e s=3r+1.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:49:43Z
---

# theory/models_computation/L5670_synchronized_carry_height_alternative

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5670_synchronized_carry_height_alternative/_proof|_proof]]: Carry-class conjugacy on its positive-tail domain and a sharp one-extra-digit height alternative.

[[theory/models_computation/L5670_synchronized_carry_height_alternative/evidence/_index|evidence/]]: Exact reproducible checks for L5670.

***

The [proof](_proof.md) establishes the stated result. The
[exact checks](evidence/_index.md) have the finite scope described there.

**Standing.** Author-recorded proof and exact author checks, tier 0. No
independent examination or Lean proof is claimed. The checks do not prove
noncollision for arbitrary positive-conductor words.

## Roadmap

The stated result is established at author standing. Its role and remaining
limitations are explained in the
[[research/models_computation/constructive_cycle_residuals/whole_word_reachability|whole-word cycle-exclusion sketch, whose noncollision link remains open]].
