---
name: theory/g0_cycles/L904_powered_green_transient_obstruction/_proof
desc: |
  Convexity gives a finite powered Green function with a collision
  credit. Four exceptional finite first arrivals and a summable
  height tail prove that one positive transient has inadequate drift.
tags: []
sources: []
created: 2026-10-21T07:13:58Z
updated: 2026-10-21T07:13:58Z
---

# theory/g0_cycles/L904_powered_green_transient_obstruction/_proof

***

Use the notation in
[[theory/g0_cycles/L904_powered_green_transient_obstruction/_index|L904]],
and let `U` be the literal positive odd map. With `p=1-2^(-s)`,
the operator of
[[theory/g0_cycles/L902_positive_inverse_green_potential/_index|L902]]
is `P_p=Lambda_p T_s`. That claim proves

\[
 1\le V_s(n)\le(3n+1)n^s Z_s<\infty,\qquad
 T_sV_s(n)=V_s(n)-1,
 \qquad Z_s=\sum_{z\ge1\ {\rm odd}}z^{-s}.             \tag{1}
\]

## The nonlinear gain

Put `x_a=(3/2^a)^s V_s(R_a(n))` for each admissible branch.
Their sum is `V_s(n)-1`. For `r>1`,

\[
 T_{rs}(V_s^r)(n)=\sum_a x_a^r
 \le\left(\sum_a x_a\right)^r<\infty.                \tag{2}
\]

If `3` does not divide `n`, the sum is positive and
`pi_a=x_a/(V_s(n)-1)` is a probability law. Dividing (2) gives
the exact identity

\[
 \frac{T_{rs}(V_s^r)(n)}{V_s(n)^r}
 =\left(1-\frac1{V_s(n)}\right)^r\sum_a\pi_a^r.       \tag{3}
\]

If `3` divides `n`, there are no inverse branches and both sides
of (2) are zero. Thus the power construction is valid despite the
fact that a crude polynomial envelope for `V_s^r` would not be
integrable term by term. The finite full-address sum in (1), rather
than that envelope, proves convergence.

The additional factor `sum pi_a^r` is a genuine local branching
credit. No uniform bound for it is assumed in (3).

## An actual transient with one dominant incoming branch

Set `n=3077`, `z_*=2051` and `N=100000`. The actual path from
`n` reaches one and does not return to `n`. Each starting integer
can therefore visit `n` at most once. For a start `z` that reaches
`n` after `t` steps with exponent sum `A`, write

\[
 h(z,n)=\frac{3^t}{2^A}
       =\frac nz\prod_{i<t}\frac{3U^i(z)}{3U^i(z)+1}
       \le\frac nz.                                  \tag{4}
\]

It contributes `h(z,n)^s` to `V_s(n)`. A start that never
reaches `n` contributes zero. Separate the empty path and the
paths whose final predecessor is `z_*`:

\[
 V_s(n)=1+A_s+E_s,\qquad
 A_s=(3/2)^s V_s(z_*).                                 \tag{5}
\]

The retained finite check follows every positive odd start at most
`N` to one. Apart from the empty path and paths through `z_*`,
exactly the following starts reach `n`:

| Start z | Odd steps t | Exponent sum A | Last predecessor |
| ---: | ---: | ---: | ---: |
| 8205 | 1 | 3 | 8205 |
| 32821 | 1 | 5 | 32821 |
| 43761 | 2 | 7 | 32821 |
| 87523 | 2 | 8 | 131285 |

The table is exhaustive in that finite domain, not a sample.
All four starts exceed `n`, so their factors in (4) are below
one. Every omitted start also exceeds `n`. Therefore for `s>=3`,

\[
\begin{split}
 E_s\le E_3
 &\le (3/8)^3+(3/32)^3+(9/128)^3+(9/256)^3
       +n^3\sum_{z>N\ {\rm odd}}z^{-3}\\
 &\le (3/8)^3+(3/32)^3+(9/128)^3+(9/256)^3
       +\frac{3077^3}{4(99999)^2}<\frac{11}{10}.        \tag{6}
\end{split}
\]

For the last comparison, the four displayed terms sum to less
than `1/10`, and the tail term is less than one. The integral
bound uses the decreasing function `x^(-3)` on intervals of
length two starting at `N-1`. It bounds all unexamined ancestors,
whatever their first-arrival times; no cutoff in time is imposed
on this infinite part.

The actual path from 27 reaches `n` after 32 odd steps with
total exponent 44 and final predecessor `2051`. Consequently

\[
 A_s\ge(3^{32}/2^{44})^s>100^s\ge10^6\qquad(s\ge3).
\]

Equations (5)-(6) now imply

\[
 \frac{A_s}{V_s(n)}
 =1-\frac{1+E_s}{A_s+1+E_s}
 >1-\frac3{10^6}=\frac{999997}{1000000}.              \tag{7}
\]

The `a=1` term of (2) alone gives

\[
 \frac{T_{rs}(V_s^r)(3077)}{V_s(3077)^r}
 \ge\left(\frac{A_s}{V_s(3077)}\right)^r
 >\left(\frac{999997}{1000000}\right)^r
 >e^{-rs/600000}.                                     \tag{8}
\]

Indeed `999997/1000000>200000/200001`, while
`e^(-s/600000)<=1/(1+s/600000)<=200000/200001`
for `s>=3`. This proves the stated strict obstruction for every
real `s>=3` and `r>1`, not only the rational parameters used by
the finite checker.

## Comparison with the cycle consumer

Keep the fixed density fence
`p_0=(log_2 3+1/(600000 ln 2))^(-1)`. If an actual cycle has
`K` odd steps, total exponent `A` and density `K/A>=p_0`, then

\[
 0<A\ln2-K\ln3\le K/600000.
\]

Its repeated path under `T_{rs}` has weight at least
`exp(-rs K/600000)` per traversal. A sufficient uniform
pointwise potential bound would therefore require a factor
strictly below `exp(-rs/600000)`. Equation (8) defeats that
supplier for the displayed family on all positive odd roots.

The witness lies below the finite minimum fence and in the known
basin of one. It does not defeat an estimate restricted to larger
roots, a whole-trajectory estimate with a starting constant, or a
different functional. Its mathematical lesson is that long growth
along an actual transient can consume the proposed branching
credit even after every inverse address is retained.
