---
name: theory/g0_cycles/L2633_complementary_denominator_descent/_refutation
desc: "Full complementary cancellation does not force a smaller nonfixed original rank, even for a least changed-forcing cycle. Argument and scope."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2633_complementary_denominator_descent/_refutation

***

Take q=191, p=2, t=12, a=23, and

```text
e=(1,1,2,1,1,2,2,2,1,1,2,3,1,2,2,1,2,2,5,1,4,2,3,2),
x=(89,229,439,377,661,1087,863,695,569,949,1519,1187,
   469,799,647,533,895,719,587,61,187,47,83,55).
```

Every row is 3x_i+191=2^e_i x_(i+1); all states are distinct positive odd
integers. The normalized source denominator is exactly 191. Moreover

```text
Delta_(12,23)=7857167=191*41137,
Phi_2=8920049,
Phi_2 divides rho_e(3).
```

The last divisibility is full prime-power cancellation, not a first-order
condition. There is nevertheless no nonfixed 3x+191 cycle of smaller rank.
The following finite reduction proves this exhaustive conclusion.

For each 1<=s<=K let a_s be the least integer with 2^a_s>3^s. Any positive
3x+q cycle of period s and minimum m obeys

```text
2^a_s <= product_i(3+q/x_i) <= (3+q/m)^s.
```

If an integer B satisfies (3(B+1)+q)^s < 2^a_s(B+1)^s for every s<=K,
every such cycle has an odd minimum at most B. Follow the literal odd map
for K steps from each odd start <=B. Every cycle of period <=K returns from
its minimum, even when some of its states exceed B. Deduplicating returns
and comparing period and maximum decides all smaller ranks.

For q=191,K=24,B=28033, the inequalities and complete enumeration give
exactly two cycles: the fixed point 191 and the displayed cycle of rank
(24,1519). This refutes the statement even if the source is required to
have least nonfixed rank, and even when the proposed target may change its
exponent sum or density.

An odd-gcd counterexample is retained at q=277,p=3,t=21,a=40. Its primitive
source has counts (63,120), minimum 13, maximum 7889, and q divides
Delta_(21,40). For K=63,B=330207 the complete enumeration again gives only
the fixed point and this source. Its full word and values, and the complete
checks, are in the shared evidence assets.

The research [[research/g0_cycles/trace_integrality/controls|rank and height controls]]
also distinguish a source least only inside a normalized-height class from
a globally least source. Neither counterexample is an ordinary positive
integer 3x+1 source. The statement restricted to that domain is not refuted.
