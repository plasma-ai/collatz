---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/reflection/price_repairs/evidence
desc: |
  Exact full-pencil, source-jet, contact-divisor and local-image tests
  replay the finite price repairs without scratch or cached success.
tags: []
sources: []
created: 2026-10-28T16:36:45Z
updated: 2026-10-28T16:36:45Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/reflection/price_repairs/evidence

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/reflection/price_repairs/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/reflection/price_repairs/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/reflection/price_repairs/evidence/main.py
```

The default runs every group below. `--select <group>` runs only the
named finite domain, not the entire evidence. There is no quick mode.
Expected runtime is several minutes, with memory below 4 GiB. Arithmetic
uses integers, rational fractions and python-flint matrices/polynomials.
The entry point reconstructs every input from explicit formulas.

| Group | Exact domain and obligations |
|---|---|
| `cyclotomic` | The ten (n,m) pairs in [nonperiodic content](../nonperiodic.md); n+1 regular-representation evaluations for each; full coefficient gcds at n=5,9; primitive specialized margins at n=5,9,17. Constant left-kernel tests at n=5,9,17,33,65,129 and polynomial left kernels through degree four at n=5,9,17,33. |
| `branch` | Binary decomposition with L=2,4,8,16,32,64 and indices below 8L; exact primitive terminal truncations; fifty parity-decomposition cases. |
| `simultaneous` | k=1,2,3,4,6,8 and n=k,3k,6k; each returned nullspace row, complete denominator clearing, actual gcd and recomputed source precision. Same-sign checks apply to n=3k,6k; the degenerate n=k rows have order zero. |
| `transport` | (P,n)=(2,3),(4,4),(4,8),(8,6), stride h=P; all Hasse derivatives, exact source discrepancy, unique minimizing transported term and primitive norm. |
| `width` | All 276 assignments h=2,...,24, r=0,floor(h/3),h-1 and four states; full-minor contents at (h,r)=(4,0),(4,1),(6,1),(8,2); all integral kernel basis rows at (i,h,r)=(4,4,1),(16,6,1),(16,8,2). |
| `content` | Three small anchor checks and the complete coordinate ideals at i=64,h=8,12,16,24, r in {1,floor(h/8),floor(h/4),floor(h/2),h-1}; also h=32,r=1. |
| `weighted` | Complete weighted coefficient kernels at (i,h,r)=(16,8,2),(16,16,4),(64,16,4),(64,24,6); all forty returned forms, their contact equations, actual gcds, original source residuals and triangle bounds. |
| `past` | Bounded local backward blocks at (i,q)=(4,4),(16,8),(16,16),(64,32),(64,64); exact coordinate and two-coordinate determinant ideals, the full-image reduction conditions and the failed formula at i=64. |

The helper `local_content.py` performs modular Smith elimination with
an explicit precision cap. Every pivot must be detected strictly below
that cap; insufficient precision or rank raises an error. Integral
coefficient kernels use integer Hermite transformations, while the
simultaneous tests explicitly concern the returned rational nullspace
rows and make no completeness claim for their integral span. Polynomial
Bareiss divisions check zero remainder. Every retained check is active
under optimized Python; an unmet obligation exits nonzero.

The [analytic arguments](../width.md) prove the guaranteed divisor
and the negative sufficient bound, not a negative optimum. The
[image analysis](../image_content.md) justifies the smaller backward
block as the full local image before its content is interpreted.
No success count or finite table proves a cofinal supplier, source-root
escape, an infinite integer realization, or an arbitrary-H1 transfer.
L3325 has its own separate universal proof and evidence owner.
