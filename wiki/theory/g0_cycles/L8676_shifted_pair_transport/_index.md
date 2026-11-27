---
name: theory/g0_cycles/L8676_shifted_pair_transport
desc: "L8676: Exact shifted-pair transport forces two crossing directions at balanced shifts; every multi-lap instance is an old shift."
id: L8676
statement: >-
  Let distinct positive odd integers x_i form one closed unit cycle
  3x_i+1=2^{e_i}x_(i+1), i modulo K, with e_i>=1, E=sum e_i,
  S_0=0 and S_(i+K)=S_i+E. For 0<s<K and integer c', set
  tau_i=c'-(S_(i+s)-S_i), z_i=2^{tau_i}x_i-x_(i+s).
  Then z_i is nonzero and 3z_i+2^{tau_i}-1=2^{e_(i+s)}z_(i+1).
  A negative-to-positive crossing requires tau_i>=3 and
  z_i=-w for an odd positive integer w with 3w<2^{tau_i}-1.
  A positive-to-negative crossing has tau_i<=-3 and
  n=2^{-tau_i}z_i an odd positive integer with 3n<2^{-tau_i}-1.
  If Kc'=sE both crossing directions occur. Replacing (s,c') by
  (s+qK,c'+qE) leaves all tau_i and z_i unchanged for every integer q.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T11:35:00Z
updated: 2026-10-28T11:49:59Z
---

# theory/g0_cycles/L8676_shifted_pair_transport

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8676_shifted_pair_transport/_proof|_proof]]: Exact shifted-pair transport forces two crossing directions at balanced shifts; every multi-lap instance is an old shift.

***

The [proof](_proof.md) gives the exact scope.
The [[research/g0_cycles/shared_integer_values/cyclic_return_decoders/_index|return-decoder sketch]] explains its role in literal period descent.

**Standing.** Author-recorded, tier 0. No independent review or proof of L526
is asserted. The uniform source and decoder suppliers remain open.

## How to verify

Read the argument and run the [[research/g0_cycles/shared_integer_values/cyclic_return_decoders/evidence/_index|exact return, word and
control evidence]] from the repository root. The default command includes the
complete finite obstructions; the reduced mode does not check L8682.

## Roadmap

The stated conditional result or obstruction is complete at author standing.
The [[research/g0_cycles/shared_integer_values/cyclic_return_decoders/_index|whole-target coverage and compatibility gaps]] are separate
obligations, not consequences of this result.
