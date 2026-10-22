---
name: theory/g2_divergence/L874_divergent_orbit_positional_sparsity/_proof
desc: |
  A uniform Fourier telescope for the perturbed irrational rotation on
  odd-point binary logarithms, followed by leading-prefix covers for
  bounded zero count and bounded carry defect.
tags: []
sources: []
created: 2026-10-21T00:13:12Z
updated: 2026-10-21T00:13:12Z
---

# theory/g2_divergence/L874_divergent_orbit_positional_sparsity/_proof

This proves the statement of
[[theory/g2_divergence/L874_divergent_orbit_positional_sparsity/_index|L874]].
All indices in the proof count successive odd points. The argument is
author-recorded by Plasma AI, tier 0.

## 1. The exact logarithmic recurrence

Write `e(u)=exp(2 pi i u)`. The odd-point recurrence gives

\[
 \log_2 x_{i+1}=\log_2 x_i+\alpha-v_i+\epsilon_i,
 \qquad \alpha=\log_2 3,\quad
 \epsilon_i=\log_2\left(1+\frac{1}{3x_i}\right).
\]

Thus `theta_(i+1)=theta_i+alpha+epsilon_i (mod 1)` and
`0<epsilon_i<=1/(3x_i ln 2)`. Divergence gives `epsilon_i->0`.
The number `alpha` is irrational: a rational equality `alpha=p/q`,
`q>0`, would give `3^q=2^p`, contrary to unique prime factorization.

Fix a nonzero integer `k`, set `u_i=e(k theta_i)` and `omega=e(k alpha)`.
Since `omega!=1` and `u_(i+1)=omega u_i e(k epsilon_i)`, summation gives

\[
 (1-\omega)\sum_{i=r}^{r+N-1}u_i
 =u_r-u_{r+N}
   +\omega\sum_{i=r}^{r+N-1}u_i\bigl(e(k\epsilon_i)-1\bigr).
\]

Use `|e(y)-1|<=2 pi |y|` to obtain precisely the Fourier bound in (a).

For every `eta>0`, choose `J` such that `epsilon_i<=eta` for `i>=J`.
Every interval of indices of length `N` then satisfies

\[
 \frac1N\sum_{i=r}^{r+N-1}\epsilon_i
 \le\frac1N\sum_{i<J}\epsilon_i+\eta .
\]

Hence each nonzero Fourier mean tends to zero uniformly over all
`r>=0`. Summability is not needed for this conclusion.

Under the additional full depth bound, the odd values are distinct:
a repeated value would make the orbit eventually periodic and prevent
divergence. They belong to `S_B`, so the
[[theory/g2_divergence/L785_bounded_depth_survivor_bounds/_index|reciprocal
mass estimate of L785(a)]] bounds every sum of `epsilon_i` by
`(2^(B+2)-2)/(3 ln 2)`. This proves the additional constant in (a).

## 2. Uniform interval frequencies

Here is the approximation step, including its uniformity in the base.
If `f` is a continuous function on the circle, its Fejer approximants

\[
 f_H(u)=\int_0^1 f(u-v)K_H(v)\,dv,\qquad
 K_H(v)=\frac1H\left|\sum_{j=0}^{H-1}e(jv)\right|^2
\]

are trigonometric polynomials and converge uniformly to `f`. Indeed
`K_H>=0`, its integral is one by termwise integration, and away from
any fixed neighborhood of zero its value is at most
`1/(H sin^2(pi v))`. Split the integral into that neighborhood and its
complement and use uniform continuity of `f`. The constant coefficient
of `f_H` is `integral f`.

For a fixed trigonometric polynomial, the Fourier bound in section 1
shows that its average over any length-`N` window tends uniformly in
`r` to its integral. Uniform approximation then gives the same
conclusion for every continuous `f`.

For an interval `I` and `eta>0`, choose continuous piecewise linear
functions `f_-<=1_I<=f_+`, with values in `[0,1]`, whose integrals
differ from `|I|` by at most `eta`. Such functions are obtained by
putting ramps in neighborhoods of the two endpoints of sufficiently
small total length. The same construction covers any convention for
including endpoints. Apply the continuous-function result to `f_-`
and `f_+`, then let `eta` decrease to zero. This proves (a). It also
proves the corresponding assertion for any fixed finite union of
intervals. Every approximation was chosen independently of `r`.

## 3. Leading-prefix languages

A leading word of length `k`, interpreted as an integer
`2^(k-1)<=a<2^k`, determines the phase interval

\[
 I_a=\left[\log_2\frac{a}{2^{k-1}},
                  \log_2\frac{a+1}{2^{k-1}}\right).
\]

For a positive integer `x` of bit length at least `k`, its leading
`k` bits equal `a` exactly when `{log_2 x}` lies in `I_a`. The
interval has length `log_2(1+1/a)<=1/(2^(k-1) ln 2)`.

Fix `k`. The set `A` in (b), apart from values of bit length less than
`k`, lies in the union of `I_a` for `a` in `A_k`. Divergence leaves
only finitely many indices with bit length less than `k`; their
contribution to any length-`N` window is bounded by that finite number
divided by `N`, uniformly in its base. Section 2 therefore gives

\[
 \limsup_{N\to\infty}\sup_{r\ge0}
 \frac{\#\{r\le i<r+N:x_i\in A\}}{N}
 \le \frac{|A_k|}{2^{k-1}\ln 2}.
\]

Let `k` tend to infinity. Nonnegativity gives the limit zero and proves
(b). The order of limits matters: `k` is fixed while `N` tends to
infinity. This is not a distribution assertion for prefixes whose
length grows arbitrarily with the observed values.

## 4. Zero count and carry defect

For a fixed `K`, the leading words of length `k` of integers with at
most `K` zeros number at most

\[
 \sum_{j=0}^{\min(K,k-1)}\binom{k-1}{j}.
\]

For fixed `K` this is polynomial in `k`, whereas the denominator in
(b) is `2^(k-1)`. This proves the assertion about `Z_i`.

For the carry assertion, number bits from zero. In the addition
`2x+(x+1)`, if `t=v_2(x+1)` and `L` is the bit length, columns below
`t` produce no carry. Column `t` produces a carry, since both input
bits there are one. Carries can be produced only in columns
`t,...,L`; the next column has at most the incoming carry. Consequently

\[
 E=L-t+1-c
   =\#\{k\in(t,L]:\text{column }k\text{ produces no carry}\}\ge0.
\]

For `k>t`, the two input bits in column `k` are consecutive bits of
`x`, in positions `k-1,k`. Two zeros force the outgoing carry to be
zero, irrespective of the incoming carry. All occurrences of `00`
inside the canonical binary word lie above the trailing ones and
give distinct such columns. Thus

\[
 E\ \ge\ \#\{\text{occurrences of }00\text{ in the binary word of }x\}.
\]

Conversely, if there is no `00`, the carry from column `t` never stops:
each next column has at least one input bit equal to one. This remains
true in the last possible column `L`, whose input bits are the top bit
one and a zero. Hence `E=0` if and only if the canonical word is
00-free. This includes `t=L`, when there is no column in `(t,L]`.

A leading word of length `k` from an integer with `E<=K` has at most
`K` occurrences of `00`. Ignore its initial one, and split its
remaining `k-1=2m+b` bits into `m` disjoint pairs and `b` leftover
bits, where `b` is zero or one. At most `K` of those pairs are `00`,
so the number of possible words is at most

\[
 2^b\sum_{j=0}^{\min(K,m)}\binom mj3^{m-j}.
\]

After division by `2^(k-1)=2^b4^m`, this becomes
`sum_(j<=K) binom(m,j)(1/4)^j(3/4)^(m-j)`, which tends to zero for
fixed `K`: each term is a polynomial in `m` times an exponentially
decaying factor. Clause (b) proves the assertion about `E_i`.
The union bound proves the assertion for `min(Z_i,E_i)` and completes
(c).

## Scope of the consumer

The theorem permits arbitrarily late sparse visits to any of these
languages. It supplies neither a return nor a lower density of returns.
It does not transfer a tripling automaton's time variable to the
Syracuse clock. Full forward survival enters only the explicit Fourier
constant; the infinite positional sparsity itself is already a
consequence of positivity and divergence.
