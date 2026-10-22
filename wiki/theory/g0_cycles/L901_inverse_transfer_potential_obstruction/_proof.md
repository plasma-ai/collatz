---
name: theory/g0_cycles/L901_inverse_transfer_potential_obstruction/_proof
desc: |
  Large inverse jumps impose an upper power exponent, while positive
  integers approaching -1 impose a conflicting contraction threshold.
  A pole at -1 propagates to infinitely many other rational addresses.
tags: []
sources: []
created: 2026-10-21T05:29:39Z
updated: 2026-10-21T05:29:39Z
---

# theory/g0_cycles/L901_inverse_transfer_potential_obstruction/_proof

***

Use the definitions of
[[theory/g0_cycles/L901_inverse_transfer_potential_obstruction/_index|L901]].
For an allowed exponent `a`, put `R_a(n)=(2^a n-1)/3`.
For positive odd `n`, this is a positive odd integer whenever it is
integral. Its numerator is odd and at least one; a positive
integer quotient is at least one. Moreover
`3R_a(n)+1=2^a n`, so the forward valuation is exactly `a`.
No formal branch with a wrong parity is introduced.

## Large exponents force s below sigma

Let `c_min=min c_r>0`. All pole factors are nonnegative, so
`V(n)>=c_min(n+1)^s`. At `n=1`, every even `a>=2` is
admissible and `R_a(1)+1=(2^a+2)/3`.
For large such `a`, `(R_a(1)+1)^s` is bounded below by a
positive constant times `2^(as)`, including when `s<0`.
Therefore the hypothesized finite value `P_p V(1)` requires

\[
 \sum_{\substack{a\ge2\\a\text{ even}}} b^{a-1}2^{as}<\infty.
\]

This geometric series converges only if `b 2^s<1`, that is
`s<sigma=-log_2(b)`. The argument uses actual predecessors,
not a relaxation of their integrality.

## If -1 is absent, positive approximants impose the threshold

Suppose no `rho_j` equals `-1`. For an integer `ell>=1` take

\[
 n_\ell=2M3^\ell-1,\qquad
 R_1(n_\ell)=4M3^{\ell-1}-1.
\]

These are positive odd integers, both congruent to `-1` modulo
`M`. For every pole, once `ell` is sufficiently large, the two
valuations of `n-rho_j` both equal `v_3(-1-rho_j)`.
This follows from the unequal-valuation rule
`v_3(u+v)=min(v_3(u),v_3(v))`: the added multiples of
`3^(ell-1)` have larger valuation than the fixed nonzero number
`-1-rho_j`. Thus the entire pole factors and the residue
coefficients agree at these two arguments. Exactly,

\[
 \frac{V(R_1(n_\ell))}{V(n_\ell)}=(2/3)^s.
\]

The `a=1` term alone in the assumed inequality gives
`lambda>=3p(2/3)^s`. Since `s<sigma` and `2/3<1`,

\[
 \lambda>3p(2/3)^\sigma.                              \tag{1}
\]

This obstruction already occurs on positive integer inputs. A
negative fixed point is not being inserted into the hypothesis.

## A pole at -1 cannot be repaired by finitely many poles

Suppose instead that `-1` is in the list, with coefficient
`d>0` and exponent `tau>0`. Choose a fixed `a>=2` such that
`rho=-2^(1-a)` is not in the finite list; these rational
numbers are all distinct. Choose positive odd integers `n_ell`
with

\[
 v_3(n_\ell-\rho)=\ell,\qquad n_\ell\longrightarrow\infty.
\]

Such integers exist by a residue class modulo `3^(ell+1)`
and the independent parity condition. For every sufficiently
large `ell`, the input pole factor is a fixed finite constant:
each of its valuations is `v_3(rho-rho_j)`, since no listed
pole equals `rho`. The residue factor remains between its
positive minimum and maximum.

For `ell>=1`, `R_a(n_ell)` is an allowed integer and

\[
 R_a(n_\ell)+1=\frac{2^a}{3}(n_\ell-\rho),\qquad
 v_3(R_a(n_\ell)+1)=\ell-1.
\]

Its `-1` pole factor is at least `d 3^(tau(ell-1))`.
Meanwhile `(R_a(n_ell)+1)/(n_ell+1)` tends to `2^a/3`.
Consequently `V(R_a(n_ell))/V(n_ell)` tends to infinity.
The single term with this fixed `a` has positive weight
`3p b^(a-1)`, so no finite `lambda` can satisfy the proposed
inequality. Adding finitely many other rational addresses does
not avoid the missing pullback address.

For the simplest one-pole repair the concrete sequence is
`n=(3^ell-1)/2` with odd `ell>=3`. It has
`v_3(n+1)=0`, while
`R_2(n)=2*3^(ell-1)-1` has
`v_3(R_2(n)+1)=ell-1`. Both inputs are positive and odd.

## Comparison with the required exponent

Taking logarithms to base three in the right side of (1) gives

\[
 \beta(p)=1+\log_3 p+(\log_2 3-1)\log_3(1-p).
\]

Binary entropy gives

\[
 1-\frac{h_2(p)}{p\log_2 3}
   =1+\log_3 p+(1/p-1)\log_3(1-p).
\]

For `1/p=log_2(3)+1/(600000 ln2)`, subtracting these
two identities yields the positive difference asserted on the
card. Hence every `epsilon<alpha` is strictly below this
certificate class's lower threshold. All parts of the statement
follow.
