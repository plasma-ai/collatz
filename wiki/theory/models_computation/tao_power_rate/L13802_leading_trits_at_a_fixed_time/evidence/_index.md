---
name: theory/models_computation/tao_power_rate/L13802_leading_trits_at_a_fixed_time/evidence
desc: |
  Check the two upper sums for the reciprocal bound by
  exact enumeration of affine maps and rational integration.
tags: []
sources: []
created: 2026-12-12T16:34:30Z
updated: 2026-12-12T16:34:30Z
---

# theory/models_computation/tao_power_rate/L13802_leading_trits_at_a_fixed_time/evidence

[[theory/models_computation/tao_power_rate/L13802_leading_trits_at_a_fixed_time/_index|..]]

[[theory/models_computation/tao_power_rate/L13802_leading_trits_at_a_fixed_time/evidence/main.py|main.py]]: ...

***

Run from the repository root.

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L13802_leading_trits_at_a_fixed_time/evidence/main.py
```

Both modes enumerate the same depth twenty affine maps,
group their intercepts and propagate the charges in
Section 1 of the proof. The program checks the two upper
sums through $2^{401}$ with rational arithmetic and the
integer inequality for the tail. The proof handles the
endpoint cost for finite segments, the comparison of the
product with the sum and the limiting frequencies.
