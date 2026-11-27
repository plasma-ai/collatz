---
name: theory/models_computation/L10903_light_binary_window_selection/_refutation
title: "Light selection from binary noncollision \u2014 refutation"
desc: "A computable relation-avoiding word refutes a bounded-mass supplier while leaving weighted spanning with growing mass open."
tags: []
sources: []
created: 2026-10-29T02:03:08Z
updated: 2026-10-29T02:16:28Z
---

# Light selection from binary noncollision — refutation

There is a computable binary word w such that for every L>=4096 no
nonzero integer vector supported on 0,...,8L, with both signed masses
at most floor(L/32), has constant sums on the first L windows.

Choose independent fair digits. For fixed L, c and integer value t,
let N be the last nonzero coefficient index. Exposing digits in order,
each equation sum c_i w_(i+j)=t determines at most one value of the new
digit w_(N+j). Thus all L equations hold with probability at most 2^-L.
This calculation allows overlap; it does not assume independent windows.

Put m=floor(L/32), D=8L+1. A vector with the stated signed masses is a
difference of two nonnegative vectors of mass at most m. There are at
most binom(D+m,m)^2 such pairs and at most 2m+1 possible t. For L>=64,
m>=L/64 and (D+m)/m<514. Since e<3 and 3*514<2^11,

```text
binom(D+m,m)^2<=2^(22m)<=2^(11L/16),
Pr(a forbidden relation at L)<=L 2^(-5L/16).
```

The union bound is summable. Grouping L=16k,...,16k+15 gives the exact
tail estimate

```text
sum_(L>=4096) L 2^(-5L/16)
 <=256 sum_(k>=256)(k+1)32^(-k)
 =256*32^(-256)*(257/(1-1/32)+(1/32)/(1-1/32)^2)
 <2^(-1262).
```

For computability let V(u) be the sum of the conditional probabilities
of all forbidden events after a finite prefix u. A finite partial sum
is computable by finite enumeration; its omitted tail is at most 2^|u|
times the corresponding displayed tail. Approximate V(u0),V(u1) to
absolute error at most 2^(-|u|-5), and append the bit with the smaller
approximation, breaking ties toward zero. Their average equals V(u),
so the chosen value increases by at most 2^(-|u|-4). The total increase
is at most 1/8. Hence V stays below one. A forbidden event, once all
of its digits were fixed, would contribute one, which is impossible.
This specifies a computable witness. Executing its enormous enumeration
is unnecessary for the proof and is not claimed as finite evidence.

Equal length-n windows with starts at most 8n would give a forbidden
relation X^i-X^j of signed mass one. Thus all such windows are distinct
for n>=4096. This also excludes eventual periodicity and supplies the
required eventual noncollision condition.

Take C=28672. A successful budget must have T<7L/log2(243/128)<8L;
the strict inequality follows, for example, from (243/128)^8>2^7.
If L<4096 then 7L<C prevents success. If L>=4096, the construction
forbids the relation even at the larger mass floor(L/32)>=128.
This disproves the stated supplier.

The evidence part `carries` checks the binomial estimates at the stated
finite sample lengths and the exact rational tail; the proof above
supplies the universal reduction. Each finite prefix can have a different
native integer realizer, but no single infinite ordinary realizer is
provided. The refutation therefore does not defeat an additional
integrality-forced property of such a source, nor the exponentially
larger threshold of L10901.
