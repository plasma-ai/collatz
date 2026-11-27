---
name: theory/g2_divergence/L12997_shifted_carry_price/_proof
title: "Shifted carry and primitive cancellation"
desc: "The recurrence, primitive core product, cheap-branch coloring and positive plus-one floor are derived explicitly."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# Shifted carry and primitive cancellation

This proves [[theory/g2_divergence/L12997_shifted_carry_price/_index|L12997's
complete price identities]] at author standing. All s_i count the actual
odd steps of one positive integer orbit. The rational originals are
evaluated on that source; they are not asserted to be new integer sources.

## Forced shifted carry

For c=h/b in lowest terms, the actual shifted state evolves by

    X_{i+1}+c=(3(X_i+c)+1-c)/2  at an odd step,
    X_{i+1}+c=((X_i+c)+c)/2     at an even step.

The transported old original P_i q_t evolves by multiplication by3/2 or
1/2 respectively. Subtracting it from X_i+c gives the stated recurrence
for W_i, with W_t=0. At u this difference is

    W_u=(X_u+c)-(3^O/2^L)(X_t+c)=D/(b2^L).

For c>1 the odd injection is negative. For example, the actual step
1->2 at c=5 gives D=2*7-3*6=-4. Thus the positive carry floor below
cannot be extended to arbitrary shifts.

## Primitive comparison and its price

At cut u the two positive values are A/(b2^L), B/(b2^L). Dividing
their integer comparison by g=gcd(A,B) gives primitive absolute
coordinates A/g,B/g,|D|/g. Since their endpoints are positive,
|D|<max(A,B), and H=max(A,B)/g.

Native multiplication leaves cores unchanged. Therefore non6(g)=g0,
and the complete nonnative product is

    CS=(U_t/g0)(U_u/g0)(non6(D)/g0).

The complete-price dictionary of
[[theory/g2_divergence/L12988_paid_source_schedule_compactness/_index|L12988]]
gives Jstar=Y CS/H, where Y=max(A,B)/(b2^L). Hence
Jstar=g CS/(b2^L). If |D|/g is prime to6, its core is itself,
so the formula simplifies exactly to

    Jstar=|D| I/(b2^L)=|W_u| I.

Suppose now min(A,B)>=max(A,B)/2 and CS/H<1/2. If either primitive
endpoint had no factor2 or3, its core alone would be at least H/2.
That would force CS/H>=1/2. Consequently each endpoint contains a
native prime. Their coprimality puts2 on one and3 on the other, leaving
neither prime in |D|/g. This proves the sufficient cheap-branch test.
Without it or direct native-defect coprimality, the full CS formula must
be used.

## The positive plus-one case

For c=1 write Z_i=X_i+1 and d=v2(Z_t). Before the first even step,
successive shortcut steps multiply Z by3/2, so exactly d initial steps
are odd. If [t,u) contains an even step, L>=d+1. Expanding the
positive even injections gives

    D=sum_{t<=i<u, X_i even} 2^(i-t)3^(s_u-s_i)>0.

The first term occurs at i=t+d and has dyadic valuation d. Every
later term has larger dyadic valuation, so v2(D)=d. The carry is zero
before that first even step and becomes1/2 there. An odd step sends it
to3W/2 and an even step to(W+1)/2; both preserve W>=1/2.

The transported old value is 3^O Z_t/2^L, whose denominator is
2^max(L-d,0); the new value Z_u is integral. In the comparable
small-price branch, D/g is prime to6 by the preceding argument, and
Jstar=W I>=I/2. Thus a power-saving price requires
I<=2C_J X_u^eta. This necessary inequality alone does not control W,
the full price, current bodies, source support or terminal transport.

For additional precision in this case, A/g is odd and B/g even.
The cheap branch forces A/g divisible by3 and B/g prime to3.
Equivalently v3(A)>v3(B). This is a constraint on the same endpoint
pair, not an assertion that large ternary content is produced only by
long odd runs.

## Scope and controls

The run relation after d odd steps and one even step is

    3^d m-2^(e+1)m'=-1,

where Z_t=2^d m and Z_{t+d+1}=2^e m' with m,m' odd. It uses
odd parts, not non6 cores. The ordinary prefix11,17,26,13 gives
9*3-4*7=-1. Substitution of the cores instead gives9*1-4*7=-19.

Ternary content can be created by an even step. The ordinary source
172186882 maps to86093441, whose plus-one value is2*3^16. The
exact evidence follows the latter to1 and checks the whole future
full-pd inequality at its depth-one start; its maximum odd run is6.
This disproves identifying that content with a preceding long odd run.

The general signed carry recurrence changes with the affine map. For
an odd rule (aX+epsilon)/2 its odd injection is
(epsilon-(a-2)c)/2. The odd-homogeneous shift is therefore
epsilon/(a-2): it is-1 for signed three and1/3 for native five,
rather than+1. Their cyclic or expanding formal controls do not inherit
the positive plus-one floor verbatim.

Every identity above uses one source's exact evaluations. None invokes
H2, global leastness, a probability model or an infinite supply theorem.
The proof is author-recorded without independent verification. The
finite evidence replays each signed carry by its recurrence, checks
primitive cancellation, and charges the actual prices and leadings.
Its scoped absence results do not prove the general supplier false.
