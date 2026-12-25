---
name: theory/models_computation/L14517_finite_counts_for_eighteen_rational_bases
desc: |
  A finite fractional-part test bounds the number of occupied
  floors on translated intervals for eighteen rational bases.
  Mixing sixth and fourth moments at 7/3 gives exponent
  0.73961402. Seven other bases admit a saving of 0.0071
  with a five percent extension of the test. The constants
  are ineffective.
tags: []
sources: []
id: L14517
statement: |
  Assume the finite-place rational Subspace Theorem. Let beta=p/q,
  alpha=log_q p, theta=alpha-1. For the following (p,q,G,k,gamma)
  take c=alpha(1-1/k)/(G-alpha(1-1/k)), with 1/infinity=0.
  (7,3,6,3,0.74977210), (8,3,6,3/2,0.89112609),
  (9,4,6,4,0.54985553), (11,4,6,2,0.71979575),
  (13,4,6,5/4,0.84991771), (11,5,6,4,0.45261463),
  (12,5,6,3,0.51328540), (13,5,4,2,0.58138952),
  (14,5,4,3/2,0.63500023), (16,5,6,2,0.71781776),
  (17,5,6,3/2,0.75855667), (18,5,6,11/10,0.79578375),
  (19,5,64,infinity,0.82803856), (21,5,128,infinity,0.89151211).
  For the following (p,q,k,gamma) take c=alpha(1-1/k)/3.
  (5,3,4,0.392242), (7,4,4,0.343855), (9,5,4,0.313206),
  (8,5,4,0.234967), (7,3,2,0.749492).
  At 7/3 one may also take (c,gamma)=(4alpha/27,0.73961402)
  or (alpha/(9-alpha),0.741709).
  For real A>=0, X>=1 and fixed real 0<=t<=1 set
  h=max(1,ceil(log_q X)) and N=h+floor(cth).
  The number of distinct floors of positive xi in [A,A+X)
  with fractional part of xi beta^i below 1/q at all integer
  dates 0<=i<=N is O(X^((1-t)theta+t gamma)), with gamma<theta.
  In particular for 5/3,7/4,9/5,8/5,9/4,11/5,12/5 the bound at
  N=h+floor(h/20) is O(X^(theta-0.0071)). At this same date
  the 7/3 bound is O(X^(theta-0.006)). For all dates i>=0
  the count of these xi is O(X^gamma) and the set of
  reciprocals of all such positive xi with zero added has upper
  box dimension at most gamma/(1+gamma). Constants may depend
  on the row and t, are independent of A and are ineffective.
  [map: powers of rational bases]
status: proved
tier: 0
depends_on: [L14478]
created: 2026-12-24T02:15:13Z
updated: 2026-12-24T03:02:15Z
---

# theory/models_computation/L14517_finite_counts_for_eighteen_rational_bases

[[theory/models_computation/_index|..]]

[[theory/models_computation/L14517_finite_counts_for_eighteen_rational_bases/_proof|_proof]]: Fix a greedy prefix to adjust the test length. Project
differences of block sums onto a prescribed fraction of
the blocks. Integer vectors or a recurrence for the last
few digits bound the resulting moments.

[[theory/models_computation/L14517_finite_counts_for_eighteen_rational_bases/evidence/_index|evidence/]]: Reconstruct the supports of the digit sums and test all
22 integer vectors. Compute two renewal bounds and check
both tables, the mixed estimate at 7/3 and its interpolation.

***

**Every interval of length $X\ge1$ contains $O(X^{0.73961402})$
generalized $Z$-numbers at base $7/3$. A test of logarithmic
length already gives that bound on occupied floors.**

## Statement

Assume the finite-place rational Subspace Theorem. Put
$\beta=p/q$, $\alpha=\log_q p$ and $\theta=\alpha-1$.
For $A\ge0$, $X\ge1$ and an integer $N\ge0$, count the
distinct integer parts of positive $\xi\in[A,A+X)$ with
$$
 \{\xi\beta^i\}<1/q\qquad(0\le i\le N,\quad i\in\mathbb Z).
$$
Braces denote fractional part. Write $h=\max(1,\lceil\log_q X\rceil)$.
For any choice of $c,\gamma$ below, fix $0\le t\le1$. Then
$$
 N=h+\lfloor cth\rfloor
 \quad\Longrightarrow\quad
 \text{count}\ll X^{(1-t)\theta+t\gamma},
 \qquad \gamma<\theta .
$$
The implied constant may depend on the row and $t$. It is
ineffective and independent of $A$.

In the first table put $z=1-1/k$, with $1/\infty=0$,
and $c=\alpha z/(G-\alpha z)$.

| $p/q$ | $G$ | $k$ | $\gamma$ |
|---|---:|---:|---:|
| $7/3$ | 6 | 3 | 0.74977210 |
| $8/3$ | 6 | $3/2$ | 0.89112609 |
| $9/4$ | 6 | 4 | 0.54985553 |
| $11/4$ | 6 | 2 | 0.71979575 |
| $13/4$ | 6 | $5/4$ | 0.84991771 |
| $11/5$ | 6 | 4 | 0.45261463 |
| $12/5$ | 6 | 3 | 0.51328540 |
| $13/5$ | 4 | 2 | 0.58138952 |
| $14/5$ | 4 | $3/2$ | 0.63500023 |
| $16/5$ | 6 | 2 | 0.71781776 |
| $17/5$ | 6 | $3/2$ | 0.75855667 |
| $18/5$ | 6 | $11/10$ | 0.79578375 |
| $19/5$ | 64 | $\infty$ | 0.82803856 |
| $21/5$ | 128 | $\infty$ | 0.89151211 |

In the second table put $G=4$ and $c=\alpha(1-1/k)/3$.

| $p/q$ | $k$ | $\gamma$ |
|---|---:|---:|
| $5/3$ | 4 | 0.392242 |
| $7/4$ | 4 | 0.343855 |
| $9/5$ | 4 | 0.313206 |
| $8/5$ | 4 | 0.234967 |
| $7/3$ | 2 | 0.749492 |

Combining the two methods at $7/3$ gives the additional choices
$$
 (c,\gamma)=\left(\frac{4\alpha}{27},0.73961402\right)
 \quad\text{or}\quad
 \left(\frac{\alpha}{9-\alpha},0.741709\right).
$$
At $N=h+\lfloor h/20\rfloor$ one may take exponent
$\theta-0.0071$ for $5/3,7/4,9/5,8/5,9/4,11/5,12/5$
and $\theta-0.006$ for $7/3$.

Let $Z$ be the positive reals satisfying the test at every
nonnegative integer date. Then $\#(Z\cap[A,A+X))\ll X^\gamma$,
and $\{0\}\cup\{1/\xi:\xi\in Z\}$ has upper box dimension at
most $\gamma/(1+\gamma)$.

## What it says

The first table uses equal groups of blocks. The second counts
the last segment separately by congruences modulo a power of
$q$. At $7/3$ a sixth moment on pairs of groups fits together
with a fourth moment on the last segment. The combination
beats both separate estimates, even at their own deadlines.
At shorter deadlines a prefix costs only the number of
actual greedy words of that length. Its contribution is
the term $(1-t)\theta$.

## What it does not give

A finite test can admit an interval of reals with one floor.
The infinite bounds leave existence open. None of these rows
tests the base of
[[problems/diophantine/mahler_three_halves_problem/_index|Mahler's original question at $3/2$]].

## What was on file and what is new

[[../library/flatto_lagarias_pollington_1995_fractional_parts/theorem_1_1|Flatto, Lagarias and Pollington, Theorem 1.1]]
gives the exponent $\theta$ from the origin for the infinite
test with $s=0,t=1/q$. The sixth moment in
[[theory/models_computation/L14478_mahler_counts_in_rational_bases/_index|L14478]]
treats bases below two. Its count near one also uses forced
zeros. [[theory/models_computation/L14499_coupled_mahler_count/_index|L14499]]
uses the terminal congruence and a projection onto pairs of
blocks at $3/2$. Here the projection size varies with the
moment bound and two rows use a recurrence for continuations
of greedy words.

[[theory/models_computation/L14492_effective_counts_for_twelve_rational_bases/_index|L14492]]
gives explicit constants for twelve bases. On the seven common
bases its savings are all below $0.0071$ and its extensions of
the test all exceed $\lfloor h/20\rfloor$ for large $h$.
The comparison concerns the exponents and test lengths. The
ineffective estimates here supply no replacement for its
explicit constants. L14492 also records Takagi's general power
saving and the energy estimates of Fable and Song.

**The search behind "new".** The comparison covers the ledger,
the problem page, the library count and proposed estimates
for generalized $Z$-numbers. It concerns these finite tests
and numerical exponents. There is no claim of optimality.

## Standing

Proved at tier 0 under the stated input. Working notes on
rational bases supplied the moment constructions, including
the pairing of nine groups, the integer vectors and the two
tables of numerical targets. The card author derived the
finite tests, the variable prefix length, the common shorter
deadline and the mixed estimates at $7/3$. A separate GPT-family
reader reconstructed the finite checks described in the
[evidence](evidence/_index.md). Another GPT-family reader
examined how the coupled moment argument extends to the
other bases. Independence from the authors of the working
notes is unverified.

**Dependency roles.** Section 2 of the proof of tier 0
[[theory/models_computation/L14478_mahler_counts_in_rational_bases/_index|L14478]]
supplies the separation lemma below two. The [proof](_proof.md)
checks its range through $p<q^2$. Both use the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
as printed in Corvaja and Zannier (2005), page 741, at infinity
and the primes dividing $pq$. Its dimension is one more than
the fixed number of nonzero block differences after projection.
The library checked the statement on the page image and imports
the proof. The other counts are comparisons.

## How to verify

Check the separation margins and the cost of the prefix in
Sections 1 to 3 of the [proof](_proof.md). In Section 7
each of nine groups occurs in exactly two pairs. For the growth
bounds check the order of reading the digits, the sign on
exchanging the two halves of a tuple and the tail in the
recurrence. The [evidence](evidence/_index.md) specifies the
integer checks and the scalar comparisons.

## Roadmap

The estimates discard restrictions at the joins between
blocks. Retaining those restrictions could lower the exponents.
A bound independent of $X$ from the origin would imply
emptiness, since multiplying a survivor by the base preserves
every test.
