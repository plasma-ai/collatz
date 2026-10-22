---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/decoder_determinant_conditioning/evidence
desc: |
  Exact Schur parameters, full polynomial contact and primitive values
  for a 24-position changed-carrier control and a 16-position literal
  analytic control. Infinite assertions rest on the owning proofs.
tags: []
sources: []
created: 2026-10-21T22:20:00Z
updated: 2026-10-21T22:27:50Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/decoder_determinant_conditioning/evidence

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/decoder_determinant_conditioning/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/decoder_determinant_conditioning/evidence/main.py|main.py]]: ...

***

`main.py` checks the finite arithmetic used by the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/decoder_determinant_conditioning/positive_schur|positive Schur source test]].
`assets/controls.json` specifies the two entire ramp constructions by
their parameters and retains named exact rational values, with finite
coverage of 24 and 16 positions respectively. The values are author-derived
witnesses, not hashes or a gold dataset. The changed-carrier recursion is
reconstructed from its defining congruence, with positive integer states
and finite telescope checked at each included step.

The checker verifies nonnegative transformed coefficients, binary
valuations, coefficientwise rational-polynomial contact at all 40
orders, full polynomial contents, reduced rational evaluations and the
commuting product formula. It checks the forced numerator floor only
for the changed-carrier control, whose binary value is proved in the
owning infinite construction. The literal control has no asserted
natural realization. All obligations remain active under optimized Python.

From the repository root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/reaching_one_iff_kills_l315/outside_methods/decoder_determinant_conditioning/evidence/main.py
```

Default and `--quick` have the same coverage and take a few seconds.
Dependencies are Python's standard library and the repository `tools`
package. The program writes no files. A bit-size ceiling causes failure
if exhausted. The universal determinant bounds and infinite Schur
induction are exposed proofs, not computational claims; these finite
controls neither test H1 itself nor prove a height supplier or Collatz.
