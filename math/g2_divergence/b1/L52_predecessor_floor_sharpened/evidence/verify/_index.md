---
name: g2_divergence/b1/L52_predecessor_floor_sharpened/evidence/verify
desc: |
  Second-route check for L52, preserved from the fresh-context
  adversarial verification round: TRUE-SUP two-sided weight
  enclosures (exact Fractions from post-hoc-certified integer
  roots, width exactly 2^-prec) for the SL certificate margins --
  feasibility at 27/64 re-proved against the least favorable
  weights, both frontier failures (273/640, 28/64) re-proved
  genuine against the most favorable weights, an
  enclosure-adequacy guard, and mutation teeth. Exit 0 = all five
  checks green.
tags: []
sources: []
created: 2026-07-24T00:40:00Z
updated: 2026-07-24T00:40:00Z
---

# g2_divergence/b1/L52_predecessor_floor_sharpened/evidence/verify

[[g2_divergence/b1/L52_predecessor_floor_sharpened/evidence/_index|..]]

[[g2_divergence/b1/L52_predecessor_floor_sharpened/evidence/verify/main.py|main.py]]:
five-check second route with no import from the primary harness: the
(s, gamma) term tables are re-derived from the mod-9 window rule and
every weight gets a rigorous two-sided enclosure from post-hoc
certified integer roots (exact Fractions, width exactly 2^-prec, prec
= 192 default). Each verdict is checked against the ADVERSE side —
feasibility at 27/64 with lo-weights, both frontier must-fail
controls with hi-weights — plus an enclosure-adequacy guard (< 1e-4
uncertainty, two orders below the smallest decisive margin) and
mutation teeth. Exit 0 iff every check passes.

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the b1kl predecessor-floor ladder during L52's adversarial
verification round, delivered as a complete self-contained script and
committed here verbatim. It is fully independent of the primary
[[g2_divergence/b1/L52_predecessor_floor_sharpened/evidence/_index|evidence]]
harness: the (s, gamma) term tables are re-derived from the mod-9
window rule of the raw map, and the certified integer nth-root
routine is local (binary search with exact power comparisons, every
root certified post hoc by r^k <= n < (r+1)^k).

**What it closes.** The primary harness certifies hypothesis (b)
with one-sided LOWER weight bounds -- sound for feasibility at
27/64, but one-sided for the two frontier MUST-FAIL controls. This
route builds rigorous two-sided enclosures
lo(s) <= lambda^{-t(s)} <= hi(s) (exact Fractions, width exactly
2^-prec at prec = 192 default) and checks every verdict against the
ADVERSE side: 27/64 stays feasible at inf-weights (C1), 273/640
fails class 7 by -2.534e-3 at sup-weights (C2), 28/64 fails every
class at sup-weights (C3), the enclosure-induced margin uncertainty
is < 1e-4 -- two orders below the smallest decisive margin -- so no
verdict can flip inside the enclosures (C4), and mutation teeth plus
the map-derived-vs-pinned table diff hold (C5).

**Running it.** `python3 main.py` (~1.5 s; `--quick` ~0.5 s halves
the untruncated precision, all checks identical; exit 0 = green).
