---
name: research/g1_tower/tape_infinitude_form_l601/leads/qdiff_tschakaloff_transposition/evidence
desc: |
  Exact-integer check of the 2-adic Tschakaloff transposition: A_n, B_n
  integrality under Zudilin's clearing at (3,2), the predicted 2-adic
  valuation identity exact on all 30 rows, margin signs (fence slice
  negative, golden corridor positive, out-of-window pair hugely
  negative, below-3/2 pair positive), the q1-clearing mutation firing
  with denominator exactly 3^36, and the window certificates
  3^5 < 2^8, 3^89 < 2^144. main.py exits 0 iff every check is green.
tags: []
sources: []
created: 2026-07-30T12:10:00Z
updated: 2026-12-09T06:13:26Z
---

# research/g1_tower/tape_infinitude_form_l601/leads/qdiff_tschakaloff_transposition/evidence

[[research/g1_tower/tape_infinitude_form_l601/leads/qdiff_tschakaloff_transposition/_index|..]]

[[research/g1_tower/tape_infinitude_form_l601/leads/qdiff_tschakaloff_transposition/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/research/g1_tower/tape_infinitude_form_l601/leads/qdiff_tschakaloff_transposition/evidence/main.py` (no arguments; under a second). Stdlib only; the
approximants are Zudilin's displays (3), (8), (9) at z = 1 with shift
m = floor(beta*n), and the 2-adic value is computed by truncated series
mod 2^K with K = P + 96 guard bits.
