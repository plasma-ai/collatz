---
name: theory/g1_tower/L834_literal_decoder_qdifference_obstruction/_proof
desc: |
  A finite linear q-difference equation has a coefficient recurrence
  with an eventually nonzero leading term; a late zero block then
  propagates forever. Rational affine changes and finite systems
  preserve scalar linear dependence.
tags: []
sources: []
created: 2026-10-21T20:00:00Z
updated: 2026-10-21T20:00:00Z
---

# theory/g1_tower/L834_literal_decoder_qdifference_obstruction/_proof

The
[[theory/g1_tower/L834_literal_decoder_qdifference_obstruction/_index|claim fixes the word, the two series and the allowed equations]].
All equalities below are formal; no analytic continuation or value
theorem is assumed.

## A coefficient-gap lemma

Let `F(X)=sum_(n>=0) a_n X^n` over a characteristic-zero field `K`.
Suppose it satisfies a nontrivial equation of the stated form.
Clear rational-function denominators. Dividing every polynomial
coefficient by their largest common power of `X` gives

```text
sum_(j=0..r) P_j(X) F(q^j X) = R(X),
P_j,R in K[X], and at least one P_j(0)!=0.                 (1)
```

The division leaves `R` polynomial: the left side before division
is divisible by that same power as a formal series, hence so is
the equal polynomial on the right. Put
`D=max_j deg P_j` over the nonzero coefficients and write
`P_j(X)=sum_(h=0..D) p_(j,h) X^h`. For `n>deg R`, coefficient
comparison is

```text
A_0(n) a_n + sum_(h=1..D) A_h(n) a_(n-h) = 0,
A_h(n)=sum_(j=0..r) p_(j,h) q^(j(n-h)).                   (2)
```

Terms with a negative coefficient index are zero. The polynomial
`A(U)=sum_j p_(j,0)U^j` is nonzero, and `A_0(n)=A(q^n)`.
The points `q^n` are distinct because `q` has infinite order.
A nonzero polynomial has finitely many roots, so there is `N` such
that (2) is homogeneous and `A_0(n)!=0` for every `n>=N`.

If `D=0`, (2) makes every coefficient after `N` zero. If `D>=1`
and a block of `D` consecutive coefficients is zero after `N`,
equation (2) makes the next coefficient zero; induction makes
every later coefficient zero. Therefore a nonpolynomial solution
of (1) has a bound on the lengths of its sufficiently late zero
blocks. The bound can depend on the equation; no uniform bound
over equations is asserted.

## Apply the lemma to the zero-event decoder

The coefficient of `X^k` in `Z_w` is zero exactly when `w_k=1`.
It is nonzero at every zero letter, since `3` is invertible in
`K`. Infinitely many zero letters make `Z_w` nonpolynomial.
Arbitrarily long one-runs give arbitrarily long coefficient-zero
blocks arbitrarily far out: any finite prefix contains only
finitely many positions, and no run can continue forever under
the infinite-zero hypothesis.

These blocks contradict the coefficient-gap lemma. Thus `Z_w`
satisfies no equation of the stated form.

## The odd-letter decoder has the same obstruction

Set `H(X)=sum_(k>=0) h_k X^k`, with `h_k=3^(-O_k)` and `h_0=1`.
The exact binary alternatives give

```text
h_k-h_(k+1) = 2 w_k 3^(-O_k-1),
H = Z_w+3 B_w,
2X B_w = (X-1)H+1.
```

Eliminating `H` yields the literal identity

```text
(X-1) Z_w = (3-X) B_w-1.                                (3)
```

In particular `B_w=((X-1)Z_w+1)/(3-X)`. If `B_w` satisfied a
nontrivial rational-coefficient linear q-difference equation,
substitution of this expression at each `q^j X` would give one
for `Z_w`, with rational right side. At least one coefficient
would stay nonzero because `(q^j X-1)/(3-q^j X)` is nonzero in
`K(X)`. Clearing its denominators produces an equation excluded
above. This proves the assertion for `B_w`.

## Finitely many auxiliary linear coordinates do not repair it

Suppose `F` is a component of a vector of `d` formal Laurent
series satisfying `Y(qX)=A(X)Y(X)+b(X)` over `K(X)`.
The vector space over `K(X)` spanned by `1,Y_1,...,Y_d` has
dimension at most `d+1` and is stable under `sigma:G(X)->G(qX)`:
applying `sigma` also replaces each rational coefficient by its
value at `qX`. Hence `F,sigma(F),...,sigma^(d+1)(F)` are linearly
dependent over `K(X)`. That is a nontrivial scalar equation of
the prohibited form, with right side zero. No invertibility of
`A` is needed.

The infinite-order hypothesis is essential. At `q=1` every series
has the vacuous difference `F(qX)-F(X)=0`; a root of unity gives
the same issue after finitely many shifts. Nor does (3) identify
the literal time series with a new series obtained by reindexing
the zero events. The claim makes no assertion about that operation.
