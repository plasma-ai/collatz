---
name: theory/spine_potential/L10870_even_return_source_identity/_proof
desc: "Author argument for L10870 at its stated scope."
tags: []
sources: []
created: 2026-10-29T04:27:30Z
updated: 2026-10-29T04:27:30Z
---

# theory/spine_potential/L10870_even_return_source_identity/_proof

***

All quantities have the meanings in the statement. Every equality below is
finite before a nonnegative sum or limit is taken.

## Actual even returns and their guards

An even input E first goes to E/2. Put l=v_2(E+2)-1. The next l
inputs are odd, and the endpoint of these l+1 steps is
S(E)=3^l(E+2)/2^(l+1)-1, a positive even integer. Thus b(E) is the
actual quarter multiplier and B_g(E)=lambda_tau_g(E)(E)^(1/4).
Conversely, S(E)=Y implies

```text
E=2^(l+1)(Y+1)/3^l-2, 0<=l<=v_3(Y+1).
```

For every displayed l, (Y+1)/3^l is odd, so v_2(E+2)=l+1 exactly.
The predecessor is positive and even. Indeed E=0 would require l=0
and Y=0, outside the domain. These are all predecessors; the transfer
formula therefore keeps every arithmetic guard and the even factor.

The ordinary cost of one return is

```text
1+e sum_(j<l)o^j = a0+C0(b(E)-1).
```

Multiplying by B_g and summing telescopes to the asserted finite identity,
including C0 B_G. Every positive integer has a finite all-odd prefix,
since its length is v_2(z+1), so all its subsequent even returns exist.
No termination or contraction is assumed.

## Canonical original-source payment

Given z, write v=v_3(z+1), c=(z+1)/3^v and m=2^v c-1.
Then 3 does not divide m+1 and

```text
T^j(m)=3^j 2^(v-j)c-1 (0<=j<=v),
w(z)lambda_n(z)^(1/4)
 = kappa^v (m+1)^(-7/4)lambda_(v+n)(m)^(1/4),
kappa=2^(17/5)/9.
```

For a fixed root m, put r=v_2(m+1). Its represented originals are exactly
z_v=3^v(m+1)/2^v-1, 0<=v<=r. Their first even endpoint is the same
E=3^r(m+1)/2^r-1, and a(z_v)=r-v. Roots m with 3 not dividing
m+1 biject with positive even E: the inverse uses r=v_3(E+1) and
m=2^r(E+1)/3^r-1. In particular

```text
sigma(E)=(m+1)^(-3/2)o^r,
zeta(E)=(m+1)^(-7/4)o^r sum_(v=0..r)kappa^v.
```

The exact inequalities (7/6)^5<2^17/3^10 and 2^63<3^40 give
7/6<kappa<2^(1/4). Therefore

```text
sum_(v=0..r)kappa^v < [kappa/(kappa-1)]kappa^r
 <7*2^(r/4)<=7*(m+1)^(1/4),
```

which proves zeta<=7 sigma. The same marked-source identity also gives

```text
sum_z w(z)G(z)
 =sum_(3 not dividing m+1)(m+1)^(-7/4)
   sum_(v=0..v_2(m+1))kappa^v sum_(t>=v)lambda_t(m)^(1/4)
 <=7 sum_(3 not dividing m+1)(m+1)^(-3/2)G(m).
```

Here G is the full ordinary-time sum. This is Tonelli on nonnegative
tails; it never subtracts two infinite Green sums.

## Original finite boundaries

The all-odd prefix of z has cost (o^a-1)/(o-1). Consequently, for every
finite N,

```text
G_(a+N)(z)+C0=o^a[G_N(E(z))+C0].
```

Apply the finite even-return identity with N=tau_G(E(z)), multiply by
the unchanged w(z), and group by E(z). This proves the original-source
equality in the statement, with every original clock and boundary present.
The un-killed 81809 rebound is part of its own original contribution.

For completeness, the infinite even-return equality is
G(E)+C0=a0 sum_(g>=0)B_g(E), in extended nonnegative reals. If the
return series is finite, B_G tends to zero and the finite identity gives
the equality. If the series is infinite, that identity forces G(E) infinite.
No cycle tail or source has been removed.

An alternative root-coordinate identity explains why a reset horizon is
unsafe. For 3 not dividing m+1, use r above and set n=(3^r c-1)/2,
c=(m+1)/2^r, v=v_3(n+1), F(m)=2^v(n+1)/3^v-1,
d=e o^(r-v). The parameters r and v cannot both be positive: if r>0,
n+1=(3^r c+1)/2 is not divisible by 3. For N>=r+1, prefix subtraction
in finite sums gives

```text
G_N(m)+C0=a0 o^r+d[G_(N-r-1+v)(F(m))+C0].
```

The right horizon may increase. At m=4102 one has r=0,v=3,F=607,
so it is N+2. The even-return representation avoids a false induction
on these root horizons.

**Verification record.** Complete author argument, tier 0. The accompanying
exact tests check source prices, finite boundaries, conjugation and inverse
guards on their declared domains. They supply no uniform mass estimate.
