---
name: theory/g1_tower/L3736_complete_return_energy_overrun/_proof
title: Proof of the complete return energy overrun
desc: The exact source trajectory has one matching positive-lag increment; full rational and finite-polynomial norms expose the return forcing without a lost normalization.
tags: []
sources: []
created: 2026-10-28T02:16:32Z
updated: 2026-10-28T02:16:32Z
---

# Proof of the complete return energy overrun

All norms use normalized Haar measure in s,u. The literal source is

    3,5 | 8,4,2 | 1,2,1,2,... .

The initial odd run has depth two, and cut five includes the entire
following even run. No terminal state is dropped.

Put beta=(3-sqrt(5))/2, so 0<beta<1 and beta^2=3beta-1.
The only pair (t,l), l>=1, with x_(t+l)-x_t=2l is (0,1).
Indeed the displayed finite transient checks this for t<=4; once
t>=5 the difference lies in {-1,0,1}, and cannot equal 2l. For
t<=4 and larger l, the later state is at most two and cannot give a
positive difference 2l. Thus this assertion holds for the entire source.

## The complete rational norm

The analytic function h=(1+beta s u^2)^(-1) has constant coefficient
one and square-summable coefficients. Its squared norm is 1/(1-beta^2).
Expanding |h|^2 and integrating hF_M leaves only the equal time and
spatial frequencies, giving

    E_M(h)=(M+1+2 sum_(l=1)^(M-1)(-beta)^l C_l)/(1-beta^2),
    C_l=#{t<M-l:x_(t+l)-x_t=2l}.

For M>=2, C_1=1 and all other C_l are zero. Since
(1-beta^2)^(-1)=(7-3beta)/5,

    E_M(h)=(M+1-2beta)/(1-beta^2)
           =((7M+1)+(1-3M)beta)/5.                       (1)

At M=2 this is 3-beta. At M=5 it is (36-14beta)/5>6,
because beta<3/7. The extra three rows cost 3/(1-beta^2)>3;
their complete cost is not their bare graph norm.

For additional normalization context,
1+|F_2|^2=(3-beta)|1+beta s u^2|^2. Hence h attains the
time-Hardy optimum under h_0=1 at that cut. No such optimality is
needed for the return inequality.

## A finite bidisk polynomial with the same failure

Let h_[L]=sum_(k=0)^(L-1)(-beta)^k s^k u^(2k). Its full
norm and product norm may be evaluated by multiplying every coefficient.
Equivalently, write

    W_M=1+|F_M|^2, E_M(h_[L])=integral W_M |h_[L]|^2.

Spatial and time matching again leave only C_1=1. With L=8 this is

    E_M(h_8)=(M+1) sum_(k=0)^7 beta^(2k)
                     -2 beta sum_(k=0)^6 beta^(2k).      (2)

Reducing (2) by beta^2=3beta-1 gives

    E_2(h_8)=-317808+832039 beta,
    E_5(h_8)=-744192+1948336 beta.                     (3)

For an exact sign certificate take

    3819660112501051517/10^19 < beta
                           < 3819660112501051518/10^19.

The polynomial X^2-3X+1 is strictly decreasing on (0,1), positive
at the left endpoint and negative at the right endpoint. Thus the
interval follows by rational arithmetic. Substituting its endpoints
into (3) gives respectively an interval inside
(2618033/10^6,2618035/10^6) and an interval strictly above six.
These inequalities are recomputed by the checker from the displayed
source and all finite product coefficients. The polynomial has time
degree seven, spatial degree fourteen and h_8(0,0)=1.

The baseline energies E_2(1)=3 and E_5(1)=6 show the asserted
overrun. This finite actual source is eventually periodic, not H1;
the failure concerns uncharged transfer of an old saving only.
