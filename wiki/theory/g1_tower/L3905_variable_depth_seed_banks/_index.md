---
name: theory/g1_tower/L3905_variable_depth_seed_banks
desc: A growing incoming word supplies explicit equal-odd banks at arbitrary adjoining depths and paid arithmetic progressions.
tags: []
sources: []
id: L3905
statement: |
  For shortcut T in Y=x+1 coordinates, let c be a positive odd
  integer with a verified finite
  word h ending at 1, with p odd and q even letters. For d,e>=0 and
  p<=d+1, put w=1^d 0 1^e 0 1, j=d+2+q-p and
  a_c=h (10)^(d+1-p) 0 1^e 0 0. Then a_c and w have equal odd
  counts and F_ac^(-1)F_w(Y)=2^j Y+c+1, a literal positive bank
  for every positive realizer of w. Appending k inverse odd steps gives
  U=2^k*(2^j Y+c+1)/3^k. It is integral and strictly below Y exactly
  when 3^k divides 2^j Y+c+1 and
  (3^k-2^(j+k))*Y>2^k*(c+1). Choosing 3^k>2^(j+k) gives a paid
  positive arithmetic progression of original realizers by CRT and
  sufficiently large lifts. Taking c=1 and the empty finite word h gives
  the bank 2^(d+2)Y+2 for every d,e>=0.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T20:16:18Z
updated: 2026-10-27T20:22:25Z
---

# theory/g1_tower/L3905_variable_depth_seed_banks

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3905_variable_depth_seed_banks/_proof|_proof]]: Proof of the exact statement and its scope for ordinary positive sources.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
is not independently reviewed or formally verified.

This repairs a fixed-tail construction that fails once the adjoining
depths change. The source progression is fully integral, but its ternary
class need not contain the actual original under investigation.

The [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/_index|growing-bank construction]] explains how this
statement enters the whole-source descent sketch. Its
[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/evidence/_index|finite evidence]] checks the displayed
identities and controls; the proof supplies the quantified statement.

## Roadmap

The stated result is closed at author standing. The construction still
needs a fully integral, paid head on the same hypothetical H1 source.
No occurrence theorem or solution of L527 is claimed.
