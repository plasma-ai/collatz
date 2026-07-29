---
name: wall/wallb/value_law/L253_margin_collatz_comparison/evidence
desc: |
  Machine evidence for L253: the loop-iff census to q <= 33 with
  the composite member 15, the walked append law with the q = 5
  repair witness, the margin fixed points, the corner-family walk
  with pairing identities, the last-letter invariance sweep, and
  the 41/21 vs 34/9 ladder census. Quick ~0.1 s and full ~0.2 s.
tags: []
sources: []
created: 2026-07-23T23:15:58Z
updated: 2026-07-24T07:22:13Z
---

# wall/wallb/value_law/L253_margin_collatz_comparison/evidence

[[wall/wallb/value_law/L253_margin_collatz_comparison/_index|..]]

[[wall/wallb/value_law/L253_margin_collatz_comparison/evidence/main.py|main.py]]:
Exact-integer verifier (exit 0 = green, ~0.1 s --quick, ~0.2 s full):
the loop-iff census for odd q <= 33 both signs (admitting sets with the
composite member 15), the append law rho' = q rho + 2^E walked on every
realized chain at the admitting pairs with the q = 5 repair witness
(rho' = 69, not 67), the margin fixed point s = c with the Collatz-step
form exactly at q = 3, the corner family t = 1..12 with the pairing
identities and the 81 = 3^4 gap, the last-letter shift invariance sweep
with the prefix-supported word polynomial, and the ladder census
reproducing equality on 21/41 (c = -1) and 9/34 (c = +1) pairs.

[[wall/wallb/value_law/L253_margin_collatz_comparison/evidence/verify/_index|verify/]]:
Second-route checks for L253 from the wall steward's adversarial adjudication:
leg A reproduces the load-bearing numerics on WIDER fences (loop-iff census to
q <= 201 both signs, append law WALKED letter-for-letter on 104 chains, corner
family t = 1..16, ladder census re-derived); leg B (original design) proves the
append-law wording gap with the witness v_0 1 -> 113 and pins the repaired
machine-check note against the committed sources. Exit 0 = confirmed.

***

Run `python3 main.py` (add `--quick` for the reduced corner
range and letter-shift sweep). Exit 0 = green; exact integer
arithmetic only. Quick ~0.1 s, full ~0.2 s.

`verify/` preserves, verbatim and runnable, the adversarial legs of the wall
steward adjudication of this claim (see the claim's standing and the verify
card).
