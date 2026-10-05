---
name: research/spine_potential/g1_tower_kill_l527/leads/signed_presentation_inequality/evidence
desc: |
  Exact evidence for the SPI dead lead. main.py (stdlib, exit 0 = green,
  CHECKS=90) independently re-derives the K = 8 witness data from
  L260(T1)/L601's definitions, enumerates the 3^q+1 slice exhaustively
  at L in {6,8,10,12}, and checks the sparse-seed bridge, the plateau
  height pattern, the Lemma-1/Lemma-2 constants (2 <= K <= 12), and the
  K = 6 key collision under both run-length readings. Clause 4's
  least-good-q table lives on positional_height_complexity_fence's
  evidence.
tags: []
sources: []
created: 2026-07-31T04:29:55Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g1_tower_kill_l527/leads/signed_presentation_inequality/evidence

[[research/spine_potential/g1_tower_kill_l527/leads/signed_presentation_inequality/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/signed_presentation_inequality/evidence/main.py|main.py]]: ...

***

The single driver is a from-scratch re-derivation written independently of
the attack code: definitions are taken from the corpus rows (L260(T1),
L601), every quantity is exact (Fractions for heights, integers elsewhere),
and the capped run-length key's definitional authority is the code itself.
The least-good-q table of the card's clause 4 is produced by the companion
driver on positional_height_complexity_fence's evidence card — cross-linked
there, not duplicated here.
