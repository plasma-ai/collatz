---
name: g2_divergence/c2/L164_level4_barrier_bracket/evidence
desc: |
  Machine evidence for L164: fresh re-verification of the four
  pinned bracket certificates (window floors and steered ceilings,
  both signs) -- availability scans, exact big-integer window-flow
  recomputation, left Perron and cap checks, decimal bounds with
  grid tightness, mirror relation -- plus the exact strict-rise and
  bracket-order comparisons. ~0.15 s quick, ~0.2 s full.
tags: []
sources: []
created: 2026-07-23T22:05:04Z
updated: 2026-07-28T10:09:56Z
---

# g2_divergence/c2/L164_level4_barrier_bracket/evidence

[[g2_divergence/c2/L164_level4_barrier_bracket/_index|..]]

[[g2_divergence/c2/L164_level4_barrier_bracket/evidence/main.py|main.py]]: Exact
integer/Fraction re-verification of the four pinned certificates in `assets/`
from the claim's stated semantics (~0.2 s): per sign, the window-floor
certificate (weight shape, availability scan, retire-cell geometry, the full
windowed min-steering flow recomputed by DP with T_a >= r c_a, the band, and
gamma = 321/500 by exact integer powers) and the steered-ceiling certificate
(rigidity scan, schedule congruences, the left Perron vector with
lam = 44769/50000 < 1, odd-edge acyclicity, decimal bound with grid tightness,
and the modelhood cap), plus the strict k2 -> k4 rise and floor < ceiling
bracket-order one-shots. `--quick` covers eps = -1 and the one-shots; full
adds eps = +1, the mirror relation, and the identical-gamma check.

[[g2_divergence/c2/L164_level4_barrier_bracket/evidence/verify/_index|verify/]]:
Second-route check for L164 from the fresh-context adversarial round: a full
independent re-implementation from the _proof.md's semantics (not the evidence
code) -- own flow DP, Perron/ acyclicity/cap checks, mirror and exact-bigint
one-shots -- plus three tightness pins the primary never checks: the floor r
exactly min T_a/c_a (zero slack), the raw Perron ratio exactly the pinned
lam_raw, and the cap root_size the smallest passing integer. 26 checks, exit
0 = all attacks survived.

***

`main.py` re-verifies the four pinned certificates in `assets/`
from scratch; `--quick` covers the eps = -1 pair plus the one-shot
comparisons, the full run adds eps = +1 and the mirror relation.
Exit 0 = green.
