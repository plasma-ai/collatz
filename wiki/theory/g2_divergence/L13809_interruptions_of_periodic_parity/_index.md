---
name: theory/g2_divergence/L13809_interruptions_of_periodic_parity
desc: |
  A parity prediction can change its periodic word between
  stretches and make arbitrary errors on short intervals.
  For a common fraction of odd steps above the growth threshold,
  the number of interruptions grows at least quadratically
  in a logarithm. The coefficient grows near the threshold.
tags: []
sources: []
id: L13809
statement: |
  Use the positive integer shortcut orbit from x. All logs
  are binary. Split the first N parities into k+1 stretches
  separated by k interruptions of length at most b, allowing
  empty parts. Each stretch agrees with a periodic word of
  period at most p. Require the same fraction sigma of ones
  per period on all stretches. Put H=1+log(1+x)+p+b,
  K=log(N/H), g=sigma log(3)-1. Uniformly as K tends to
  infinity, for g>=2^(-K/5) one has
  k>=(1-o(1))(K-4log(1/g))^2/(2log(1+8g)log(96/g)).
  For 0<g<2^(-K/5), k+1 is at least a constant times
  min(2^(K/2),1/g). For g<=0 and the first N states
  distinct, k+1 is at least a constant times
  2^(K/2)+|g|2^K. Constants are absolute.
  [map: shortcut]
status: proved
tier: 0
depends_on: []
created: 2026-12-12T22:07:48Z
updated: 2026-12-12T22:09:57Z
---

# theory/g2_divergence/L13809_interruptions_of_periodic_parity

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13809_interruptions_of_periodic_parity/_proof|_proof]]: Subtract rational periodic orbits, locate interruptions
near grid points and propagate equal sums. A common
terminal date separates all the sums. Counting them
at their starting dates gives the contradiction.

***

**Different periodic words can describe different stretches
of a parity sequence. If they have the same fraction of ones,
there is a lower bound on the number of interruptions. For
distinct states this bound grows faster than the square of
a logarithm as that fraction approaches the growth threshold.**

## Statement

Start with any positive integer $x$ and put $x_j=T^j x$,
where $T(2v)=v$ and $T(2v+1)=3v+2$. Record the parity of
$x_0,\ldots,x_{N-1}$. Fix integers $p,b\ge1$. Split this word
into $k+1$ stretches separated by $k$ interruptions. Parts
may be empty. Every interruption has length at most $b$ and
arbitrary contents. Each stretch agrees with some periodic
binary word of period at most $p$. The word, period and
starting position can change. Require only that the fraction
$\sigma$ of ones in a period is common to the chosen words.
A stretch can be shorter than one period.

Use binary logarithms and put
$$
 H=1+\log(1+x)+p+b,\qquad K=\log(N/H),\qquad
 g=\sigma\log 3-1 .
$$
Uniformly as $K\to\infty$, if $g\ge2^{-K/5}$ then
$$
 k\ \ge\ (1-o(1))
 \frac{(K-4\log(1/g))^2}
      {2\log(1+8g)\log(96/g)} .                              \tag{1}
$$
For $0<g<2^{-K/5}$ we have
$$
                 k+1\gg\min(2^{K/2},1/g).                   \tag{2}
$$
If $g\le0$ and $x_0,\ldots,x_{N-1}$ are distinct, then
$$
                 k+1\gg 2^{K/2}+|g|2^K .                     \tag{3}
$$
The implied constants are absolute.

Thus on distinct segments $k\gg K^2$ uniformly in the choice
of fraction. If $g\to0$ then $k/K^2\to\infty$. In (1) the
bound has order $K^2/(g\log(2/g))$.

For one prediction on the entire segment, $k$ can be the
minimum number of intervals of $b$ consecutive dates covering
all its errors. Indeed starting a covering interval at the
first uncovered error and continuing to the right gives a
disjoint cover with that number. When $\sigma=1$ the errors
are the even inputs.

## Standing

Proved, tier 0, recorded by Plasma AI.

The method of propagating an equality of integer sums is
from Rahil Banthia's
[How fast can one Collatz orbit grow?, sections 2–4](https://github.com/anotb/collatz-growth/blob/9afb5d8fb1643519b6f1604fd3095c7021429655/paper/growth.tex#L64-L134).
The proof gives all arguments here. It subtracts a different
rational orbit on each stretch, uses two grids with separate
rounding and chooses narrower windows for small $g$.
For a different restriction on a parity word, see
[[theory/g2_divergence/L13796_superlinear_parity_complexity/_index|L13796]]
on the number of distinct factors of one length.

**Scope.** The estimate permits both escape with many changes
of pattern and cycles. It gives no upper bound on the number
of interruptions required by a trajectory.

## How to verify

Check the sign of the periodic fixed point and the common
denominator. Check that the ends of both grids stay inside
the trimmed window. In propagating a collision cancel only an
odd factor. For the final separation expand about a common
terminal date. Compare the two strict margins at scale
$g^2m$ before summing the counts of interruptions.

## Roadmap

- [x] Bound interruptions for changing periods and words.
- [x] Retain a uniform gain for small positive growth.
- [ ] Independent adversarial verification for tier 1.
- [ ] Control segments with many changes of pattern.
