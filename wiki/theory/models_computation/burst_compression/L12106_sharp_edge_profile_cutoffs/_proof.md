---
name: theory/models_computation/burst_compression/L12106_sharp_edge_profile_cutoffs/_proof
title: "Sharp quadratic edge cutoffs with paid integral repairs — argument"
desc: "Exact author argument with the original-pair scope and controls."
tags: []
sources: []
created: 2026-10-29T08:30:00Z
updated: 2026-10-29T08:30:00Z
---

# Sharp quadratic edge cutoffs with paid integral repairs — argument

***

Use the [statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/conventions|the fixed-word profile conventions]].

## Exact left-edge cutoff

Let the local window 6n+1,...,9n-1 be `1 0^(3n-2)`, n>=2. Only entry
(i,k)=(1,2n) differs from the zero-word matrix. Set

    g=binom(n,2)-1,
    D'=product_(h=2)^(n-1)(1-Y^h),
    D=(1-Y)D'.

For every integral or rational polynomial kernel row R,

    D' divides R_(2n) in Q[Y].

Indeed, in Q[Y,Y^-1][X] put
`F_R(X)=sum_k Y^binom(k+1,2) R_k X^k`. The unchanged equations i=2,...,n
force divisibility by `product_(i=2)^n(1-Y^i X)`. Division is legitimate
in the Laurent coefficient ring because each leading coefficient is a unit.
Evaluation at X=Y^-1 therefore gives a multiple of D, up to a monomial.
The modified first equation says this value is, up to a monomial and sign,
`(1-Y)R_(2n)`. Cancel 1-Y. D' has nonzero constant term, so Laurent
divisibility is ordinary polynomial divisibility.

In B_t the last coordinate has degree at most t and order at least zero.
For t<g it must therefore vanish. The original kernel vectors with last
coordinate zero have rank n (the construction below supplies n such
independent vectors). Thus B_t cannot have full point rank n+1, and
mu_max>=g. This lower bound is structural, not a failed basis estimate.

## Exact left-edge construction and price

Let G_(n,m) be the Gaussian binomial and write the zero-word rows as

    Z^j_(j+m)=(-1)^m Y^(j(n-m)) G_(n,m),  0<=m<=n.

The shifted rows `Zhat^j=Y^(n(n-j))Z^j`, j=0,...,n, lie in B_0 for the
zero word. On their support k=j+m,

    ord Zhat^j_k = n^2-jm >= o_k,
    deg Zhat^j_k = n^2+m(n-j)-m^2 <= s_k.

The first difference is floor((j-m)^2/4); the second upper allowance is
j(n-j)+(m-j)^2/4 before harmless integer rounding. The coordinate l1
heights are at most 2^n. For j<n the last coordinate is zero, so these n
rows are unchanged by the edge bit.

Define

    U_(n+m)=(-1)^m Y^((n-1)(n-1-m)) G_(n-1,m), 0<=m<n,
    a=(n^2+3n-4)/2,
    W=D' Z^n-(-1)^n Y^a U.

The Gaussian product identity proves TW=0 exactly, as in [[theory/models_computation/burst_compression/L9962_paid_constant_and_edge_ghosts/_index|the exact Gaussian edge-response construction]]. Here it also proves the precise profile bound: both summands
have degree at coordinate n+m at most `n^2-m^2+g`, which is <=s_(n+m)+g,
and both meet the lower profile. W_(2n)=(-1)^n D'. Consequently

    Zhat^0,...,Zhat^(n-1),W are in L_g,
    their values at q have rank n+1,
    H<=2^(2n-1), and mu_max=g.

The last value is nonzero since D'(8/9) is nonzero; independence is
triangular in the first supported coordinates. This is an actual integral
repair, not a quotient lift. Its complete uniform surplus has leading
coefficient `c0-log2(3)=12.30751245...>0`.

## Right edge

For local window `0^(3n-2)1`, only (n,0) changes, by multiplication by Y.
The same Laurent polynomial argument, now using unchanged rows 1,...,n-1,
gives D'|R_0. Since ord R_0>=n^2, a nonzero R_0 has degree at least n^2+g.
At t=g its contribution to equation n has top degree

    n^2+g+binom(n,2)+1 = 2n^2-n.

Every other coordinate contribution has degree at most 2n^2-n-1, by the
upper profile. Hence that top coefficient cannot cancel. Full point rank
requires a row with R_0 nonzero, so mu_max>=g+1.

For the matching construction put

    U_(1+m)=(-1)^m Y^(n-1-m) G_(n-1,m), 0<=m<n,
    W=D' Zhat^0+(-1)^(n-1)Y^(n^2+binom(n,2))U.

U kills rows 1,...,n-1, and its row-n response is `(-1)^(n-1)D`.
The two displayed responses cancel exactly. W and Zhat^1,...,Zhat^n lie
in L_(g+1). The bound follows coordinatewise from the same quadratics;
the second summand needs exactly one more unit of slack at column 1.
The values are triangularly independent, H<=2^(2n-1), and

    mu_max=binom(n,2).

The leading paid margin is again c0-log2(3)>0.

## Scope and the corrected degree target

Already n=4 gives left mu_max=5 and right mu_max=6, refuting all-word
mu_max<=2 and all-word slack-1 jet surjectivity. At n=12 the exact values
are 65 and 66. These examples also refute a uniform all-order o(n^2)
cutoff. They can occur at infinitely many orders of one unchanged word:
put bits at 6*2^j+1 and nowhere else, so the corresponding local windows
are disjoint left-edge windows. This is a binary-word counterexample,
not a hypothetical positive integer orbit.

It does **not** refute a theorem selecting some other cofinal good orders
of each fixed word. Nor does it refute the actual paid supplier. The
explicit repairs show why rejecting the profile method here would be wrong.

The stronger general candidate is

    [DEG-Q] mu_max <= binom(n,2) for every word.

It is **open**. First test: all 2048 order-4 and all 16384 order-5 local
words have full image increment over F_2 at this cutoff. These are modular
screens only; they are not a proof of the integral jet index or the rational
uniform theorem. Exact integer constructions prove the two edge families.
The weaker adequate target is any uniform mu_max<=alpha*n^2+O(n),
alpha<c0/(2log2(3)), or an appropriately proved cofinal version.
