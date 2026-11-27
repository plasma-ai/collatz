---
name: theory/spine_potential/L10852_original_band_adjoint_sign/_refutation
desc: "Complete original bands can make strictly positive incoming adjoint contributions despite all signed compensation. Complete argument."
tags: []
sources: []
created: 2026-10-29T00:04:10Z
updated: 2026-10-29T00:04:10Z
---

# theory/spine_potential/L10852_original_band_adjoint_sign/_refutation

***

Use the positive shortcut map T(x)=x/2 for even x and (3x+1)/2
for odd x; lambda_t(z)=3^o_t(z)/2^t. Put sigma=7/20,
w(z)=2^((7/5)v_3(z+1))/(z+1)^(7/4), B_H=[2^H,2^(H+1)), and
W_H=sum_(B_H)w. Let ell(x)=max(1,floor(log_2 x)), R(x)=T^ell(x)(x),
and tau_g(z) be its actual successive sample times. Set

```text
gamma(z)=min{g>=1:R^g(z)<=z/2}, infinity allowed,
p_g(z)=1_(g<gamma(z))lambda_tau_g(z)^sigma,
a(z)=sum_(g>=3)p_g(z),
V_(H,g,q)=sum_(z in B_H)w(z)p_g(z)^q.
```

The threshold belongs to the original z. Every source keeps its complete
actual future; an infinite head and its cycle tail are not removed.

Here b_K(z) sums the prices w(m)Pi_i^(7/20) of every original m in B_K
whose completed reset chain reaches z; Pi_i is its cumulative multiplier.
Use the [[theory/spine_potential/L10843_sampled_half_descent_renewal/_index|original-labelled reset law]],
never a new price w(z) at a destination. Exact positive examples are:

| K | H | g | Contributing originals | Lower numerator | Upper numerator |
| --- | --- | --- | --- | --- | --- |
| 14 | 12 | 3 | 108 | 9451293710256061253 | 9451293710256061960 |
| 13 | 12 | 4 | 9 | 280211758154929698 | 280211758154929769 |

Both enclosing intervals have denominator 6044629098073145873530880.
The first sum has 40 positive and 68 negative original contributions;
the second has seven positive and two negative contributions. All terms
of both complete original bands are included, including the negative
current term when a head exits.

The largest positive term of the first witness comes from m=18710 at
reset root 7496. At local age 3 its original elapsed time and odd count
are (52,32), its current state is 7721, and its next window reaches 37111
with length 12 and nine odd inputs.

To reconstruct the enclosure, for original source m, elapsed t and odd
count o, take the integer twentieth root of the integer part of

```text
2^(28 v_3(m+1)+1600)*3^(7o) / [(m+1)^35*2^(7t)].
```

The root and root plus one enclose 2^80*w(m)*lambda_t(m)^(7/20).
Check both defining twentieth-power inequalities. Multiply the surviving
next interval by 5 and subtract four times the current interval; after
summing, divide by 5*2^80. The evidence enumerates all originals in the
two stated bands, follows every head until its exact half exit, and stops
the reset chain only below 4096. Roots decrease at resets, so none in B_12
can then be omitted. Guards fail on any unresolved finite computation.

This refutes the sign for EACH original band, not the sum across bands.
It does not refute L10849's complete-b contraction or the fixed-source
Green construction. A repair must preserve signed compensation between
different original bands and, where used, different reset depths.
