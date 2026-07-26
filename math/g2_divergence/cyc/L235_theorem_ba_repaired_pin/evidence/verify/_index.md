---
name: g2_divergence/cyc/L235_theorem_ba_repaired_pin/evidence/verify
desc: |
  Second-route check for L235 from the fresh-context adversarial
  round, sharing no series or code with the primary: ln 2 by
  Mercator, own CF extraction and interval logic, reproducing the
  certified quotient ladder (q_37, a_39 = 1), the headline firing
  and registry bracket, m = 93 non-firing, the fire set {91, 92} on
  m = 91..140, a floor-dimension bracket, and a Theorem BA battery
  at depth n = 9..13 (2008 samples). Exit 0 = all attacks survived.
tags: []
sources: []
created: 2026-07-24T04:30:00Z
updated: 2026-07-24T04:28:55Z
---

# g2_divergence/cyc/L235_theorem_ba_repaired_pin/evidence/verify

[[g2_divergence/cyc/L235_theorem_ba_repaired_pin/evidence/_index|..]]

[[g2_divergence/cyc/L235_theorem_ba_repaired_pin/evidence/verify/main.py|main.py]]:
Second route sharing no series, code, or interval helpers with the
primary: ln 2 and ln 3 enclosed by Mercator-type series with proved
tail bounds, own CF extraction and convergent recurrences
re-deriving q_37..q_39, n*(X_0, 92) = 37 certified on both sides,
the headline firing with the registry bracket, the m = 93
non-firing, and the fire set {91, 92} on m = 91..140. Adds the
floor-dimension bracket (Fire(2^70, 92) true, Fire(2^69, 92) false)
and a Theorem BA battery at n = 9..13 beyond the evidence's depth;
every decided comparison raises on insufficient interval width.

***

**Provenance.** `main.py` was written by the fresh-context verifier of the cyc
corner band during L235's adversarial verification round, delivered
as a complete self-contained script and committed here verbatim
(no flags parsed -- `--quick` is accepted and ignored). Disjoint
log-series foundations: ln 2 via sum 1/(k 2^k), ln 3 = ln 2 +
sum 1/(k 3^k), where the primary uses a proved series enclosure of
a different shape.

**What it adds.** two regions the primary never exercises: the floor-dimension
bracket (Fire(2^69, 92) false, Fire(2^70, 92) true, consistent with
X_fire(92) ~ 2^69.06) and the deep Theorem BA battery at n = 9..13
with zero violations.

**Runtime.** ~1 s; no quick/full split.
