---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/arithmetic_precision/rectangular_forms
title: 'Rectangular approximants and primitive height'
desc: |
  Exact refits separate a failed degree choice from an unproved uniform height estimate.
tags: []
sources: []
created: 2026-10-28T03:45:00Z
updated: 2026-10-28T03:45:00Z
---

# Rectangular approximants and primitive height

***

Put q=8/9 and t=1024/2187. For binary digit parity epsilon_j,
let e_k=k(k-1)/2+sum_(i=1)^(k+1)epsilon_i-epsilon_1. The fitted
polynomials use F(T)=sum q^e_k T^k. The classical unperturbed comparison
instead has e_k=k(k-1)/2.

Retain binary digit parity for epsilon and exact fitting over Q. Extending
the choice m=3n gives:

| m | n | exact error v_2 | primitive height bits | margin |
|---:|---:|---:|---:|---:|
| 36 | 12 | 3877 | 3567 | 310 |
| 48 | 16 | 6608 | 6722 | -114 |
| 72 | 24 | 14221 | 17154 | -2933 |

Thus positivity of the m=3n margin at every order is **false**, already at
n=16. The actual normalized interpolation coefficient denominators have
1132, 2563 and 8176 bits in these three cases. There is no primitive-pair
content saving: the common integer numerator content is one. This is an
exact finite failure of that proposed positivity statement, not an
asymptotic theorem against its subsequences or against all rectangles.

For the unperturbed series, the exact general rectangle is

```text
Q_(m,n)(T)=sum_(j=0)^n (-1)^j q^(mj) [n choose j]_q T^j,
P_(m,n)=[Q_(m,n) F_q]_(degree<=m),      m>=n,
v_2(Q_(m,n)(t) F_q(t)-P_(m,n)(t))
  =3m(m+2n+1)/2+10(m+n+1),
D_(m,n)=3^(m^2+n^2+6m+n).
```

The annihilating polynomial is now
`product_(r=m+1)^(m+n)(1-q^r X)`. This proves the formula by the same
coefficient calculation as in [[theory/g2_divergence/L4985_p5_affine_run_irrationality/_index|L4985]], and D clears both evaluated forms.
The quadratic part of valuation minus the clearing height, writing
`l=log_2(3)`, is

```text
(3/2-l)m^2+3mn-l n^2.
```

At fixed n its optimal real degree ratio is
`m/n=3/(2l-3)`, approximately 17.65. This is a degree choice for a numerical
height margin, not a theorem for an irregular coefficient sequence.

The exact irregular refit at m=18n repairs the finite tests:

| m | n | exact error v_2 | primitive height bits | margin |
|---:|---:|---:|---:|---:|
| 216 | 12 | 80737 | 77456 | 3281 |
| 288 | 16 | 142208 | 137161 | 5047 |
| 432 | 24 | 316981 | 308741 | 8240 |

Its normalized coefficient denominators still have 1127, 2528 and 8194
bits. The original single-rectangle uniform height/content input is therefore
**open**, not proved by repairing these orders. Exact valuations here are
certified by a finite first-remainder calculation and a strictly increasing
lower bound for every subsequent coefficient. They do not depend on a fixed
precision numerical expansion.

## Diagonal fits and the height failure

Set A=8/9.

The affine-run proof uses exact affine growth of the run lengths. To test its extension,
put `g_j=j+epsilon_j`, where epsilon is either binary digit parity of j or
the indicator that j is a square. After removing the same initial factor,
the coefficients are

```text
c_k=A^[k(k-1)/2+E_(k+1)-E_1],
E_j=sum_(i=1)^j epsilon_i,
t=1024/2187.
```

The original Gaussian denominator no longer annihilates its middle
coefficients. Refit the diagonal Padé denominator exactly over Q. At degree
three for binary digit parity, it is

```text
1 -(888832/531441)T
  +(3128688640/6586148313)T^2
  +(134217728/731794257)T^3.
```

The old D_n does not clear the evaluated pair: the remaining denominators
of D_n P_n(t) and D_n Q_n(t) are 153 and 17. Thus carrying over the old
height proof to bounded perturbations is **false**. At diagonal degree nine,
the primitive integer pair has height 743 bits and exact error valuation 610
for binary digit parity (margin -133). The square-indicator test has height
697 bits and valuation 574 (margin -123). Neither finite failure proves that
all later or differently selected approximants fail.

The best immediate repair is rectangular interpolation: numerator degree m,
denominator degree n, with exact annihilation in degrees m+1,...,m+n. Testing
every m from n through 3n at n=3,6,9 gives these best binary-digit-parity forms:

| m | n | exact error v_2 | primitive height bits | margin |
|---:|---:|---:|---:|---:|
| 9 | 3 | 370 | 251 | 119 |
| 18 | 6 | 1114 | 865 | 249 |
| 27 | 9 | 2275 | 1928 | 347 |

This is a tested, unrefuted **q-difference/approximation** repair, not a
same-frame full-joint supplier. Its precise open input is an unbounded sequence
of primitive pairs with nonzero evaluated remainder and
`v_2(b_n F-a_n)-log_2 max(|a_n|,|b_n|)->infinity`, with controlled construction
for the irregular gap class. The finite computations certify actual valuations
using 4096 two-adic bits and a tail bound; they do not prove the limiting
inequality. Extension from such a class to every P5 word remains another gap.

Scope: the periodic-window barrier is real at its own scope, but its W*
countermodel is not an arithmetic counterexample. Structured approximants use
more than periodic prefix matching. The affine family succeeds, the naive
bounded-perturbation height proof fails exactly at denominator growth, and the
rectangular repair deserves a height/content test before any broad rejection.
