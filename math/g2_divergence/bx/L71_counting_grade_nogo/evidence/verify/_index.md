---
name: g2_divergence/bx/L71_counting_grade_nogo/evidence/verify
desc: |
  Second-route check for L71, preserved from the fresh-context
  adversarial verification round: the witness family S_W(m)
  re-implemented from the filed prose alone -- independent of the
  cited L49 estate -- and simulated end-to-end: tracks, phis, Ax-P,
  the 1 - 1/m bad-set density floor by direct orbit simulation, the
  uniform C2 = 2 itinerary discrepancy, and Ax2 at C1 = 11m.
  Exit 0 = all checks green.
tags: []
sources: []
created: 2026-07-24T01:45:00Z
updated: 2026-07-24T01:45:00Z
---

# g2_divergence/bx/L71_counting_grade_nogo/evidence/verify

[[g2_divergence/bx/L71_counting_grade_nogo/evidence/_index|..]]

[[g2_divergence/bx/L71_counting_grade_nogo/evidence/verify/main.py|main.py]]: Rebuilds
the cited witness family S_W(m) from the filed prose alone (explicit
phi inverses, no L49 evidence code) and simulates it end-to-end for
m in {3, 4}: track partition with Ax-P literal, the bad-set density
floor by direct orbit simulation against both the 1 - 1/m and
finite-N forms, the uniform C2 = 2 itinerary discrepancy for all
words of length k <= 6 at adversarially unaligned N, and Ax2 at
C1 = 11m. Under --quick only m = 3 is checked at horizon N = 10000;
every leg keeps its full logical strength.

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the BX band during L71's adversarial verification round and is
committed verbatim except for a quick gate added at filing (under
`--quick` the family is checked at m = 3 only and the horizon N
drops 40000 -> 10000; every attack leg keeps full logical
strength). It is independent of the cited L49 estate -- the
construction S_W(m) was re-implemented from the filed prose alone,
via explicit phi inverses, without reading L49's evidence code.

**What it closes.** The claim's entire mathematical load is the
cited witness family, so the harness rebuilds S_W(m) exactly as
written in the filed proof and checks, for m in {3, 4}: the track
partition with consistent phi inverses, both phis strictly
increasing, Ax-P literal (pi(x) = x mod 2, s = id), and the anchors
including the planted cycle {3, 4}; the bad set measured by direct
orbit simulation, against both L71's 1 - 1/m form and the L49
finite-N floor 1 - 1/(2m) - 4m/N; the uniform C2 = 2 itinerary
discrepancy for all words of length k <= 6 at several N including
values not aligned to block boundaries (adversarial offsets); and
Ax2 at C1 = 11m with the max deviation reported. Any silent
constant or construction drift between L71's citation interface and
L49's family would kill one of these legs.

**Running it.** `python3 main.py` (~11 s; `--quick` ~1.7 s gates to
m = 3, N = 10000; exit 0 = green).
