---
name: research/g0_cycles/trace_integrality/source_transport/arithmetic_limits
desc: "Fully shared block obstructions, foreign-prime scope and the exact fixed-331 ordinary minimum and period bounds."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# research/g0_cycles/trace_integrality/source_transport/arithmetic_limits

***

## Shared determinants do not supply admissible blocks

If Delta divides both the source determinant and the residual modulus
E=D/gcd(D,b), the source gives a periodic unit sequence with zero
whole sum. A length-t block gives the target carry modulo Delta, but
its last exponent is forced by the target total. A zero block with a
nonpositive last exponent is not a literal return.

[[theory/g0_cycles/L2644_shared_window_admissibility/_index|The unbounded
primitive family]] proves this failure at target counts (3,5). Its
source counts are coprime, its determinant has exactly one factor of
five, its forcing is a unit at five, and its period is unbounded. All
vanishing three-blocks have inadmissible closing exponents. It therefore
rules out a prescribed-cell argument using only full sharing and large
source length relative to the unit group. It does not rule out choosing
a different cell or using ordinary b=1.

The complete small coprime census has 21 applicable source-cell cases,
all (7,13)->(3,5). Their 105 admissible phases give no closure. The
conditional periodic-block repair requires a sequence period dividing
both K and t, and gcd(Delta,K/d_0) dividing t/d_0; it has no applicable
case in this census. Its hypothesis is not forced by an ordinary source
theorem here.

## Foreign prime scope

The source relation D|rho_e can be reduced automatically modulo a
target modulus only at a divisor of D. Sharing a prime is not the
same as sharing its full target valuation. The guaranteed common
modulus is gcd(D,Delta), or gcd(E,Delta) for changed forcing.
One cannot cancel a missing target power by asserting that it belongs
to the same prime support. Conversely, absence of a common modulus
does not prove that the actual ordered integer source has no useful
relation at the foreign prime. Ambient residue independence is not an
impossibility theorem for source-conditioned selectors.

The complete proper-window construction L2642 retains a common
integer parameter and finite closing-exponent cap. A shorter period
can justify a larger maximum. The 233/499 and 191/277 controls remain
obstructions to replacing actual closure by an enclosing interval.
They do not refute a law using ordinary forcing one.

For an ordinary primitive source with minimum m and maximum M, a
nonfixed proper-window target starting at y and source phase x_u has
y=x_u modulo 2^(S+1), where S is the retained prefix sum. Equality
y=x_u would force the same closing valuation and a source return at
the shorter period t, contradicting primitivity. Hence
2^(S+1)<=abs(y-x_u)<max(y,M), and t<=S+1<log_2(max(y,M)).

There is also a conditional quantitative bound. Write
beta_i=2^S_i/3^i and s_i=sum_(j<i)beta_j. Source rows give
beta_i*x_(u+i)=x_u+s_i/3 and therefore
s_t<=3*x_u*((1+1/(3m))^t-1). The target numerator is
3^(t-1)*s_t. Consuming
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's
published-source-qualified effective measure]] gives
Delta>3^t*ln(2)/(360*t^(133/10)), so

```text
y < 519.4*t^(133/10)*(exp(t/(3m))-1)*x_u.
```

If t<=3m, this implies y<298*t^(143/10)*M/m. Since source rows
also give 2^S>=3^(t-1)*m/M, a successful target in that range obeys

```text
(t-1)*log_2(3)
  < log_2(M/m)+log_2(max(298*t^(143/10)*M/m,M)).
```

This author-derived bound restricts an existing target's length. The
condition t<=3m belongs to the simplified bound, and L328's source
qualification remains attached. No existence or attainment assertion
follows from it.

## Fixed residual 331

For alphabet {1,31}, residual Q=331, the normalized integer rows are
2*z_next=3*z for low rows and 2^31*z_next=3*z+331 for high rows.
[[theory/g0_cycles/L2645_fixed_residual_331_bounds/_index|The minimum and
count bound]] uses the smallest positive integer high-state residue,
an increasing run map, and exact rational logarithm bounds to give

```text
minimum high z >= 1611901092819505566274791,
minimum original x >= 14609375450014855200767,
K >= 6667214361676.
```

The period conclusion combines A=K+30n with ord_331(2/3)=11.
It does not consume L328 or assume coprime counts. The proof contains
the rational interval certificate, so no rounded logarithm or hidden
large numerical threshold is a premise.

The product identity and exact two-adic/three-adic run valuations also
hold for nonintegral rational anchors. All 5755 anchors in the declared
two-high/three-high domain have that defect and lie below the necessary
ordinary high minimum. The complete changed-forcing control has high
constant 331*b, so it cannot be used as an exception to the ordinary
bound. Arbitrary high-row count and full denominator cancellation
remain open. The quantitative bound makes a few additional high-row
enumerations irrelevant to surviving ordinary sources; a uniform
integer anchoring argument is the missing input.

These are necessary source restrictions and exact counterexamples to
weakened suppliers. They do not constitute a lower-rank ordinary target.
