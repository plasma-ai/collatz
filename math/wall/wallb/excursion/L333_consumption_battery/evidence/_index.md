---
name: wall/wallb/excursion/L333_consumption_battery/evidence
desc: |
  Machine evidence for L333: both detectors as single function
  objects shared with the planted controls, the cleaning-shift
  linearization and residual grid-solves, the four CONSUMING legs
  with exact swap witnesses (the swapped-slope diagonal comparison
  executed), the break-at-22 ladder, the two BLIND legs, and the
  cross-fed controls. 26 checks; ~2 s both modes; exit 0 = green.
tags: []
sources: []
created: 2026-07-24T01:53:41Z
updated: 2026-07-24T07:22:34Z
---

# wall/wallb/excursion/L333_consumption_battery/evidence

[[wall/wallb/excursion/L333_consumption_battery/_index|..]]

[[wall/wallb/excursion/L333_consumption_battery/evidence/main.py|main.py]]: Exact
integer/Fraction verification of the battery: the U0 cleaning
shifts and U1 residual grid-solves computed from the actual maps,
the four CONSUMING legs (P1 anchor letter with the executed
swapped-slope diagonals and the break-at-22 ladder computed in
place, P2 entry germ with pinned pole witnesses, P3 ray fixed
point, P4 map-swap displays), the two BLIND legs (N1 cylinder, N2
rung lattice), and the planted controls cross-fed through the same
detector function objects.

[[wall/wallb/excursion/L333_consumption_battery/evidence/verify/_index|verify/]]:
Second-route checks for L333 from the wall steward's adversarial adjudication:
leg A reproduces the battery core with fresh machinery (P1-P4, N1, cleaning
shifts); leg B (original design) executes the formerly dead swapped-slope BFS
comparison (fails at every r <= 8 both signs -- verdict robust) and computes the
break-at-22 constant in place (first break exactly at r = 22). Exit
0 = confirmed.

***

The suite is a fresh implementation on the shared harness, importing
nothing from any other driver; the two detectors are single function
objects, and the planted cross-fed controls consume THE SAME objects
as the live legs, so a miswired detector fails its control. The
uniqueness legs grid-solve residuals computed from the actual maps:
the odd-branch residual (c - b(q - 2))/2 and the even-branch
residual b/2 are each evaluated at two points and solved over a
rational grid containing all candidate roots -- a deliberate repair
of a known hazard in this row's history, where a decorative
even-branch assert was a tautology (both sides identically
x/2 + b) and did no verdict work; here the even-branch conclusion is
carried by a check that can fail. Two house rules from this row's
verification history are followed by the suite itself: numerics in
check names are transcribed verbatim from the computed objects
(display slips historically came from paraphrase-time embellishment,
never from the recorded facts), and byte-stability attestations
should capture stdout only. Runtimes measured on the committed
bytes: full ~0.12 s, --quick ~0.10 s (quick trims the P2 sweep to
v_0 <= 501 and N1 to k <= 10; every verdict leg and every witness
leg is kept). 25 checks, both modes exit 0.

`verify/` preserves, verbatim and runnable, the adversarial legs of the wall
steward adjudication of this claim (see the claim's standing and the verify
card).
