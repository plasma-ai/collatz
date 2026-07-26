---
name: wall/strips/L320_pinch_width_classification/evidence
desc: |
  Machine evidence for L320: exact integer certificates around the
  width-L3 threshold, forced-run and DP-census deaths below it,
  exact word counts and entropy slopes on scope with the
  out-of-scope failure exhibited at B = 2, the mechanical boundary
  word realized at width L3, and negative controls. Kept whole: its
  ledger-side sections re-verify L321 as a side effect. ~0.2 s;
  exit 0 = green.
tags: []
sources: []
created: 2026-07-24T06:50:00Z
updated: 2026-07-24T06:47:39Z
---

# wall/strips/L320_pinch_width_classification/evidence

[[wall/strips/L320_pinch_width_classification/_index|..]]

[[wall/strips/L320_pinch_width_classification/evidence/main.py|main.py]]:
Independent refutation driver for lots 5 and 6 (L320/L321), sharing no code
with the authoring pod: integer strip and branch-threshold certificates, the
exact Lambda ledger and speedometer on random orbits (q in {3, 5, 9}, both
signs), forced-run and DP census deaths with exact N_L counts, the slope-1/L3
Sturmian boundary (factor complexity n + 1), exhaustive twin survival caps
under the exact linear horizon, twin-cycle drifts, plus-side vacuity, and
negative controls poisoning every checker. Exit 0 with 'RESULT: ALL CHECKS
PASS (S0-S7)'.

***

`main.py` (exact integer arithmetic in every verdict path, floats
display-only and marked; deterministic, exit 0 = green, ~0.2 s) is
an independently authored reimplementation of the strip machinery —
its own exact O-interval sweep for the strip test, its own DP, its
own forced-run and survival scanners, its own Sturmian generator and
factor-complexity check — sharing no code with the original
authoring workflow; only the input specs (scan windows, caps, cells)
follow the published runs so counts are comparable. Sections, in
order: self-test plus negative controls (each real checker must fire
on a poisoned input); the integer certificates
(84/53 < L3 < 485/306, 5^59 < 2^137, 9^153 < 2^485, the drift
certificates 3^2 > 2^3 and 3^7 > 2^11, the branch certificates
3^q <= 2^{2p} at 3/4 and 25/32 below the threshold and 51/64, 13/16,
1 above, the threshold equivalence, and parity spot-checks for
irrationality); the Lambda-ledger identity and speedometer checks;
the width machinery of clauses (a), (b), (d) — forced-run deaths
(3/4 at k = 3, 25/32 at 41, 49/64 at 22, 101/128 at 41; zero branch
states below threshold), DP census deaths (1/2 at L = 1, 25/32 at
L = 42), exact word counts N_L at B = 1 (first 40 values) and
N_1000 digit counts, entropy slopes h(1) = 0.26200 vs bound 0.26186
and h(51/64) = 0.00550 vs 0.00554, and the out-of-scope exhibit
h(2) = 0.750 << 1.524 = the unscoped formula; the clause-(c)
boundary stratum (the exact mechanical word of slope 1/L3 realized
in-strip, its escape from every strictly narrower strip — leaving
STRIP(25/32) at k = 7 — and its factor complexity); the twin-cap,
twin-cycle, and plus-side-vacuity sections, which belong to L321's
ledger face and re-verify
[[wall/strips/L321_twin_strip_finiteness/_index|L321]]'s caps as a
side effect — the leg is kept whole rather than split, because the
sections share the exact strip machinery under test. Expected
banner: `RESULT: ALL CHECKS PASS (S0-S7)`.
