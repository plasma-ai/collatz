---
name: theory/models_computation/tao_power_rate/L14188_three_fifths_on_progressions
desc: |
  On 2^m starts in a progression of step 3^K with K=O(m), requiring
  an odd fraction of at least three fifths at every prefix has the
  same exponential cost as the final test alone through 50m/27 steps.
  The corresponding size barrier decreases with time.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, Subspace Theorem"
id: L14188
statement: |
  Assume the finite-place rational Subspace Theorem at infinity, 2 and 3.
  On positive integers take T(2v)=v, T(2v+1)=3v+2. Let J_i(x) count
  odd entries among T^j x for 0<=j<i. Put p=3/5, d_0=1-p log_2 3
  and I(p)=1+p log_2 p+(1-p) log_2(1-p). For fixed C>=0 take integers
  m>=1, x_0>=1, 0<=K<=Cm, 0<=N<=50m/27. Put x=x_0+3^K u for integers
  0<=u<2^m. Let A count the indices satisfying J_i(x)>=p i for
  every 1<=i<=N, or count those satisfying just J_N(x)>=p N.
  If x_0>=2^m, A may instead count those with T^i x>=2^(-d_0 i)x
  for every 1<=i<=N, or with strict inequality throughout.
  For each test separately, as m tends to infinity, uniformly in x_0,
  K and N in the indicated ranges, log_2 A=m-I(p)N+o_C(m).
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-22T21:30:48Z
updated: 2026-12-22T21:42:35Z
---

# theory/models_computation/tao_power_rate/L14188_three_fifths_on_progressions

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14188_three_fifths_on_progressions/_proof|_proof]]: Separate block sums in two groups. For the upper bound choose
biases to control two linear expressions at once. For the lower
bound match the high bits in seven stages while retaining a
surplus of odd departures at every prefix.

[[theory/models_computation/tao_power_rate/L14188_three_fifths_on_progressions/evidence/_index|evidence/]]: Integer and rational checks for the six ternary residue classes,
the thirteen intervals in the upper bound and the margin for
seven successive binary matches. One small progression has no
passing final count.

***

**Requiring the odd count to reach three fifths at every prefix
has the same exponential cost as requiring it only at the last step.**

## Statement

Assume the finite-place rational Subspace Theorem at $\infty,2,3$.
For $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers put
$J_i(x)=\sum_{0\le j<i}(T^jx\bmod 2)$. Write
$$
 \theta=\log_2 3,\qquad p=3/5,\qquad d_0=1-\theta p,\qquad
 I(t)=1+t\log_2 t+(1-t)\log_2(1-t)
$$
with $0\log_2 0=0$. Fix $C\ge0$. Take integers
$$
 m\ge1,\quad x_0\ge1,\quad 0\le K\le Cm,\quad 0\le N\le50m/27.
$$
For $x=x_0+3^K u$ let $A$ count the integers $0\le u<2^m$
passing one of the following tests, counted separately.

- $J_i(x)\ge p i$ for every $1\le i\le N$.
- $J_N(x)\ge p N$.
- $T^ix\ge 2^{-d_0 i}x$ for every $1\le i\le N$, assuming $x_0\ge2^m$.
- $T^ix>2^{-d_0 i}x$ for every $1\le i\le N$, assuming $x_0\ge2^m$.

Then as $m\to\infty$, uniformly in the indicated $x_0,K,N$,
$$
                     \log_2 A=m-I(p)N+o_C(m).                     \tag{1}
$$

## What it says

The first $m$ parities run through all binary words exactly once.
The same exponential rate for the count persists beyond those
$m$ free letters. At $N=\lfloor 50m/27\rfloor$ the coefficient
of $m$ in (1) is $1-50I(p)/27=0.9462048045...$.

## What it does not give

Here $p<1/\theta$, so $d_0>0$. For example the path
$43,65,98,49,74,37$ passes the prefix count through five
steps yet drops below its start. The longer deadline gives no
extension at the critical slope $1/\theta$ for staying above the
start. The error in (1) gives neither a relative asymptotic nor an
effective threshold. It excludes no individual trajectory.
At $m=4,N=7,K=0,x_0=138$ even the final count test is empty.

## What was on file and what is new

In `paper/parts/p03_long_parity_words/stopping_times_rates.tex`,
`prop_rate_barrier` gives the prefix count and both prefix size
counts through $87m/59+O(1)$ for slopes from $1/2$ to $1/\theta$.
[[theory/models_computation/tao_power_rate/L14143_stopping_exponent_through_the_extended_deadline/_proof|The proof of L14143]]
uses its critical endpoint for the stopping exponent.
L14144 and L14145 study continuations after conditioning on a
count at $m$. Here the counts are on the whole progression.
The longer range and the final count formula apply at $3/5$.

**The search behind "new".** On 2026-12-22 a search of the
ledger, theory, research and library pages covered `50m/27`,
`50/27`, `0.9462048`, `87/59`, `prop_rate_barrier` and
three-fifths barriers on progressions. The comparison also used
the paper section above. No literature search or priority claim
is made.

## Standing

Proved, tier 0, on the stated input. The statement and argument
come from a working proof. A separate GPT-6 reader independent of
its writer and the card author checked the upper and lower bounds,
including the digit estimates and scalar comparisons. The card
author derived the block estimates, choice of biases, seven matches
and passage to sizes from the inputs below and reran the finite
checks. These readings confer no independent verification tier.

**Dependency roles.** The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
separates sums of a fixed number of blocks for both bounds, using
coordinate forms at two and three and consecutive differences
after the first coordinate at infinity. The library checked the
statement on printed page 741 and imports the theorem. The
paper's `lem_hypercontractive_digits` supplies the ternary norm
bound at $174/143$ for the upper estimate. Its proof and the
binary case of `lem_rate_reverse` for the lower estimate were
read in the chapter. The latter argument is included in the
[proof](_proof.md). The nearby claim cards serve only for comparison.

## How to verify

In the proof check the cost of the enlarged binary interval in
(4), the two spacings in (5) and the mixture for (7). For the
lower bound check that each stage sums over all compatible
pairs before choosing the next block counts. Run the
[[theory/models_computation/tao_power_rate/L14188_three_fifths_on_progressions/evidence/_index|finite comparisons]]
from the repository root with

~~~sh
nice -n 19 uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14188_three_fifths_on_progressions/evidence/main.py
~~~

## Roadmap

All four bounds follow on the stated input.
