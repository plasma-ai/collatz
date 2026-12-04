---
name: theory/models_computation/L9916_odd_core_rank_normalization
title: "Lossless odd-core normalization of the unit rank"
desc: "A complete odd/even run reduces the full even-unit payment problem without losing existence and pays all halving edges identically."
tags: []
sources: []
id: "L9916"
statement: "For the halted shortcut 3x+1 map on positive ternary units, define E and k by the complete odd run. For odd m>1, write m+1=2^k u and E(m)=3^k u-1=2^a U(m), with u and U(m) odd, and put w(m)=k+a. Given any natural F on odd units with F(1)=0, the reserve S(1)=0 and S(2^b m)=b+F(m) pays S(n)>=S(E(n/2))+k(n/2)+1 at every even unit if and only if F(m)>=F(U(m))+w(m) at every odd unit m>1. A natural paying S of this normalized form exists whenever any natural paying even-unit S exists. Conditional on either all-input payment inequality, the odd lift and finite nonunit-exit clock give termination of every positive integer."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T00:42:45Z
---

# Lossless odd-core normalization of the unit rank

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9916_odd_core_rank_normalization/_proof|_proof]]: A complete odd/even run reduces the full even-unit payment problem without losing existence and pays all halving edges identically.

***

**Statement.** For the halted shortcut 3x+1 map on positive ternary units, define E and k by the complete odd run. For odd m>1, write m+1=2^k u and E(m)=3^k u-1=2^a U(m), with u and U(m) odd, and put w(m)=k+a. Given any natural F on odd units with F(1)=0, the reserve S(1)=0 and S(2^b m)=b+F(m) pays S(n)>=S(E(n/2))+k(n/2)+1 at every even unit if and only if F(m)>=F(U(m))+w(m) at every odd unit m>1. A natural paying S of this normalized form exists whenever any natural paying even-unit S exists. Conditional on either all-input payment inequality, the odd lift and finite nonunit-exit clock give termination of every positive integer.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and its
finite checks have not received independent examination or Lean verification.
No all-input Collatz rank is asserted.



**How to verify.** Read the proof and run, from the repository root,
`uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/joint_energies/odd_core/evidence/main.py`.
The [[research/models_computation/nonlinear_divisibility_reserves/joint_energies/odd_core/evidence/_index|evidence contract states its exact finite scope]].

## Roadmap

The stated result is closed at author standing. The
[[research/models_computation/nonlinear_divisibility_reserves/joint_energies/odd_core/_index|research sketch identifies the unpaid all-input link]].
