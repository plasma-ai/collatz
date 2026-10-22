---
name: theory/g2_divergence/L881_bounded_lift_bridge_cells/_proof
desc: |
  Exact bridge elimination, valuation separation and all ten
  degeneracy cases for the bounded-lift bridge theorem. ESS gives
  qualitative finiteness after the coefficients are fixed.
tags: []
sources: []
created: 2026-10-20T21:30:00Z
updated: 2026-10-20T21:30:00Z
---

# theory/g2_divergence/L881_bounded_lift_bridge_cells/_proof

This proves [[theory/g2_divergence/L881_bounded_lift_bridge_cells/_index|L881's
bounded-coordinate conclusion]]. The only external input is the
nondegenerate solution count imported by
[[theory/g1_tower/L611_ess_uniform_count_import_row/_index|L611]].

## Actual segments and the signed defect

For a binary word `w` of length `a` and positive weight `k`, write

\[
 F_w(x)=\frac{3^k x+c_w}{2^a},\qquad \delta_w=2^a-3^k.
\]

The nonzero integer `delta_w` is prime to six. If an actual integer
segment `w^q` starts at `x` and ends at `b`, geometric summation gives

\[
 \delta_w b-c_w
 =\frac{3^{qk}(\delta_w x-c_w)}{2^{qa}}.
\]

The left side is integral. Since the numerator's factor `3^(qk)` is
odd, `2^(qa)` divides `delta_w*x-c_w`. Thus

\[
 y_w=\frac{\delta_w x-c_w}{2^{qa}}\in\mathbb Z,
 \qquad \delta_w b=c_w+3^{qk}y_w.                 \tag{1}
\]

Let `u^r h v^s` be an actual segment. Use `(A,K,c_u)` for `u`,
`(B,N,c_v)` for `v`, and `(L,J,c_h)` for `h`; the bridge may be empty.
Let `b` end `u^r` and let `x'` start `v^s`. With `delta_u=2^A-3^K`
and `delta_v=2^B-3^N`, equation (1) and the bridge map give

\[
 \delta_u b=c_u+3^{rK}y,\qquad
 2^Lx'=3^Jb+c_h,\qquad
 \delta_v x'=c_v+2^{sB}z.
\]

Eliminating `b,x'` gives

\[
 \delta_u2^{L+sB}z-\delta_v3^{J+rK}y=W,             \tag{2}
\]

where the signed integer defect is

\[
 W=\delta_v3^Jc_u+\delta_u\delta_v c_h
                   -\delta_u2^Lc_v.              \tag{3}
\]

No independent choice of residue representatives occurs in this identity.

## Large coordinates separate the valuations

Fix `C>=1,H>=0`. Choose a positive integer `q` with
`2^q>max(C,H,1)` and `3^q>max(C,H,1)`. Cases with a parent coordinate
below `q` already satisfy a uniform bound on the minimum, so suppose
`A,K,B,N>=q`. Put

\[
 E=L+sB\ge B,\qquad F=J+rK\ge K.
\]

In (2) the first term has two-adic valuation `E+v_2(z)`, while the
second has valuation `v_2(y)<q`. They differ, so

\[
 W\ne0,\qquad v_2(W)=v_2(y).                     \tag{4}
\]

Both conductors are prime to three. The first term has three-adic
valuation `v_3(z)<q`, and the second has valuation `F+v_3(y)>=q`.
Consequently

\[
 v_3(W)=v_3(z).                                  \tag{5}
\]

Here valuations of a signed nonzero integer mean those of its absolute
value. If `H=0`, (4) already rules out this large-coordinate regime.

Expand (2) as `M_1+...+M_5=0`, where

\[
\begin{aligned}
 M_1&=z2^{E+A}, &M_2&=-z2^E3^K,\\
 M_3&=-y2^B3^F, &M_4&=y3^{F+N}, &M_5&=-W.
\end{aligned}                                      \tag{6}
\]

All five terms are nonzero.

## The nondegenerate case

Suppose no proper nonempty subsum in (6) vanishes. Divide the first
four terms by `W`. For each fixed coefficient triple `(y,z,W)` this
is an equation with coefficient vector `(z,-z,-y,y)/W` and unknown
tuple

\[
 (X_1,X_2,X_3,X_4)
 =(2^{E+A},\ 2^E3^K,\ 2^B3^F,\ 3^{F+N})
 \in(\langle2,3\rangle)^4.                         \tag{7}
\]

Work in an algebraic closure of the rationals. This multiplicative
group has rank eight. L611 at `n=4` gives finitely
many nondegenerate tuples for each coefficient triple. There are only
finitely many such triples because `y,z,W` are bounded nonzero
integers. The ratios

\[
 X_1/X_2=2^A/3^K,\qquad X_3/X_4=2^B/3^N
\]

recover all four parent coordinates by their two- and three-adic
valuations. Thus the parent coordinates in this case range over a
finite set depending only on `C,H`. No injection of entire orbit
events into (7) is needed.

## Every degeneracy

A proper vanishing subsum of five nonzero terms has size two or three:
size one is impossible, and size four would leave a zero singleton.
Taking the complementary subsum in the size-three case gives a
vanishing pair. The ten pairs are exhausted as follows.

1. `M_1+M_2=0` and `M_3+M_4=0` would respectively give
   `2^A=3^K` and `2^B=3^N`. Both are impossible.
2. `M_1+M_3=0` gives `v_3(z)=v_3(y)+F>=q`, and
   `M_1+M_4=0` gives `v_3(z)=v_3(y)+F+N>=q`. Both
   contradict `3^q>C`.
3. `M_2+M_4=0` gives `v_2(y)=v_2(z)+E>=q`, contrary
   to `2^q>C`.
4. Any of the four pairs `M_i+M_5=0`, `i<=4`, gives
   `|M_i|=|W|<=H`. Each `|M_i|` exceeds `H`, since its
   nonzero integer coefficient has absolute value at least one and
   its monomial contains a two- or three-power with exponent at
   least `q`.
5. The remaining pair is `M_2+M_3=0`. Dividing its equation
   by `2^B3^K` gives

\[
 z2^{L+(s-1)B}=-y3^{J+(r-1)K}.                    \tag{8}
\]

Taking valuations in (8),

\[
\begin{aligned}
 L+(s-1)B&=v_2(y)-v_2(z),\\
 J+(r-1)K&=v_3(z)-v_3(y).
\end{aligned}                                     \tag{9}
\]

Each right side is nonnegative and less than `q`. Since `B,K>=q`,
we obtain `s=r=1` and `z2^L=-y3^J`. The complementary triple
`M_1+M_4+M_5=0` now reads

\[
 W=-y3^J\bigl(2^{A+B}-3^{K+N}\bigr).             \tag{10}
\]

Thus `d=2^(A+B)-3^(K+N)` is a nonzero integer with `|d|<=H`.
For each possible nonzero `d`, apply L611 to

\[
 \frac1d2^a-\frac1d3^b=1,
 \qquad (2^a,3^b)\in\langle2\rangle\times\langle3\rangle.
\]

The group has rank two. At `n=2` the equation is automatically
nondegenerate, since a single nonzero term cannot vanish. There are
finitely many `(a,b)` for each `d`. Substituting `a=A+B,b=K+N`
bounds both exponent sums, hence every positive parent coordinate.

Taking a maximum over these finite coordinate sets and the initial
threshold `q` proves the existence of the claimed `M(C,H)`. This
maximum is qualitative: a bound on the number of solutions does not
locate their heights.

## A valuation-sensitive version

For `W!=0` write
`W^*=|W|/(2^(v_2(W))3^(v_3(W)))`. In the regime where all parent
coordinates exceed the threshold determined by `C`, (4)--(5) imply

\[
 |W|\le C^2 W^*.
\]

Consequently a uniform bound on the part of the defect prime to six
also suffices for a bounded-coordinate conclusion. The possible case
`W=0` has already been excluded in this regime. This reformulation
does not establish that either bound holds on a divergent orbit.

## Why lift integrality matters

If bounded rational lifts were permitted, the assertion would fail.
For every `k>=2` set `A=K=B=N=k`, `r=s=1`, `L=J=0`, and
`delta=2^k-3^k`. The choices

\[
 y=3^{-k},\qquad z=\frac{\delta+1}{\delta2^k}
\]

are nonzero rationals of absolute value at most one and give `W=1`
in (2), while all four coordinates tend to infinity. These are not
lifts of actual integer segments. They show exactly why boundedness
without integrality does not supply a finite coefficient set.
