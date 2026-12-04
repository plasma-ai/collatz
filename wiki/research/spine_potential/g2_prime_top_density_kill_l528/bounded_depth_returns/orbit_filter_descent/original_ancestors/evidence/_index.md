---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/original_ancestors/evidence
title: "Original-ancestor evidence"
desc: "Reconstructs literal guards, rational completions, complete-tail counterexamples and finite covers without cached success."
tags: []
sources: []
created: 2026-10-27T23:10:00Z
updated: 2026-12-04T04:00:12Z
---

# Original-ancestor evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/original_ancestors/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/original_ancestors/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/original_ancestors/evidence/main.py
```

The default checks cover the finite content of L4547-L4549, the negative-cycle
formulas and controls, the all-length cycle-prefix exclusion at 507, twelve
single-burst guards, and every inverse tail through length 18 with all
integrality-permitted attachments. The completion witnesses are reconstructed
from their finite words and checked to the literal 1,2 tail before their
complete depth envelopes are computed.

The default also regenerates the larger length-24 cover with attachments
1 through 7 shorter than the tail; `--quick` omits that larger test. Both
cover calculations independently
reconstruct each inserted guard and replay it on a positive CRT source;
direct residue arrays check the exact union against the reduced cylinders.
Allow a few minutes and under 1 GiB. All arithmetic is integer or Fraction.
All obligations remain active under `python -O`; the driver returns nonzero
on any failure through the shared Checker. There are no input caches or
machine-local dependencies. The quantified conclusions require the linked
proofs; finite counts do not constitute an infinite covering argument.

`util/README.md` describes the files in `util/`.
