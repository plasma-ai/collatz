---
name: g2_divergence/cyc/L235_theorem_ba_repaired_pin/evidence
desc: |
  Machine evidence for L235: certified CF of delta from fresh
  series enclosures, Theorem BA batteries (exact on sqrt(2),
  enclosure-certified on delta), the headline firing comparison at
  (92, 2^71-1) with the m = 93 non-firing ratio, the band-head fire
  set {91, 92}, and the twin kill-test walked exactly.
tags: []
sources: []
created: 2026-07-23T22:29:51Z
updated: 2026-07-24T04:28:55Z
---

# g2_divergence/cyc/L235_theorem_ba_repaired_pin/evidence

[[g2_divergence/cyc/L235_theorem_ba_repaired_pin/_index|..]]

[[g2_divergence/cyc/L235_theorem_ba_repaired_pin/evidence/main.py|main.py]]:
Deterministic verifier (exit 0 = green; --quick ~0.1 s, full ~1 s): seven legs
-- the certified CF of delta = log2 3 from fresh series enclosures with the
anchor convergents q_37, q_39 and a_39 = 1, the Lemma CF1 instance battery, the
two Theorem BA batteries (exact on sqrt(2), enclosure-certified on delta),
n*(2^71 - 1, 92) = 37, the headline firing comparison with the m = 93
non-firing ratio, the band-head fire set exactly {91, 92}, and the twin
kill-test walked exactly.

[[g2_divergence/cyc/L235_theorem_ba_repaired_pin/evidence/verify/_index|verify/]]:
Second-route check for L235 from the fresh-context adversarial round, sharing
no series or code with the primary: ln 2 by Mercator, own CF extraction and
interval logic, reproducing the certified quotient ladder (q_37, a_39 = 1), the
headline firing and registry bracket, m = 93 non-firing, the fire set {91, 92}
on m = 91..140, a floor-dimension bracket, and a Theorem BA battery at depth n
= 9..13 (2008 samples). Exit 0 = all attacks survived.

***

`main.py` (exit 0 = green; ~0.1 s with `--quick`, ~1 s full) checks
the seven legs documented in its docstring: certified enclosures and
the CF ladder, Lemma CF1 instances, the two Theorem BA batteries, the
n* computation, the headline and non-firing comparisons with their
registry brackets, the band-head fire set, and the twin kill-test.
