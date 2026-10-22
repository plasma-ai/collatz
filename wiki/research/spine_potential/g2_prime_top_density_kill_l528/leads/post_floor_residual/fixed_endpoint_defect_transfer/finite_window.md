---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/fixed_endpoint_defect_transfer/finite_window
desc: |
  Literal source-conditioned suffix identity, exact binomial and
  geometric factors, rounded endpoint support, and the subcritical
  density restriction in the fixed-endpoint transfer.
tags: []
sources: []
created: 2026-10-21T16:42:28Z
updated: 2026-10-21T16:42:28Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/fixed_endpoint_defect_transfer/finite_window

The [transfer sketch](_index.md) needs a comparison on the original
positive source. The following is an author derivation, before any
averaging or change of measure.

## Endpoint and rounded identities

For a word `v` of length `b` and count `m`, put

\[
 S(v)=\sum_{i:v_i=1}2^i3^{\sum_{j>i}v_j},\qquad
 F_v(X)=\frac{3^mX+S(v)}{2^b}.
 \tag{1}
\]

An integer predecessor of a positive integer endpoint `y` exists exactly
when `3^m` divides `2^b y-S(v)`. Its value is

\[
 a_v(y)=\frac{2^b y-S(v)}{3^m},\qquad
 y\equiv 2^{-b}S(v)\pmod {3^m}.
 \tag{2}
\]

This is a literal shortcut path. Reduction of the endpoint identity
modulo two forces the first parity; one step gives the corresponding
identity for the remaining word. Induction forces every parity and
intermediate integer. Nonpositive integers are forward invariant, so the
predecessor is positive. If `v` begins with one, it is odd.

For an actual window `[t,t+b)`, let `v_i=w_(t+i)`,
`q_j=floor(e_j)` and `z_j=x_j+q_j`. The separate rounded identity is

\[
 2^b z_{t+b}=3^m z_t+D_c(v),\qquad
 D_c(v)=\sum_{i<b}2^i3^{\sum_{j>i}v_j}c_{t+i}
       =S(v)+2^bq_{t+b}-3^mq_t.
 \tag{3}
\]

The coefficients use the **original** symbols. In general `D_c(v)`
is not `S(v)`, and those symbols are not the parities of `z_j`.
The same original word is a literal inverse path at `z_(t+b)` only if
`3^m | q_(t+b)`. Its predecessor, when integral, is
`x_t+2^b q_(t+b)/3^m`, not generally `z_t`.

For prefixes of a Div+F source, eventually
`1<=q_N<3^(O_N)`: indeed
`q_N/3^(O_N) <= (e_N/x_N)L_N/2^N -> 0`.
Thus the original prefix is eventually absent from the inverse tree of
the rounded endpoint. A direct change of measure preserving that word
has different support. This calculation does not rule out a coupling
that changes words; constructing and pricing such a coupling is a gap.

## The original fixed-count coefficients

Fix a positive integer source `x`, a length `A`, the count `K` of its
actual word `w`, and its actual endpoint `y=T^A(x)`. Assume
`1<=m<=K`, put `q=3^m`, `N=binom(A,K)`, and let `0<=H(w)<=1`
be any specified mark. It may test a defect using an explicitly
specified terminal remainder. Define the original, unrenormalized slice

\[
 E_{x,y}(H)=\frac qN\sum_{w\in\mathcal W_{A,K}}
 H(w)\,\mathbf1_{\{F_w(x)=y\}}.
 \tag{4}
\]

An equality in (4) implies the full integer itinerary by (2).
Hence the sum contains exactly the actual word, and
`E_(x,y)(H)=q H(w_actual)/N`.

Cut just before the last `m` ones, writing `w=uv`, with
`b=|v|`, `a=A-b`, `k=K-m`, and `v_0=1`. Then, exactly,

\[
 E_{x,y}(H)=q\sum_{b=m}^{A-K+m}
 \frac{\binom{A-b}{K-m}}{\binom AK}
 \sum_{\substack{v\in\mathcal W_{b,m},\ v_0=1\\
                  y\equiv 2^{-b}S(v)\ (3^m)}}
 \mathbb E_{u\in\mathcal W_{a,k}}
 \left[H(uv)\mathbf1_{\{F_u(x)=a_v(y)\}}\right].
 \tag{5}
\]

The expectation has its original uniform prefix denominator. Its
indicator retains the actual source parity condition, equivalently
`2^a | 3^k x+S(u)`, as well as the endpoint equality. There is no
independence assertion after that indicator. Empty and singleton prefix
fibers are included. For the source's actual cut its prefix probability
is `1/binom(a,k)`, so its full contribution is exactly `q/N`.

Put `p=K/A`, `r=1-p`, with `0<p<1`. The exact coefficient is

\[
 \frac{\binom{A-b}{K-m}}{\binom AK}
 =p^m r^{b-m}
 \frac{\Pr(\operatorname{Bin}(A-b,p)=K-m)}
      {\Pr(\operatorname{Bin}(A,p)=K)}
 \le (A+1)p^m r^{b-m}.
 \tag{6}
\]

The last step uses that `K` is a binomial mode and its mass is at
least `1/(A+1)`. Dropping the prefix factor in (5) gives a valid
upper bound, but discards precisely the fixed-source information.
The source event has probability `1/N`. Its conditional expectation
of `H` is `H(w_actual)`; conditioning the scaled slice (4) gives
`q H(w_actual)`. An estimate for the unconditioned slice cannot
silently keep its small denominator after this conditioning.

## Geometric weights and endpoint completion

Write `y=2^e y_o`, with `y_o` odd. Append exactly `e` zeros to
each literal suffix in (5). The resulting `m` odd blocks have total
ordinary length `B=b+e`. The injection into positive odd inverse paths
is exact: remove the last `e` zeros to recover the suffix. Its weight is

\[
 W_p(v0^e)=(3p)^m r^{B-m}=r^e q p^m r^{b-m}.
 \tag{7}
\]

Consequently the unconditioned upper bound has the compulsory factor
`r^(-e)`. Its inverse operator is

\[
 (P_p f)(y_o)=\sum_{a\ge1:\ 3\mid 2^a y_o-1}
      3p r^{a-1} f((2^a y_o-1)/3).
 \tag{8}
\]

In particular, (5)--(7) give
`E_(x,y)(H)<=(A+1)r^(-e)P_p^m 1(y_o)`.
This is an inequality on the original measure, not equality with a
geometric conditional law.

For `sigma(p)=-log_2(1-p)` and
`Lambda(p)=3p(2/3)^sigma(p)`, any literal path has the exact identity

\[
 W_p=\Lambda(p)^m(3^m/2^B)^{\sigma(p)}.
 \tag{9}
\]

Thus for `p>=p_*` its exact weight ratio is

\[
 \frac{W_p}{W_{p_*}}=
 \left(\frac p{p_*}\right)^m
 \left(\frac{1-p}{1-p_*}\right)^{B-m}
 =\left(\frac{\Lambda(p)}{\Lambda(p_*)}\right)^m
    (3^m/2^B)^{\sigma(p)-\sigma(p_*)}.
 \tag{10}
\]

Positivity gives `2^B y_o>=3^m`, and hence the last factor is at
most `y_o^(sigma(p)-sigma(p_*))`. The completion factor satisfies
the exact relation

\[
 (1-p)^{-e}y_o^{\sigma(p)-\sigma(p_*)}
 =(1-p_*)^{-e}y^{\sigma(p)-\sigma(p_*)}.
 \tag{11}
\]

This rederives the consumed path comparison. It does not prove a strict
inverse estimate. The supplied fixed-endpoint consequence requires
`1/2<p_*<=p<pc=log_3(2)` and the unproved bound
`P_(p_*)^m1(y_o)<=C(y_o)3^(epsilon m)`, where
`0<=epsilon<alpha(p_*)` and
`alpha(p)=1+[p ln p+(1-p)ln(1-p)]/(p ln3)`.
It permits arbitrary finite `C(y_o)` and retains the endpoint factor
`(1-p_*)^(-e)y^(sigma(pc)-sigma(p_*))C(y_o)`.

## Density and orientation at the original source

NT gives `A_N=3^(O_N)/2^N -> infinity`, so every sufficiently late
original prefix has `O_N/N>pc`. On the odd-step clock, completion to
an odd endpoint has the same conclusion. The quadratic formal clock
approaches this threshold from above in its prefix ratio; periodic
`110` and `1110` have ratios `2/3` and `3/4`. Neither lies in the
stated subcritical interval.

Some local windows can be subcritical. Reanchoring them at the original
seed adds all intervening symbols and restores the supercritical prefix.
The algebraic identities (9)--(10) remain available outside the supplied
theorem's range; its cycle conclusion does not. Alternatively one may
choose a fixed subcritical parameter as an auxiliary weight, but then
(6) is no longer its mode estimate for an arbitrary source count.

The direction also matters. The inverse tree at a later actual endpoint
contains the original seed as an ancestor. The inverse tree at that seed
does not contain its future endpoints on a divergent orbit. A fixed-root
constant at the seed therefore bounds only one subtree of each later
tree. The [source-reserve construction](source_reserve.md) deals with
the other branches, while retaining the full actual path weight.
