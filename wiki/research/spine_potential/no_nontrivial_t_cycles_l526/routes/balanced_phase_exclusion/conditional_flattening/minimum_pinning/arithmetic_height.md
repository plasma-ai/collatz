---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/minimum_pinning/arithmetic_height
desc: |
  Actual expanding segments rule out eventual pointwise nonincrease
  for positive-logarithmic heights with arbitrary joint corrections
  from finitely many polynomial valuations and congruences. An exact
  pair-energy identity survives, but its minimum-and-spacing relaxation
  has both signs even with the first moment and parity order retained.
tags: []
sources: []
created: 2026-10-21T06:46:34Z
updated: 2026-10-21T06:46:34Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/minimum_pinning/arithmetic_height

The target remains the entire positive integer complement of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/minimum_pinning/_index|order-separation
test]]. The arguments below are by Plasma AI at author standing. They
decide two proposed suppliers for a minimum argument; they do not prove
a strict integer minimum bound or exclude an unknown cycle.

A pointwise height with eventual nonincrease, strict decrease somewhere
on every nontrivial cycle above its threshold, and a checked treatment
of cycles meeting the finite interval below that threshold would imply
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]]. The
nonincrease requirement already fails for the arithmetic height class
specified below. The second attempt instead uses all pairwise orbit
distances. Its exact identity is valid, but its proposed one-sided
estimate from minimum, spacing and coarse recurrence data fails.

## Arbitrary joint arithmetic corrections

Fix a positive integer `e` prime to six, and write

\[
 T_e(n)=
 \begin{cases}n/2,&n\text{ even},\\(3n+e)/2,&n\text{ odd}.
 \end{cases}
                                                               \tag{1}
\]

Choose an integer `Q>=1`, a finite list of primes `p_j` and nonzero
polynomials `P_j` in `Z[X]`, and any real-valued function `F` of

\[
 \sigma(n)=\bigl(n\bmod Q,
        v_{p_1}(P_1(n)),\ldots,v_{p_s}(P_s(n))\bigr).
                                                               \tag{2}
\]

Values at the finitely many positive integer roots may be omitted:
only sufficiently large inputs will be used. The primes may repeat,
and `F` need not be additive, bounded or continuous. All this data may
depend on the fixed `e`. For every `kappa>0`, the height

\[
 H(n)=\kappa\log(n/e)+F(\sigma(n))                  \tag{3}
\]

fails eventual pointwise nonincrease on the positive integers prime
to `3e`. More precisely, for every threshold `N`, some `n>N` prime
to `3e` satisfies `H(T_e(n))>H(n)`.

This includes joint corrections using finitely many shifted valuations,
not just a sum of a function of `v_2(n)` and a function of
`v_2(n+e)`. A valuation of a nonzero rational function can likewise be
expressed using the valuations of its numerator and denominator. The
number of polynomials and primes must be finite and fixed. A feature
that records the full integer itself is not covered by (2).

### An actual segment with two fixed endpoint signatures

Choose integers `a,h>=1` so that, for every `j`,

\[
 P_j(-2^a e)\ne0,\qquad P_j(-e/2^h)\ne0.             \tag{4}
\]

There are only finitely many forbidden choices: a nonzero polynomial
has finitely many roots, and each of the two displayed arguments takes
infinitely many distinct values.

Choose an integer `c>e` satisfying

\[
 \begin{split}
 c&\equiv e+2^h\pmod {2^{h+1}},\\
 c&\equiv0\pmod3,\\
 c&\equiv1\pmod p\quad\text{for every prime }p\mid e.
 \end{split}                                                   \tag{5}
\]

These congruences are compatible by the Chinese remainder theorem.
There are infinitely many such `c`, so also require that no `P_j`
vanish at either of the integers

\[
 X_*=2^a(c-e),\qquad Y_*=(c-e)/2^h.                \tag{6}
\]

Each additional condition excludes finitely many `c`. In particular
`c` and `Y_*` are odd, and `gcd(c,e)=1`.

Let `S` be the finite set containing two, three, the `p_j`, and the
prime divisors of `Q`. For `p` in `S` define the following two
`p`-integral limiting values:

\[
 \alpha_p=
 \begin{cases}-2^a e,&p=2,\\X_*,&p\ne2,\end{cases}
 \qquad
 \beta_p=
 \begin{cases}-e/2^h,&p=3,\\Y_*,&p\ne3.\end{cases}                \tag{7}
\]

All `P_j(alpha_(p_j))` and `P_j(beta_(p_j))` are nonzero by
(4) and (6). For each `p`, choose `N_p>=1` with

\[
 N_p\ge v_p(Q),\qquad
 N_p>v_p(P_j(\alpha_p)),\ v_p(P_j(\beta_p))
       \quad\text{whenever }p_j=p.                              \tag{8}
\]

These are finite, explicitly determined thresholds. Put

\[
 B=\operatorname{lcm}\left(
    \varphi(2^{N_2+h}),\ \varphi(3^{N_3}),\
    \{\varphi(p^{N_p}):p\in S,\ p\ge5\}\right).
                                                               \tag{9}
\]

For every sufficiently large positive multiple `b` of `B`, set

\[
 X_b=2^a(c2^b-e),\qquad Y_b=(c3^b-e)/2^h.            \tag{10}
\]

These are endpoints of a literal `T_e` segment with parity word
`0^a 1^b 0^h`. The first `a` steps divide down to `c2^b-e`, an
odd integer. After `j` of the following odd steps the value is

\[
 z_j=3^j c2^{b-j}-e,\qquad0\le j\le b.             \tag{11}
\]

It is odd for `j<b`. Euler's theorem and (9) give
`3^b=1 mod 2^(N_2+h)`. Thus (5) implies
`v_2(c3^b-e)=h`, proving that the last `h` steps are exactly
the indicated even steps and that `Y_b` is odd.

Every point in this segment is prime to `3e`. Coprimality with `e`
follows from (5) and the invertibility of two and three modulo `e`.
At the odd-step points (11), the factor `3|c` gives
`z_j=-e mod 3`; the preceding and following even steps preserve
nondivisibility by three.

For `b>=max(N_2,N_3)`, Euler's theorem also gives

\[
 X_b\equiv\alpha_p\pmod {p^{N_p}},\qquad
 Y_b\equiv\beta_p\pmod {p^{N_p}}
       \quad(p\in S).                                         \tag{12}
\]

For the first congruence at two, `2^b` tends to zero modulo the
specified power; at three the unit `2^b` is one. For the second
congruence at three, `3^b` is zero and `2^h` is invertible; at
two the congruence for `3^b` has the additional `h` bits needed
before division. At every prime at least five, both unit powers are
one. This checks every division in (12).

An integral polynomial evaluated at congruent `p`-integral arguments
is congruent modulo the same `p`-power. The strict inequalities in
(8) therefore make each valuation in (2) constant at each endpoint.
The congruences for the prime divisors of `Q` make the residue
constant too. Consequently there are two fixed signatures `sigma_X`
and `sigma_Y`, independent of `b`, such that

\[
 \sigma(X_b)=\sigma_X,\qquad\sigma(Y_b)=\sigma_Y.    \tag{13}
\]

The two signatures need not equal one another. Their independence
of the unbounded parameter is what the height argument uses.

### Growth contradicts nonincrease

Since `c2^b>e` and `e>0`, direct cross multiplication gives

\[
 \frac{Y_b}{X_b}
 =\frac{c3^b-e}{2^{a+h}(c2^b-e)}
 >\frac{(3/2)^b}{2^{a+h}}.                          \tag{14}
\]

For `b>=2h`, also `Y_b>c2^b-e`. During the odd segment the
values increase; during the last even segment they decrease to
`Y_b`. Hence every value of the whole segment is at least
`c2^b-e`, which tends to infinity. It can be placed entirely above
any proposed threshold `N`.

Equations (3), (13) and (14) give

\[
 H(Y_b)-H(X_b)>
 \kappa\bigl(b\log(3/2)-(a+h)\log2\bigr)
       +F(\sigma_Y)-F(\sigma_X).                    \tag{15}
\]

The right side is positive for all sufficiently large allowed `b`.
If the height were nonincreasing at every step above `N`, telescoping
along this actual segment would give the opposite inequality. Thus
some step increases the height, proving the assertion following (3).
The argument allows any finite values of `F` at the two endpoint
signatures; it assumes no uniform bound on `F`.

For example, at `e=1`, `a=h=2`, `c=45`, and positive multiples
`b` of 24, the literal family is

\[
 4(45\,2^b-1)\ \xrightarrow{\ 00\,1^b\,00\ }\
       (45\,3^b-1)/4.                              \tag{16}
\]

For the signature

\[
 (n\bmod35,v_2(n),v_2(n+1),v_3(n),v_3(n+1),
       v_3(2n+1),v_5(n),v_5(n^2+1),v_7(2n+1)),       \tag{17}
\]

its endpoint values are respectively `(1,2,0,0,1,0,0,0,0)` and
`(11,0,2,0,1,0,0,0,0)`. The retained finite checks run the actual
segments at `b=24,48,72`. The universal result is (4)–(15), not an
extrapolation from those three values.

### Scope and the next requirement

The construction disproves the proposed eventual pointwise supplier,
including arbitrary joint tuning of finitely many arithmetic features.
It uses actual positive integer orbits and the literal positive offset.
It does not use a negative-cycle transport or a convex relaxation.
The segments have no asserted return or minimum rotation. In
particular, they do not refute a statement restricted to cycle minima,
a cycle-averaged inequality, an orbit-dependent correction of unbounded
depth, or the open reduced-denominator minimum bound itself.

Adding finitely many polynomial valuations or residue coordinates to
this height cannot repair it. A continuation needs a quantity outside
(2)–(3), or an inequality whose domain is genuinely restricted by the
entire cycle. That motivates the following whole-set attempt.

## Exact pair energy and a failed relaxation

Let `C` be a set of `A` distinct nonzero integers, with `K` odd
members `O` and even members `E`. Suppose `T_e` is injective on
`C`. Define

\[
 \begin{split}
 V(C)&=\prod_{\{u,v\}\subset C}|u-v|,\\
 R_e(C)&=\prod_{o\in O,\ z\in E}
           \frac{|3o+e-z|}{|o-z|}.
 \end{split}                                                    \tag{18}
\]

Every denominator is nonzero, and injectivity makes every numerator
nonzero. Splitting the pairs by parity gives the exact identity

\[
 \frac{V(T_e(C))}{V(C)}
    =2^{-\binom A2}3^{\binom K2}R_e(C).              \tag{19}
\]

Indeed, an even-even difference is divided by two, an odd-odd
difference is multiplied by `3/2`, and a mixed difference is
replaced by `(3o+e-z)/2`. If `C` is a cycle, its image is itself,
so necessarily

\[
 R_e(C)=\frac{2^{\binom A2}}{3^{\binom K2}}.          \tag{20}
\]

This uses the full orbit set and actual locations. A repeated period
can be reduced to its least-period orbit before applying (18), avoiding
duplicate factors. Excluding every nontrivial primitive positive orbit
would exclude all its repeated words as well. This reduction is for
cycle exclusion, not a bound on a total word count.

The hoped-for estimate was a strict one-sided version of (20), deduced
from the integer minimum, separation and order data without already
assuming equality of the two supports. The following exact sets show
that either direction can fail even after retaining several further
necessary conditions. Take `e=1`, `A=5`, `K=3`, and

\[
 C_-=\{5,10,23,41,62\},\qquad
 C_+=\{5,10,11,17,26\}.                             \tag{21}
\]

Both sets have minimum five, all their points are prime to three,
and every nonzero pair core `c_6(u-v)` is at least `e=1`.
At this cofactor the pair-core condition is automatic for distinct
integers; it is exactly the integral case the complement must handle.
They satisfy the exact product-floor condition: `M(5,3)=5`, since
`32*5^3<=16^3` but `32*6^3>19^3`. Their literal images are

\[
 T(C_-)=\{5,8,31,35,62\},\qquad
 T(C_+)=\{5,8,13,17,26\}.                           \tag{22}
\]

Thus each restriction is injective, preserves its minimum and maximum,
keeps every image inside its support interval, and preserves its first
moment. Each set and its image have the same sorted parity pattern
`10110`. Nevertheless

\[
 R_1(C_-)=\frac{11776}{1183}
 <\frac{1024}{27}
 <\frac{13312}{105}=R_1(C_+).                        \tag{23}
\]

Equivalently, their Vandermonde ratios in (19) are `621/2366`
and `117/35`. These rational comparisons are checked directly from
the five integer points, not fitted to an orbit sample.

Neither set is invariant under `T`; neither is claimed to be a
closing word or a rational branch cycle. They refute the proposed
estimate from the listed relaxed hypotheses, not an estimate that
uses the missing support equality. They show why retaining the
first moment, extrema and sorted parity pattern still does not supply
the sign of the pair-energy change. The exact recurrence would have
to do additional work at precisely that point.

The identity also holds on actual negative and positive affine cycles,
with their literal offset in (18). The retained signed and `3x+5`
controls check that no sign or cofactor distinction is supplied by
(19) alone. A successful inequality for positive offset one must
establish its additional restriction rather than infer it from this
identity.

## Disposition of the two attempts

The pointwise repair has a complete obstruction for its stated
arithmetic feature class. The attempted pair-energy relaxation has
explicit counterexamples meeting its retained integer, minimum,
separation, moment and parity conditions. Restoring full invariance
leaves (20) as a necessary identity, with no proved inequality that
contradicts it and no easier supplied premise for that inequality.

Neither attempt moves the strict zero-defect exclusion in
[[theory/g0_cycles/L895_minimum_parity_decoder/_index|L895's decoder]].
The reduced-denominator bound remains open, as does the
[[theory/g0_cycles/L896_minimum_residue_stopping_equivalence/_index|stronger
stopping-time supplier identified by L896]]. There is no supported
claim here that every minimum method fails. These post-mortems close
the two specified constructions and explain what their replacements
would have to retain.

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/minimum_pinning/evidence/_index|exact
evidence]] reconstructs (16) at its declared finite parameters, checks
(21)–(23), and checks (19) on the retained literal affine cycles.
The unbounded height obstruction rests on its elementary proof above.
