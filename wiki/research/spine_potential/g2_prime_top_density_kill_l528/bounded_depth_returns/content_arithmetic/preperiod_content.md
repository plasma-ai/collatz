---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/content_arithmetic/preperiod_content
title: Preperiod content and primitive periods
desc: Matching terminal depth symbols account for all preperiod powers of three, while a primitive period can still have exponential odd content.
tags: []
sources: []
created: 2026-10-25T00:50:00Z
updated: 2026-10-25T00:50:00Z
---

# Preperiod content and primitive periods

***

These author-recorded calculations refine
[[theory/g2_divergence/L1019_original_seed_periodic_certificates/_index|the complete periodic certificate]]
at complete P5 depth-block cuts. They explain which cancellation
comes from a preperiod and which remains a periodic arithmetic issue.
All depths in this page are two or three, with one even step per run.

## Exact preperiod content

Let the preperiod v have length a, odd count r and transformed
deposit E_v, and let the nonempty period u have length p, odd count
s and deposit E_u. Put Delta=3^s-2^p>0. Its form in the original
z_0=n+1 coordinates is

```text
A=3^r Delta,  B=Delta E_v+2^a E_u.
```

Both coefficients are positive. Since Delta is coprime to six,

```text
gcd(A,B)=3^min(r,v_3(B))*gcd(Delta,E_u).                 (1)
```

Strip matching terminal depth symbols from v and the backward
periodic extension of u, rotating the last symbol of u to its front
at each strip. If the stripped symbols have total odd count h, direct
affine composition shows that the original pair (A,B) is exactly
3^h times the shorter-preperiod pair. Stop when v is empty or its
last symbol differs from that of the rotated u. Then

```text
min(r,v_3(B))=h       if v is exhausted,
min(r,v_3(B))=h+2     otherwise.                       (2)
```

To check the mismatch case, call the distinct remaining last depths
d and e, with shortened deposits E_v' and E_u'. For any nonempty
depth word of length l, its deposit is `2^(l-1)` modulo three and
is a 3-adic unit. Expanding the remaining B gives

```text
B=3^d Delta E_v' + 2^a 3^e E_u' + 2^(a-1)3^s.
```

If d=3,e=2, the second term has exact valuation two unless u' is
empty, in which case the third term does. The other terms have
higher valuation. If d=2,e=3 and v' is nonempty, the first term
has exact valuation two. If v' is empty, the remaining r=2 already
caps the valuation at two. This proves (2), including one-block
boundary cases. Exhaustion leaves no remaining power of three in A.
Cyclic rotation preserves `gcd(Delta,E_u)`, by the same composition
identity and coprimality with two and three.

Thus preperiod cancellation is cut movement through an already
periodic suffix, plus at most an extra factor nine. The separate
periodic content in (1) cannot be discarded.

## A primitive-period counterexample to subexponential content

For k>=1 take the depth word

```text
W_k=2 (23)^(k-1) 2 3 (32)^(k-1) 3.
```

It has 4k depth symbols, shortcut time 14k and odd count 10k. Its
cyclic word has exactly one occurrence of 22 and exactly one of 33;
therefore it has no proper cyclic period.

Put U=243^k, V=128^k, R=(U-V)/115. Direct composition gives

```text
Delta=(U-V)(U+V),
E=4R(51U+43V),
gcd(Delta,E)=R.
```

For the deposit computation write f_2(z)=az+c, f_3(z)=bz+c with
a=9/8, b=27/16, c=1/2, and P=ab. With t=P^k, the first half
of W_k has multiplier (a/b)t and additive part
`c(a+1)(t-1)/(P-1)`; the second has multiplier (b/a)t and additive
part `c(b+1)(t-1)/(P-1)`. Composing gives the fixed point
`-4(51U+43V)/(115(U+V))`, yielding the displayed deposit.

Moreover `gcd(U+V,51U+43V)=1`: subtract 43(U+V) and use
coprimality of U,V and oddness of U+V. The second expression is
coprime to 115, since U=V modulo 5 and modulo 23 with a nonzero
residue, and 94 is coprime to 115. The claimed gcd follows.

The primitive pair and its height are therefore

```text
(115(U+V), 4(51U+43V)),
h=319U+287V.
```

In particular `log_2(gcd(Delta,E))/(14k)` tends to
`log_2(243)/14>0`. Removing powers of a shorter period does not
make the remaining gcd subexponential. This is a negative rational
periodic root, not a positive divergent integer orbit.

The family by itself contains long alternating subwords, so it does
not decide whether all competing raw certificates could already
provide the same useful surplus. That distinction is settled by
[[theory/g2_divergence/L1021_raw_primitive_surplus_separation/_index|the single-tape separation]],
which uses the more general cancellation of
[[theory/g2_divergence/L1020_complementary_return_certificates/_index|complementary arbitrary half words]].
The [evidence](evidence/_index.md) checks (1)--(2) on all preperiods
and nonempty periods through seven depth symbols, and W_k through
k=100. The infinite statements follow from the identities above.
