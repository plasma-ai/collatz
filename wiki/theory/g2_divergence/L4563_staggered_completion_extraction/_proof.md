---
name: theory/g2_divergence/L4563_staggered_completion_extraction/_proof
title: "Staggered completion payment and later depth exits \u2014 proof"
desc: "Complete author-recorded argument with exact hypotheses and remaining scope."
tags: []
sources: []
created: 2026-10-27T01:30:50Z
updated: 2026-10-27T01:30:50Z
---

# Staggered completion payment and later depth exits — proof

***

This proves [[theory/g2_divergence/L4563_staggered_completion_extraction/_index|the displayed claim]] at author standing.

For the actual positive shortcut map put

    P_m(r)=3^{O_m(r)}/2^r,
    K_m(r)=(T^r(m)+1)/P_m(r),
    D(y)=max_{s>=0}(3 v_2(T^s(y)+1)-2s).

K is nondecreasing: its increment is zero on an odd step and 1/P_m(r)
on an even step. D is an attained finite maximum; L4560's exact cutoff
13 bit_length(y+1) computes it. These are actual ordinary integer quantities.

**Staggered extraction.** Fix a finite B. Suppose positive integer sources
m_j and entrance clocks r_j satisfy

    y_j=T^{r_j}(m_j) -> infinity,       K_{m_j}(r_j)<=B.       (1)

For every j suppose there is a finite s_j>=0 with

    D(T^{r_j+s_j}(m_j))<=W                                  (2)

for one finite W. Then one ordinary positive m is divergent H2 and
kappa(m)<=B. No bound on s_j, no lower bound on the exit value relative to
y_j, and no completion test at the exit are needed.

Proof. Since m_j+1<=K_{m_j}(r_j)<=B, the sources lie in a fixed finite set.
Pass to an infinite subsequence with m_j=m. Entrance growth implies
r_j->infinity; finitely many clocks of one integer source have bounded
values. For any r, a later r_j and monotonicity give K_m(r)<=B. An ordinary
positive orbit not tending to infinity repeats a bounded state and is
eventually periodic. Every positive cycle has multiplier less than one,
by its positive affine carry, and then K_m(r)->infinity. Thus m diverges,
K_m has a limit at most B, and its exit clocks r_j+s_j are cofinal.
Equation (2) and L4506 give H2. This proves the assertion. Cofinal r_j may
replace entrance growth in (1).

Apply this with n minimizing kappa over the whole divergent H2 class and
B=theta*kappa(n), 0<theta<1. L683 and integer local finiteness give that
minimum exactly as in L4560. The resulting m contradicts minimality.
The effective entrance condition K_{m_j}(r_j)<=theta*K_n(t_j) suffices.

There is an explicit return to L4560's simultaneous certificates. Choose
theta' with theta<theta'<1. On the extracted m, every exit satisfies
K_m(r_j+s_j)<=theta*kappa(n). For all sufficiently late input clocks t,
theta' K_n(t)>theta*kappa(n). The exit values tend to infinity because m
diverges. Append the actual intervening word to the original inverse word;
these are literal original-source certificates with cap theta'. If the
original t_j are cofinal they may be retained; otherwise choose cofinal
input clocks anew, as L4560 permits. No uniform bound on the extra word
length is imported.

This is a genuine removal of quantitative obligations from the proposed
construction, not a new supplier. In particular it does not mean that one
affordable entrance proves divergence, that every affordable entrance has
a shallow future, or that a family of finite positive realizers supplies
one infinite integer. Cofinal payment is the finite-source extraction.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/companions/completion_budget/staggered_exits/evidence/_index|evidence owner]] identifies the finite checks and their limits.
