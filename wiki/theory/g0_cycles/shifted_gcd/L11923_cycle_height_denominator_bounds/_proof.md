---
name: theory/g0_cycles/shifted_gcd/L11923_cycle_height_denominator_bounds/_proof
title: "Proof: Cycle height and denominator bounds"
desc: "Cycle height and denominator bounds."
tags: []
sources: []
created: "2026-10-29T18:15:00Z"
updated: 2026-10-29T18:20:58Z
---

# Proof: Cycle height and denominator bounds

***

Put a=3^266,b=2^422 and use the exact K of the source-switching owner,
C=K/5. A word with m letters and n B letters has
S_tot=422m+n, R_tot=266m+n and Q=2^S_tot,P=3^R_tot.
For D>0 let Lambda=S_tot ln2-R_tot ln3>0.

L328 consumes Rhin's 1987 Proposition as published; it does not reconstruct
its proof. Its specialization with u0=0,u1=S_tot,u2=-R_tot gives
Lambda>=S_tot^(-133/10), since S_tot is the largest coefficient.
For t>0, 1-exp(-t)>min(t,1)/2. Hence

    D>2^(422m)/(2*(423m)^14)>2^(408m-113).

The last inequality uses m<=2^(m-1) and 423<512. As C<2^228 and
5^m<2^(3m), the displayed bound exceeds C*5^m because 405m>341.
L11914 gives gcd(D,S)<5^m for its three-jump profiles, including full
prime-power multiplicities. Ordinary closure D|CS would imply
D<=C*gcd(D,S)<C*5^m, a contradiction. The argument does not cover its
general feasible profiles or arbitrary noncoprime-count components.

For a positive closed orbit at the original K, multiply
Z_next/Z=(3^r/2^s)*(1+K*2^s/(3^r*Z)) around the cycle. The larger
inverse slope is b/a, so

    0<Lambda<(b/a)*K*m/Z_min.

Combine this with Rhin and S_tot<=423m. The exact integer comparison

    (b*K)^10*423^133 < a^10*2^3463

gives the claimed height bound. Positivity of K and the actual phases
supplies the sign; a negative-offset cycle has a different orientation.
The logarithms are those of two and three, not a measure for five.
No assertion about the existence of the orbit is used to drop q=1.
