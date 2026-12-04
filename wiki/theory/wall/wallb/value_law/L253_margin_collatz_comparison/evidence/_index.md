---
name: theory/wall/wallb/value_law/L253_margin_collatz_comparison/evidence
desc: |
  Machine evidence for L253: the loop-iff census to q <= 33 with
  the composite member 15, the walked append law with the q = 5
  repair witness, the margin fixed points, the corner-family walk
  with pairing identities, the last-letter invariance sweep, and
  the 41/21 vs 34/9 ladder census. Quick ~0.1 s and full ~0.2 s.
tags: []
sources: []
created: 2026-07-23T23:15:58Z
updated: 2026-12-04T02:12:50Z
---

# theory/wall/wallb/value_law/L253_margin_collatz_comparison/evidence

[[theory/wall/wallb/value_law/L253_margin_collatz_comparison/_index|..]]

[[theory/wall/wallb/value_law/L253_margin_collatz_comparison/evidence/main.py|main.py]]: ...

[[theory/wall/wallb/value_law/L253_margin_collatz_comparison/evidence/verify/_index|verify/]]: Second-route checks for L253 from the independent reviewer's adversarial
adjudication: leg A reproduces the load-bearing numerics on WIDER
fences (loop-iff census to q <= 201 both signs, append law WALKED
letter-for-letter on 104 chains, corner family t = 1..16, ladder
census re-derived); leg B (original design) proves the append-law
wording gap with the witness v_0 1 -> 113 and pins the repaired
machine-check note against the committed sources. Exit 0 =
confirmed.

***

From the repository root, run `uv run --no-sync python wiki/theory/wall/wallb/value_law/L253_margin_collatz_comparison/evidence/main.py` (add `--quick` for the reduced corner
range and letter-shift sweep). Exit 0 = green; exact integer
arithmetic only. Quick ~0.1 s, full ~0.2 s.

`verify/` preserves, verbatim and runnable, the adversarial legs of the
independent adjudication of this claim (see the claim's standing and the
verify card).
