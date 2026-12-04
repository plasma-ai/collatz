---
name: theory/g0_cycles/L7916_finite_seam_start_bound/_proof
desc: "An exact numerator maximum bounds every starting value in a fixed returned-sum seam cell."
tags: []
sources: []
created: 2026-10-27T18:45:00Z
updated: 2026-10-27T18:45:00Z
---

# theory/g0_cycles/L7916_finite_seam_start_bound/_proof

***

For a positive t-word of total E, every prefix before letter j is at
most E-t+j. Simultaneously maximize all those prefixes by putting every
excess unit in the first letter. The first numerator term stays 3^(t-1);
the remaining geometric sum is

    rho_max(t,E)=3^(t-1)+2^(E-t+1)*(3^(t-1)-2^(t-1)).

Writing c=3^t, L=2^H, the two path equations are
2^(a+H)*x_t=c*x+rho(u) and 2^(a-H)*y_t=c*y+rho(v).
Multiply the second by L and use x+L*y=L*x_t+y_t=S to get
D*S=rho(u)+L*rho(v). Both positive starts are smaller than S.
The numerator maxima therefore give the asserted complete cutoff.

For (17,27) the exact ceilings for H=1,...,10 are

    52034,86724,156102,294859,572373,1127402,
    2237458,4457572,8897798,17778252.

The largest bound is strictly below 17778252. The checker follows every
odd start from 3 through 17778253 for 17 steps, retaining exactly the paths
that avoid 1. For a high-total path it records (H,x-2^H*x_t); for a low-total
path it records (H,y_t-2^H*y). Equality of keys is exactly the returned sum.
Every matching pair is tested, including paths that coalesce.

There are 8677839 surviving paths, 5510074 high entries, 749541 low entries,
117 matches and no arithmetic guard failure. Put k=x-L*x_t and delta=x-y_t.
The identity U_0*U_t=delta^2-k^2 gives no reversal for any match. Every
match satisfies 20*abs(k)<=7*abs(delta), and equality occurs at

    H=1, x=459, y=243, x_t=233, y_t=479,
    k=-7, delta=-20, S=945, U_0=-27, U_t=-13.

The exact rational maximum abs(k)/abs(delta) is therefore 7/20.
The executable check uses bounded integer arithmetic with explicit overflow
guards; the displayed witness is also reconstructed with arbitrary-precision
Python. These are author finite checks, not a proof of L7906 at other cells.
