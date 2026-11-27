---
name: theory/models_computation/sparse_transport/L8061_marked_progression_full_transport/_proof
title: "L8061: One marked progression carries the full positive transport \u2014 proof"
desc: "A fixed reserve-nine source progression admits every global atom through bounded transport and eliminates the separate other-original remainder."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T15:40:31Z
---

# L8061: One marked progression carries the full positive transport — proof

***

[[theory/models_computation/sparse_transport/L5193_progression_source_transfer/_index|L5193 supplies bounded-clock linear-height ancestors for every fixed two-prime progression]]; [[theory/models_computation/sparse_transport/L8060_mixed_renewal_source_diagonal/_index|L8060 supplies the complete P* originals, internal decoding and exact positive split]].

Fix r0=9, without fixing any future reserve. Its complete original class is

    P*={A*+Delta*l:l>=0},
    A*=101188011517965070184929521047699451,
    Delta=3*2^116=249230249209671726169463823802564608. (1)

Every member is canonical j=2, has the original companion and enters
the initial chain at literal 86, Q clock 23. These are whole-class
identities, established by the original CRT and prefix certificate.

The first part of L5193 applies to every fixed class modulo 2^alpha3^beta.
Its source-comparison proof uses only that fact, the canonical j=2
weight and a fixed finite boundary clock. Apply that proof to (1) and
h=23. For each global canonical source x it constructs an actual ancestor
y in P* at a bounded clock, with y+1<=C rho(x), bounded multiplicity, and a
summable signed path correction. Therefore

    ||w_N(c)||_2<=M||w_N(L^23 a_P*)||_2+B            (2)

for finite M,B independent of N. Their potentially enormous values are
irrelevant to the zero-rate target. This is a reapplication of the held
proof to a subprogression and clock 23, not a claim that the displayed
boundary clock in L5193 was already 23 in every case.


For completeness, the quantitative comparison reuses the following precise construction. The bounded-clock ancestor theorem for a fixed progression gives constants D,C_P and, for each positive three-unit z, a selected y in P* with T^d y=z, d<=D, y+1<=C_P z. A fixed y serves at most D+1 targets. Send a canonical representative h to h if it is a three-unit, and to T(h) otherwise. These two injective branches have different residues modulo three, and their target is below 2rho(h). Reassign c(h)=rho(h)^(-2) to the selected y. The two finite paths to their meeting define a signed G with

    c-r_P=(I-L)G, ||G||_1<infinity,
    0<=r_P<=M a_P*, M=(D+1)C_P^2.

Telescoping bounds the occupation error by 2||G||_1. The 23-edge prefix has norm at most 23||a_P*||_1, yielding (2). Thus the new clock and subprogression satisfy every hypothesis actually used by the earlier transfer proof.

Every P* source enters the stopped mixed grammar. At its finite exit put its unchanged mass alpha_n on the actual first omitted state e_n, and call the resulting measure c_exit. Exact time splitting gives

    ||w_N(c)||_2 <= M (||U_N||_2+||w_N(c_exit)||_2)+B.

The actual exit term is sum_(tau_n<N) alpha_n w_(N-tau_n)(delta_e_n); positivity bounds it by w_N(c_exit). This keeps all mergers after exit. There is no separate other-original term: the ancestor reassignment already carries every global integer atom into P*. Neither the forest's least-atom limit nor the exit norm is estimated here.

## Section height relative to the original

When the initial phase takes A, put K0=245*2^78+81B0. Direct substitution into the original reconstruction gives its next section coordinate

    z_0=(3^73 n+3^18 K0+2^113)/2^116.

The exact comparisons 3^73<2^116 and 3^18 K0+2^113<6*2^116 imply z_0+2<n+8 and z_0+1<7R. Later renewals need not preserve this initial height comparison. The original n,R,m and alpha_n remain fixed through every continuation.

Sublinear full occupation for b*=L^23 a_P* is equivalent to convergence of every positive integer by the faithful positive diagonal and (2); conversely convergence bounds any summable positive source by finite-source approximation. These implications do not construct that occupation estimate. Native control cycles retain their mass and quadratic energy under the same transport principle.


## Verification scope

This is a complete author argument for the stated scope. Exact finite tests check the displayed identities and retained witnesses; they do not extrapolate to unproved continuations. No independent verification tier is claimed.
