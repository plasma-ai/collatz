---
name: wall/wallb/d1/L241_prepayment_ledger/evidence
desc: |
  Machine evidence for L241: the certificate ladder, the W2(i)
  recurrence sweep, OL0-OL4 and OL7 on fresh orbit scans with the
  saturation and ladder witnesses, exact-power response verdicts
  in every path. Quick ~2 s, full ~7 s, exit 0 = green.
tags: []
sources: []
created: 2026-07-24T00:19:53Z
updated: 2026-07-24T00:19:53Z
---

# wall/wallb/d1/L241_prepayment_ledger/evidence

[[wall/wallb/d1/L241_prepayment_ledger/_index|..]]

[[wall/wallb/d1/L241_prepayment_ledger/evidence/main.py|main.py]]:
Exact-integer verifier (every verdict an integer power comparison,
exit 0 = green, ~7 s full / ~2 s --quick): the certificate ladder
(3^3 < 2^5, the delta*_3 / delta*_41 / 1/L3 chain, the one-odd-step
payment certificate), the W2(i) recurrence D3(x) = max(3 v_2(x+1),
D3(Tx) - 2) exhaustively below 2^13, OL0-OL2 on fresh orbit scans
(pd attainment and recurrence, 3 Delta v <= 2N with the 61-saturation
witness, the product identity and the pd-point collapse
D3 = 3 v_2(x+1)), OL3's sound certified descent and forced-ledger
inequalities on off-base windows, OL4's escalation algebra with
realized tail-loud climb entries, and OL7's dichotomy with both
horns realized.

***

One entry point, `main.py` (`--quick` for the reduced fences; the
default full fences are documented in the module docstring). All
verdict paths are integer power comparisons — response signs are
decided by x_N^24 2^(15 dv) against x_0^24, never by floats. The
D3 evaluator stops under the certified majorant (3^3 < 2^5) and
fails loud at its cap rather than returning a capped value.
