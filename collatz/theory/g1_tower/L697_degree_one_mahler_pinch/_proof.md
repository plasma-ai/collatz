---
name: theory/g1_tower/L697_degree_one_mahler_pinch/_proof
desc: |
  Proof of L697: exact support of H_g, order-5 degree-one remainder,
  unique-minimum 2-adic valuation, exact denominator clearing, and the
  ordinary-height contradiction certified by 4>3.
tags: []
sources: []
created: 2026-07-31T23:25:09Z
updated: 2026-07-31T23:25:09Z
---

# theory/g1_tower/L697_degree_one_mahler_pinch/_proof

[[theory/g1_tower/L697_degree_one_mahler_pinch/_index|..]]

***

Let `g,D >= 1`, let

\[
H_g(x)=x^2+2^g x^3+4^gH_g(x^2),
\]

and set

\[
B(x)=1-2^gx,\qquad A(x)=x^2,\qquad R(x)=B(x)H_g(x)-A(x).
\]

## Exact remainder

The coefficients of `H_g` satisfy `h_2=1`, `h_3=2^g`, and
`h_{2k}=4^g h_k`.  Thus its support is

\[
\{2^{m+1}:m\ge0\}\cup\{3\cdot2^m:m\ge0\},
\]

with

\[
v_2(h_{2^{m+1}})=2gm,
\qquad
v_2(h_{3\cdot2^m})=2gm+g.
\]

Writing `r_j=h_j-2^g h_{j-1}-[j=2]`, direct substitution gives

```text
r_2 = 1 - 0 - 1       = 0
r_3 = 2^g - 2^g       = 0
r_4 = 4^g - 2^g 2^g   = 0
r_5 = -2^g 4^g         = -2^(3g)
r_6 = 2^(3g),  r_7 = -2^(4g),  r_8 = 2^(4g),
r_9 = -2^(5g), ... .
```

Past degree `4`, the support of `H_g` contains no two consecutive
integers (the only consecutive pairs are `2,3` and `3,4`).  Hence each
nonzero `r_j`, `j>=5`, is a single term, so
`v_2(r_j)>=3g`; equality occurs exactly at `j=5,6`.  In particular,
`R` has order exactly `5` with leading coefficient `-2^(3g)`.

If `q=(2/3)^D`, `q_n=q^(2^n)`, and `t=v_2(q_n)=D2^n>=1`, then for every
`j>=6`,

\[
v_2(r_jq_n^j)\ge3g+6t>3g+5t
 =v_2(r_5q_n^5).
\]

The leading term is uniquely of least valuation, for every `n>=0`; thus

\[
v_2(R(q_n))=3g+5D2^n.                              \tag{1}
\]

## Mahler iteration and the integer form

Suppose for contradiction that `H_g(q)=a/b` in `Q_2`, with integers
`a,b` and `b != 0`.  Iterating the functional equation gives

\[
H_g(q)=U_n+4^{gn}H_g(q_n),
\]

where

\[
U_n=\sum_{j<n}4^{gj}
 \left(q^{2\cdot2^j}+2^gq^{3\cdot2^j}\right).
\]

Therefore

\[
4^{gn}R(q_n)=B(q_n)H_g(q)
 -\{B(q_n)U_n+4^{gn}A(q_n)\}.                       \tag{2}
\]

The largest `q`-exponents are `2^n` in `B(q_n)`,
`4*2^(n-1)` in `A(q_n)`, and exactly

\[
2^n+3\cdot2^{n-1}=5\cdot2^{n-1}
\]

in `B(q_n)U_n`.  Put `E_n=5*2^(n-1)` for `n>=1`.  Then

\[
\begin{aligned}
N_n:=3^{DE_n}\{aB(q_n)-bB(q_n)U_n-b4^{gn}A(q_n)\}
   &=b\,3^{DE_n}4^{gn}R(q_n)
\end{aligned}                                       \tag{3}
\]

is an integer.  It is nonzero by (1), and since the power of `3` is odd,

\[
v_2(N_n)=v_2(b)+2gn+3g+10D2^{n-1}.                  \tag{4}
\]

## Ordinary height and contradiction

At the real place `0<q_n<1`, so
`|B(q_n)|<=1+2^g`, `|A(q_n)|<=1`, and the finite positive sums `U_n`
are bounded by the convergent real series

\[
\sum_{j\ge0}4^{gj}
 \left(q^{2\cdot2^j}+2^gq^{3\cdot2^j}\right).
\]

Thus a constant `C=C(a,b,D,g)>0`, independent of `n`, satisfies

\[
|N_n|\le C\,4^{gn}3^{5D2^{n-1}}.                   \tag{5}
\]

This uses only finite rational expressions and the integers `a,b`; it does
not identify the 2-adic value `H_g(q)` with a real sum.

Every nonzero integer satisfies `v_2(N)<=log_2|N|`.  Combining (4) and
(5), and canceling `2gn`, gives

\[
5D2^{n-1}(2-\log_2 3)
 \le \log_2C-v_2(b)-3g.                             \tag{6}
\]

The right side is fixed, while the left side tends to infinity because
`2>log_2 3`, equivalently `4>3` (or, at the displayed fifth-power scale,
`2^10=1024>243=3^5`).  This contradiction proves that `H_g(q)` is
irrational.

## Sign-site and scope

The `+1` carry is represented by the inhomogeneous term
`x^2+2^g x^3`.  Deleting that term gives `H_g=4^gH_g(x^2)`; coefficient
descent on `v_2(k)` forces the only formal solution to be zero, so the
order-5 nonzero remainder just used disappears.  The sign-site is therefore
spent rather than merely named.

The ratio of the order coefficient `5*2` to the cleared denominator
coefficient `5` is exactly `2`, the construction's ceiling.  The earlier
`[4/4]` route retained inside
[[theory/g1_tower/L696_doubling_ladder_mahler_class/_proof|L696's proof]] has
ratio `18/11` and exact certificate `2^18>3^11`; it is correct but has the
smaller margin.
