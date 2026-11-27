---
name: theory/g2_divergence/L4894_one_signed_lag_run_prices/_proof
title: "One-sign comparison, run ledger and exact return product"
desc: "The run-start price pays for intervening multipliers; the return product retains its full signed logarithmic budget."
tags: []
sources: []
created: 2026-10-28T14:20:00Z
updated: 2026-10-28T14:20:00Z
---

# One-sign comparison, run ledger and exact return product

***

**Verification record.** Author-recorded at the scope of
[[theory/g2_divergence/L4894_one_signed_lag_run_prices/_index|L4894]].
The proof consumes the integer-carry recurrence and the completed identity
at their filed scopes. Finite evidence checks these interfaces and controls;
there is no independent review or ordinary-source exclusion.

## Coordinates and sign split

Let T be the shortcut 3x+1 map. For an odd ordinary n>=3 set h=(n-1)/2,
X_t=T^(t+1)n and Y_t=T^t h. With s_z(j) denoting the number of odd
steps in the first j iterates, put

    a_t=s_n(t+1)-s_h(t), p_t=3^max(a_t,0), q_t=3^max(-a_t,0),
    c_t=q_t(X_t+1)-p_t(Y_t+1), E_t=c_t/q_t,
    G_t=3^(s_n(t+1)-1)/2^t, k_t=3^a_t-1.

The lag changes by at most one. Therefore either it visits zero infinitely
often or it eventually has one strict sign. In the bounded-lag case these
give recurrent zero lag, 1<=a<=K, or -K<=a<=-1.

When both ordinary tracks diverge, L4893 gives absolute convergence of

    Phi_t=sum_(v>=1)G_t/G_(t+v),
    L(t)=sum_(v>=1)(G_t/G_(t+v)) k_(t+v),
    E_t=G_t Delta+L(t)/4-k_t/2.                       (1)

Here reciprocal summability gives Phi's convergence on bounded lag. On a
positive lag tail, each coefficient k is between 2 and 3^K-1; on a negative
tail, -k is between 2/3 and 1. Thus

    2 Phi_t <= L(t) <= (3^K-1) Phi_t,
    (2/3) Phi_t <= -L(t) <= Phi_t                    (2)

on the respective tails. At Delta=0, q and k are bounded and q>=1, so
(1)-(2) give constants depending only on K that bound |c| above by a
multiple of Phi+1 and Phi above by a multiple of |c|+1. This proves the
cofinal boundedness equivalence. If Phi tends to infinity, the additive
term in (1) is negligible: |c| is comparable to Phi and has the lag's sign.

The additive term cannot be omitted without this escape condition. A
formal constant nonzero lag, c=0, and two all-one future words give
Phi=2 and L=2k. The carry is zero. This is a formal lock, not a positive
ordinary divergent pair, and does not refute any actual-source supplier.

## The odd-run ledger

Suppose Y is odd on [s,s+d), with |a|<=K through its final endpoint.
Writing f for X's parity, a'=a+f-1. If r of these X steps are even,

    r=a_s-a_(s+d)<=a_s+K<=2K.                       (3)

On a common odd step the integral carry satisfies c'=3c/2. At an
X-even step in this Y run the carry is odd, since the two endpoint
coefficients p,q are odd. Hence a common odd stretch of length l starting
at nonzero carry satisfies

    2^l divides c_start, |c_start|>=2^l,
    c_end=3^l c_start/2^l, |c_end|>=3^l.             (4)

If c=0, the forced X parity is also odd and c remains zero until the
Y run ends. The input then inherits the remaining odd run.

Let d_Z(t)=v2(Z_t+1) and D_Z(t)=sup_(u>=0)(3d_Z(t+u)-2u).
Suppose an actual quiet cut has D_X(tau)<=M. Choose a finite Y run
starting at s=tau+u, of length d, with N=3d-2u>M. If D_Y(tau) is
infinite, choosing a finite witness is sufficient; no maximum is assumed.
Since q_s(X_s+1) is congruent to c_s modulo 2^d, quietness excludes
an input odd run of length d and proves

    j=v2(c_s)=d_X(s)<d,
    j<=(M+2u)/3, d-j>=(N-M)/3.                     (5)

A carry lock at offset i would give an input run of length at least d-i
and therefore input score at least N-5i. Thus no lock occurs at an integer
i<(N-M)/5. Set H=ceil((N-M)/5). The first H starting clocks are nonzero.
Among at most r+1 common odd stretches, one has length at least
(H-r)/(r+1), and therefore at least (H-2K)/(2K+1). Formula (4) gives
a correspondingly large carry at its start and end.

For a bounded-lag pair with input H2 and companion H1, quiet input cuts
occur cofinally while finite companion witnesses can have N-M arbitrarily
large. The preceding conclusion gives limsup |c_t|=infinity. It supplies
neither a bounded-carry recurrence nor an upper budget.

## Paying for the run's initial clock

The large carry in (4) may occur inside the run. Its bound cannot be moved
back to s without paying the intervening multiplier. Suppose more generally
that the first H steps of a Y run have nonzero carry at their starting
clocks and |a|<=K including the endpoint. Let

    A=|c_s|+3^K, B=log2 A,
    r=# X-even steps in these H steps, Q_r=2^(r+1)-1.

The carry recurrence has linear coefficient at most 3/2 and additive
magnitude at most 3^K/2. Induction gives

    |c_(s+i)| <= (3/2)^i A-3^K <= 2^i A.            (6)

If a common odd stretch starts at offset b_i and has length l_i, its
nonzero carry and (4),(6) imply l_i<=b_i+B. Index the r+1 stretches,
allowing zero lengths at boundaries, by b_0=0 and
b_(i+1)=b_i+l_i+1 for i<r. Then

    b_(i+1)<=2b_i+B+1,
    b_i<=(2^i-1)(B+1),
    H+1=b_r+l_r+1 <= (2^(r+1)-1)(B+1).

Rearranging proves

    |c_s|+3^K >= 2^((H+1)/Q_r-1),
    Q_r<=2^(2K+1)-1.                              (7)

If the carry first locks exactly at H, the final odd stretch can be empty;
the same estimate remains valid. Combining (7) with (1)-(2) gives a
corresponding exponential lower bound on Phi_s+1 in the one-sign,
zero-defect branch. It does not give the sharper interior exponent at s.

There is also an exact rational shadow. While Y is odd, the recurrence is
E'=(3^f E+1-f)/2. Thus E-1 follows the shortcut map on rationals with
odd denominators, with parities f. It reaches -1 exactly when c reaches zero.

## Why the direct consumer remains open

For one ordinary source, d<=log2(Y_s+1). The proved lower carry price is
compatible with carry small relative to the endpoints. Write W=G_s/G_(s+d).
The future potential obeys

    Phi_s=sum_(v=1)^d G_s/G_(s+v)+W Phi_(s+d).

With at most 2K X-even steps, the finite sum is bounded in terms of K and
W=2^d/3^(d-r) is small for a long run. A large Phi_s therefore requires
a still larger Phi at its end. A subsequent preparation can contract it.
An upper or inward budget for that preparation, including its entire
original multiplier, is not supplied. Overlapping H1 witnesses cannot
simply be summed as disjoint costs with a common normalization.

## Exact zero-lag excursions

For successive zero-lag visits t<t', put L=t'-t, let S_v be the X weight
through offset v and S=S_L, and define

    A=(1/4) sum_(v=1)^L (2^v/3^S_v)(3^a_(t+v)-1), R=3^S A.

The finite L4893 identity has k=0 at both endpoints. Multiplying by
3^S/4 proves

    3^S c_t-2^L c_t'=R,
    (E_t'/G_t')/(E_t/G_t)=1-rho, rho=A/c_t          (8)

when c_t is nonzero. At successive zero clocks without departure, A=0.
A nontrivial excursion has one strict interior sign, so A has that sign.
No bound on its size follows. If zero lag persisted forever with nonzero
integer carry, each common parity step would reduce v2(c) by one, which
is impossible. Thus recurrent zero lag without merging gives infinitely
many nontrivial excursions.

Product decay alone has no small-factor or small-parameter dichotomy.
The integer-carry path with repeated Y word 011 has forced X word 101:

    (0,3) -> (1,3) -> (0,2) -> (0,3).

Its nontrivial excursion has L=2, S=1, R=1, rho=1/9. The normalized
factor is always 8/9, so the product tends to zero without any factor
of magnitude at most 1/2 and without rho tending to zero. The pair
(-7,-10) on the negative 3x+1 cycle (-5,-7,-10) realizes this control;
negation gives the native positive 3x-1 cycle. It is not a positive
ordinary half-source counterexample.

Even rho->0 is insufficient to force a divergent positive signed sum.
For each m>=3, repeat (+1/m,-1/m) exactly m times. The partial sums
tend to zero but the products tend to zero because
sum_m m log(1-1/m^2)=-infinity. This is a scalar-product control,
not an asserted integer-carry history.

For nonzero factors the exact criterion is

    product magnitudes tend to zero
    iff sum_(k<N) -log|1-rho_k| tends to +infinity. (9)

If eventually |rho_k|<=1/2 and sum rho_k^2 is finite, the criterion is
equivalent to sum_(k<N)rho_k tending to +infinity, by the quadratic
Taylor bound. Neither extra condition is supplied in the slow branch.
Similarly, sum 1/|c_k|=infinity does not imply bounded carry recurrence:
c_k=k+1 disproves that scalar inference. These controls leave the
ordinary-source logarithmic budget and occurrence questions open.
