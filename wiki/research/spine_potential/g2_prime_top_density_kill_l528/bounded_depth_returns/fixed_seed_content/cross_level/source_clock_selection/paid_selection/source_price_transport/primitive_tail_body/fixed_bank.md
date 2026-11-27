---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/primitive_tail_body/fixed_bank
title: A fixed earliest bank preserves uniform paid quality
desc: |
  Every eligible primitive original has a literal earliest-bank row whose complete endpoint cost is within one explicit source-dependent factor of its original norm.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# A fixed earliest bank preserves uniform paid quality

This is an author-derived corollary of
[[theory/g2_divergence/L10268_earliest_odd_root_image/_index|L10268's complete odd-scalar image of the earliest three columns]].
It removes a separate representation obligation from a fixed-threshold
two-direction supplier. It does not construct a good original or give an
upper local acquisition rate.

## Literal bank and full norm

Use the [whole-original notation](cell_transport.md):
a_t z+E_t=2^t Y_t. Fix a positive-depth anchor T and put
M0=T+v2(Y_T). Retain the three actual columns

```text
I=(M0-1,M0,M0+1), U=M0+1,
M_i=(2^i Y_i, a_(i+1), 2^(i+1)Y_(i+1)), i in I.
```

Let M be the matrix with these columns. L10268 proves invertibility
and represents every primitive original f=(A,B), odd A>0,
V=Az+B!=0, nu=v2(V)>=M0, by an odd-scalar first-failure row on
this bank. Its unique normalized rational coefficient row is

```text
c/sigma = A r+B s,
r=M^(-1)(0,1,z), s=M^(-1)(0,0,1).                    (F1)
```

Define exact constants using the whole original weights:

```text
K_i=a_(i+1)+E_(i+1),
C_col=max(sum_i K_i|r_i|, sum_i K_i|s_i|),
C_end=K_U max(sum_i |r_i|, sum_i |s_i|).              (F2)
```

For the least clearing denominator sigma and its actual integer row c,

```text
A+|B| <= J_col <= J_end <= C_end(A+|B|),
J_col <= C_col(A+|B|), 1<=C_col<=C_end.              (F3)
```

The lower bound is the triangle inequality on both complete output
coordinates, divided by their full gcd sigma. The weights K_i are
nondecreasing, giving J_col<=J_end. Applying the weighted and
unweighted l1 operator norms to (F1) proves the upper bounds.

L10268's image calculation gives sigma odd, including its native
factor with gcd(m,A) retained. If an integer divided every c_i, it
would also divide sigma because (A,B) is primitive; this contradicts
the least denominator. Thus the coefficient-row gcd is one. The full
output gcd is exactly sigma. The final coefficient is nonzero by the
odd leading-output condition, so U is the actual endpoint.
The matrix equation is literally

```text
M c=(0,sigma A,sigma(Az+B)).
```

It retains the source zero and the nonzero next value. No rational
direction is substituted for the actual integer row.

## Consequence for a fixed quality threshold

Put Q=2^nu/(A+|B|), Q_col=2^nu/J_col and Q_end=2^nu/J_end.
Equation (F3) implies

```text
Q/C_end <= Q_end <= Q_col <= Q.                     (F4)
```

Hence Q>=1/q on any later sequence gives literal endpoint-paid
quality at least 1/(q C_end) on the same sequence. Replacing q once
by the fixed integer ceil(q C_end) pays the full original. The
constant depends only on this source and this bank, not on the cut.
No DIV, H2, full pd, permanent source floor or real-tail convergence
is needed for this implication.

Let B^end_q(t) minimize local pair price subject to actual endpoint-paid
certificates >=1/q, allowing all available old columns. After the fixed
bank is available,

```text
B_q(t) <= B^end_q(t),
B^end_ceil(q C_end)(t) <= B_q(t).                    (F5)
```

Thus existence of some fixed quality threshold and a given cofinal
intrinsic price rate is equivalent to its fully paid version. This is
not equality at the same q. Raw row cost is not identified with local
maximum norm, and a norm comparison manufactures no new quality.

## Local conversion with both contents

For a primitive local row (alpha,beta), let G be its full pullback gcd,
and let h be the full local content of the resulting primitive original.
The adjugate identity gives hG=2^t a_t. Therefore

```text
(2^t/h) J_end
  <= C_end[alpha+|C_t alpha+rho_t beta|]
  <= C_end(1+C_t+rho_t) max(alpha,|beta|).            (F6)
```

The left side is the explicitly transformed endpoint cost, not raw
J_end, and it need not dominate |beta|. A consumer needing both must
retain their maximum. A uniform bound on the factor in (F6) would need
bounds on C_t and rho_t; the paid-quality implication (F4)-(F5) needs
neither. An intrinsic signed-generator norm is another norm again;
bounded atom geometry alone supplies no fixed original quality.

## Exact evidence and scope

The [evidence entry](evidence/_index.md) reconstructs 28 selected rows
and 11,400 additional primitive originals, including signed z=-4,-16
and native-five z=22. It checks the least odd scalar, both gcds,
source zero, nonzero next value, actual endpoint, both costs and (F4).
Exact constants include C_end=1638/125 at z=28, 13365/388 at z=32,
and 1540/73 for native five at z=22. Additional adaptive rows in the
[departure tests](departure_renewal.md) are paid by the same method.

The argument works for both native primes and the signed controls. It
does not supply the specifically-three input needed for exclusion. The
remaining task is the intrinsic source-dependent cofinal supplier on
the [whole-L528 sketch](_index.md), at its unchanged open standing.
