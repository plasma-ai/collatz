---
name: theory/wall/wallb/d1/L241_prepayment_ledger/evidence
desc: |
  Machine evidence for L241: the certificate ladder, the W2(i)
  recurrence sweep, OL0-OL4 and OL7 on fresh orbit scans with the
  saturation and ladder witnesses, exact-power response verdicts
  in every path. Quick ~2 s, full ~7 s, exit 0 = green.
tags: []
sources: []
created: 2026-07-24T00:19:53Z
updated: 2026-09-05T00:54:50Z
---

# theory/wall/wallb/d1/L241_prepayment_ledger/evidence

[[theory/wall/wallb/d1/L241_prepayment_ledger/_index|..]]

[[theory/wall/wallb/d1/L241_prepayment_ledger/evidence/main.py|main.py]]: ...

***

One entry point, `main.py` (`--quick` for the reduced fences; the
default full fences are documented in the module docstring). All
verdict paths are integer power comparisons — response signs are
decided by x_N^24 2^(15 dv) against x_0^24, never by floats. The
D3 evaluator stops under the certified majorant (3^3 < 2^5) and
fails loud at its cap rather than returning a capped value.
