---
name: theory/g1_tower/pointwise_slack/L8841_prefix_relation_lifts/_proof
desc: |
  Complete author-recorded argument for L8841.
tags: []
sources: []
created: 2026-10-28T04:58:45Z
updated: 2026-10-28T05:10:19Z
---

# theory/g1_tower/pointwise_slack/L8841_prefix_relation_lifts/_proof

[[theory/g1_tower/pointwise_slack/L8841_prefix_relation_lifts/_index|Statement and standing]]


## First change

No nonzero constant coefficient vector annihilates the positive sum.
If a_0=...=a_j and a_(j+1)!=a_0, reduction of the relation modulo
2^B_(j+1), followed by division by its odd factor and by 2^B_j,
gives

```text
a_0 3^D_j m_j+a_(j+1)C_j = 0 mod 2^K_j.
```

The edge equation and odd C_j give the claimed divisibility. A nonzero
integer multiple of 2^K_j has absolute value at least 2^K_j, whereas
the difference of two coefficients has absolute value at most twice
their sup norm.

## Integral kernel quotient

The gcd of the first j+1 leaves is
g_j=3^(E_n-E_j)d_j. The first leaf is odd, the last has the uniquely
least ternary valuation, and powers of two and three are units at
every remaining prime; these facts give the formula prime by prime.
In a relation ending at coordinate j, g_(j-1) divides a_j x_j.
Consequently g_(j-1)/g_j=q_j divides a_j. Conversely, Bezout for
the preceding leaves gives a relation with a_j=q_j. Its last-coordinate
zero subgroup is precisely the old kernel. This proves exactness over
the integers, not merely over the rationals.

Write the old prefix g_(j-1)u and the new leaf g_j t. Then gcd(u)=1,
gcd(q_j,t)=1, and g_(j-1)=q_j g_j. A relation with last coordinate
q_j has old dot product -t with u. Its representative perpendicular
to the old real kernel is therefore -t*u/Q.

## Complete denominator

Since gcd(u)=1, the least denominator of -t*u/Q is Q/gcd(Q,t)=L.
Clearing it gives (-(t/b)u,q_j L). The gcd of these coordinates is
gcd(t/b,q_j Q/b)=1, using gcd(t,q_j)=1 and gcd(t/b,Q/b)=1.
Thus the cleared vector is primitive and gives its exact projective
height, not only an upper bound.

When j>=2, the first two coordinates of u are odd and later ones
are divisible by four. Hence Q=2 mod 8. All but the last coordinate
are divisible by three, so Q=1 mod 3. The integer t has binary
valuation B_(j-1)>=2 and odd part C_(j-1)/d_j. Thus b has exactly
one factor two and no factor three, and b<=2C_(j-1)/d_j. This proves
both conclusions for L. Its source term also gives

```text
L >= 3^(2E_(j-1))(M/d_(j-1))^2/(2C_(j-1)/d_j).
```

## Quotient volume and limits

Put V_j=(x_0,...,x_j). The projected generator has length
ell_j=q_j ||V_j||_2/||V_(j-1)||_2. Their product is
||V_n||_2/d_n, the covolume of the saturated full kernel. Projection
need not preserve the first-change lower bound, since it need not
preserve integer coefficients. The relation
(C_0/g,-3^D_0 M/g,0,...,0), g=gcd(M,C_0), survives every extension.
Thus the global first minimum has a fixed upper bound on an infinite
path; it cannot be forced upward by later clocks alone.

The integer arguments transport to signed tolls with their signs and
to multiplier five with powers of five. They are not on their own
a distinction between the three dynamical systems. The positive
bounds on later projection data require positivity separately.
