---
name: theory/g0_cycles/L231_corner_both_signs_duty/evidence
desc: |
  Machine evidence for L231: the pinned CF facts the proof consumes,
  certified -- the convergent chain against the pinned constants
  (q_42, q_43, q_44), the squeeze chain eps_42 = 4.78315665e-21 >
  1/(q_42 + q_43) = 2.99785e-21 > eps_43 = 1.28410754e-22, the
  consistency window 1/eps_43 = 7.7875e21 in (q_42 + q_43,
  q_43 + q_44), and Lambda(q') > 0.
tags: []
sources: []
created: 2026-07-23T17:30:00Z
updated: 2026-12-09T06:13:26Z
---

# theory/g0_cycles/L231_corner_both_signs_duty/evidence

[[theory/g0_cycles/L231_corner_both_signs_duty/_index|..]]

[[theory/g0_cycles/L231_corner_both_signs_duty/evidence/main.py|main.py]]: ...

***

From the repository root, run `uv run --no-sync python wiki/theory/g0_cycles/L231_corner_both_signs_duty/evidence/main.py` (BITS = 500), then add `--bits 700` for the stability rerun; exit 0 = green. Exact rational interval
arithmetic throughout; order predicates raise on straddle.
