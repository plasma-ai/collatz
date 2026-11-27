---
name: theory/g0_cycles/L2912_fixed_division_path_bound/evidence
desc: "Exact separation comparisons, complete small-height paths, infinite-tail inputs and cycle controls for the dwell bound."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T19:32:14Z
---

# theory/g0_cycles/L2912_fixed_division_path_bound/evidence

[[theory/g0_cycles/L2912_fixed_division_path_bound/_index|..]]

[[theory/g0_cycles/L2912_fixed_division_path_bound/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2912_fixed_division_path_bound/evidence/main.py
```

The checker uses Python integers only and runs in seconds. It checks all
separation parameters in 10<=H<256, the complete literal first-return
graphs for 1<=H<=9, every period 2<=K<2900 in the minimum bound,
every odd start 3<=x<=860945 until its first strict descent, the
infinite-tail constants and four affine cycle
controls. Both parameter coverage and failures remain active under -O.
The [proof](../_proof.md) supplies the infinite reduction and consumes
L328 and L2911 at their stated qualification; computation does not verify
those premises or exclude cycles with unrestricted numbers of changes in k.
