---
name: wall/strips/L321_twin_strip_finiteness/evidence
desc: |
  Machine evidence for L321: the integer certificates behind every
  display constant, the Lambda ledger identity on random 40-bit
  orbits (q in {3, 5, 9}, both signs), both squeeze legs at every
  in-strip prefix time (105,938 on the plus side), the exhaustive
  and windowed twin cap scans with pinned maxima and zero
  violations, the cycle-compliance and word-exit mechanics, the
  plus-side Lambda > x_0 witness at (1, 5), width monotonicity, and
  negative controls. Quick ~0.2 s, full ~0.3 s; exit 0 = green.
tags: []
sources: []
created: 2026-07-24T03:15:30Z
updated: 2026-07-24T11:52:03Z
---

# wall/strips/L321_twin_strip_finiteness/evidence

[[wall/strips/L321_twin_strip_finiteness/_index|..]]

[[wall/strips/L321_twin_strip_finiteness/evidence/main.py|main.py]]: Deterministic
verifier (exit 0 = green; --quick ~0.2 s, full ~0.3 s): the integer
certificates behind every display constant, the Lambda ledger identity on
seeded random 40-bit orbits at q in {3, 5, 9} both signs, both squeeze legs at
every in-strip prefix time (105,938 on the plus side), the exhaustive and
windowed twin cap scans with pinned maxima and zero violations, the twin-cycle
compliance and x_0 = 67 word-exit mechanics, the plus-side vacuity witness at
(1, 5), width monotonicity, and two negative controls.

[[wall/strips/L321_twin_strip_finiteness/evidence/verify/_index|verify/]]:
Second-route checks for L321 from the adversarial adjudication: leg A removes
the step-cap fence and re-proves every pinned survival maximum as a TRUE maximum
(uncapped exhaustive + windowed twin scans, zero cap violations, plus-side
stress at cap 10000); leg B (original design) reads the rational strip test
display literally and convicts a base-3 hardwiring defect at q = 5 (8192/8192
disagreement), fixed in the statement. Exit 0 = confirmed.

***

`main.py` (exact integer arithmetic, deterministic, exit 0 = green;
`--quick` ~0.2 s, full ~0.3 s) checks, in order: the integer
certificates behind every display constant (84/53 < L3 < 485/306,
the horizon identity 3 * 485/306 = 485/102, L5 < 137/59,
L9 < 485/153, the drift certificates 3^2 > 2^3 and 3^7 > 2^11, each
cross-checked through the shared exact-log tool); the Lambda ledger
identity 2^k x_k = q^{O_k} x_0 + s c_k at every step of seeded
random 40-bit orbits at q in {3, 5, 9} on both signs (360 orbits
full, 90 quick); both squeeze legs in integer form at every
in-strip prefix time — the Lambda floor and cap
O 3^{O-1} <= c 2^B <= O 3^{O-1} 4^B and the certified lower edge
485 O >= 306 (k - B) — over odd x_0 < 20000 on the plus side
(105,938 prefix times, matched exactly in full mode; quick
x_0 < 4000) and odd x_0 < 4001 on the twin; the twin caps by the
exact rational cap test on every scanned point (exhaustive odd
x_0 < 4001 at B in {1, 2} with maxima 15 @ 1223 and 119 @ 67, and
the 2^14 windows at (q, B) in {(3, 2), (5, 2), (9, 3)} on both
signs with the pinned maxima and the q = 5 sign-split exhibit
275 vs 29); the twin-cycle compliance and the x_0 = 67 word-exit
mechanism (upper-side strip violation at k = 120, value alive); the
plus-side vacuity witness (Lambda_k > x_0 first at (1, 5), B = 2)
against zero such twin events; width monotonicity of survival; and
two negative controls (a poisoned survival claim fires the cap
checker, a corrupted accumulator fires the ledger checker).

`verify/` preserves, verbatim and runnable, the adversarial legs of the
wall steward adjudication of this claim (see the claim's standing and the
verify card).
