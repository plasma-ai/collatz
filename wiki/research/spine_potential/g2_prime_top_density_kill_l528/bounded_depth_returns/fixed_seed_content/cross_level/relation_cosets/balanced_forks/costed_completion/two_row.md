---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/two_row
title: Exact two-row cost and complete pure-power optimization
desc: |
  The adjugate, full numerical content and divisor progressions give complete finite-budget pure-power optima, with no arbitrary precision cutoff.
tags: []
sources: []
created: 2026-10-26T23:00:00Z
updated: 2026-10-26T23:00:00Z
---

# Exact two-row cost and complete pure-power optimization

**Standing.** Author-recorded algebra and exact finite optimization.
The pure-power optimum is a global ratio optimum only when it exceeds
$z/3$. General smaller odd-cofactor optima are not claimed.

Let the independent raw rows be $F_i=(A_i,B_i)$ with determinant $D$.
For a primitive pair $f=(a,b)$ put

$$
w(f)=(aB_2-bA_2,A_1b-B_1a).
$$

Then $w(f)$ maps to $Df$, and every rational preimage of a multiple
of $f$ is proportional to $w(f)$. Its unique primitive integer
preimage, up to sign, is $w(f)/\gcd(w(f))$. Thus

$$
C(f)=\frac{|aB_2-bA_2|+|A_1b-B_1a|}{\gcd(w(f))}.
\tag{1}
$$

For primitive coefficients $(u,v)$, the adjugate also shows that the
full content of $uF_1+vF_2$ divides $|D|$.

Remove only the common gcd of all four row entries. This changes no raw
coefficient cost or primitive output. Write $F_i$ for these commonly
divided rows, and put

$$
e_i=F_i(z),\quad E=\gcd(e_1,e_2)>0,\quad
a_0=e_1/E,\ b_0=e_2/E,\quad u_0a_0+v_0b_0=1,
\quad\lambda=D/E,\quad A_0=u_0A_1+v_0A_2.
$$

The unimodular coefficient basis $(b_0,-a_0),(u_0,v_0)$ gives rows

$$
(\lambda t+A_0k,Ek-z(\lambda t+A_0k)),
\tag{2}
$$

with raw cost $|tb_0+ku_0|+|-ta_0+kv_0|$ and full content
$\gcd(\lambda t+A_0k,Ek)$. The basis is not an isometry for cost.
In the canonical ternary case $\lambda$ is odd and
$\gcd(\lambda,A_0,E)=1$; these are the hypotheses of the optimizer below.

## Divisor classes and the complete precision range

Put $l=v_2(E)$, and let $N$ be the largest divisor of $|\lambda|$
coprime to $E$. A primitive pair of positive pure-power value has form
$f=(a,2^v-za)$, $v\ge0$, with $a$ odd when $v>0$.
The gcd of its adjugate preimage is exactly

$$
2^{\min(v,l)}\gcd(N,Ea-A_0 2^v).
\tag{3}
$$

Indeed the unimodular change above turns that gcd into
$\gcd(Ea-A_02^v,\lambda2^v)$. The two-part is $2^{\min(v,l)}$.
An odd prime dividing both $\lambda$ and $E$ does not divide $A_0$,
so it contributes nothing. The remaining odd primes give (3).

At raw budget $C$ the primitive value satisfies

$$
2^v\le C\max(|e_1|,|e_2|).
\tag{4}
$$

This follows by bounding the raw evaluation and then dividing its
positive content. It closes the precision range without a search cutoff.
For each $v$ allowed by (4) and each $\delta\mid N$, impose

$$
\begin{gathered}
a\equiv A_0E^{-1}2^v\pmod\delta,\\
|ae_2-A_22^v|+|A_12^v-ae_1|
\le C2^{\min(v,l)}\delta.
\end{gathered}
\tag{5}
$$

The latter condition is four linear inequalities and hence an exact
integer interval. Impose odd parity if $v>0$. On the resulting arithmetic
progression, the height $|a|+|2^v-za|$ is minimized at a point adjacent
to $2^v/z$, clipped to the interval. Check those two points. A candidate
whose actual gcd exceeds $\delta$ has smaller actual cost and is still
valid. Conversely every feasible pair occurs in the class of its actual
gcd. This proves completeness of the finite search.

If a primitive nonzero value is $2^vm$ with $m$ odd, the consumer gives
$Q\le z/|m|$. Every non-pure value has $|m|\ge3$. Therefore a
pure-power optimum above $z/3$ is the global optimum; absence of a
pure-power form above $z/3$ excludes all forms above that threshold.

The implementation uses exact integer intervals and rational comparisons.
Proposed prime factors are certified recursively using full $n-1$ Lucas
witnesses and their product is checked. No unproved factorization or
external Diophantine estimate is an input.

## Exact finite comparison and its repair

For source $28$, depth $1$, starts $(20,43,60)$, the global optima are:

| Budget | Cost of an optimum | Ratio, approximately |
| ---: | ---: | ---: |
| 8 or 32 | 7 | 12.0544 |
| 64 | 55 | 20.8918 |
| 256 | 67 | 23.9515 |
| 4096 | 3629 | 27.8027 |

Every value exceeds $28/3$. For source $704$, depth $1$, starts
$(13,22,46)$, there is no primitive pure-power value through budget
$1566$. The first has cost $1567$, weights $(-1377,-190)$ and
primitive pair $(51606297587187,-302036482415680)$ of value $2^{55}$.
The first ratio above $704/3$ costs $2309$, with weights $(1782,527)$
and primitive pair $(6393106640475,2852552476096)$ of value $2^{52}$.
At budget $4096$ the global optimum is
$72057594037927936/138585820744447$, attained at cost $2501$.

These are statements for the two raw rows. Adding their own genuine
zero row gives a pure-power value at cost $51$ and a larger ratio at
cost $65$. [[theory/g2_divergence/L4318_three_row_all_scalar_cost/_index|L4318]]
computes the exact representation cost with every output scalar; keeping
only the least scalar would miss this repair.

For the zero-completion class of
[[theory/g2_divergence/L4319_odd_completion_cost/_index|L4319]],
replace the numerator of (5) by $|p|+|q|+|p+Bq|$, where
$p=ae_2-A_22^v$ and $q=A_12^v-ae_1$. Its eight linear inequalities
give the same interval method with the inherited norm. The retained
implementation explicitly requires an odd kernel multiplier and checks
that domain on each supplied fixture. It claims no omitted even-kernel case.
