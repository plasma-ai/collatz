---
name: theory/g2_divergence/L4153_small_rank_return_repetition/_proof
title: "Proof of small window rank supplies affordable repetition"
desc: "Binary windows of small rational rank repeat early, giving a positive original-macro-seed certificate with an explicit preceding-time cost."
tags: []
sources: []
created: 2026-10-26T07:04:33Z
updated: 2026-10-26T07:04:33Z
---

# Proof of small window rank supplies affordable repetition

***

Use the conventions of [[theory/g2_divergence/L4153_small_rank_return_repetition/_index|the exact statement]].

Choose r columns whose coordinate projections are injective on the
rational row span. Each binary row is determined by these r bits,
so there are at most 2^r distinct rows. Pigeonhole among the first
2^r+1 rows gives i<j as stated.

Equality of the windows implies `z_i=z_j (mod Q^m)`, by subtracting
their length-m affine identities and canceling odd P^m. The actual
segment of p=j-i letters satisfies `P^p z_i+E_p=Q^p z_j`, hence

```text
(P^p-Q^p)z_i+E_p=Q^p(z_j-z_i)=0 (mod Q^(m+p)).
```

Pull back through the entire first i letters, as in
[[theory/g2_divergence/L4150_signed_return_certificates/_index|L4150's exact prefix construction]].
This gives A,B and precision 7(m+j). A is positive and odd and
B is positive, so the evaluation at any positive seed is nonzero
and the full common divisor is odd.

Put C=172/115. Positive deposits give
`E_i<=C(P^i-Q^i)` and `E_p<=C(P^p-Q^p)`. Substitution gives

```text
A+B <= (1+C)P^i(P^p-Q^p) <= (287/115) P^j.
```

Primitive odd division only improves the surplus. If n=2m and
2^r<=2m, the lower bound is at least
`(7-2 log_2(243/128))m-log_2(287/115)`. Its coefficient is positive,
so cofinal such scales contradict the fixed positive-integer
inequality of L4150. An additional pre-macro prefix must also be
pulled back; one may not reset the seed at a later anchor.

The exact example `(011)^10`, m=6,n=12, has rank three and equal
windows at 0 and 3. The resulting pair is
`(12251755,16614796)`, with precision 63 and height 28866551.
The proof covers all histories with the stated rank condition,
not only this example.

The range `log_2(2m)<r<=m` is not covered. General H2 returns
need not admit the 23/32 grouping. On 3x-1 cycles the analogous
periodic form can vanish. On 5x+1 positivity survives, but the
corresponding gain uses log_2(3125/128) and does not have the
same linear margin at j=2m.
