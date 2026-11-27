---
name: theory/g1_tower/L3581_canonical_record_window
desc: Exact canonical pullback windows at one original bank, eventual loss of raw positive records, and automatic distinctness of cofinal survivors.
tags: []
sources: []
id: L3581
statement: |
  Fix kappa>0. Let M,M' be positive odd integers and 2^K M'=3^D M+A with A>0 and nonnegative
  integer K,D. Write c_M(E,L) for the least positive residue of 2^L-3^E M modulo
  2^(L+1), L>=1. The canonical pullback of all local queries (a,k), a>=0,k>=1,
  is exactly the original table window E>=D,L>=K+1, via E=D+a,L=K+k and
  c_M(E,L)=(3^a A+2^K c_M'(a,k)) mod 2^(L+1). For positive-toll composed
  prefixes with first odd exponent d_1 and toll A_1, every raw positive pullback
  C has L-log2(C)-kappa*E<=log2(1+3^d_1*M/A_1)-kappa*E. Thus raw strong records
  eventually vanish as D grows, whereas canonicalization gains exactly
  log2(C/c_M(E,L)). Cofinal canonical strong survivors, if they existed, would
  be automatically distinct. A strong record has L-log2(c)-kappa*E>1.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T16:38:53Z
updated: 2026-10-26T16:47:02Z
---

# theory/g1_tower/L3581_canonical_record_window

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3581_canonical_record_window/_proof|_proof]]: Canonical residue identity, its inverse, and the positive-toll cutoff.

***

**Standing.** Author-recorded, tier 0. The [argument](_proof.md) has not
been independently reviewed or formally verified. Its source premises and
scope are stated explicitly. This is not a proof of L527.

**How to verify.** Read the proof and run the
[[research/spine_potential/g1_tower_kill_l527/finite_boundaries/evidence/_index|shared finite evidence at its declared scope]].
Finite computations do not establish the all-parameter claims.

## Roadmap

The stated proposition is proved at author standing. The
[[research/spine_potential/g1_tower_kill_l527/finite_boundaries/_index|whole-target supplier sketch]] still needs an arithmetic
estimate on one original positive integer H1 orbit. No cofinal H1 supplier
or strictly weaker keystone follows from this proposition.
