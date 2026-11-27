---
name: theory/models_computation/sparse_transport/L5177_sparse_affine_defects/_proof
title: "A lower bound on defects from an affine code"
desc: "A positive integer code below an affine envelope needs logarithmically many defects; infinitely sparse changes only at powers of seven are excluded."
tags: []
sources: []
created: 2026-10-27T00:29:33Z
updated: 2026-10-27T00:29:33Z
---

# A lower bound on defects from an affine code

This is the author proof of [[theory/models_computation/sparse_transport/L5177_sparse_affine_defects/_index|L5177]]. [[theory/models_computation/sparse_transport/L5176_transported_affine_windows/_index|L5176 supplies the window inequality with the actual preceding exponent retained]].

Assume an infinite guarded integer code obeys

    19<=k_i<=b+d(i-1)+e,  b>=19,d>=1,e>=0,

and call i a defect when `k_i != b+d(i-1)`. If the code is clean for
the 5t+1 positions immediately following its first t macros, then in
L5176 take `r=t`, `b_*=b+dt`, and
`K_t<=(b+e)t+d t(t-1)/2`. Exact simplification gives

    log2(Z_0+100)
      > (d/8)t^2 + [66+(287d-28b-47e)/80]t+b-19.     (P10)

For fixed Z_0,b,d,e the right side tends to infinity. Thus, from some
point onward, there is no clean window of length 5t+1 starting after t
macros. If the defect indices are d_j, this implies

    d_(j+1)<=6d_j+1

for all sufficiently large j. There must be infinitely many defects,
since an eventual affine tail is already excluded; alternatively (P10)
applies directly to that tail. Iterating
`d_(j+1)+1/5<=6(d_j+1/5)` gives

    #{i<=N : i is a defect} >= log(N)/log(6)-O(1),   (P11)

where the constant can depend on Z_0,b,d,e. This is a necessary condition
on this bounded-above perturbation class, not a complexity theorem for
all Collatz codes.

For example,

    k_i=20+(i-1)+1_(i is a power of 7)                (P12)

cannot be the infinite code of any positive integer. At t=7^j>=7 the
next defect is 7t, leaving at least 5t+1 clean positions, and (P10) reads

    log2(Z_0+100)>t^2/8+62t+1.

This contradicts a fixed source as j grows. For the original L5170 rank
the lower bound is `log2 R>t^2/8+62t-7`.
This example has infinitely many defects and unbounded centers, while
`M_(n+h)/M_n -> 1` for every fixed h. It is not covered merely by the
fixed-period or lacunary exclusions, nor by assuming an eventual affine
code. The proof uses actual preceding growth, rather than resetting the
height when a clean window starts.

The alternating perturbation `k_(i+1)=20+i+(-1)^i` has a defect at every position relative
to its baseline and no six-term affine subwindow with positive integer
slope. It passes this necessary condition. This explicitly identifies
where the sparse-change repair stops; it does not refute the two-phase
integer exclusion itself.
