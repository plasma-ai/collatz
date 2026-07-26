---
name: g2_divergence/cyc/L240_one_bit_window_form/evidence
desc: |
  Machine evidence for L240: Machin-like enclosures (164 agreed
  digits full mode), the certified product Lambda * X* in (1, 2)
  with its log2 bracket, the X_0* integer part and errata
  comparison, the width enclosure 1.200583... in (1, 2), the
  trichotomy arithmetic, a toy near-return battery, and the
  twin-gate walk. 27 checks, ~0.2 s both modes, exit 0 = green.
tags: []
sources: []
created: 2026-07-23T23:44:43Z
updated: 2026-07-24T04:46:29Z
---

# g2_divergence/cyc/L240_one_bit_window_form/evidence

[[g2_divergence/cyc/L240_one_bit_window_form/_index|..]]

[[g2_divergence/cyc/L240_one_bit_window_form/evidence/main.py|main.py]]: The
full harness: enclosures, product and width certification, errata comparison,
trichotomy arithmetic, toy near-return battery, twin gate. Run `python main.py`
(full) or `python main.py --quick`.

[[g2_divergence/cyc/L240_one_bit_window_form/evidence/verify/_index|verify/]]:
Second-route check for L240 from the fresh-context adversarial round: every
load-bearing constant re-certified via the classic atanh route the primary
deliberately avoids, the displayed 106-digit product and 111-digit Lambda
prefixes verified digit-for-digit against an independent enclosure, a
window-framed trichotomy schema test at a toy cell with real +1/-1 drift
witnesses each killed by the next letter, and the twin gate re-walked
independently. Exit 0 = all attacks survived.

***

`main.py` (exit 0 = green; ~0.2 s both modes) checks the eight legs
documented in its docstring: Machin-like enclosures with exact
identity checks and the 164-digit agreement counts, the product
Lambda * X* in (1, 2) with its exact-powering log2 bracket, the X_0*
integer part with the errata comparison, the exact width identity and
enclosure, the trichotomy and transport arithmetic, the toy
near-return battery, and the twin-gate walk. X* is a named constant
at the top of the script (the re-certification door's one line).
