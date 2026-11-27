---
name: theory/g1_tower/L3905_variable_depth_seed_banks/_proof
desc: Proof of the exact statement and its scope for ordinary positive sources.
tags: []
sources: []
created: 2026-10-27T20:16:18Z
updated: 2026-10-27T20:16:18Z
---

# theory/g1_tower/L3905_variable_depth_seed_banks/_proof

***

Use T(x)=(3x+1)/2 at odd x and x/2 at even x, with Y=x+1.
Its shifted branches are F_1(Y)=3Y/2 and F_0(Y)=(Y+1)/2;
F_w composes these branches in chronological word order.
The shifted forward map of 10 is

```text
F_10(X)=(3X+2)/4,
F_(10)^r(X)=2+(3/4)^r*(X-2).
```

Also F_h(X)=2+(3^p/2^(p+q))*(X-c-1), since h takes c to 1.
Composing this formula with r=d+1-p copies of 10, and then with
the common suffix 0 1^e 00, gives
F_ac(2^j Y+c+1)=F_w(Y). Counting letters gives len(a_c)-len(w)=j
and counting odd letters gives d+e+1 on both sides. The coefficient
and constant establish the identity, including its offset.

The same finite trajectory proves j>=0. In unshifted coordinates its
affine carry is nonnegative, so 2^(p+q)>=3^p*c. As p<=d+1,

```text
2^j >= 2^(d+2)*(3/4)^p*c >= 3*c*(3/2)^d > 1.
```

Thus the bank is an integer at every ordinary original realizer.
Terminal integrality forces the whole inverse word legal: all
intermediate states lie in both Z[1/2] and Z[1/3]. The inverse
letters preserve shifted positivity. After k further inverse odds,
the stated divisibility and price are obtained by clearing 3^k.
Their integral source is at least two automatically.

The binary realizer class modulo 2^len(w) and the displayed ternary
class modulo 3^k are coprime. Their positive intersection is an
arithmetic progression. If 3^k>2^(j+k), its sufficiently large
members satisfy the strict price. This selects a family of finite
realizers, not the original of a hypothetical infinite H1 orbit.

For example c=1,d=3,e=4,k=9 gives

```text
n_r=92263+20155392*r,
u_r=76799+16777216*r,
T^10(n_r)=T^24(u_r),       r>=0.
```

Both full parity words hold at the base pair. The increments preserve
them and give the same endpoint increment; n_r-u_r=15464+3378176*r>0.
Only a verified finite trajectory of c is used. There is no hypothesis
that all positive integers converge.
