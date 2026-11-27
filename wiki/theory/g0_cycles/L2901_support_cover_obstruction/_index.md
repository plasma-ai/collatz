---
name: theory/g0_cycles/L2901_support_cover_obstruction
desc: "An exponent support-cover condition blocks every positive synchronous shortening; nonbinary rational witnesses have unbounded minima."
tags: []
sources: []
id: L2901
statement: |
  Let e be a primitive positive exponent word of length K and total A,
  2^A>3^K, A<2K and gcd(K,A)=3, and put t=K/3.
  Assume max(e_r,e_(r+t),e_(r+2t))>=2 for every 0<=r<t.
  A positive synchronous mixture means nonnegative real coefficients c_j
  such that sum_j c_j*2^E_j(i)=2^V(i) for all i>=0, where E_j(i)
  is the source prefix of length i at j and V(i) is the prefix of a
  positive integer target word. No such mixture has a target of primitive
  period smaller than K. Repeating the source presentation or composing
  finitely many such mixtures does not evade this conclusion. There are
  infinitely many primitive nonbinary positive rational cycle words satisfying
  these hypotheses whose minima tend to infinity and whose maximum absolute
  discrepancies at both eligible proper shifts t and 2t are at least 4.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T06:06:41Z
updated: 2026-10-26T06:06:41Z
---

# theory/g0_cycles/L2901_support_cover_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2901_support_cover_obstruction/_proof|_proof]]: Complete return cone, support-cover exclusion, and an unbounded critical-slope rational family.

***

The [proof](_proof.md) first reduces every nonnegative real coefficient
solution to a finite cone by return symmetrization. It then uses a target
letter 1 to prove the obstruction. The result permits arbitrary real weights,
repeated source presentations and finite compositions of the stated operation.
It excludes no integer cycle by itself.

The unbounded rational family has a unique exponent 5, a prescribed support
cover, and discrepancies at least 4 at its eligible proper shifts. Its minimum
tends to infinity as its slope approaches log_2(3) from above. Thus neither
a larger lower-size guard nor departure from binary words repairs universal
positive-mixture coverage. An explicit affine correction lies outside this
obstruction and works on one fixture, as the
[[research/g0_cycles/changing_mass_trace/affine_repair|affine repair calculation]] shows.

**Standing.** Author-recorded proof, tier 0. This is an obstruction to a named
operation on rational cycles, not a refutation of
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]] and not a
claim that all integer-conditioned operations fail.

**Verification.** Read the proof and run `uv run --no-sync python -O wiki/research/g0_cycles/changing_mass_trace/evidence/main.py`.
The [[research/g0_cycles/changing_mass_trace/evidence/_index|shared evidence]] checks the complete (9,15)
cone, six exact dual certificates, the (918,1455) fixture, all 918 affine rows,
and the literal controls. The written argument supplies the infinite family.

## Roadmap

The scoped obstruction is complete at author standing. The
[[research/g0_cycles/changing_mass_trace/_index|cycle sketch]] needs an operation that uses full ordinary
integer closure or leaves the positive synchronous class with a separately
proved integral target and rank decrease.
