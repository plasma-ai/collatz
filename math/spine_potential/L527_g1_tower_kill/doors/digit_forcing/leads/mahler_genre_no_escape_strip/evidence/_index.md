---
name: spine_potential/L527_g1_tower_kill/doors/digit_forcing/leads/mahler_genre_no_escape_strip/evidence
desc: |
  The NT lead's own runnable check (stdlib-only, disjoint from the
  sibling family's battery): certificates; the closing-L grid under the
  exact 485/306 bracketing; the Pade engine end-to-end on four general
  grammars (s = 3, s = 4, negative c included) with constructed pairs,
  ord >= L+M+1, cleared integrality, and exact valuations; the H_g
  zero-run evidence at finite scope; and a rebuilt mutation control
  naming the non-rationality hypothesis as load-bearing.
tags: []
sources: []
created: 2026-07-31T21:55:48Z
updated: 2026-07-31T21:55:48Z
---

# spine_potential/L527_g1_tower_kill/doors/digit_forcing/leads/mahler_genre_no_escape_strip/evidence

[[spine_potential/L527_g1_tower_kill/doors/digit_forcing/leads/mahler_genre_no_escape_strip/_index|..]]

[[spine_potential/L527_g1_tower_kill/doors/digit_forcing/leads/mahler_genre_no_escape_strip/evidence/main.py|main.py]]: ...

***

`main.py` is deterministic, stdlib-only, takes its JSON report destination as
an argument (default `output/report.json` beside itself), and exits nonzero
if any check fails.  Its five checks:
the `2 > log_2 3` and `485/306` bracketing certificates; the grid of
closing `L` over `s in {2,3,4}`, `deg P in {2,3,4,6}` (some `L <= 2` closes every
cell, limit ratio `2`); the Padé engine end-to-end on four general grammars
(`s = 3`, `s = 4`, negative `c` included) with constructed pairs of order
`>= L+M+1`, cleared integrality at `E_n = s^{n-1}(Ls+p)`, and exact
valuations; the `H_g` coefficient zero-run evidence at finite scope; and a
rebuilt mutation control (`P = x - c·x^s` telescopes to the RATIONAL
`H = x`, naming the non-rationality hypothesis as load-bearing).

The finite checks do not prove THEOREM NT; the derivation on the lead page
supplies the proof.  Run from the door directory:

    python leads/mahler_genre_no_escape_strip/evidence/main.py \
           leads/mahler_genre_no_escape_strip/evidence/output/report.json
