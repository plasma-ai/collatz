---
name: theory/g2_divergence/div/L14351_confinement_with_a_fitted_correction_law
desc: |
  For fixed band ratios between three and four, the time
  outside the band and the information in the corrections
  bound the length of a list of distinct sites. One distribution
  can be fitted to the whole list. A pointwise error of two
  alone permits laps of length proportional to the band floor.
tags: []
sources: []
id: L14351
statement: |
  Assume the finite-place rational Subspace Theorem. Use
  T(2v)=v, T(2v+1)=3v+2 on positive integers. Fix 3<R<4
  and epsilon>0. Set a=0.7936 log_3(R/3). For real M>1 put
  m=ceil(log_2 M). In a list x_0,...,x_(N-1) of distinct
  positive integers let D count entries outside [M,RM].
  For any one probability distribution p on the nonzero
  integers let E sum min(m,1+log_2(1/p(c))) over all nonzero
  corrections c=x_(i+1)-T(x_i), 0<=i<N-1, charging m if
  p(c)=0. There are C and M_0 depending only on R,epsilon
  such that for M>=M_0 one has N<=M^(a+epsilon)+C(D+E),
  even if p is fitted after observing the list.
  Unconditionally for arbitrarily large integers q there
  are cyclic lists of q distinct integers in [4q-2,12q)
  with absolute correction at most two on every step,
  including the closing step. On every b consecutive
  departures with 1<=b<=q the odd count differs from
  b log_3 2 by less than two. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T00:46:23Z
updated: 2026-12-23T01:03:31Z
---

# theory/g2_divergence/div/L14351_confinement_with_a_fitted_correction_law

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L14351_confinement_with_a_fitted_correction_law/_proof|_proof]]: Freeze the corrections in short observations. The remaining
choices swap disjoint parity pairs. Compare signed residue
differences at selected slots, then bound the entropy by
repeatedly matching slots. Rounding a rotation gives long
approximate laps.

[[theory/g2_divergence/div/L14351_confinement_with_a_fitted_correction_law/evidence/_index|evidence/]]: Bound the 211 terms of the entropy recursion by exact rational
arithmetic. Check the loss after sixteen iterations and the
comparison at band ratio 3.01.

***

**Under the finite-place rational Subspace Theorem, a list of
distinct sites confined to $[M,RM]$ with a sublinear cost of
corrections has length at most
$M^{0.7936\log_3(R/3)+o(1)}$ for fixed $3<R<4$.**

## Statement

Let $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers. Write
$\log=\log_2$. Fix $3<R<4$ and $\varepsilon>0$. Set
$$
 \delta=\log_3(R/3),\qquad a=0.7936\,\delta,\qquad
 m=\lceil\log M\rceil
$$
for real $M>1$. Consider any list $x_0,\ldots,x_{N-1}$ of
distinct positive integers. Let $D$ count the entries outside
$[M,RM]$. Choose a probability distribution $p$ on the nonzero
integers. Put
$$
 c_i=x_{i+1}-T(x_i),\qquad
 E=\sum_{\substack{0\le i<N-1\\c_i\ne0}}
       \min\{m,1+\log(1/p(c_i))\},
$$
charging $m$ when $p(c_i)=0$.

Assume the finite-place rational Subspace Theorem. There are
constants $C,M_0$ depending only on $R,\varepsilon$ such that
for $M\ge M_0$,
$$
                 N\le M^{a+\varepsilon}+C(D+E).                 \tag{1}
$$
One distribution is used throughout the list. It may be chosen
after seeing every entry.

There are also, unconditionally, cyclic lists of $q$ distinct
integers in $[4q-2,12q)$ for arbitrarily large integers $q$.
Every correction has absolute value at most two, including at
the closing step. On every $b$ consecutive departures with
$1\le b\le q$, the odd count differs from $b\log_3 2$ by
less than two.

## What it says

If there are $s>0$ nonzero corrections, choose their empirical
distribution. Then $E\le s(1+H(p))$ with Shannon entropy in bits.
In particular, $s$ uses of one nonzero integer cost $s$ however
large that integer is. Taking $p(c)=1/(2|c|(|c|+1))$ instead gives
$E\le4\sum_i\log(1+|c_i|)$ by telescoping the probabilities and
bounding each charge.

For $D+E=o(N)$ as $M\to\infty$, (1) gives $N\le M^{a+o(1)}$.
At $R=3.01$ this is at most $M^{0.002404}$ eventually. On an
exact path with $N\ge M^{a+\varepsilon}$, applying (1) with
$\varepsilon/2$ shows that a positive fraction of its sites lie
outside the band.

The cyclic lists fit the band with $M=4q-2$ for every fixed
$3<R<4$ and all sufficiently large examples. Use the uniform law
on $\{-2,-1,1,2\}$ and omit the closing step in (1). Taking
$a+\varepsilon<1$ gives $E\gg q$. Each nonzero correction
costs at most three, so a positive fraction of the remaining
steps must be corrected. A sublinear function of the cost could not
replace its linear contribution in (1).

## What it does not give

The onset in (1) is ineffective. The exponent need not be
optimal. The estimate gives no logarithmic duration bound at
fixed $R>3$ and makes no assertion at $R=3$ or $R=4$. Rapid
passage through successive bands is compatible with escape.

## What was on file and what is new

L13872 gives the logarithmic scale for an exact stay at ratio
three. In the present range L14032 gives the strip exponent
$\delta$ for the count of confined starts at full bit length.
Its short swing bound gives an upper exponent $\delta$ for
exact stays of distinct sites. Here matching both the words
and their signed differences lowers the residence exponent
to $0.7936\delta$.

L13886 and L14098 bound images and descent with logarithmic
correction costs. L14043 allows unbounded amplitudes for a
small family of sparse schedules, and L14194 allows a common
table making bounded corrections. Here the cost can depend on
the observed frequencies and the outside sites have no height
bound. The elimination in L13886 (M5) through (M7) motivates
the [proof](_proof.md), which derives the needed special case
without the numerical inputs of those claims. For complete
cycles L13713 (a1) already gives a stronger restriction under
its own hypotheses. The largest odd site has a shortcut image
more than $3/2$ times as large.

**The search behind "new".** A search on 2026-12-23 of the
ledger, theory, research and library pages covered confinement,
threefold residence, $[M,RM]$, $\log_3(R/3)$, correction
schedules, correction cost, fitted distribution and $0.7936$.
The comparison concerns this corpus. No literature search was
made.

## Standing

Proved, tier 0, recorded by Plasma AI. The estimate and examples
come from working notes on time in a band with integer errors.
Two Astra readers independent of the writers and the card author
examined the argument, one deriving the bound and one testing
the uniformity, projections and conditional entropy. Both checked
the scalar calculation. The card author derived the grouping,
elimination, entropy induction and cyclic construction and
recomputed the numerical bounds with rational arithmetic.
The readings of the notes confer no verification tier.

**Dependency roles.** The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
supplies a fixed rational relation on a subsequence in Section 3
of the proof. The forms use infinity, two and three, in fixed
dimensions at most $1000$. The library records the statement
as checked against the print. Its proof is imported without
verification. No other claim is a premise.

## How to verify

Check the count of schedules on a fixed support. In Section 3
cancel the correction sum before estimating heights. In Section 4
distinguish conditioning on a set of slots from conditioning on
both the slots and their values. The
[[theory/g2_divergence/div/L14351_confinement_with_a_fitted_correction_law/evidence/_index|rational calculation]]
checks the scalar bound and the example at $R=3.01$.

## Roadmap

A logarithmic estimate for exact stays at a fixed ratio above
three would require further control of the varying parity pairs.
