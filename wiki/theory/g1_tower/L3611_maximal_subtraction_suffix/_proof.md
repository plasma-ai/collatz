---
name: theory/g1_tower/L3611_maximal_subtraction_suffix/_proof
desc: Subtracting below the cut decrements the high quotient at most once, and either outcome leaves a zero immediately below the retained suffix.
tags: []
sources: []
created: 2026-10-27T03:07:55Z
updated: 2026-10-27T03:07:55Z
---

# theory/g1_tower/L3611_maximal_subtraction_suffix/_proof

***

Let h=bit_length(b), t=max(L,h), and suppose t<U. Since b<2^t,
write z=q*2^t+r with 0<=r<2^t. The high quotient of y is q when
r>=b and q-1 otherwise. The lowest bit of q is one, because bit t
belongs to the given run. Thus subtracting one changes just that
lowest one to zero, with no further borrow. The bits t+1,...,U-1
stay one and bit U stays zero.

If r<b, bit t of y is zero. Therefore the nonempty interval
[t+1,U) has a zero at each boundary and is maximal.

Suppose r>=b. Bit t of y remains one. Its lower part is r-b.
If t=L, maximality of the original run gives r<2^(t-1).
Here t>=h>=1, so this assertion has no zero-index exception.
Consequently r-b<2^(t-1). If instead t=h>L, then
b>=2^(t-1), while r<2^t, again giving r-b<2^(t-1).
In both cases bit t-1 of y is zero. Hence [t,U) is maximal.

These two cases exhaust all nonempty guaranteed suffixes. No conclusion
is asserted when the cut is at or above U, or when the one remaining
bit is erased. The subtraction may leave other one-runs below the cut;
this argument neither counts nor discards their possible value.

In a complete positive-toll reset, a maximal interval [l,K) of
3^a*m-1 gives a maximal interval [k+l,k+K) of
2^k*3^a*m-1. Subtract b=3^a*A0. The phase-specific rule keeps the
suffix above max(k+l,bit_length(b)), deleting one further bit if
it is zero. The theorem applies exactly to this rule. The inserted
bottom interval [bit_length(A0),k) is itself maximal when nonempty:
the bit below it is zero by the leading bit of A0, and the bit at k
is zero because m-1 is even. Induction therefore shows that recursively
transporting just these guaranteed maximal suffixes, then completing
them, produces the same intervals as suffix transport alone.

This last statement concerns the phase-specific cut. A common cut chosen
from a larger endpoint can truncate an interval more than its own phase
requires; recovering that additional truncation is a different operation.
Negative-toll addition is also outside the stated subtraction law.
