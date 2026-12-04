---
name: theory/g0_cycles/L2699_cyclic_cut_valuation_certificates/_proof
desc: "Affine cyclic cancellation, entire-M divisibility and exact first-mismatch integer spacing."
tags: []
sources: []
created: 2026-10-27T21:55:03Z
updated: 2026-10-27T21:55:03Z
---

# theory/g0_cycles/L2699_cyclic_cut_valuation_certificates/_proof

***

Write A(y)=u*y+b_0 and B(y)=v*y+d_0. The phase x_i is fixed by
B composed with A, hence (1-u*v)x_i=v*b_0+d_0. Subtracting x_i from
A(x_i) gives

```text
x_j-x_i = (b_0*(1-v)-d_0*(1-u))/(1-u*v)
          = J/(2^(2a)-3^(2t)) = J/(D*M).
```

Every rational phase has the same reduced odd denominator f, coprime to
three. By
[[theory/g0_cycles/L2691_modular_transport_conductor/_index|L2691's denominator split]],
full U implies f|D. Therefore M divides J and z=J/M is integral.
Primitivity makes x_i and x_j distinct, so z is nonzero.

Let the identical forward contexts have length l and total c. Their
affine difference satisfies

```text
2^c*(x_(j+l)-x_(i+l))=3^l*(x_j-x_i).
```

Primitivity implies that the contexts disagree before a whole period.
At that first mismatch, 3*x_(i+l)+1 and 3*x_(j+l)+1 have distinct
2-adic valuations. The valuation of their difference equals their smaller
valuation b. Multiplication by three does not change that valuation.
The last display therefore gives v_2(x_j-x_i)=c+b. D is odd, so this is
v_2(z) as claimed. The common context may be empty.

If all phases are ordinary integers, division of their difference by its
exact power of two gives a nonzero odd integer. Since D is coprime to
three, further division by 3^v, v=v_3(z), gives a nonzero integer coprime
to six. Its absolute value is at least one. These are the two exclusions.

There is also a useful weaker context-only consumer. For any common
context of total c and length l, ordinary phases force

```text
kappa=(x_j-x_i)/2^c=(x_(j+l)-x_(i+l))/3^l in Z \ {0}.
```

Thus endpoints within one identical-context class are separated by at
least 3^l. Sorting that class and checking adjacent endpoints can certify
an exclusion even when the whole orbit has large width. This argument
does not assert that any class has a close pair.

At actual changed forcing f the necessary integer quotients are f times
the unit quotients. A rational unit example with a small quotient is
therefore compatible with a valid ordinary forcing-f cycle. The proof of
the first-mismatch identity works for any odd multiplier and odd forcing;
it is not a theorem separating 3x+1 from 3x-1 or 5x+1. Such separation
would have to enter the still-missing certificate supplier.
