---
name: theory/g0_cycles/L908_fixed_endpoint_inverse_transfer/_proof
desc: |
  Keep actual suffix addresses, bound their original binomial
  coefficients, and complete each even endpoint to an odd inverse
  root. A path length inequality compares the geometric weights at
  two densities without changing the path set.
tags: []
sources: []
created: 2026-10-21T10:13:59Z
updated: 2026-10-21T10:13:59Z
---

# theory/g0_cycles/L908_fixed_endpoint_inverse_transfer/_proof

***

This proves the
[[theory/g0_cycles/L908_fixed_endpoint_inverse_transfer/_index|fixed-endpoint
transfer]] at author standing. Write `r_p=1-p`. Every row of `P_p`
has sum at most `3p sum_(a>=1) r_p^(a-1)=3`. Thus
`0<=f_(p,m)(n)<=3^m`, and all nonnegative path sums used below are
finite. There is no summability assumption on a conjectural bound.

## The original word slice and its actual inverse paths

Cut each word just before its last `m` ones, as in the
[[theory/g0_cycles/L906_compact_positive_phase_lattice_bound/_proof|actual
positive suffix formula]]. Write `w=uv`, with suffix length `b`,
prefix length `a=A-b` and prefix weight `k=K-m`. The suffix begins
with one, and `m<=b<=A-K+m`. A congruent positive endpoint `y`
has the integer predecessor

\[
 z=\frac{2^b y-S(v)}{3^m}>0,\qquad z\text{ odd},
 \qquad T^b(z)=y,                                      \tag{1}
\]

with literal itinerary `v`. Indeed the integer numerator identity
forces each prescribed parity successively; an integer at or below
zero cannot reach a positive endpoint. The number of such suffixes
of length `b` is denoted `M_(b,m)(y)`. Each has a prefix average
of a tent times a real-cut indicator, lying in `[0,1]`. Dropping
only this bounded factor gives

\[
 E_y\le q\sum_{b=m}^{A-K+m}
     \frac{\binom{A-b}{K-m}}{\binom AK}M_{b,m}(y).
 \tag{2}
\]

Empty and singleton prefix fibers satisfy the same inequality. No
conditional law is introduced after applying the endpoint event.

For `p=K/A`, the mass at `K` is a mode of `Binomial(A,p)`
and is at least `1/(A+1)`. The corresponding prefix binomial mass
is at most one. Therefore

\[
 \frac{\binom{A-b}{K-m}}{\binom AK}
 \le(A+1)p^m r_p^{b-m}.                               \tag{3}
\]

Write `y=2^e n` with `n` positive odd. Append exactly `e` zero
steps to each suffix in (1). The resulting literal path starts odd,
ends at `n`, and has `m` complete odd blocks with exponents
`a_1,...,a_m>=1` in forward order. Their total is `B=b+e`.
The last forward exponent obeys `a_m>e`; it is the first exponent
chosen when the inverse operator is read from the root `n`.

The completion is injective across all `b`: the exponent sequence
recovers the complete literal itinerary, and deleting its final `e`
zeros recovers `v`. Repetition of vertices causes no identification
of distinct paths. Its weight in `P_p^m1(n)` is

\[
 (3p)^m r_p^{B-m}=r_p^e q p^m r_p^{b-m}.              \tag{4}
\]

Summing (4) over this subset of the inverse paths and using (2)--(3)
proves

\[
                  E_y\le(A+1)r_p^{-e}f_{p,m}(n).
 \tag{5}
\]

The omitted inverse paths only increase the right side. This bound
retains literal suffix realizability; enlarging to arbitrary affine
odd predecessors would not justify the injection.

## Comparison of densities on the same positive path set

Fix `1/2<p_*<=p<pc`. Every inverse path in `f_(p,m)(n)`
is also in `f_(p_*,m)(n)`. Its positive starting value `z>=1`
and literal carry satisfy

\[
 2^B n=3^m z+S\ge3^m,
 \qquad B\ge m\log_2 3-\log_2 n.                    \tag{6}
\]

Put `Delta_sigma=sigma(p)-sigma(p_*)>=0`. The ratio of its two
weights is, since `r_p/r_*<=1`,

\[
 \begin{aligned}
 \frac{w_p}{w_*}
 &=\left(\frac p{p_*}\right)^m
       \left(\frac{r_p}{r_*}\right)^{B-m}\\
 &\le n^{\Delta_\sigma}
       \left[\frac p{p_*}
        \left(\frac{r_p}{r_*}\right)^{\log_2 3-1}\right]^m\\
 &=n^{\Delta_\sigma}
       \left(\frac{\Lambda(p)}{\Lambda(p_*)}\right)^m.
 \end{aligned}                                         \tag{7}
\]

Summing over the unchanged path set proves the density comparison.
Positivity of the integer paths, including their starting values, is
essential to (6).

## Transfer of a strict exponent at one density

Assume the stated bound
`f_(p_*,m)(n)<=C(n)3^(epsilon*m)`. Equations (5) and (7) give

\[
 E_y\le(A+1)r_p^{-e}n^{\Delta_\sigma}C(n)
             q^{\epsilon+\beta(p)-\beta(p_*)}.
 \tag{8}
\]

The endpoint factor has the exact identity

\[
 r_p^{-e}n^{\Delta_\sigma}
       =r_*^{-e}y^{\Delta_\sigma}
       \le r_*^{-e}y^{\sigma(p_c)-\sigma(p_*)}.        \tag{9}
\]

To compare the exponents, differentiate on `(1/2,pc)`:

\[
 \alpha'(p)=\frac{-\ln(1-p)}{p^2\ln3}
       >\frac1{p\ln3},\qquad
 \beta'(p)=\frac1{p\ln3}
       -\frac{\log_2 3-1}{(1-p)\ln3}
       <\frac1{p\ln3}.                              \tag{10}
\]

The first strict inequality follows from `-ln(1-p)>p`.
Thus `beta-alpha` decreases, and

\[
 \epsilon+\beta(p)-\beta(p_*)
       \le\alpha(p)-\bigl(\alpha(p_*)-\epsilon\bigr).
 \tag{11}
\]

Equations (8)--(11) prove the asserted conditional endpoint bound.
They do not prove its strict inverse premise. Nor do they bound the
sum over endpoints uniformly when `C(n)` has unrestricted growth.
