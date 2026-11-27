---
name: theory/g0_cycles/literal_compensation/L10624_common_boundary_obstruction/_proof
desc: "Complete five-chart classification followed by real and 2-adic control of negative fixed points for every longer packet."
tags: []
sources: []
created: 2026-10-29T07:07:11Z
updated: 2026-10-29T07:07:11Z
---

# theory/g0_cycles/literal_compensation/L10624_common_boundary_obstruction/_proof

***

## Classify the boundary charts

Let $c_B,c_C$ be the target carries for B and C. Coefficient comparison
in the two affine identities gives

$$
70025u+6487t=c_B,\qquad 83u+781t=c_C.
$$

The determinant is
$J=70025\cdot781-83\cdot6487=54151104=2^6 3\cdot282037$.
Thus

$$
u=\frac{781c_B-6487c_C}{J},\qquad
t=\frac{70025c_C-83c_B}{J}. \tag{1}
$$

For $u,t\in\mathbb Z[1/6]$, BOTH numerators must be divisible by
282037. Every positive word of length $k$ and total $a$ is the sequence
of gaps between a subset of $k-1$ cuts in $\{1,\ldots,a-1\}$.
The complete finite check therefore uses
$\binom{15}{9}=5005$ B words and $\binom94=126$ C words.
It computes their exact carries and applies the two divisibilities in
(1), without a positivity filter on $u,t$. The resulting distinct pairs
are exactly those in the table below. The deterministic enumeration is
retained in the evidence, including equality with this exact five-pair
set; it does not read an exploratory search output.

For instance $T(Y)=(7Y+3)/4$ sends B to
$(1,1,3,1,1,1,2,2,1,3)$ and C to $(1,1,2,5,1)$.

## A short orbit obstruction, uniform in run length

Write $p=531441$, $q=131072$, $c=607537$ and

$$
z_*=T\left(-\frac{c}{p-q}\right).
$$

For each chart the exact odd rational $3x+1$ orbit of $z_*$ enters
the positive half-line along a short prefix. All preceding phases are
negative. The exact prefix words are retained in
`wiki/research/g0_cycles/higher_support_literal_descent/paired_return_packets/evidence/assets/boundary_charts.json`.

| $u$ | $t$ | Prefix length $L$ | Exponent total $s_*$ | B threshold | C threshold |
| --- | --- | --- | --- | --- | --- |
| $7/4$ | $3/4$ | 8 | 15 | 2 | 3 |
| $21/8$ | $13/8$ | 7 | 14 | 2 | 3 |
| $49/16$ | $33/16$ | 14 | 22 | 3 | 4 |
| $337/48$ | $97/48$ | 25 | 43 | 3 | 4 |
| $63/16$ | $47/16$ | 6 | 13 | 2 | 3 |

For the first row the prefix is $(1,1,1,3,1,1,5,2)$. With common
denominator 400369, its phase numerators are

```text
-762913, -944185, -1216093, -1623955, -558937,
-638221, -757147, -58471, 56239.
```

Every edge and exact valuation of all five short prefixes is checked
directly. No assertion about their infinite rational orbits is needed.

For $E(Y)=(rY+d)/s$ equal to B or C, put
$J_E=(s-r)c+(p-q)d>0$. Let $Y_n$ be the fixed point of
$E\circ A^n$. The geometric sum in $A^n$ gives

$$
T(Y_n)-z_*
=\frac{uJ_E q^n}{(p-q)(s q^n-r p^n)}. \tag{2}
$$

For $n$ beyond the listed threshold $n_0$, the denominator
$s q^n-r p^n$ is negative. The error in (2) is negative and increases
monotonically to zero as a real number: divide numerator and denominator
by $q^n$ and use $p/q>1$. This determinant is odd for every $n\ge1$.
Since $p-q$ is odd, the 2-adic valuation of the error is

$$
v_2\left(\frac{uJ_E}{p-q}\right)+17n. \tag{3}
$$

At each listed threshold the exact check verifies
$v_2(T(Y_{n_0})-z_*)\ge s_*+1$, and that applying the prefix affine
map to $T(Y_{n_0})$ gives a positive value. Formula (3) preserves the
first fact for every larger $n$. Positive slope of the prefix map and
real monotonicity preserve the second.

To justify the parity conclusion, a change of input divisible by
$2^{s_*+1}$ changes the $j$th numerator by a quantity of valuation at
least $s_*+1$ minus the sum of preceding exponents. This exceeds the
prescribed exponent at that step. Hence all prefix valuations stay
exact, by induction. Each $T(Y_n)$ with $n\ge n_0$ follows this same
literal prefix and becomes positive.

If a positive exponent word with the required counts conjugated
$E\circ A^n$, then $T(Y_n)$ would be its periodic point. Its determinant
$s q^n-r p^n$ is negative, while every rotated carry is positive.
Every cyclic phase would consequently be negative. Its actual odd
orbit could not have the positive phase just proved. This is a
contradiction for all $n\ge n_0$.

## The finite exceptions

Only $1\le n<n_0\le4$ remain in each case. Their forced target carry is

$$
u\left(r c\frac{p^n-q^n}{p-q}+d q^n\right)
+t(s q^n-r p^n).
$$

The evidence decodes each exactly. For a word of length $k$, its
carry has the form $3^{k-1}+2^{e_0}C(\text{tail})$, where the tail
carry is odd. Thus its first exponent, if it exists, is uniquely
$v_2(C-3^{k-1})$; repeat on the divided tail. Nonpositive tails,
zero exponents, nonintegral carries or a nonpositive last exponent
are exact failures. Every remaining case fails one of these guards.
Together with (2)--(3), this proves the assertion for every $n\ge1$.

The result is word algebra for multiplier 3 and unit forcing. It does
not assert ordinary-source coverage. The change from a singleton C
boundary to a CB boundary is outside its hypotheses and is explicitly
realized by the buffered descent construction.
