---
name: theory/g0_cycles/L2932_grouped_paired_zero_exclusion/evidence
desc: "Exact cap comparisons and the complete one-candidate-per-length remainder for grouped paired words."
tags: []
sources: []
created: 2026-10-27T15:31:01Z
updated: 2026-10-27T15:51:47Z
---

# theory/g0_cycles/L2932_grouped_paired_zero_exclusion/evidence

[[theory/g0_cycles/L2932_grouped_paired_zero_exclusion/_index|..]]

[[theory/g0_cycles/L2932_grouped_paired_zero_exclusion/evidence/main.py|main.py]]: ...

***

The entry point checks the explicit L>=8192 cap comparison and its
monotonicity inequality. For every 1<=L<8192 it maintains exact integer
powers and finds the largest M with positive conductor, checks that this is
the only possible ordinary-unit candidate, and proves its unit coordinate
strictly below one. It also reconstructs the rational L=52,M=127 guard.
No floating logarithm, random sample or cached success is used.

The maximum candidate unit is 725/6487 at (L,M)=(1,2), and the last
candidate has M=20006. The finite loop does not independently verify the
infinite logarithmic input: that is the declared L2921 dependency. Runtime
is a few seconds in the documented environment.

From the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L2932_grouped_paired_zero_exclusion/evidence/main.py
```
