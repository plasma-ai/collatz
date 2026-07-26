---
name: g2_divergence/cyc/L236_corner_both_signs_duty/evidence
desc: |
  Machine evidence for L236: corner constants and eps43 brackets
  from a fresh certified CF, the exact comparison chain with its
  23.35x margin, the semiconvergent naming, the exhaustive toy-cell
  both-signs battery (191 compositions), and the twin mirror-cell
  walk.
tags: []
sources: []
created: 2026-07-23T22:36:25Z
updated: 2026-07-24T04:28:55Z
---

# g2_divergence/cyc/L236_corner_both_signs_duty/evidence

[[g2_divergence/cyc/L236_corner_both_signs_duty/_index|..]]

[[g2_divergence/cyc/L236_corner_both_signs_duty/evidence/main.py|main.py]]:
Exact verification of the corner constants from a fresh certified continued
fraction of log2 3, the eps43 and Lambda(q_43) brackets of record, the
comparison chain eps43 < 1/(q_42 + q_43) < |q_42 delta - p_42|, the
semiconvergent naming of q_43 + q_44, the exhaustive toy-cell both-signs
battery with its m = 1 single-sign control, and the three realized 3n-1 twin
cycles walked exactly. ~0.1 s in either mode.

[[g2_divergence/cyc/L236_corner_both_signs_duty/evidence/verify/_index|verify/]]:
Second-route check for L236 from the fresh-context adversarial round (own log
series, own CF, own enumeration): corner constants and eps43/Lambda brackets
reproduced, the toy battery re-counted (exactly 191), an adversarial all-upper
scan of 1635 structured candidates below q_43 plus the BA floor, and the
off-corner negative controls the primary lacks (all-upper m = 2 witnesses at a
generic cell and the doubled corner). Exit 0 = attacks survived.

***

`main.py` (exit 0 = green; ~0.1 s either mode) checks the six legs
documented in its docstring; the toy-cell enumeration is exhaustive
in both modes.
