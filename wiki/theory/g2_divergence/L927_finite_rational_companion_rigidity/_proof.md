---
name: theory/g2_divergence/L927_finite_rational_companion_rigidity/_proof
desc: |
  Infinitely used transitions on distinct actual inputs become rational
  identities. Cycle multipliers force affine functions and an exact
  odd-count state potential; constants are treated separately.
tags: []
sources: []
created: 2026-10-21T22:35:19Z
updated: 2026-10-21T22:35:19Z
---

# theory/g2_divergence/L927_finite_rational_companion_rigidity/_proof

This proves
[[theory/g2_divergence/L927_finite_rational_companion_rigidity/_index|L927's
finite rational-companion classification]]. All equalities of rational
functions below are formal identities over Q, after cancellation.

## Extracting identities from one actual orbit

A divergent deterministic orbit has pairwise distinct values. Otherwise
two equal values would give a periodic tail. There are finitely many
transition labels e=(s,w,b,s'). Discard the labels occurring finitely
often and choose N beyond their last occurrences and the initial
exceptional times in the statement. Every edge traversed after N now
occurs infinitely often. Every vertex on this tail occurs infinitely
often as well. Given any two such vertices, sufficiently late visits
and the actual intervening path show reachability in both directions.
The retained graph is therefore strongly connected.

For each retained edge the rational function

\[
 H_{s'}(T_w(X))-T_b(H_s(X))                         \tag{1}
\]

vanishes at infinitely many distinct actual integers x_t. The values
are in its domain by hypothesis. The numerator of a nonzero rational
function has only finitely many roots, so (1) is identically zero.
No recurrent cylinder, lower density, or limit of integer orbits was
used. The same positive source orbit supplies every root.

Since both branch maps are affine with nonzero slope, this identity
makes H_s constant if and only if H_(s') is constant. Strong
connectivity gives the constant/nonconstant alternative on all retained
vertices. Transient functions have no bearing on it.

## The rational identity on a cycle

Take a directed cycle of length k>=1, with v input ones and u output
ones. Composing its edge identities gives

\[
 H_s(\lambda X+A)=\mu H_s(X)+B,\qquad
 \lambda=3^v2^{-k},\quad \mu=3^u2^{-k}.             \tag{2}
\]

Both multipliers differ from one, since k>=1 and powers of two and
three are multiplicatively independent. Put
xi=A/(1-lambda), eta=B/(1-mu) and R(Z)=H_s(xi+Z)-eta. Then

\[
                       R(\lambda Z)=\mu R(Z).       \tag{3}
\]

In the nonconstant case R is a nonzero rational function. Its formal
Laurent expansion at infinity has a largest nonzero exponent j in Z.
Comparing that coefficient in (3) gives lambda^j=mu. Taking the
2-adic valuations of these rational multipliers gives -kj=-k,
so j=1. Taking their 3-adic valuations then gives v=u.

Every other nonzero Laurent coefficient, at exponent ell, would
similarly require lambda^ell=mu=lambda. Since lambda is positive
and different from one, this implies ell=1. Thus R(Z)=aZ, with
a nonzero. A rational function is determined by its Laurent series,
so H_s is affine. Every retained vertex lies on a cycle; the argument
therefore proves this conclusion at each vertex. It also proves u=v
on every closed path, whether or not that particular path is traversed
infinitely often as a whole. Its edges already carry identities.

## Exact count transport

Write H_s(X)=a_s X+c_s on retained vertices. Comparing coefficients
in (1) gives

\[
                 a_{s'}=3^{b-w}a_s.                \tag{4}
\]

Choose one retained reference vertex. Along a path to s, equation (4)
writes a_s as the reference slope times 3^(h_s), with h_s an integer.
The exponent is independent of the chosen path, either by (4) and
uniqueness of an integral power of three, or by the zero cycle sums
just proved. Consequently every retained edge satisfies
h_(s')-h_s=b-w. Telescoping along the actual tail gives the exact
formula in the statement; its right side is bounded by a constant
depending only on the finite retained state set and its slopes.

If the output has no adjacent ones, every output interval of length m
has at most ceil(m/2) ones. The input count differs by a bounded
amount. Hence, for fixed N and all m>=1,

\[
 \frac{3^{\sum_{N\le t<N+m}w_t}}{2^m}
 \le C\left(\frac{\sqrt3}{2}\right)^m\longrightarrow0
                                                               \tag{5}
\]

for a fixed C. Removing a fixed input prefix changes the global
ratio by only a constant. This contradicts the NT hypothesis in the
claimed special case. It does not assert NT for every divergent orbit.

## The last-run marker and constant states

Every odd run of a positive integer orbit is finite: if x+1=2^d m
with m odd, precisely d consecutive odd branches lead to 3^d m-1,
which is even. At the beginning of such a run, the last-run marker
has prefix 0^(d-1)1. Divergence implies infinitely many odd steps
and hence infinitely many such markers.

In the nonconstant case, suppose a run starting after N has d>|S_inf|,
where S_inf is the retained vertex set. Its first d-1 edges have
input w=1 and output b=0. A path of |S_inf| such edges repeats a
vertex. That closed subpath has strictly more input than output ones,
contrary to the proved cycle identity. Thus every such d is at most
|S_inf|. The finite earlier portion has a finite maximum depth.

In the constant case, the actual outputs belong to a finite set C.
They have odd denominator and follow the deterministic rational
shortcut map with the stated actual parities. No tail output can be
zero, because zero would remain zero forever and forbid all later
markers. Thus

\[
       d-1=v_2(y_t)\le\max_{c\in C,\ c\ne0}v_2(c)  \tag{6}
\]

at each late run start, since the marked tail first has a one at
d-1. All the displayed valuations are finite. This treats constant
states without assuming nonconstancy or excluding valid rational
cycles. Again the finite earlier portion adds only a finite maximum.
The conclusion is a conditional depth bound; no finite rational
representation of the marked origin has been constructed.
