---
name: theory/wall/wallb/d4_d5/L207_q7_sign_variance/evidence
desc: |
  Machine evidence for L207, the q = 7 legs vendored as
  re-derivations: the order lift ord_{7^r}(2) = 3*7^{r-1}, index-2
  and square-membership criterion legs, both committed witness
  replays with margin, the r = 7, 8 fence certificates
  (E_min = 189039, 541987), full-period emptiness scans for
  (7, -1), the ord-odd law equivalence at all 9 window bases, the
  q = 3 symmetry legs, and the point-coordinate identity.
tags: []
sources: []
created: 2026-07-24T03:20:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/wall/wallb/d4_d5/L207_q7_sign_variance/evidence

[[theory/wall/wallb/d4_d5/L207_q7_sign_variance/_index|..]]

[[theory/wall/wallb/d4_d5/L207_q7_sign_variance/evidence/main.py|main.py]]: ...

***

`main.py` shares no code with L206's evidence: the q = 7 legs are
re-implemented from the statements they check (the vendoring is the
re-derivation). Exact integer/Fraction arithmetic only,
deterministic, exit 0 = green. Default mode scans the (7, -1)
emptiness through r <= 8 (the largest full period is
3 * 7^7 = 2470629 states); `--quick` scans r <= 4. All other legs
run identically in both modes.

Runtimes: ~0.1 s `--quick`, ~0.4 s default full.
