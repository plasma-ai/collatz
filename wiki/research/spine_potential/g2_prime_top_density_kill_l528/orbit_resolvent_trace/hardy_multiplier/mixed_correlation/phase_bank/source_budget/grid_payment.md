---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/grid_payment
title: "Exact dyadic evaluation without a value-contraction inference"
desc: "A spatial-span condition makes a dyadic grid exact for the entire mixed Gram form; the ternary height factor guarantees eventual resolution but not a mass estimate."
tags: []
sources: []
created: 2026-10-27T17:05:33Z
updated: 2026-10-27T17:05:33Z
---

# Exact dyadic evaluation without a value-contraction inference

***

Let D=max_(t<N)x_t-min_(t<N)x_t be the spatial span of F_N. If the union of the spatial supports in a trial space has span W, then the complete quadratic cost

    ||1-q||^2+lambda||F_N q||^2

is exactly its average over the 2^q spatial roots of unity, with the full time circle still integrated, whenever

    2^q>D+W.                                           (9)

Indeed F_N q has support span at most D+W, so no nonzero spatial difference in its squared norm is a multiple of 2^q. The unweighted term and the linear term obey the same orthogonality condition. If 1 belongs to the space, its spatial frequency zero is in the union used for W. Polarization also gives every mixed Gram entry. This is exact Fourier orthogonality, not approximate numerical quadrature.

The original difference bank and its retained scale closure have W<=2D, hence 2^q>3D suffices. A polynomial trial of degree m in |F_N|^2 has W<=2mD, so 2^q>(2m+1)D suffices.

For a fixed ternary source, the elementary positive-height bound is

    D<=(3/2)^(N-1)(n+1),
    3D/2^N<=2(n+1)(3/4)^N.

For example T(x)+1<=(3/2)(x+1) proves the height bound by induction. Thus q=N eventually satisfies (9) for one fixed n. The corresponding quinary estimate carries (5/4)^N and supplies no eventual guarantee, though a particular quinary prefix can still be resolved. For the full successor target in the original trial space, its span D' obeys D'<=(3/2)^N(n+1), giving

    (D'+2D)/2^N<=(7/3)(n+1)(3/4)^N.

This is smaller than the deliberately generous epsilon_N=3(n+1)(3/4)^N in the contraction controls. It remains a resolution margin, not an inequality for the optimized values.

Pair-difference counts cease to alias once 2^q>2D. Coarse grids can manufacture many equalities that disappear at exact resolution. For the completed glide n=2081751768559:

| N | lag cap H | q | modular repeated pairs | exact repeated pairs |
| --- | --- | --- | --- | --- |
| 64 | 8 | 6 | 519 | 0 |
| 64 | 8 | 64 | 0 | 0 |
| 128 | 11 | 7 | 944 | 0 |
| 128 | 11 | 128 | 0 | 0 |
| 512 | 22 | 9 | 5807 | 0 |
| 512 | 22 | 512 | 0 | 0 |

Counts include all starts; they do not create full-pd coincidences. The quadratic non-orbit likewise has 4036 modular repeated pairs at N=64,H=8,q=6 and no exact ones. [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/evidence/_index|The retained exact tests]] also cover sources 1, 27, powers of two, odd completions, quinary 7 and all three formal marking families.

For a non-orbit tape the difference F_N-s L F_N contains internal defects, not just two endpoints. Time orthogonality gives

    ||F_N-s L F_N||^2=2+2*#{t<N-1:x_(t+1)!=T(x_t)}.

For the eight-term quadratic tape this is 16>4, excluding a pointwise bound by two. The doubling and retained formal controls fail it as well. Replacing L F by the next tape polynomial would erase the very forcing hypothesis required by L4819 and is inadmissible.

The exact lifting rule (9) is proved. Treating coarse modular collisions as continuous gain is false on the displayed controls. Bounding the exactly evaluated fine-grid joint Schur credit remains the open arithmetic supplier L4822. A fixed-source resolution guarantee neither averages over independent phases nor supplies its missing mass gain.
