---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/arithmetic_incidence
title: "Shifted-cycle incidence required by a coherent supplier"
desc: "An exact word-root formula and a critical-scale energy bound give a necessary aggregate incidence condition, while positivity and suffix shortcuts fail on explicit complete sources."
tags: []
sources: []
created: 2026-10-27T17:05:33Z
updated: 2026-10-27T17:05:33Z
---

# Shifted-cycle incidence required by a coherent supplier

***

Fix a parity word w of length h>=1 with o odd steps, and write its affine shortcut branch as

    T_w^h(y)=(3^o y+B_w)/2^h,  D_w=2^h-3^o.

Since D_w is an odd nonzero integer, for every integer delta there is a unique two-adic solution of displacement delta,

    y_w(delta)=(B_w-2^h delta)/D_w.                    (6)

Reduction modulo 2^h gives the word cylinder residue -3^(-o)B_w. Induction through the branches identifies this as exactly the residue producing w. Thus (6) lies in that cylinder. It is a positive ordinary integer exactly when the numerator is divisible by D_w and the quotient is positive. Two-adic existence alone implies neither condition.

No two distinct starts with the same word can have the same displacement, because the displacement slope (3^o-2^h)/2^h is nonzero. Cross-word equality remains possible.

## The aggregate necessary condition

For a fixed prefix put

    a_N(h,delta)=#{t<N-h:x_(t+h)-x_t=delta},
    mu_h=max_delta a_N(h,delta).

If the first N states are distinct, mu_h is at most the largest number m_h of distinct roots (6), for one common delta, lying among those original prefix states. Visits cannot be replaced by states when the prefix repeats.

Assume a uniformly bounded coherent scale sum C along unbounded cuts, as follows from either the original retained-bank supplier or the endpoint-paid successor supplier (with the 10/3 allowance included in C). Put

    r=ceil(log_4 N)-1, H=2^r, lambda=H^(-2), q=N/H^2.

For N>256 the prescribed time cutoff is H and 1<q<=4. Coherent costs b_(N,k) are nonincreasing in k. Hence b_(N,r)<=epsilon=C/(r+1). For sufficiently large N, epsilon<1.

[[theory/g2_divergence/L4818_selected_correlation_energy_requirement/_index|L4818's selected-energy requirement]] gives

    R>=N H^2/2-epsilon H^4/[2(1-epsilon)].

Here R sums a_N(h,delta)^2 over eligible positive lag frequencies, but each a_N counts all original starts. At each lag,

    sum_(eligible delta)a_N(h,delta)^2
       <=mu_h sum_delta a_N(h,delta)=(N-h)mu_h.

Combining these inequalities yields

    sum_(h<=H)mu_h
       >=(H^2/2)[1-epsilon/((1-epsilon)q)]
        =(1/2-o(1))H^2.                               (7)

The same bound holds for sum m_h on distinct prefixes. This is an aggregate necessary condition, not a bound at each lag or on a positive fraction of lags without a further upper bound. It is not sufficient for inverse-Gram alignment. It does not show that H2 implies (7), nor refute the desired supplier.

## Positive CRT needs signs and one-orbit incidence

At h=2, words 00 and 11 have (B,D)=(0,3) and (5,-5). Their displacement roots are

    -4delta/3,  (4delta-5)/5.

The first is positive only for delta<0, and the second only for delta>5/4. The denominator moduli 3 and 5 are coprime, yet no delta gives two positive roots. At delta=-15 the roots are 20 and -13.

Choosing denominators with one sign and compatible congruences repairs this positivity issue: a sufficiently large displacement of the appropriate sign makes the CRT roots positive. It supplies no linearly sized compatible family, no incidence of the roots on one original history, and no full-pd membership. Those are additional missing inputs, not consequences of CRT.

The finite census enumerates all words through h=18 and scans |delta|<=2^(2h) for h<=9. Its maximal numbers of positive roots are

    1,3,4,3,6,4,6,11,6.

At h=8, delta=-58530, the eleven roots are

    65431, 65432, 85622, 85624, 1152607, 1152617,
    1152619, 1152637, 1152641, 1152668, 1152677.

Only 65432 and 1152619 are full pd of depth at most two at their starts. Every root's completed forward history contains only that one root from this list. This separates an all-integer root census from one-orbit incidence; it is not an asymptotic upper bound. By contrast, all three roots 62,61,20 of the h=2, delta=-15 displacement occur on the history of 62, and the latter two are shallow full pd starts.

## A common suffix transports a difference, not an equal shift

Suppose two length-h words producing a common displacement delta have a common suffix of length ell with o_v odd letters. Put

    eta=x_u-x_t,
    eta_(h-ell)=x_(u+h-ell)-x_(t+h-ell).

Subtracting their common suffix branches gives exactly

    3^(o_v) eta_(h-ell)=2^ell eta.                     (8)

It gives divisibility and a rescaled difference. It does not give eta_(h-ell)=eta or a shorter equal displacement. In fact for distinct starts the equality would force 3^(o_v)=2^ell.

On source 27, positions 56 and 64 are 61 and 20. Their length-two paths are 61,92,46 and 20,10,5. Both are full pd of depth at most two; both displacements are -15, and their words share the suffix 0. The shorter shifts are 31 and -10. Here eta=-41 and eta_1=-82, exactly as (8) requires.

The valid repair is (8) with all its divisibility and future-incidence conditions. No argument here turns that relation into the mass supply. The corresponding algebra also works for odd multipliers five and for signed-three; it therefore provides no ternary exclusion by itself. [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/evidence/_index|The exact census and completed histories]] retain the witnesses and their finite scope.
