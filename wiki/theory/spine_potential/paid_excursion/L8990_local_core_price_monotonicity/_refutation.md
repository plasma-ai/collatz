---
name: theory/spine_potential/paid_excursion/L8990_local_core_price_monotonicity/_refutation
desc: "Refutation of L8990."
tags: []
sources: []
created: 2026-10-28T02:25:59Z
updated: 2026-10-28T02:25:59Z
---

# theory/spine_potential/paid_excursion/L8990_local_core_price_monotonicity/_refutation

***

Take m=2^20-1. Its first twenty letters are odd, so at u=20 the
state has coordinates (a,b,d)=(0,20,1). The next state has
coordinates (0,0,1743392201). Direct exact orbit computation gives

    (W_21/W_20)^3=13909598844958422617796084321/85184 > 1,
    (W_24/W_20)^3=829076775161640285987/31250 > 1.

All coefficients through time 24 are live. Since W is positive, the
second inequality is an aligned counterexample to the statement.
The evidence reconstructs these actual states and prices from m.

For context, at an odd step the exact W multiplier is
((b+2)/(b+1))^(2/3)*(u+1)/(u+2). At an even step a=0 and
2^(a'+1)*3^b'*d'=3^b*d+1, so it is
(1/2)*(3/2)^a'*((b'+1)/(b+1))^(2/3)*(d'+1)/(d+1)
times (u+1)/(u+2). The newly created d' causes the displayed failure.
