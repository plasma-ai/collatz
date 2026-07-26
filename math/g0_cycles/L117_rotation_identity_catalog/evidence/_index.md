---
name: g0_cycles/L117_rotation_identity_catalog/evidence
desc: |
  Machine evidence for L117: the full identity catalog in exact
  arithmetic on the trivial cycle, the three negative-side integer
  T-cycles, hundreds of seeded random parity words on both sign
  sides (with certified ln 2 / ln 3 enclosures for the margin link),
  and the tower-shaped profile-blindness witness.
tags: []
sources: []
created: 2026-07-23T16:36:51Z
updated: 2026-07-23T16:36:51Z
---

# g0_cycles/L117_rotation_identity_catalog/evidence

[[g0_cycles/L117_rotation_identity_catalog/_index|..]]

[[g0_cycles/L117_rotation_identity_catalog/evidence/main.py|main.py]]: entry
point; exit 0 = green. Runtime < 1 s (--quick trims the random-word count).

***

`main.py` re-verifies the whole catalog in exact arithmetic: the
trivial cycle and the three negative-side integer T-cycles, seeded
random parity words on both sign sides of D (the margin link checked
against certified rational enclosures of ln 2 and ln 3), and the
tower-shaped word witnessing profile blindness. Runtime under a
second; `--quick` trims the random-word count.
