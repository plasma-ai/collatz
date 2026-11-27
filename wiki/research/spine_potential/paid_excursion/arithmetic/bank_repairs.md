---
name: research/spine_potential/paid_excursion/arithmetic/bank_repairs
desc: "Exact geometric-tail, renormalized and future-dependent repairs, with their source-payment failures."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/spine_potential/paid_excursion/arithmetic/bank_repairs

***

The [[theory/spine_potential/paid_excursion/L9013_summable_valuation_rank_barrier/_index|summable-bank theorem]]
rules out a specified global certificate class. These repairs keep all
infinite tails and test ways to leave that class. Their failures do not
refute L9005 or all source-dependent certificates.

## Closing the inverse-center orbit

Use the [[research/spine_potential/paid_excursion/arithmetic/least_starts|positive partial map]] A(t)=3t/2 on even t and
B(t)=(9t+1)/8 on t=7 mod 8. The A-inverse orbit of the B fixed point -1
consists of b_j=-(2/3)^j. For 0<r<1, try

    U_r(t)=sum_(j>=0) r^j v2(t+(2/3)^j).

This bank has summable logarithmic height cost. For a=v2(t), u=t/2^a,
the valuations are j when j<a, a when j>a, and a+v2(3^a u+1) at j=a.
Thus the exact infinite sum, including the complete tail, is

    U_r(t)=sum_(j<a) r^j j+r^a[a+v2(3^a u+1)]+a r^(a+1)/(1-r).

Let t_s=2(4^s-1)/3 and z_s=4^s-1. These are positive integers and
A(t_s)=z_s. Direct substitution gives

    U_r(t_s)-U_r(z_s)=r(2s+1)+r^2/(1-r)-2s -> -infinity.

At r=1/2 the difference is 1-s. The proposed log_q(t)-U_(1/2)(t)
therefore has increment log_q(3/2)+1-s, already failing at t=10->15
for q=8/5. The native original edge is 39->59. The same source can
then follow floor(2s/3) more B steps, so a fixed future lookahead does
not remove this counterfamily. It is a family of originals, not an
infinite positive orbit.

The exact original-control test also evaluates this bank on record edges
inside each of the eleven prescribed finite optima, retaining its own
original. For m=27 the edge 31->47 at times 3->4 has zero bank increment
and shifted ratio 3/2<8/5. The m=31 cases fail at their first edge.
The larger and all-odd originals have failing record edges too. The
selected original incoming masses and repeated odd cores are checked
separately and remain unchanged.

## Removing geometric decay by a counterterm

An unweighted renormalization lies outside the theorem's summability
hypothesis:

    R(t)=sum_(j>=0)[v2(t+(2/3)^j)-v2(t)]
        =v2(3^a u+1)-a(a+1)/2.

Each individual sum is finite. On A its increment is a. The edge 10->15
therefore forces c>0 if log_q(t)+cR(t) is to gain one with q>3/2.
But the B edge 63->71 has R increment -3 and height ratio less than 3/2,
so every c>0 fails. No scalar c pays both branches. At t=2^a with a even,
R(t)=1-a(a+1)/2; its absolute source cost is quadratic in log t.
The counterterm fixes the decaying-weight mismatch but loses the other
branch and the required cheap evaluation. More general signed or
history-dependent renormalizations are not excluded.

## Paying the entire future

Let tau(t) count legal A/B steps before exit, possibly infinity, and put
E_H(t)=min(H,tau(t)). At any legal edge t->z,

    E_H(t)=1+E_(H-1)(z).

Hence V_H=-E_H has time-dependent gain one. Its original cost on an
H-step survivor is exactly H. Telescoping to terminal zero does not
remove that payment. This is a valid finite representation of the
unknown future, with no cheap source estimate. The fixed source t=7
has costs 1,2,3,4,4,4 at horizons 1,2,3,4,8,16. Moving sources t=2^H
have cost H. Neither observation supplies a uniform arithmetic bound.

## Rational-input periodicity is insufficient

Any import from a rational-base periodicity theorem would have to match
the adic place, direction, canonical coding and switching branches here.
No such converter is supplied. Rational input alone does not imply an
eventually periodic digit sequence for a rational affine dynamical system.

For an elementary control, J(n)=(3n+(n mod 2))/2 is integral and strictly
increases every positive integer. If its parity coding were eventually
periodic with period r, the period map would be (3^r n+B)/2^r with B>=0.
Its inverse contracts in the 2-adic metric to the nonpositive rational
fixed point -B/(3^r-2^r). The actual integer states are 2-adically bounded,
so iterating that inverse on arbitrarily late states would force the
initial state of the period to equal this fixed point, a contradiction.
The 256-step prefix from 1 is a finite arithmetic control, not a proof of
the general argument. J is not an orbit of the admitted A/B map and does
not refute its avoidance statement.

## Exact scope

The [[research/spine_potential/paid_excursion/arithmetic/evidence/_index|checker]] independently sums the banks on 2048
positive inputs, replays eight counterfamilies through s=128, checks the
literal partial map for all positive t<2^15, checks 25344 rational-height
inequalities, and retains the original finite controls. These verify the
displayed finite identities and witnesses. The general obstruction rests
on its proof, and the uniform rank and source prices remain open.
