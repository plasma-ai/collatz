---
name: wall/strips/L321_twin_strip_finiteness/evidence/verify
desc: |
  Second-route checks for L321 from the adversarial adjudication:
  leg A removes the step-cap fence and re-proves every pinned
  survival maximum as a TRUE maximum (uncapped exhaustive +
  windowed twin scans, zero cap violations, plus-side stress at
  cap 10000); leg B (original design) reads the rational strip
  test display literally and convicts a base-3 hardwiring defect
  at q = 5 (8192/8192 disagreement), fixed in the statement.
  Exit 0 = confirmed.
tags: []
sources: []
created: 2026-07-24T07:19:39Z
updated: 2026-07-24T07:19:39Z
---

# wall/strips/L321_twin_strip_finiteness/evidence/verify

[[wall/strips/L321_twin_strip_finiteness/evidence/_index|..]]

[[wall/strips/L321_twin_strip_finiteness/evidence/verify/leg_a_uncapped_scans.py|leg_a_uncapped_scans.py]]:
independent reproduction with the step-cap fence REMOVED: uncapped twin scans
with the theorem horizon as in-loop assertion, all pinned maxima exact, plus
windows at cap 10000; ~0.1 s.

[[wall/strips/L321_twin_strip_finiteness/evidence/verify/leg_b_rational_test_hardwiring.py|leg_b_rational_test_hardwiring.py]]:
original design: the literal base-3 display vs the correct base-q test at q = 5
-- 8192/8192 window disagreement, rider 5557 misclassified, maximum moves to
(52, 2479); ~0.05 s.

***

**Provenance.** Both legs were written by the wall verification
steward during the adversarial adjudication that returned NOT
REFUTED on L321, resolved the scan-cap concern BENIGN with proof
(the scanner returns min(true, cap), so a truncated ride would
surface as the cap and break the pinned-maxima equalities), and
confirmed the base-3-hardwired rational-test display as a statement
defect -- the display fix and the scan-fence disclosure are folded
into the claim page. Committed here verbatim, runnable, stdlib-only.

**What they check.** `leg_a_uncapped_scans.py` -- own map/strip/
ledger/cap machinery; all six certificates; the Lambda ledger
identity on 150 random 40-bit orbits; UNCAPPED exhaustive twin
scans (maxima exactly (15, 1223) at B = 1, (119, 67) at B = 2) and
window scans at (3,2)/(5,2)/(9,3) (maxima (119,67)/(29,5557)/
(31,13129)), zero violations; plus windows at cap 10000; the C5
word, the 67-ride word-exit at k = 119, the 17-cycle drift margin;
the (1, 5) plus vacuity witness. `leg_b_rational_test_hardwiring.py`
-- the as-written base-3 test agrees with the integer-B test at
q = 3 but disagrees at q = 5 everywhere it matters; rational-width
monotonicity and the ceil transport under the corrected test; two
mutation probes (poisoned maximum, corrupted base).

**Runtime.** ~0.1 s (leg A) + ~0.05 s (leg B); no flags.
