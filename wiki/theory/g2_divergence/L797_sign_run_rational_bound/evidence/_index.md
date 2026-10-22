---
name: theory/g2_divergence/L797_sign_run_rational_bound/evidence
desc: |
  Evidence for L797 on rational instances: eventually periodic +-1
  sequences with exact values u/v, exact peel integrality, the
  valuation identity and bound on maximal positive two-term intervals
  and seeded multi-term runs, a finite bit-length slack proxy, and
  a corrupted value breaking integrality. Exit 0 = green.
tags: []
sources: []
created: 2026-10-20T01:44:39Z
updated: 2026-10-20T17:48:44Z
---

# theory/g2_divergence/L797_sign_run_rational_bound/evidence

[[theory/g2_divergence/L797_sign_run_rational_bound/_index|..]]

[[theory/g2_divergence/L797_sign_run_rational_bound/evidence/main.py|main.py]]: ...

[[theory/g2_divergence/L797_sign_run_rational_bound/evidence/verify/_index|verify/]]: Full L797 review and PASS grade with adverse finite-coverage findings preserved.

***

Run `uv run --no-sync python
wiki/theory/g2_divergence/L797_sign_run_rational_bound/evidence/main.py`
from the repository root (`--quick` for a reduced sample). Both modes take a
few seconds. The checks test the implication on rational instances; the
universal statement is the proof. The two-term scanner omits proper
right-maximal suffixes and zero-length runs. The displayed slack is a
difference of integer bit lengths, not an exact logarithmic slack.
