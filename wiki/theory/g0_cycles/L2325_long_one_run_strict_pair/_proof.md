---
name: theory/g0_cycles/L2325_long_one_run_strict_pair/_proof
desc: "Literal exponent-one divisibility gives a strict pair and, in a six-row run, an original canonical embedding."
tags: []
sources: []
created: "2026-10-27T18:38:32Z"
updated: 2026-10-27T18:42:13Z
---

# theory/g0_cycles/L2325_long_one_run_strict_pair/_proof

***

## Run identity and strictness

Let 2^a_i*x_(i+1)=3*x_i+1 on one positive rational source, with
x_i=n_i/D, D positive and prime to six, and all n_i odd. Suppose
a_0=...=a_(L-1)=1. Iterating x_(i+1)+1=(3/2)*(x_i+1) gives

```text
x_L+1=(3/2)^L*(x_0+1),
2^L*(n_L+D)=3^L*(n_0+D).
```

Since n_L and D are odd,
v2(n_0+D)=L+v2(n_L+D)>=L+1. Also
x_1-x_0=(x_0+1)/2, and multiplication by a signed power of two or
three does not change N. It follows that

```text
N(x_1-x_0)=N(x_0+1)<=(x_0+1)/2^(L+1).
```

The difference is positive and nonzero. Under x_0+1<2^(L+1), it is a
strict ordinary pair. Every adjacent difference in the run is a 2,3-unit
multiple of this one and therefore has the same norm.

## Canonical embedding in the run

Assume L>=6, K>L and x_0>=1. The states x_0,...,x_5 strictly increase,
and each consecutive ratio is at most two, so the floor-height increments
are zero or one. The run identity bounds

```text
2 < (3/2)^5 < x_5/x_0 <= 2*(3/2)^5-1 < 16.
```

If all five height increments were one, x_5/x_0 would exceed 16. Hence
some adjacent pair has equal height. Since x_5/x_0>2, some other label
among these six states has a different height. Use that label as the
third presentation label. The corresponding annular weights have one
equal pair and one different weight. Removing the actual coefficient
gcd gives exactly the pair (+1,-1), up to sign, with zero coefficient
on the third label. This is an original canonical form and has the
norm already bounded above.

The pair also lies in the original attached bounded family: attach the
same oriented pair with p=q=1 to this canonical presentation and remove
the actual combined gcd two. No arbitrary coefficient enlargement is used.

## Finite repairs and scope

The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/evidence/_index|exact replay]]
replaces prefixes of the retained K=15601,E=24727,input-1 word by ones,
moving their even exponent budget to specified remote rows. The retained
modification lists preserve K,E, literal closure and proper positivity.
Lengths 16,24,40,64 and 96 all give strict original canonical forms,
with the actual primitive embeddings checked.

This obstruction is specific to the displayed low run condition. It does
not rule out all faster block laws. The separate retained first test of
six placements of the 3 in (1,1,1,1,1,3) has a strict canonical form and
22 close gaps in its 60-label window, but is not an asymptotic refutation
of that law.

Verification: complete author argument with exact finite tests, tier 0.
The shift x+1 and multiplier 3/2 use q=3,c=1. Applying these identities
unchanged to either control map would be invalid. The result concerns
literal rational sources; it is an obstruction to a proposed supplier
repair and does not by itself exclude integer cycles.
