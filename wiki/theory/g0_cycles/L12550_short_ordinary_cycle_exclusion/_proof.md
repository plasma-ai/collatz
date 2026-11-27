---
name: theory/g0_cycles/L12550_short_ordinary_cycle_exclusion/_proof
desc: "Complete author argument and qualifications for L12550."
tags: []
sources: []
created: 2026-10-29T20:48:16Z
updated: 2026-10-29T20:48:16Z
---

# theory/g0_cycles/L12550_short_ordinary_cycle_exclusion/_proof

This argument uses no linear-forms input. Take a putative nontrivial
ordinary cycle with K positive odd states x_i, literal exponents e_i,
A=sum e_i, D=2^A-3^K>0, Lambda=A ln2-K ln3, and m=min_i x_i. Its product identity gives

```text
Lambda=sum_i ln(1+1/(3x_i)) < K/(3m).
```

Also Lambda=-ln(1-D/2^A)>D/2^A. Therefore

```text
m < K 2^A/[3(2^A-3^K)].                                (8)
```

For fixed K the right side decreases as A increases. Its largest
permitted value occurs at a=bit_length(3^K), the least integer with
2^a>3^K. For each K=1,...,8191 compute the exact integer bound

```text
floor((K*2^a-1)/[3(2^a-3^K)]).
```

The maximum is 4,687,852, at (K,a)=(7621,12079).

The full evidence short-period replay then checks every odd n from 3 through that bound in
ascending order. It follows the exact accelerated ordinary orbit until
the first odd x<n. Strong induction, beginning with 1, proves that
every tested n reaches 1. The program has an explicit failure cap on
unfinished paths; reaching it is an error, never acceptance. Python
integer arithmetic has no fixed-width overflow.

The full exact domain has these checkable totals:

- 2,343,925 odd starts, all with a strict smaller positive odd landing;
- 8,174,244 actual odd transitions;
- largest odd state seen 439,600,764,977;
- longest tested prefix 141 rows, starting at 1,126,015.

Thus no nontrivial cycle has K<8192 at the standing of this exact author
computation. This closes the finite interface in this argument; it
does not amount to a uniform cycle exclusion. The evidence --quick mode omits this induction check and does not verify this claim.
