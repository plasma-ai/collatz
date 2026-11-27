---
name: theory/g2_divergence/L10270_complete_local_signed_price/_proof
title: Complete local normalization and signed original price — proof
desc: |
  Complete author proof with original-source accounting and explicit controls.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Complete local normalization and signed original price — proof

Use the literal shifted identity `a_t z+E_t=2^t z_t`, with a_t odd
and a power of three. No source is replaced at the local cut.

## Original to local

For primitive `(A,B)` the raw local pair is
`(2^t A,a_t B-AE_t)`. Its evaluation is `a_t(Az+B)`.
Primes other than 2 and 3 cannot divide both entries: such a prime
would divide A and then B. At 3, if 3 divides A, primitivity makes
B a unit; the leading entry caps the common order at v3(A), and
the second caps it at k_t whenever k_t<v3(A). This gives
`3^min(k_t,v3(A))`, including the equality case.

At 2, write the second entry as
`a_t V-A 2^t z_t`. The order of the first entry is
`t+v2(A)`, while a_t is odd. If v2(V) is smaller, it fixes the
second entry's order; if it is larger or equal, the leading entry
caps the common order. The two-primary content is therefore
`2^min(t+v2(A),v2(V))`. This proves the complete h_t formula.
The excluded A=0 case is a primitive constant; valuations of zero
are not used. Nonzero evaluation is an explicit hypothesis.

## An actual coefficient row pays both contents

If `F_1=sum c_i P_(i+1)` has complete output gcd g and primitive
output `(A,B)`, the exact local coefficients are

```
alpha = sum c_i 2^t a_(i+1)/(g h_t),
beta  = sum c_i (a_t E_(i+1)-E_t a_(i+1))/(g h_t).
```

Hence

```
max(|alpha|,|beta|)
 <= sum |c_i| max(2^t a_(i+1),
                  |a_t E_(i+1)-E_t a_(i+1)|)/(g h_t).
```

This is a complete cost translation. It is an upper bound, not equality
with an endpoint or column l1 selection price. Dividing a coefficient-row
gcd changes g and the numerator together and does not erase h_t.

## Local to original, including residual cores

Take a primitive local pair `(alpha,beta)` with alpha>0 and
`S=alpha z_t+beta!=0`. Its raw original pair is
`(alpha a_t,alpha E_t+2^t beta)`. At 2 the common valuation is
`min(v2(alpha),t)`: when alpha is even, beta is odd, and the leading
entry settles the equal-valuation case. At 3 write the second entry
using `2^t S-alpha a_t z`; primitivity of the local pair gives the
common order `min(k_t,v3(S))`. Other primes are excluded as above.
Thus the full gcd is exactly
`G=2^min(v2(alpha),t) 3^min(k_t,gamma)`.

After division, the surviving odd value core is
`kappa=u 3^max(gamma-k_t,0)`, where
`u=|S|/(2^v 3^gamma)`, `v=v2(S)`, `gamma=v3(S)`.
The binary content cancels between value and height, yielding

```
Q = rho_t 2^v 3^min(k_t,gamma)
      /[alpha+|rho_t S-alpha z|],
Q kappa = |z+C_t+delta|/[1+|C_t+delta|],
delta = rho_t beta/alpha.
```

Since z>=2, the last ratio is at most z. This proves the finite-core
bound `kappa<=z/epsilon` whenever Q>=epsilon. The core u need not
equal 1, and alpha need not be odd. Restricting either discards valid
local directions without justification.

## The cheap-direction asymptotic is conditional, not a supplier

Let `B_t=max(alpha,|beta|)=o(z_t)` on a divergent source. Then

```
|delta|/(1+C_t) <= W_t B_t/z_t <= z B_t/z_t -> 0.
```

If C_infinity is finite and positive, delta tends to zero; if it is
infinite, delta/C_t tends to zero. Substitution in the exact ratio
proves `Q kappa -> W_infinity`. It follows that only finitely many
odd residual cores can occur among uniformly good cheap directions.
In the special case C_infinity=infinity and epsilon>1/3, those cores
are eventually one. That restricted conclusion does not justify a
core-one assumption in the general case.

## Finite control and limitations

At z=4194304, t=45, z_t=73632408 is a full-pd cut of depth three.
The primitive local pairs `(1,0)` and `(1,-6)` have primitive originals

```
(205891132094649,14713782009856),
(2541865828329,-687098298368),
```

with qualities `281474976710656/220604914104505` and
`70368744177664/3228964126697`. Their odd value cores are 3068017
and 151507. Both evaluations are nonzero and their determinant is
nonzero. Their local prices are 1 and 6. This is an exact finite
counterexample to an unrestricted core-one characterization, not a
cofinal pair supplier.

The identities extend to signed-three sources with the consumer
`max(1,|z|)`, and to native five with 3 replaced by 5 in the gcd.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/signed_price_bodies/evidence/_index|finite tests check both directions of normalization and all original evaluations, including those controls]].
There is no specifically-three exclusion in these algebraic identities.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/signed_price_bodies/finite_witnesses|same two local directions have fully paid finite earliest-bank and complete-window embeddings]],
which establish neither a bound at all future endpoints nor a cofinal
two-direction rate.
