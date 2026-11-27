---
name: theory/g1_tower/L3724_residual_block_moments/evidence
desc: Exact affine-polynomial convolutions check the reference moment, signed actual collisions, periodic multiplicities and switch specialization.
tags: []
sources: []
created: 2026-10-27T20:08:25Z
updated: 2026-10-27T20:08:25Z
---

# theory/g1_tower/L3724_residual_block_moments/evidence

[[theory/g1_tower/L3724_residual_block_moments/_index|..]]

[[theory/g1_tower/L3724_residual_block_moments/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3724_residual_block_moments/evidence/main.py
```

Allow one minute, one thread and 2 GiB. Default and `--quick` have
identical coverage. The driver uses exact integer and rational
arithmetic and `tools.Checker`, active under `python -O`. It writes
no files and does not treat cached output as evidence.

The 630 formal cases are all binary words of lengths one through six
for (a,c)=(3,1),(3,-1),(5,1),(5,-1),(9,1). Full quadratic
convolution is compared with the closed moment formula. The four
retained actual-source fixtures reconstruct every extra collision and
primitive equation, including negative and zero signed excess. The
signed period-three formulas and single primitive equation are
checked at m=1,2,3,4,8,12,20. The switch identity is also checked
on 23,552 positive-mark transitions; the zero-mark signed fixed state
is handled separately.

The files in `assets/` specify expected exact values and the ordinary
source inputs. All polynomials and norms are recomputed. These finite
checks support the [general proof](../_proof.md); they are not an
independent verification or a cofinal upper estimate.
