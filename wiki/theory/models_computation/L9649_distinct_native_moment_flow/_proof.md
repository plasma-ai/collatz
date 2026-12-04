---
name: theory/models_computation/L9649_distinct_native_moment_flow/_proof
desc: "Exact argument, hypotheses, costs and limits."
tags: []
sources: []
created: 2026-10-28T10:43:46Z
updated: 2026-10-28T10:43:46Z
---

# theory/models_computation/L9649_distinct_native_moment_flow/_proof

***

## Exact native witness

Let T(n)=(3n+1)/2^v_2(3n+1). Take these four paths:

```text
203 -> 305 -> 229 -> 43
451 -> 677 -> 127 -> 191 -> 287
47 -> 71 -> 107 -> 161 -> 121 -> 91 -> 137 -> 103 -> 155
   -> 233 -> 175 -> 263 -> 395 -> 593 -> 445 -> 167 -> 251
   -> 377 -> 283 -> 425 -> 319
559 -> 839 -> 1259 -> 1889 -> 1417 -> 1063 -> 1595 -> 2393
    -> 1795 -> 2693 -> 505 -> 379 -> 569 -> 427 -> 641 -> 481
    -> 361 -> 271 -> 407 -> 611
```

Each arrow is exactly T. The exponent words, in this order, are

```text
(1,2,4)
(1,4,1,1)
(1,1,1,2,2,1,2,1,1,2,1,1,1,2,3,1,1,2,1,2)
(1,1,1,2,2,1,1,2,1,4,2,1,2,1,2,2,2,1,1).
```

The four displayed lists have no common vertex. They contain 46 edges
and 50 vertices, all greater than three. Their weights sum to 73. The
[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/closure_arithmetic/evidence/_index|literal path replay]] checks every arrow, exponent,
distinctness condition and height bound directly with integers.

## Boundary identities

Cancel the internal vertices in each product or power sum. It remains to
compare

    A={203,451,47,559}, B={287,319,43,611}.

The products agree pairwise because

    203*451=287*319=91553,
    47*559=43*611=26273.

The pair sums 654 and 606 are exchanged between these two product levels.
Thus both total sums are 1260, and both sums of squares are
654^2+606^2-2(91553+26273)=559300. This proves product, first-moment
and second-moment equality for the full edge lists.

For P_A(X)=prod_(a in A)(X-a) and similarly P_B, pair the roots as above:

    P_A-P_B
      =(X^2-654X+91553)(X^2-606X+26273)
       -(X^2-606X+91553)(X^2-654X+26273)
      =3133440 X.

At X=-1, the shifted products therefore differ by -3133440. The
boundary sets are disjoint and nonempty; they are not the boundary of a
closed cycle. This proves the claim and the precise failure of the Q2
nonexistence assertion in the
[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/closure_arithmetic/native_flows|native-flow sketch]].

## Scope and controls

The argument uses actual positive integer native edges, not freely chosen
residues or rational endpoints. Nevertheless it has four open components.
Concatenating their exponent words does not identify these displayed
integers with the closed source of the concatenated word. No assertion
about the existence of a nonterminal integer cycle follows.

All complete native control cycles have equal endpoint multisets, so they
balance every product and moment automatically. This example shows that
even a distinct nonclosed native flow can balance the first three selected
statistics. The shift-1 product failure leaves Q01 unrefuted by this
witness. A prospective cycle-exclusion argument must still handle the
exact zero boundary of an ordinary cycle.
