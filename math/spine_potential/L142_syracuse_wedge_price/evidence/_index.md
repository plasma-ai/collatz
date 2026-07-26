---
name: spine_potential/L142_syracuse_wedge_price/evidence
desc: |
  Machine evidence for L142: the integer certificates, the span
  identity on three maps, the deficit sweep, the zero-hit
  natural-rate scan with its armed 5x+1 control and trivial-cycle
  exhibit, the reversal data on the 5x+1 orbit of 7, the episode
  composition ledger, and the per-floor rate certificates.
tags: []
sources: []
created: 2026-07-23T13:12:14Z
updated: 2026-07-23T15:13:35Z
---

# spine_potential/L142_syracuse_wedge_price/evidence

[[spine_potential/L142_syracuse_wedge_price/_index|..]]

[[spine_potential/L142_syracuse_wedge_price/evidence/main.py|main.py]]: Exact
integer/Fraction legs: the deficit and reversal certificates, the cleared span
identity on (3, 1), (5, 1), and (3, -1) orbit data, the deficit sweep and
zero-hit forced-descent scan with armed 5x+1 and trivial-cycle controls, the
reversal data on the 5x+1 orbit of 7, the episode-composition ledger, and the
per-floor rate certificates; exit 0 iff all checks pass.

***

`main.py` (exact integer/Fraction arithmetic, deterministic, exit 0 =
green; `--quick` ~0.04 s, full ~10 s) checks, in order: the four
integer certificates with literals spelled out; the cleared span
identity on every span of the (3, 1) rides of 27, 703, 871, 26623 and
on (5, 1) and (3, -1) data; the deficit 4e <= 7p - 1 on every off-base
non-descending span of the (3, 1) data; the zero-hit scan (no
off-base, e >= 2p, non-descending span exists at all) with the
trivial-cycle exhibit and the 5x+1 mutation control that MUST find
hits; the reversal on the orbit of 7 (growth, ceiling,
at/above-natural non-descending witnesses); the episode composition
sum(d_i - r_i) <= e <= (7p - 1)/4 over the ride of 27 with the germ
episode ledger re-derived in-file; and the per-floor rate machinery
((7, 4) and rate 5/2 at floor 3, (40, 23) at denominators <= 24,
<= 8/5 at floor 81, always strictly above log2 3).
