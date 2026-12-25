---
name: theory/g2_divergence/L14545_maximal_matches_of_parity_words
desc: |
  On a fixed escape with limiting odd frequency, all early
  repeats of parity words of a given length come from one
  interval and period. Two distinct maximal intervals cost
  both match lengths even when they overlap. No early repeat
  is required.
tags: []
sources: []
id: L14545
statement: |
  Assume the finite-place rational Subspace Theorem. Use
  T(2v)=v and T(2v+1)=3v+2. Fix a positive integer x with
  T^t x tending to infinity and the fraction of odd sites
  at dates 0 through t-1 tending to alpha. Put lambda=3^alpha/2.
  A match (a,b,n) means identical parities for n>=1 consecutive
  dates starting at 0<=a<b. A maximal match cannot extend at
  either end at this lag, with date zero a left boundary. Its
  outer interval is [a,E) with E=b+n. Then lambda>=1.
  At lambda=1 for each fixed gamma>0 eventually no length-n
  match has b<=gamma n. At lambda>1 put rho=log_lambda(3^alpha).
  (1) Two maximal matches with different outer intervals and
  N=n_1+n_2 tending to infinity have max(E_1,E_2)>=rho N-o(N).
  (2) For fixed 0<gamma<2rho-1 and all sufficiently large n,
  if any length-n match has b<=gamma n, there are integers
  a>=0, E>a and q>=1 such that all these matches extend to
  maximal matches with outer interval [a,E), the parity word
  there has period q, and for 0<=i<j<=gamma n a match at i,j
  of length n occurs iff i>=a, j+n<=E and q divides j-i.
  (3) In both cases for every sufficiently large n more than
  3n distinct length-n words start at dates 0 through 4n.
  The dates in this range with a word seen earlier form one
  consecutive interval or the empty set. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-24T05:48:08Z
updated: 2026-12-24T05:48:22Z
---

# theory/g2_divergence/L14545_maximal_matches_of_parity_words

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14545_maximal_matches_of_parity_words/_proof|_proof]]: A short pair forces equal ratios of slope differences to
state differences. Group products by normalized time to
control cancellation at infinity and two. Correcting the
states by the common ratio gives a periodic continuation.

***

**On an escape with a limiting odd frequency, the early
repetitions of long parity words share one interval and period.**

## Statement

Assume the finite-place rational Subspace Theorem. Write
$T(2v)=v$, $T(2v+1)=3v+2$. Fix a positive integer $x$ with
$x_t=T^t x\to\infty$. Put $e_t=x_t\bmod 2$ and
$s_t=\sum_{0\le j<t} e_j$. Suppose $s_t/t\to\alpha$ and put
$\lambda=3^\alpha/2$.

A match $(a,b,n)$ with integers $0\le a<b$ and $n\ge1$ means
$e_{a+t}=e_{b+t}$ for $0\le t<n$. It is maximal if
$e_{a+n}\ne e_{b+n}$ and either $a=0$ or
$e_{a-1}\ne e_{b-1}$. Its outer interval is $[a,E)$ with
$E=b+n$. It includes the intervening gap if the copies are
disjoint.

We have $\lambda\ge1$. At $\lambda=1$, for each fixed
$\gamma>0$ and all sufficiently large $n$, no match of length
$n$ has $b\le\gamma n$. At $\lambda>1$ put
$$
        \beta=\log_\lambda 2,\qquad
        \rho=\log_\lambda(3^\alpha)=1+\beta .
$$

**Two matches.** For $\lambda>1$ take two maximal matches with
different outer intervals. Along every sequence of such pairs
with $N=n_1+n_2\to\infty$,
$$
             \max(E_1,E_2)\ge\rho N-o(N).                    \tag{1}
$$
The two intervals may overlap and one length may stay bounded.

**One period.** For $\lambda>1$ fix $0<\gamma<2\rho-1$.
For all sufficiently large $n$, suppose some length-$n$ match
has $b\le\gamma n$. All such matches extend at their respective
lags to maximal matches with one outer interval $[a,E)$.
There is an integer $q\ge1$ giving a period on this interval
such that for $0\le i<j\le\lfloor\gamma n\rfloor$,
$$
 \begin{aligned}
 &(i,j,n)\text{ is a match}\\
 &\quad\Longleftrightarrow\quad
    a\le i,\quad j+n\le E,\quad q\mid(j-i).
 \end{aligned}                                                \tag{2}
$$

**Factor count.** For all $\lambda\ge1$,
let $p(n)$ count the distinct length-$n$ words starting at
$0,\ldots,4n$. For all sufficiently large $n$,
$$
                         p(n)>3n .                            \tag{3}
$$
Among those starts the dates whose word occurred earlier form
one consecutive interval or the empty set.

## What it says

The factor count uses all $4n+1$ possible starts in the first
$5n$ parities. When a repeat occurs, (2) specifies every earlier
copy of every repeated word. The interval may extend beyond
the observed prefix. The bound (1) also compares matches of
different lengths.

## What it does not give

The result gives no effective threshold and does not treat
an escape with oscillating odd frequency. Even at positive
limiting growth there need not be a repeat in the tested range
for the bound to hold.

## What was on file and what is new

[[theory/g2_divergence/L13796_superlinear_parity_complexity/_index|L13796]]
gives superlinear complexity on the whole orbit.
[[theory/g2_divergence/L14344_factor_counts_without_a_growth_rate/_index|L14344]]
and [[theory/g2_divergence/L14402_factor_counts_and_initial_height/_index|L14402]]
bound finite factor counts without a limiting frequency.
[[theory/g2_divergence/L14340_ternary_precision_and_the_matching_past/_index|L14340]]
compares ternary divisibility with a matching past at short
lags. Here (1) charges both lengths even where the later
copies overlap, and (2) locates the repeated factors.
[[theory/g2_divergence/L14544_maximal_matches_of_two_block_words/_index|L14544]]
uses a fixed slope for two blocks. Individual steps here
have different slopes. The proof groups products of slopes
by their limiting normalized times.

**The search behind "new".** The comparison covers the
ledger and the theory pages on repeated parity words, match
lengths and factor counts, and the repeated summands argument
in the paper's separation lemmas. It concerns this corpus
only. There was no literature search.

## Standing

Author-recorded at tier 0. The [proof](_proof.md) gives the
moving slope argument and the endpoint calculation. No
independent verification tier is claimed.

**Dependency roles.** The imported
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
gives a fixed rational relation in §4 of the proof at the
places infinity, two and three. The dimension is fixed on a
subsequence. The other claims above are comparisons only.

## How to verify

Check the two valuations at a maximal endpoint and the
periodic continuation of the corrected states. Check that
equal normalized times permit cancellation, that the
selected minor stays invertible, and that the exceptional
relation controls the two-adic denominator. Count later
starts only after clipping to the first $5n$ steps.

## Roadmap

A contradiction by (1) would require forcing two different
maximal intervals with endpoints below its bound by a fixed
fraction of the sum of their lengths. Whether any such
repetition can be forced remains open.
