---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/finite_windows
title: "Exact finite windows and the original-source conversion"
desc: "A finite Hadamard theorem with integer endpoint certificates and explicit normalized-to-original source bounds."
tags: []
sources: []
created: 2026-10-28T20:54:43Z
updated: 2026-10-28T20:54:43Z
---

# Exact finite windows and the original-source conversion

***

[[theory/models_computation/growing_burst_arithmetic/L8206_finite_binary_path_bound/_index|The finite theorem]] concerns coprime p>q>=2 and a positive integer path qy_(j+1)=py_j+(p-q)epsilon_j with binary epsilon. Let r=p/q and H(t)=(t+1)^((t+1)/2)/2^t. For integers B>=y_0+1 and N_s>=N_0>=3, it suffices that

    H(N-1)B sum_(j=1)^(N+1)r^j < q^(N-1)   (N_0<=N<=N_s),
    r^(N_s-2N_0+1)>2(N_0-1)^2H(N_0-2).

Then the path cannot last 2N_s transitions. The proof first bounds a rational-spanning integer kernel family by binary minors, uses the exact conductor to kill every source evaluation, and glues the resulting rational digit recurrences. Cramer's rule bounds the initial source representation; growth then contradicts that bound. Rank deficiency is allowed throughout.

After enlarging the geometric sum, convexity in N reduces the first range to its two endpoints. With L_0=N_0-1 and e=N_s-2N_0+1, the evidence checks only the exact integer inequalities

    N^N B^2 p^(2N+4)<4^(N-1)(p-q)^2q^(4N),
    p^(2e)4^(L_0-1)>4L_0^(L_0+4)q^(2e).

| p/q | B | N_0 | N_s | Excluded path length in transitions |
| --- | --- | --- | --- | --- |
| 9/8 | 10 | 4 | 185 | 370 |
| 243/128 | 10^100 | 90 | 17702 | 35404 |
| 243/128 | 10^500 | 717 | 15686 | 31372 |
| 243/128 | 10^900 | 1797 | 13300 | 26600 |
| 2187/2048 | 10^1000 | 445 | 17028 | 34056 |
| 2187/2048 | 10^10000 | 5890 | 339161 | 678322 |
| 2187/2048 | 10^100000 | 90450 | 7086296 | 14172592 |

The exact endpoint comparisons are the certificates; numerical searches or cached success are not premises. The last conductor uses y_(2N_s), so a length of 2N_s-1 would be insufficient. These are finite source exclusions, not a finite reduction of an infinite target.

## Keep the affine bank

For GE_bin the normalized integer is y=(115x+251)/36 after guarded entry. If an ordinary original x precedes the first block, whose bank is c in {251,287}, then

    y_1=(27945x+115c+32128)/4608.

Thus an infinite path would have y_1>=B and hence only

    x>=ceil((4608B-65133)/27945).

It does not follow that this earlier ordinary x itself is at least B. In the eleven-letter class y=139(x+17)/128, so y>=B gives x>=128B/139-17; in the three-letter class y=(x+5)/2. For a chart reached from an earlier time, [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/block_classes|use its unreduced full original bank]].

No larger finite census or source floor supplies the missing unbounded estimate. The next link is the source-specific useful direction described in [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/height_and_roots|the quantitative root analysis]].
