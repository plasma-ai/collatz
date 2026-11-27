---
name: theory/models_computation/growing_burst_arithmetic/L11610_source_dual_minimum_control/_proof
title: "Proof of L11610"
desc: "Complete author argument at the stated scope."
tags: []
sources: []
created: 2026-10-29T12:10:00Z
updated: 2026-10-29T12:10:00Z
---

# Proof of L11610

***

The same recurrence and coprimality calculation as in L11608 gives q^L|s(a). Thus f_N belongs to Hom(K_N,Z). The envelope y_j<=(y0+1)(p/q)^j gives |f_N(a)|<=U_N H(a). Its intrinsic norm is the infimum of the weighted ambient maximum norm over representatives differing by a row-space functional; the coordinate maximum of the unadjusted source vector is only an upper bound, not generally an equality.

Every rational-spanning family of K_N contains a vector outside ker f_N. Its nonzero integer value has absolute value at least d. Therefore the largest norm in any such family is at least d/||f_N||_*. Taking the infimum proves the last-minimum lower bound directly, without a transference theorem. It is a lower price and supplies no upper estimate.

## Exact intrinsic minima on the fixed ceiling control

At each of the seven displayed scales, the retained kernel basis has k-1 independent source-zero rows V and one row with source value +1 or -1. Write h0 for the largest H-norm of these k-1 rows. The certificate contains a rational vector a with f_N(a)=1 and H(a)=Hmin, and a supporting ambient form eta with |eta_i|<=(2/3)^i whose restriction to the whole kernel equals Hmin f_N. Thus |f_N(v)|<=H(v)/Hmin for every real kernel vector, with equality at a. It follows that ||f_N||_*=1/Hmin.

Every retained certificate verifies h0<Hmin. Any nonzero integral dual functional g with norm less than 1/Hmin then satisfies |g(v)|<1 on every row of V, hence g(v)=0. Those rows span ker f_N over Q, so g is a scalar multiple of f_N. A kernel row with f_N=1 makes that scalar an integer. Its norm cannot be smaller than ||f_N||_*. This proves lambda_1(K_N*)=||f_N||_* exactly, including the displayed rational value at N24.

The full primal and dual rational witnesses are in `assets/source_dual_minima.json`. The verifier reconstructs the unchanged path, all digit equations, the basis span, f values, norm equality and supporting-form inequalities. A numerical optimizer was used only for discovery. No asymptotic uniqueness is claimed. At N16 the particular reduced basis has two nonzero source rows, so that basis does not support the corank-one certificate used here.

At N24 the unadjusted ambient coordinate norm is 30723/131072,
strictly greater than the intrinsic value 20617356163113/89957879273290.
This is also an actual-source counterexample to identifying the two norms.

## A finite GE source where the direction is not shortest

On L11608's proper GE source at N4,N8,N10, `assets/source_dual_tests.json` supplies a nonzero coordinate functional independent of f_N. A coordinate a_i has dual norm at most (p/q)^i. The verifier also evaluates f_N on explicit kernel vectors to obtain a lower bound on its intrinsic norm and recomputes the image gcd on a saturated kernel. At all three scales the coordinate upper bound is strictly smaller than the lower bound for f_N/d. Hence the primitive source direction is not shortest there.

These large-source examples precede their paid source transient; they do not refute eventual shortest-direction behavior. Neither shortest-direction uniqueness nor a lower bound on the second dual minimum eliminates the first source ray. On the fixed ceiling control that ray is precisely what permits the genuine positive integer path to persist.
