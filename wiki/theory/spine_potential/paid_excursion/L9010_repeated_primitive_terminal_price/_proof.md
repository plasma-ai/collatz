---
name: theory/spine_potential/paid_excursion/L9010_repeated_primitive_terminal_price/_proof
desc: "Proof of L9010."
tags: []
sources: []
created: 2026-10-28T07:13:00Z
updated: 2026-10-28T07:13:00Z
---

# theory/spine_potential/paid_excursion/L9010_repeated_primitive_terminal_price/_proof

***

All prefixes of V are coefficient live, since its primitive factors
are live and expanding. Also o>=r and P>Q. The complete affine
carry obeys

    B/P=sum_(i<k, odd)1/(3 lambda_i)<=o/3<=(P-1)/6<P/6.

The penultimate inequality uses 3^o>=2o+1. With D=P-Q,
iteration of the actual literal block gives

    D z+B=(P/Q)^s(D n+B).

This is a positive integer. Coprimality of P and Q implies
P^s divides D z+B, so

    z>=(P^s-B)/(P-Q)>(5/6)P^(s-1)>=(5/6)3^(r(s-1)).

The strict estimate uses B<P^2/6 and s>=2. Since s-1>=s/2,
the square-root-three price follows. For the constant-one 8/5 price,
if s>=3 use (8/5)^s/3^(s-1)<=512/1125<5/6. For s=2,r>=2
use (64/75)^r<=4096/5625<5/6. The remaining r=1,s=2 case
follows from z>5*3/6.

The entry n can be an actual interior state of a larger original
orbit; no freedom to reset that original was used. This bounds the
displayed repeated chain, not all possible ancestor chains ending
at z. It is a terminal form of the divisibility principle in L8997.

At native -5 with V=110, (P-Q)z+B=0 and the positive lower bound
fails. For native five the same argument has square price sqrt(5),
which is below its primitive cap 5/2. For three, sqrt(3)>3/2.
There is no corresponding ordinary positive height for a general
2-adic source.
