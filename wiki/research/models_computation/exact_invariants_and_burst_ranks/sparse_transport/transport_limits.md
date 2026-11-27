---
name: research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/transport_limits
title: "Class mass, excess-length compression and scoped failures"
desc: "Exact positive energy coefficients, the limit of signed conservation arguments, and arithmetic barriers with their precise repair scope."
tags: []
sources: []
created: 2026-10-26T16:40:00Z
updated: 2026-10-26T19:37:36Z
---

# Class mass, excess-length compression and scoped failures

***

These author-recorded arguments qualify possible suppliers to the
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/_index|positive-source energy estimate]].
They do not show that every arithmetic transport construction must fail.

## Conserved signed sums and exact energy coefficients

Declare y~z when Q^s y=Q^t z for some nonnegative s,t, including the
absorber. Each class S is completely invariant. For g in ell1 and a
nonabsorbing class, sum_S Lg=sum_S g by absolute summability.
The ell1 norm is conserved when g is nonnegative; it need not be
conserved for signed g. For example the 3x-1 shortcut sends both 7
and 20 to 10 in the nonabsorbing 5-class: delta_7-delta_20 has norm
two and image zero. In particular

\[
\sum_S(I-L)G=0\qquad(G\in\ell^1).
\tag{1}
\]

Let p_N(y,x) count actual visits before absorption and before time N.
The positive pair expansion is

\[
E_N(a)=\sum_{y,z}a(y)a(z)\sum_x p_N(y,x)p_N(z,x).
\tag{2}
\]

If there are no surviving cycles, each visit count is zero or one, and
the inner kernel is at most N. For two fixed sources in one infinite-ray
class, their prefixes overlap in N-O_(y,z)(1) vertices. Distinct classes
never overlap; terminating pairs have bounded overlap. Dominated convergence
in the summable pair series gives

\[
\lim_{N\to\infty}\frac{E_N(a)}N
=\sum_{S\text{ an infinite-ray class}}a(S)^2.
\tag{3}
\]

Without the no-cycle hypothesis, the kernel divided by N^2 is at most
one. For a fixed pair in a cycle class of period p_S, both occupations
are asymptotically uniform on that cycle, giving limit 1/p_S. Every
other pair has zero normalized limit. Thus generally

\[
\lim_{N\to\infty}\frac{E_N(a)}{N^2}
=\sum_{S\text{ a cycle class}}\frac{a(S)^2}{p_S}.
\tag{4}
\]

These formulas retain all unequal-time and cross-source mergers, as well
as the persistent synchronous atom diagonal. They do not assume that any
nonabsorbing Collatz class exists.

Equation (1) is not an abstract obstruction to proving the energy bound
with coboundaries. On the killed chain Q(n)=n-1, n>=1, take
a(n)=2^-n and G(n)=2^(1-n). Then a=(I-L)G with G in ell1 and
w_N(a)=G-L^N G uniformly bounded. For Collatz, a construction
a=(I-L)G_K+r_K would give

\[
\|w_N(a)\|_2\le2\|G_K\|_1+N\|r_K\|_1.
\tag{5}
\]

Appropriate simultaneous bounds would suffice. Even ||r_K||_1 tending
to zero would force every nonabsorbing class mass to vanish by (1).
Neither bound is supplied merely by restating class conservation.

## Complementing ancestry at the first sparse endpoint

Let v be positive odd, r>=1, H=2^r v-1 and R=(3^r v-1)/2.
A literal positive path of length u>=1 to R with q<=r odd letters
ends in E, since R=1 mod 3. Put a=u-1 and
z=2^a3^(r-q)v-y. Before the last E, its complementary homogeneous
path has even integer value, so the differences follow the positive
3x-1 shortcut S with the same letters and end at 1. Positivity follows
by reversing the S steps. If the odd positions are d_i, its carry obeys

\[
B^- =\sum_{i=0}^{q-1}3^{q-1-i}2^{d_i}
\le2^{a-q}(3^q-2^q),\qquad
z=\frac{2^a+B^-}{3^q}\le2^{a-q}.
\tag{6}
\]

It follows that y>=2^(a-q)(2^q3^(r-q)v-1)>=H. Thus a smaller
ancestor requires q>r. This is the full-unit version of the
[[theory/models_computation/sparse_transport/L5153_sparse_endpoint_odd_barrier/_index|first-endpoint odd-count barrier]].

There is also a quantitative compression of a longer head. Let y<H
reach R in u letters and put e=u-r-1. Cut immediately after the
(q-r)-th odd letter, at time h, leaving r odd letters in the suffix.
If d is the suffix's even count before its last E, then

\[
y_b=2^{r+d}v-z,\quad S^{r+d}z=1,\quad 1\le z\le2^d,
\qquad e=h+d\ge1.
\tag{7}
\]

Follow the S path only to its first visit to 1, with q_0 odd letters.
This prefix contains all d even letters: after 1 the S path is the
fixed odd loop. Odd shadow values before the first visit are at least
three, so 1>=z(4/3)^q_0/2^d and 2q_0<=5d, using (4/3)^5>4.
Complementing just this first-hit prefix gives the literal merger

\[
T^{h+q_0+d}y=T^{q_0}H.
\tag{8}
\]

Its total undirected length is e+2q_0<=6e. Therefore bounded excess
u<=r+1+C would imply a smaller-source merger within radius 6C.
For odd r>=D with r=1 mod 2*3^(D-1), H=-1 mod 2^D and
H=1 mod 3^D. The
[[theory/models_computation/sparse_transport/L5152_mixed_prime_merger_delay/_index|mixed-prime radius obstruction]]
then forces e>D/6. Variable excess or a later forward meeting is outside
this obstruction's scope.

## Precision and completeness cautions

An arbitrary full binary ball is uncountable, whereas terminating 2-adic
orbits have a finite prefix followed by the cycle and form a countable set.
This does not refute a claim restricted to ordinary integers in that ball.
Nor does bitlength bound absolute congruence precision: exponents 3 and
3+2^K have v2(3^(3+2^K)-3^3)=K+2; exponents 1 and 1+2*3^K
have v3(2^(1+2*3^K)-2)=K+1. Bounds for comparison with smaller
parameters do not become bounds for arbitrary compatible lifts. Here K>=1
in the binary example and K>=0 in the ternary example.

A table capped at inverse depth U certifies only that inverse window.
For H=2^19-1, R=(3^19-1)/2, the shifted head has y=459759 and
meets T(R) at inverse depth 43. Thus an inverse-depth-40 search cannot
identify the unrestricted earliest forward meeting; it omits an actual
meeting at forward time one. Missing searches are not mathematical barriers.

[[theory/models_computation/sparse_transport/L5159_all_clock_ternary_reserve/_index|L5159]]
extends the interior-root exclusion to q<=i+D using the original
ternary reserve t=2 mod 3^D, with no clock cap.
[[theory/models_computation/sparse_transport/L5160_finite_odd_inverse_constructor/_index|L5160]]
then bounds every even tail for a specified finite odd budget by an
exact first-crossing inequality. Its
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/inverse_constructor|guarded implementation]]
retains fractional carries and reports its whole-class scopes. Finite
odd excess and a frozen endpoint remain restrictions; neither is proved
sufficient for every original source.

## A normalized Dirichlet carry loses its sign information

For a completely invariant positive set A under the 3x+c shortcut,
c in {1,-1}, consider

\[
D_A(s)=\sum_{m\in A}m^{-s},\qquad
E_{A,c}(s)=\sum_{\substack{m\in A\\2m\equiv c\ (3)}}
\left[\left(\frac{2m-c}3\right)^{-s}-(3/2)^s m^{-s}\right].
\tag{9}
\]

On a compact real s interval the mean-value theorem bounds each absolute
summand by a constant times m^(-s-1). Hence E converges one half-plane
farther left than D and is locally bounded at any finite abscissa sigma
where D diverges on approach from the right. There E/D tends to zero.
For positive s the correction has the sign of c; normalizing by divergent
D loses that distinction. This defeats that chosen limiting statistic,
not every finite-part or carry-sensitive Dirichlet method. A new supplier
must state an actual inequality using the retained finite part.
