---
name: g2_divergence/realization/L113_level3_density_barrier/evidence/verify
desc: |
  Second-route check for L113 from the fresh-context adversarial
  round: a full independent 19683x2 sweep both signs (exact minimum
  59113/68513 and pinned winners confirmed) with a tie census — 9
  minimizing schedules per sign, tie sets exactly mirror-equivariant
  — plus independent cap/floor arithmetic, deficit simulations both
  signs reproducing the +1 native-cap refutation, a Lemma-P
  instance, and the odd-edge chain-length pin. Exit 0 = all attacks
  survived.
tags: []
sources: []
created: 2026-07-24T02:19:14Z
updated: 2026-07-24T02:19:14Z
---

# g2_divergence/realization/L113_level3_density_barrier/evidence/verify

[[g2_divergence/realization/L113_level3_density_barrier/evidence/_index|..]]

[[g2_divergence/realization/L113_level3_density_barrier/evidence/verify/main.py|main.py]]:
a full independent sweep of both signs with its own implementation
(float pre-pass for ordering, exact Fraction certification of every
schedule), confirming the exact minimum 59113/68513 and the pinned
winners, enumerating the complete tie census at the certified-value
level, and proving the tie sets mirror-equivariant. Independent
cap/floor arithmetic re-derives C0 and the ceiling bracket
(c = 350478 works, 350477 fails), exact deficit simulations
reproduce the (1/3) 2^m doubling that refutes the draft +1 native
cap, a Lemma P instance checks the projected schedule's level-2 lift
condition, and the odd-edge digraph is confirmed acyclic with
longest chain 3.

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the realization band during L113's adversarial verification round
— the declared statement repair got the hardest scrutiny — and was
delivered as a complete self-contained script, committed here
verbatim.

**What it closes.** The primary sweep's winner checks pass only
because enumeration order yields the first member of an exact 9-way
tie per sign; this route documents the tie census and proves the tie
SETS mirror-equivariant (end-to-end corroboration of the L16
transport, stronger than comparing optima alone). Its deficit
simulation reproduces the refutation of the draft +1 native cap from
the repair record ((1/3) 2^m deficits, doubling under even steps),
demonstrating the repaired route's necessity independently.

**Runtime.** ~6 s (the double exhaustive sweep dominates); no
quick/full split (the `--quick` flag is accepted and ignored).
