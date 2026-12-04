---
name: theory/g0_cycles/L11492_native_run_end_separation/_proof
title: "Separation of nearby native run-end levels \u2014 argument"
desc: "Author-recorded argument, precise premises, and exact computational reduction."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Separation of nearby native run-end levels — argument

***

Write `x=x_0`, `x'=x_t`, `a'=b`, `s'=u`, `g'=h`, and
`Delta=2k-t-2(g'-g)`. The native word `U` has affine form
`T_U(v)=(3^k*v+c_U)/2^t`, with `c_U>=0`. Put

    L=c_U+2^t*a'-3^k*a=2^t*(x'+a')-3^k*(x+a).

This integer is nonzero. If it were zero, `T_U(-a)=-a'` would be an integer.
Since `3^k` is invertible modulo `2^t`, this would force `x=-a mod 2^t`,
contrary to the oddness of `x+a`. This is where the actual integer source
word and the odd run-end sum enter.

If `g'>g+k`, then `t+Delta=2(g+k-g')<0`, so `t<=5`.
Moreover `3^(g+k)` divides `L`. Enumerate every binary word of length
1 through 5 and every pair `a,a' in P`. For each nonzero `L`, its valuation
gives `g<=v3(L)-k`, hence `x<=137*3^g-1`. The exact maximum of this
upper bound is 33290.

Otherwise put `j=g+k-g'>=0`, so `2j=t+Delta`, and

    Q=s'*2^t/(s*3^j),
    Pi=2^t*x'/(3^k*x)=product_odd(1+1/(3*x_i)).

The numerator of `Q` is even and its denominator odd, so `Q!=1`.
From `c_U>=0` and the displayed formula for `L`,

    -a/(x+a) <= Q-1 <= (Pi-1)+a'*Pi/x'.

Suppose every row exceeds `B=304641`. With

    lower(t)=2^t/(137*3^floor((t+6)/2)),
    upper(t)=(1+1/(3B))^t*(1+136/B),

we have `lower(t)<=Q<=upper(t)`. Exact rational comparisons show
`lower(58)>upper(58)` and `lower(59)>upper(59)`. Advancing `t` by 2 multiplies
the lower bound by `4/3`, more than the upper bound's multiplier.
Thus `t<=57`.

Enumerating `1<=t<=57`, `-6<=Delta<=6`, integral nonnegative
`j=(t+Delta)/2`, and `s,s' in S` gives

    1-Q >= 1/2241                         if Q<1,
    Q-1 >= 43789593895/70324954583769       if Q>1.

The lower-side extremum is `2240/2241`. It implies
`x<=a*Q/(1-Q)<=136*2240=304640`. On the upper side,
`upper(57)<1+43789593895/70324954583769`, a contradiction.
All enumerations and comparisons are exact in `t1_constants.py`.

For completeness, different odd run-end anchors at the same time satisfy
`3^min(g,g') | a-a'`, so `min(g,g')<=4` and `x<=137*81-1=11096`.
This auxiliary observation is not needed to extend the stated range of `t`.


## Verification record

Author-recorded. The accompanying exact evidence checks the stated finite
obligations; the mathematical reduction and any published input have not
received independent review here.
