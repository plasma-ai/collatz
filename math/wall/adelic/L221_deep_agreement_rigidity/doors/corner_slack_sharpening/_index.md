---
name: wall/adelic/L221_deep_agreement_rigidity/doors/corner_slack_sharpening
desc: |
  Sharpening the corner threshold from p' + 27 toward p' + 7: the
  literature's window refinement (Simons-de Weger Cor. 5) reduces
  the effective ceiling so the certified slack drops to ~log2 92 ~
  6.53 bits. Unpushed; a certified-arithmetic re-derivation of the
  refined row would be the move.
tags: []
sources: []
status: dormant
created: 2026-07-23T23:00:00Z
updated: 2026-07-23T23:07:27Z
---

# wall/adelic/L221_deep_agreement_rigidity/doors/corner_slack_sharpening

[[wall/adelic/L221_deep_agreement_rigidity/doors/_index|..]]

***

**Status: dormant.** The certified corner threshold is one period
plus 27 letters, from 2^26 < Lambda(q') x_max(92) < 2^27 at the
m = 92 window row. The literature holds a sharper window
(Simons-de Weger, Corollary 5 refinement of the cycle-element
ceiling, attributed not re-derived): with it the product drops to
~ 92 Lambda(q') scale and the threshold to about p' + 7 — slack
~ log2 92 ~ 6.53 bits. Nothing downstream consumes the difference
(both thresholds are equally unreachable by halo data alone, and
the forcing direction is already sealed at + 27), which is why the
door sleeps. Reopening is mechanical, not conceptual: re-derive the
refined ceiling in the same exact rational interval arithmetic as
the main certification and re-run the sandwich. The gate: a
certified enclosure of the refined x_max with the product pinned
between consecutive powers of 2.
