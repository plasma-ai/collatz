---
name: theory/g1_tower/L3907_proper_completion_clock_spectrum
desc: One divergent positive integer has a proper real completion and only finitely many coalescent phase pairs at any bounded clock price.
tags: []
sources: []
id: L3907
statement: |
  For a divergent ordinary positive shortcut orbit x_t=T^t(n), let
  s_t count its odd steps and A_t=3^s_t/2^t. The limit
  Phi(n)=lim (x_t+1)/A_t is finite and at least n+1. If positive u
  has T^L(u)=T^t(n), with S odd donor steps and s_t original odds,
  then Phi(u)=lambda*Phi(n), where lambda=2^(L-t)*3^(s_t-S).
  For each fixed finite C>0, all such heads with lambda<=C start
  among 1<=u<=floor(C*Phi(n))-1 and have only finitely many distinct
  phase pairs (L-t,S-s_t). Each source has a unique first contact
  with the divergent original path, so only finitely many primitive
  heads occur at price at most C, including empty heads.
status: proved
tier: 0
depends_on: [L6000]
created: 2026-10-27T20:16:18Z
updated: 2026-10-27T20:22:25Z
---

# theory/g1_tower/L3907_proper_completion_clock_spectrum

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3907_proper_completion_clock_spectrum/_proof|_proof]]: Proof of the exact statement and its scope for ordinary positive sources.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
is not independently reviewed or formally verified.

The result gives a second sufficient consumer for L527: infinitely
many primitive legal heads on the same H1 source, all at some finite
price C(n), would be impossible. Supplying those heads is open; the
good-window mass alone does not supply them. No strictly weaker
keystone classification is asserted.

The [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/_index|growing-bank construction]] explains how this
statement enters the whole-source descent sketch. Its
[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/evidence/_index|finite evidence]] checks the displayed
identities and controls; the proof supplies the quantified statement.

## Roadmap

The stated result is closed at author standing. The construction still
needs a fully integral, paid head on the same hypothetical H1 source.
No occurrence theorem or solution of L527 is claimed.
