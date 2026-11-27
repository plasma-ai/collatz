---
name: theory/spine_potential/L10851_head_moment_decoupling/_proof
desc: "Incoming-law Holder decoupling is sufficient, and its existential moment condition is exactly a sub-three-quarter polynomial head bound. Complete argument."
tags: []
sources: []
created: 2026-10-29T00:04:10Z
updated: 2026-10-29T00:04:10Z
---

# theory/spine_potential/L10851_head_moment_decoupling/_proof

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

The [[theory/spine_potential/L10843_sampled_half_descent_renewal/_index|half-reset renewal]]
gives b(B_H)=O(2^(-3H/4)), completed exits L(x)<=x/2 with
Lambda(x)<=L(x)/x, at most one reset root per band, and payment of
head ages 0,1,2. Its pointwise law is b=w+Qb; heads that never exit feed
nothing to Q but remain in a.

First obtain an explicit source bound. Write A=2^(7/5)<8/3 and
J=floor(log_3(2^(H+1))). Divisor layers and their exact count bound give

```text
sum_(m in B_H) A^v_3(m+1)
 <= [1+(A-1)/(3-A)]2^H+A^J <8*2^H.
```

Indeed the divisor count is at most 2^H/3^j+1, the layer coefficient
is (A-1)A^(j-1), the main factor is below 6, and A^J<2^(H+1).
Multiplying by (m+1)^(-7/4)<=2^(-7H/4) proves the W bound.
Also W_H>=2^(-7/4)2^(-3H/4).

For z in B_H every completed predecessor x has x>=2z. Thus

```text
I(z)<=z^sigma sum_(K>=H+1)2^(-sigma K)b(B_K)
    <=C*2^(-3H/4).
```

Division by the actual w(z) proves the ratio bound. For p=q/(q-1),
Holder at finite head horizons gives

```text
sum_(B_H) I*a
 <= [sum I^p*w^(1-p)]^(1/p) [sum w*a^q]^(1/q)
 <= [sup I/w]^(1/q) I(B_H)^(1-1/q) W_H^(1/q) M_(H,q)
 <= C*2^((1/q-3/4)H) M_(H,q).
```

The fresh term is at most W_H*M_(H,q). Monotone limits justify extended
sums, without assuming the conclusion. Under the stated moment condition
the resulting band costs are O(2^(-delta H)), so their sum converges.
The paid early ages and renewal give D finite; then
[[theory/spine_potential/L10835_complete_diagonal_green_consumer/_index|the sampled diagonal consumer]]
gives L529 at its recorded author standing.

For the equivalence, each z in B_H has w(z)>=2^(-7(H+1)/4), hence

```text
a(z)<=(W_H/w(z))^(1/q) M_(H,q)
     <=C*2^((3/4-delta)H).
```

Conversely, from a(z)<=C(z+1)^(3/4-epsilon), choose a finite
q>max(4/3,1/epsilon) and delta=epsilon-1/q. A normalized q-mean is
at most the band's maximum. This proves both directions. It does not
prove that this stronger polynomial condition is necessary for L529.

Finally, an original m in B_K, K>=N>H, contributes to at most one
reset root in B_H. Its cumulative multiplier there is at most
2^(H+1)/m. Multiplying by its ORIGINAL w(m), summing each original
band, and summing the resulting geometric series gives the stated
omitted-ancestry bound T_(H,N). Therefore any bounded signed d supported
on B_H obeys

```text
<b,d> <= <b^(N),d>+T_(H,N)*max_(B_H)(d)_+.
```

This keeps the known negative terms. It supplies neither a uniform
bound on max(d)_+ nor a uniform negative margin for late-head defects.
The finite positive orbit, original price and actual exit are essential;
no changed-source averaging appears in the argument.
