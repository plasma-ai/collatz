---
name: theory/spine_potential/paid_excursion/L11393_two_unit_fejer_charge/_refutation
desc: "Integer enclosures for Fejer masses, their primitive remainder, and an exact sharp-count jump."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/spine_potential/paid_excursion/L11393_two_unit_fejer_charge/_refutation

***

All residues are defined without a floating computation:

    M=8^L, lambda_i=-8^i 9^(-i-1) modulo M,
    A_L={sum_(i<L)e_i lambda_i modulo M:e_i in {0,1}},
    H=2^(L-1), K_H(t)=|sum_(j<H)exp(2 pi i j t)|^2/H^2,
    S_L=sum_(a in A_L)K_H(a/M).

The following outward enclosures have denominator 10^9:

| L | Lower numerator | Upper numerator |
| --- | --- | --- |
| 11 | 1999999999 | 4773849195 |
| 12 | 8412140217 | 9869352385 |
| 15 | 3825446459 | 6707867047 |
| 16 | 11024724135 | 12779639536 |

The lower numerator at 12 minus the upper numerator at 11 is
3638291022>2*10^9; at 16 and 15 the difference is
4316857088>2*10^9. Each independently refutes the statement.

Here is a reproducible rational enclosure for every term. Put
d=min(a,M-a). At d=0 the term is exactly one. Otherwise

    K_H(a/M)<=min(1,M^6/[H^2 d^2(3M^2-5d^2)^2]).

Indeed, for 0<=x<=1/2, sin(pi x)>=3x(1-5x^2/3)>0,
using 9<pi^2<10 and sin t>=t-t^3/6, while the numerator
sin^2(pi Hx)<=1. If 2Hd<=M, also

    K_H(a/M)>=(3M^2-5H^2d^2)^2/(9M^4),

by sinc(Hx)>=1-5H^2x^2/3 and sinc(x)<=1. Otherwise use
zero as the lower bound. Multiply each rational bound by 10^9,
round its lower bound down and upper bound up, and add. The
[[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/evidence/_index|checker]]
does exactly these integer operations and compares the totals.

The same procedure, using
R_(16,32768)=S_(16,32768)-S_(15,4096)/4, gives

    23759780993/4000000000 <= R_(16,32768)
                          <= 35966383494/4000000000.

The identity for R is the Fourier splitting proved in
[[theory/spine_potential/paid_excursion/L11391_signed_admission_consumer/_proof|L11391]].
In particular R>5.939. Since log 4<7/5,
log(9/8)>2/17 and pi^2>9, its proposed cap
kappa=4 log 4/(pi^2 log(9/8)) is less than 238/45.
Thus the specific cap R<=kappa is false too.

There is an integer sharp-count witness:

    A_11 intersect [1,4^11] is empty,
    A_12 intersect [1,4^12]
      ={5545023,6238151,7017920,13256071}.

The checker verifies all twelve admissions for every listed source.
The changing thresholds do not violate nesting of the admission
conditions at one unchanged source. None of these finite failures
rules out S_L=o(L), a subcritical liminf, cancellation after
averaging, or a larger finite remainder cap.
