---
name: theory/g1_tower/L833_inverse_weight_height_obstruction/_proof
desc: |
  Even and odd inverse chains force the height exponent to equal the
  operator parameter; the remaining positive branch then accumulates
  a uniform cost along arbitrarily long guarded integer chains.
tags: []
sources: []
created: 2026-10-21T17:40:00Z
updated: 2026-10-21T17:40:00Z
---

# theory/g1_tower/L833_inverse_weight_height_obstruction/_proof

The
[[theory/g1_tower/L833_inverse_weight_height_obstruction/_index|claim fixes the operator, positivity and uniform comparison]].
Suppose all its inequalities hold for some `s>0`, real `t` and
positive constants `c,C`.

## The exponent is forced

The even inverse branch alone gives, for every `k>=0`,

```text
phi(z)>=2^(-sk) phi(2^k z)>=c 2^(-sk)(2^k z+1)^t.
```

If `t>s`, then `t>0`, and the right side is at least
`c z^t 2^((t-s)k)`. It tends to infinity at fixed `z`, contradicting
the finiteness of `phi(z)`. Hence `t<=s`.

For the reverse restriction, fix a positive even integer `u` and any
`k>=1`. The actual integer chain

```text
z_j=2^j 3^(k-j)u-1,   0<=j<=k,
z_(j+1)=(2z_j-1)/3
```

has `z_j=2 mod3` for `j<k`. Every state is positive and odd.
Iterating its positive contribution to the operator gives

```text
C(3^k u)^t >= phi(z_0)
             >= (3/2)^(sk) phi(z_k)
             >= c (3/2)^(sk)(2^k u)^t.
```

Therefore `C/c >= (3/2)^((s-t)k)` for every `k`, forcing `t>=s`.
Only `t=s` remains.

## The other positive contribution cannot be discarded

Set `psi(z)=phi(z)/(z+1)^s`, so `c<=psi(z)<=C`. Division of the
operator inequality by `(z+1)^s` gives exactly

```text
psi(z) >= ((2z+1)/(2z+2))^s psi(2z)
          + 1_(z=2 mod3) psi((2z-1)/3).
```

The odd coefficient is one because
`((2z-1)/3)+1=2(z+1)/3`. This retains the literal carrier.

Use the same length-`k` odd chain. Every `z_j>=2`, so its first
coefficient is at least `(5/6)^s`. Retaining that contribution at
each step yields

```text
C >= psi(z_0) >= psi(z_k)+k c(5/6)^s
               >= c(1+k(5/6)^s).
```

The right side is unbounded as the integer `k` grows, a contradiction.
All chains in the argument consist of positive integer inverse states;
no negative fixed point or unproved forward behavior is used.
