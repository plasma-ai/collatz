---
name: theory/g2_divergence/L1011_full_tape_primitive_seed_hankel/_proof
title: Proof of full-tape primitive seed-Hankel forms
desc: |
  L1011: full parity tapes admit primitive seed-Hankel forms with exact
  content-adjusted divisibility. A fixed positive divergent integer seed
  gives unbounded nonvanishing; the required height estimate stays open.
tags: []
sources: []
created: 2026-10-24T21:23:56Z
updated: 2026-10-31T20:26:15Z
---

# Proof of full-tape primitive seed-Hankel forms

***

Use the conventions of [[theory/g2_divergence/L1011_full_tape_primitive_seed_hankel/_index|the statement]].

Put z_t=x_t+1. The odd z-branch is `z_(t+1)=3z_t/2`; the even
branch is `(z_t+1)/2`. Multiplication by `2^t3^(-O_t)` telescopes:

```text
h_t(n+1)=2^t b_t z_t.                                (1)
```

## Determinant and scalar content

In the Hankel matrix `(h_(i+j)(Z))`, subtract column j-1 from column
j in descending order, then subtract row i-1 from row i in descending
order. The increment is `h_(k+1)-h_k=2^k c_k`. The resulting boundary
entries are `2^(j-1)c_(j-1)` and `2^(i-1)c_(i-1)`; an interior entry
is `2^(i+j-2)(2c_(i+j-1)-c_(i+j-2))`. Factoring `2^(i-1)` from each
row i>=1 and `2^(j-1)` from each column j>=1 gives

```text
H_s(Z)=2^((s-1)(s-2)) det N_s(Z).                    (2)
```

Every denominator divides D_s, so `D_s N_s(Z)` has integral
coefficients and only its upper-left entry depends on Z. Its determinant
is affine in Z. Removing the gcd of its two coefficients and substituting
Z=n+1 proves the asserted primitive identity; indeed
`gcd(alpha_s,alpha_s+beta_s)=gcd(alpha_s,beta_s)`.

By (1), each summand indexed by a permutation pi in H_s(n+1) has
valuation

```text
sum_i (i+pi(i)+d_(i+pi(i)))
  =s(s-1)+sum_i d_(i+pi(i)).
```

Cancellation can only raise the minimum valuation. D_s is odd, so
(2) and division by the complete scalar content leave the lower bound
`2s-2+mu_s-v_2(g_s)`. Most of the apparent quadratic valuation has
already been spent on the row and column factors. No even scalar
factor may be discarded a second time.

## Rationality and the same fixed positive seed

Define formal series `B(X)=sum b_t X^t`, `C(X)=sum c_t X^t` and
`H(X)=sum h_t(n+1)X^t`. Their coefficient recurrences give

```text
(3-X)B(X)=3+2X C(X),
(1-X)H(X)=n+1+X C(2X).                               (3)
```

Thus H is rational over Q exactly when B is. B is rational exactly
when the parity word is eventually periodic. One direction follows
by summing a periodic tail, since b multiplies by one fixed power of
three over each period. For the other, rational B gives a linear
recurrence of finite length r on its entire tail. Divide its state
`(b_t,...,b_(t+r-1))` by its last entry. The successive ratios are
always one or one third, so only finitely many normalized states are
possible. The recurrence determines the next ratio from that state;
all actual entries remain nonzero. The normalized state evolution is
deterministic and finite. It, its ratios, and the parity word are
eventually periodic. This uses an infinite recurrence, not a fit to a
finite prefix.

An actual positive divergent orbit cannot have eventually periodic
parity. For a proposed period of length L with O ones, its affine map
is `x -> (3^O x+C)/2^L`. Its fixed point is
`r=C/(2^L-3^O)`, a rational with odd denominator (and `r=0` for the
all-even period). After k periods its difference from r is
`(3^O/2^L)^k(x-r)`. To remain two-adically integral for every k,
this requires x=r. The resulting actual orbit is periodic and bounded;
when `3^O>2^L`, r is negative. Either way it cannot be positive and
divergent. Therefore H in (3) is nonrational under the stated
hypothesis.

## Elementary leading-Hankel defect argument

This is the classical argument behind Kronecker's criterion: a power
series over a field is rational exactly when its leading Hankel
determinants vanish from some order on. The block determinant identity
(5) is standard Hankel-determinant theory, and no novelty is claimed
for either.

Write `H_m=det(h_(i+j))_(0<=i,j<m)` at Z=n+1. Since h_0=n+1 is
nonzero, some leading Hankel determinant is nonzero. Given H_m!=0,
solve uniquely for coefficients q_0,...,q_(m-1) such that

```text
e_j=h_(j+m)-sum_(k<m) q_k h_(j+k)=0,  0<=j<m.        (4)
```

If the first later nonzero residual is e_(m+v), consider the Hankel
matrix of size m+v+1. In descending order replace every column j>=m
by that column minus `sum_(k<m)q_k column_(j-m+k)`.
Its first m rows in the new right block are zero: their residual
indices are at most m+v-1. The lower-right block has entries
`e_(m+r+ell)` for 0<=r,ell<=v. These are zero when r+ell<v, and
equal e_(m+v) on its anti-diagonal. Hence

```text
H_(m+v+1)=(-1)^(v(v+1)/2) H_m e_(m+v)^(v+1) != 0.   (5)
```

If only finitely many leading determinants were nonzero, choose the
largest such m. Equation (5) would force every later residual in (4)
to vanish. This supplies a recurrence for the entire tail and makes H
rational, a contradiction. Thus H_s(n+1) is nonzero for unbounded s.
By (2), the primitive forms are nonzero at those same indices and at
that same n.

## Conditional height consumer and controls

At a nonzero index ordinary integrality gives

```text
2^nu_s <= |L_s(n)| <= n (|a_s|+|b_s'|).              (6)
```

This contradicts an unbounded precision-minus-height surplus on the
same indices. Unbounded favorable heights and unbounded nonvanishing
on unrelated subsequences do not suffice.

For the odd branch `(ax+b)/2`, put `z=(a-2)x+b`. Its odd z-branch
is az/2 and its even branch is (z+b)/2. The analogue of (1) is

```text
2^t a^(-O_t)z_t=z_0+b sum_(j<t, even)2^j a^(-O_j).
```

The same difference calculation multiplies all c-entries outside the
upper-left corner by b and uses odd denominator `a^O_(2s-2)`.
Depth means v_2(z_t), with z_t=0 treated separately. The 3x-1 cycle
through 5 and the 5x+1 cycle through 1 obey these identities; their
leading determinants eventually vanish. They lack the divergence
hypothesis used above. The construction itself is not a 3x+1-specific
height theorem, and none is inferred from these controls. ∎
