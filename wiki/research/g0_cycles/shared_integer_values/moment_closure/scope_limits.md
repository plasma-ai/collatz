---
name: research/g0_cycles/shared_integer_values/moment_closure/scope_limits
desc: >-
  Exact finite strip bounds, a wide-strip word-growth barrier, and the
  denominator-only scope of the affine p-adic valuation invariant.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# research/g0_cycles/shared_integer_values/moment_closure/scope_limits

***

These results limit specific implications in the
[[research/g0_cycles/shared_integer_values/moment_closure/_index|shared-value
cycle-replacement sketch]]. They do not classify all possible refinements
or justify retiring the ordered integer-set frame.

## The strict context endpoint and finite count

If distinct odd integer states have the same L successive exponents, with
sum S, their transported difference satisfies

    2^S(y_(j+L)-y_(i+L))=3^L(y_j-y_i).

The first difference is a nonzero even multiple of 3^L. Thus a cycle of
diameter Delta obeys 2*3^L<=Delta. Distinctness of all length-L contexts
is assured when 2*3^L>Delta, with safe choice
L=floor(log_3(Delta/2))+1. Replacing this by an unqualified ceiling fails
at equality: the 3x-1 cycle {5,7} has Delta/2=1, but its two length-zero
contexts coincide. [[theory/g0_cycles/L2170_narrow_integer_cycle_bound/_index|L2170]]
already uses the strict threshold.

For theta=log_2 3, each individual cyclic context of a positive unit cycle
has height range at most w'=log_2 R+L/(3a log 2), where R=max Y/min Y
and a=min Y. For 1<=w'<2 put alpha=w'-1, and let C_alpha(q) be the
largest occupancy of a closed arc of length alpha by q successive rotation
points t theta modulo one. Anchoring at a minimum-height position gives

    N_(w')(L)<=(L+1) 2^(C_alpha(L+1)-1).

Indeed each anchored fractional height has one lift to [0,w'] except
those in the length-alpha arc, which have two; the anchored height zero
itself has only one. Summing over at most L+1 choices of the anchor gives
the bound. For any fixed q, block splitting gives the exact estimate

    C_alpha(L+1)<=floor((L+1)/q) C_alpha(q)
                 +C_alpha((L+1) mod q),

with C_alpha(0)=0. This is the finite tool underlying the narrow-spread
argument, not an extrapolated numerical growth rate.

## What a growth rate does not imply

A limsup exponential growth rate alone supplies no polynomial prefactor:
lambda^L exp(sqrt(L)) has rate lambda and exceeds every polynomial times
lambda^L. A limsup permits an epsilon enlargement in the exponential rate,
with its sufficiently large threshold. Width enlargements must also be
retained; no continuity of an entropy function is a premise here. The
small width-error estimate is a fixed-spread statement, not uniform over
unrestricted growing R.

[[theory/g0_cycles/L2181_wide_strip_word_growth/_index|L2181]] gives an
exact wider-strip obstruction: N_14(13n)>=1287^n and 1287^2>3^13. Thus
plain counting of all such strip words cannot supply the comparison needed
at a worst-case context length near 2 log_3 K. Counting only genuinely
integer-compatible contexts, a better diameter bound or a new unit-forcing
condition remain outside this obstruction.

Positive offset controls can refute an offset-independent density assertion.
They cannot refute a statement explicitly using c=1. Finitely many observed
ratios log(Delta/2)/log K do not refute a big-O claim with unspecified
constant and threshold. A counting argument could in principle prove an
exact count of zero; its missing input is a distribution or residue theorem,
not a logical prohibition on counting.

## Pair identities and valuations

For the multiplier-three map, let pi denote the actual successor
permutation. If two states have equal exponent j, then
pi(y)-pi(z)=3(y-z)/2^j. Write P_same for the number of unordered
equal-label pairs, J_same for the sum of their common labels, and n_j for
the size of label class j. Cancelling these pairs against the fact that pi
permutes all unordered pairs gives

    sum_cross v_3(y-z)=P_same+sum_cross v_3(pi(y)-pi(z)),
    sum_cross v_2(pi(y)-pi(z))
      =J_same+sum_(j<k) j n_j n_k,
    product_cross |y-z|/|pi(y)-pi(z)|=3^P_same/2^J_same.

Here cross means unequal source labels. For j<k the numerator of the
subtracted rows has valuation j, so v_2(y-z)=j. Values must be odd
2-adic units for that conclusion. The identities also hold on the relevant
odd rational cycles. They do not by themselves supply integer exclusion.

An affine p-adic isometry preserves distances, not distance from zero.
For the literal positive rational unit cycle (19,31,49)/5, word (1,1,3),
the 19-adic valuations are (1,0,0). For 3x-1, {5,7} has 5-adic
valuations (1,0); the integer offset-59 six-cycle has 7-adic valuations
(1,0,0,0,0,0). Thus constancy of every p-adic absolute value is false.

The valid statement is about negative valuations: if p does not divide
2m and c is an integer, an integral-at-p state stays integral at p. If
v_p(y)<0, then v_p(my+c)=v_p(y), so the negative valuation is unchanged
by the odd affine step. Around a cycle either all states are integral at
p, or they share one negative valuation. Numerator valuations can vary.
These identities remain compatible with rational centers and offset scaling;
they are not an exhaustive account of integer-specific methods.
