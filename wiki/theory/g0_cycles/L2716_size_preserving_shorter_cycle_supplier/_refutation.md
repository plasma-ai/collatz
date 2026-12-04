---
name: theory/g0_cycles/L2716_size_preserving_shorter_cycle_supplier/_refutation
desc: "Full unit U and source values above the forcing do not guarantee any shorter cycle whose minimum remains above that forcing."
tags: []
sources: []
created: 2026-10-28T04:55:18Z
updated: 2026-10-28T04:55:18Z
---

# theory/g0_cycles/L2716_size_preserving_shorter_cycle_supplier/_refutation

***

Use f=251 and the positive exponent word

```text
(1,1,1,1,3,1,1,1,2,1,1,1,4,2,1,3,1,1,1,1,1,1,3,2,2,
 1,1,1,1,1,1,3,2,1,1,1,3,1,1,1,1,1,1,2,5,3,1,3,3,2).
```

Literal iteration from 1445 gives 50 distinct positive odd phases and
returns with total 80. All valuations are exact. The source has

```text
t=25, a=40, D=252223018333, M=1946800237219,
S_0=12313/251, U_0=-3, h_0=-2.
```

The complete rotated numerator calculation gives integral U at every phase,
nonconstant H with maximum six, and minimum 1445>5*251. The source word and
values are the exact forcing-251 input in
[[theory/g0_cycles/L2113_forcing_covariant_half_cell_descent/_index|L2113's refutation]].
Only that input is reused; its false supplier is not a premise. The shared
evidence reconstructs all source phases and the properties just listed.

Let a putative shorter cycle have n odd steps, exponent total b and
minimum m>f. Multiplying its literal equations gives

```text
2^b=product_j(3+f/x_j),
3^n<2^b<4^n,
2^b<=(3+f/m)^n.
```

Thus b runs through every integer from bit_length(3^n) to 2n-1. For each
such pair, the least positive integer B with

```text
(3B+f)^n < 2^b*B^n
```

exists, and the target must have odd minimum m<B. The displayed ratio is
strictly decreasing in B, so exact doubling and integer bisection find
this bound. This is the same product bound used in L2113, now applied to
every shorter period rather than just the half cell.

For n=2,...,49 there are exactly 484 possible pairs (n,b). The complete
minimum search examines 530111 odd candidate minima m>251; its largest
strict bound is 299214. Starting at each candidate, take n exact odd
3x+251 steps. Reject if an iterate is below the proposed minimum, or if
the accumulated exponents plus one for each remaining step exceed b.
Neither rejection can discard a cycle presented at its minimum. Accept
only exact return with exponent total b. There are no accepted candidates.
Repetitions are included, so no shorter primitive cycle is omitted.

Period one is excluded analytically: its positive fixed point would be
f/(2^e-3)<=f. Consequently all shorter periods are covered. The evidence
also replays the literal cycle from 91: its primitive period is 40, its
total is 74, and its minimum is 91. Since the point f belongs to the
fixed cycle f, every shorter nonfixed cycle for this example must have
minimum strictly below f.

The unit-normalized source has nonordinary S. This is not a counterexample
on the globally least ordinary unit domain. It rules out repairing the
forcing-uniform half-target supplier merely by dropping the exact half
period while retaining the size of the output.
