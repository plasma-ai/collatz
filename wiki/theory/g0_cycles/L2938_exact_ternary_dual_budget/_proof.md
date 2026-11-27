---
name: theory/g0_cycles/L2938_exact_ternary_dual_budget/_proof
desc: "The shared-word sum identity, exact valuations and backward positive reconstruction for the dual budget equivalence."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2938_exact_ternary_dual_budget/_proof

***

For a word e_0,...,e_(K-1) let B_j=sum_(i<j)e_i and

    C_j=sum_(i<j) 3^(j-1-i)2^B_i.

The opposite forcing compositions on a common prefix are

    y_j=(3^j y+C_j)/2^B_j,
    z_j=(3^j z_alpha-C_j)/2^B_j,
    y_j+z_j=3^(j-K)2^(A-B_j)(y+alpha).             (1)

Suppose first that the native negative-forcing path is positive,
has K steps and total A, and ends at alpha. At phase j its next
exponent e_j is at most A-B_j. The sum of the two next numerators is
3(y_j+z_j), whose 2-adic valuation is at least A-B_j+1, since
y+alpha is even. The negative numerator has exact valuation e_j;
therefore the positive numerator has the same valuation. Induction
from the positive odd integer y constructs positive odd integers
y_j on the positive-forcing path. At j=K, (1) gives y_K+alpha=y+alpha,
so y_K=y. This is the ordinary-integrality step; no integrality of
the starting rational z_alpha was assumed.

Conversely, let the positive cycle have the stated counts. Its full
numerator is C_K=Delta*y. Starting from z_K=alpha and applying the
inverse rows

    z_j=(2^e_j z_(j+1)+1)/3

produces positive rationals with odd numerator and odd denominator.
Their forward negative numerator is exactly 2^e_j z_(j+1), so every
valuation is exact. Full composition gives the prescribed z_alpha.
This works for every positive odd alpha and proves both equivalences.

For an open positive path with total A the same affine calculation
gives z_K=alpha+y-y_K. If this is positive, it is a positive odd
integer, and backward inversion again proves that the entire dual
path is positive and native. The converse follows from positivity
of its endpoint. With alpha=1, beta=z_K is positive odd and hence at
least one, giving y_K=y+1-beta<=y. Equality is precisely beta=1.

The construction does not claim that every smaller y has the required
budget or endpoint. Replacing alpha changes the endpoint by exactly
the same amount: it leaves y-y_K unchanged. The integral-start
parametrization alpha=2t*3^K-y is only a sufficient subclass of
admissible rational dual starts, not a necessary restriction.

The algebra extends to odd multipliers g with 3 replaced by g; it
therefore cannot by itself exclude the native multiplier-five cycles.
Positive 3x-1 source cycles have the opposite defect sign, so a
positive-defect source corridor must not be transferred to them.
The linked research evidence checks both signs and the multiplier-five
controls. This theorem is a consumer, not an ordinary-cycle selector.
