---
name: theory/g1_tower/L3882_rational_bank_conductor
desc: The rational parity orbit of minus a reciprocal power of three clears its conductor with a retained offset, and odd depths need more than two even steps.
tags: []
sources: []
id: L3882
statement: |
  Extend the shortcut map T to rationals with odd denominator by their
  dyadic parity. For an integer d>=1 let ell_d be the first time T^ell_d(-1/3^d)
  is an integer, and write that integer b_d. Then ell_d is finite and
  exactly d odd steps occur before it; b_1=0 and b_d>=1 for d>=2.
  For every odd d>=3, ell_d>d+2. If positive integers M,N and an integer h>=0
  satisfy 3^d M=2^h N-1 and ell_d<=h, then
  T^ell_d(M)=b_d+2^(h-ell_d)N. Thus transport retains both its
  conductor-clearance condition and its integer offset.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T14:40:00Z
updated: 2026-10-27T14:43:45Z
---

# theory/g1_tower/L3882_rational_bank_conductor

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3882_rational_bank_conductor/_proof|_proof]]: The rational parity orbit of minus a reciprocal power of three clears its conductor with a retained offset, and odd depths need more than two even steps.

***

**Standing.** Author-recorded, tier 0. The complete
[proof](_proof.md) has not been independently reviewed or formally verified.
No infinite positive integer H1 orbit is asserted or excluded by this claim.

**Scope and consequence.** In the strict one-even bank recurrence,
`3^d M=2^(e+1)N-1`, so the available precision is h=e+1.
The displayed identity cannot be used when ell_d>e+1 and does not
transfer H1 from the next bank when its positive offset is present. The
[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/_index|source-descent sketch]] supplies a formal
tending-pd word whose single-window clearance fails infinitely often.
That word is a control, not an asserted positive integer orbit.

**How to verify.** Read the complete proof and the scope of the
[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/evidence/_index|retained exact finite controls]].
From the repository root run
`uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/coupled_source_descent/evidence/main.py`.
The all-parameter conclusion rests on the written argument, not on its finite
calibrations.

## Roadmap

The conductor and offset laws are proved at author standing. A
cross-window construction retaining the residual denominator, offset
and original source would be needed to repair this particular bank
transport. Its role and controls are in the
[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/_index|whole-H1 descent sketch]].
