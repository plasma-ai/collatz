---
name: g2_divergence/bx/L96_backward_package_bx/evidence/verify
desc: |
  Second-route check for L96, preserved from the fresh-context
  adversarial verification round: the difference system pushed to
  level k = 3 (the shipped evidence stops at k = 2), the class-level
  C1-window form -- whose window arithmetic no shipped evidence
  exercised -- tested on a perturbed-size member at two window
  constants, and a fresh unmixed j = 2 threshold-converse instance.
  Exit 0 = all checks green.
tags: []
sources: []
created: 2026-07-24T01:05:00Z
updated: 2026-07-24T01:05:00Z
---

# g2_divergence/bx/L96_backward_package_bx/evidence/verify

[[g2_divergence/bx/L96_backward_package_bx/evidence/_index|..]]

[[g2_divergence/bx/L96_backward_package_bx/evidence/verify/main.py|main.py]]:
three original attacks re-implemented from scratch: the (D1)/(D2)
difference system pushed to level k = 3 in both signs (the primary
stops at k = 2); Theorem D's class-level C1-window arithmetic — never
exercised by the primary's arithmetic-collapse cases — tested on a
perturbed-size member (s(n) = n + (n mod 7), C1 = 16) at both the 2C1
and tighter (4/3)C1 windows; and the Theorem M+(e) threshold converse
re-decided on a fresh unmixed j = 2 member with offsets 1 and 13.
Exit 0 iff every attack fails to kill.

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the BX band during L96's adversarial verification round and is
committed verbatim, except for its author's own one-line quick gate
(the search horizon N drops 6000 -> 1500 under `--quick`; every
attack leg keeps full logical strength -- A1 stays at k = 3 both
signs, A2 keeps both window variants, A3 is unchanged). It is fully
independent of the primary
[[g2_divergence/bx/L96_backward_package_bx/evidence/_index|evidence]]
harness.

**What it closes.** A1 tests the difference system at level k = 3
where the primary evidence stops at k = 2, both signs. A2 tests the
class-level C1-window form of Theorem D on a perturbed-size member
(s(n) = n + (n mod 7), C1 = 16, Ax2 verified first) at both the
stated 2C1 window and the tighter (4/3)C1 window, k <= 3 -- the
window arithmetic itself, which the primary evidence's arithmetic
collapse never exercises. A3 verifies the threshold-converse exactly
on a fresh unmixed j = 2 member with both offsets 1 mod 3.

**Running it.** `python3 main.py` (~25 s; `--quick` ~0.1 s shrinks
only the search horizon; exit 0 = green).
