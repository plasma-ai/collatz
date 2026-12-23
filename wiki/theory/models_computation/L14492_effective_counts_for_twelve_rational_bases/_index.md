---
name: theory/models_computation/L14492_effective_counts_for_twelve_rational_bases
desc: |
  Explicit upper bounds count integer parts that survive
  a finite fractional-part test for twelve rational bases.
  At base 3/2 the bound on any translated interval of
  length X at least one is 180000 X^(log_2(3/2)-0.0072488).
tags: []
sources: []
id: L14492
statement: |
  For real A>=0, X>=1, let coprime p,q and the positive
  integers u,v,C be as follows, in order (p,q,u,v,C).
  (3,2,75109,72488,180000), (4,3,118621,59302,90000),
  (5,4,75264,31844,340000), (5,3,200645,39848,20000),
  (7,4,176464,36905,10000), (6,5,53899,15263,1720000),
  (7,5,96212,39786,110000), (8,5,131188,48176,20000),
  (9,5,161062,33267,10000), (9,4,75109,15783,30000),
  (11,5,58242,21364,120000), (12,5,67748,14265,20000).
  Put h=ceil(log_q X), c=u/10^6, delta=v/10^7 and
  N=h if ch<4, otherwise N=h+floor(ch)-2. The number of
  distinct integer parts of positive reals xi in [A,A+X)
  with fractional part of xi(p/q)^i below 1/q at every
  integer 0<=i<=N is at most C X^(log_q(p/q)-delta).
  The same bound counts the reals when the test holds for
  all integers i>=0. [map: powers of rational bases]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T06:28:49Z
updated: 2026-12-23T07:42:06Z
---

# theory/models_computation/L14492_effective_counts_for_twelve_rational_bases

[[theory/models_computation/_index|..]]

[[theory/models_computation/L14492_effective_counts_for_twelve_rational_bases/_proof|_proof]]: Separate selected blocks in frequency and count their
additive energies by a finite carry graph. An independent
terminal piece supplies a second moment. Keep the constants
uniform in the translation and the length.

[[theory/models_computation/L14492_effective_counts_for_twelve_rational_bases/evidence/_index|evidence/]]: Reconstruct twelve greedy automata and their carry graphs.
Check the integer energy inequalities and the finite and
large-height estimates using rational bounds.

***

**An explicit bound for Mahler's $Z$-numbers holds on every
translated interval of length at least one.**

## Statement

For the coprime integers $p,q$ in one row below put

$$
 \beta=p/q,\qquad \alpha=\log_q p,\qquad
 \theta=\log_q\beta=\alpha-1,\qquad
 \rho=\theta/\alpha,\qquad B=\frac{p}{p-q}.
$$

Given real $A\ge0$ and $X\ge1$, set $h=\lceil\log_q X\rceil$,
$H=\lceil4/c\rceil$ and

$$
 M=\begin{cases}
 0 & h<H,\\
 \lfloor ch\rfloor-2 & h\ge H,
 \end{cases}
 \qquad N=h+M.
$$

The positive reals $\xi\in[A,A+X)$ satisfying

$$
 0\le\{\beta^i\xi\}<1/q\qquad(0\le i\le N)
$$

occupy at most $C X^{\theta-\delta}$ distinct integer parts.
If the inequalities hold for all $i\ge0$, the bound counts the
reals themselves.

| $p/q$ | $10^6 c$ | $H$ | $10^7\delta$ | $C$ |
| --- | --- | --- | --- | --- |
| $3/2$ | 75109 | 54 | 72488 | 180000 |
| $4/3$ | 118621 | 34 | 59302 | 90000 |
| $5/4$ | 75264 | 54 | 31844 | 340000 |
| $5/3$ | 200645 | 20 | 39848 | 20000 |
| $7/4$ | 176464 | 23 | 36905 | 10000 |
| $6/5$ | 53899 | 75 | 15263 | 1720000 |
| $7/5$ | 96212 | 42 | 39786 | 110000 |
| $8/5$ | 131188 | 31 | 48176 | 20000 |
| $9/5$ | 161062 | 25 | 33267 | 10000 |
| $9/4$ | 75109 | 54 | 15783 | 30000 |
| $11/5$ | 58242 | 69 | 21364 | 120000 |
| $12/5$ | 67748 | 60 | 14265 | 20000 |

In particular the bound at $3/2$ is
$180000 X^{\log_2(3/2)-0.0072488}$. Longer tests can only reduce
the count. The bounds leave existence open.

## What it says

The [proof](_proof.md) enlarges the set of words to independent
pieces while the counting kernel is still nonnegative. The
pieces then separate exactly in the Fourier sum. The fourth
or sixth moment on each selected block is controlled by one
integer vector per base. No ineffective threshold is needed.

## What it does not give

The count for a finite test concerns occupied floors. An interval
of real numbers can pass the same finite test. The infinite
count leaves
[[problems/diophantine/mahler_three_halves_problem/_index|Mahler's existence question]]
open. A smaller asymptotic exponent with an ineffective constant
cannot by itself give the displayed bound at each length.

## What was on file and what is new

Compare [[../library/flatto_lagarias_pollington_1995_fractional_parts/theorem_1_1|Flatto, Lagarias and Pollington, Theorem 1.1]]
for the original counting exponent.
[Takagi, A Power Saving in the Count of Generalized Z-Numbers](https://www.alphaxiv.org/abs/2612.generalized-z-numbers-counting)
already gives a computable saving for coprime $2\le q<p<q^2$
and separates blocks by eliminating adjacent witnesses.
[Fable and Song, Additive Energies and the Counting Function for Mahler's Z-Numbers, Theorem 8.1](https://www.alphaxiv.org/abs/2612.additive-energies-mahler-z-numbers.pdf#page=30)
state the effective bound $660000 X^{\log_2(3/2)-0.00724}$
for $X\ge2$. Their proof outline also uses independent pieces
and three sixth moments. Here the first row improves both printed
parameters. The entire table specifies the length of the finite
test and includes the required integer vectors.

**The search behind "new".** The ledger, library, problem pages
and proposed additions were compared for Mahler numbers, rational
bases, counting exponents, energy estimates and finite tests.
The numerical comparison concerns the stated bounds. It makes
no general claim of priority or optimality.

## Standing

Proved at tier 0. The graph data and twelve vectors come from
working notes on effective counting. The argument here derives
the estimate from the individual energy inequalities, using an
independent choice on each gap and a two-digit reduction of the
terminal length. A separate reader checked the revised derivation
and recomputed the energy rows. The record does not establish
that reader's model or independence from the writers. An independent
mathematical reader (Codex, GPT family) checked the argument on the
card and recomputed the inequalities for all twelve bases.
The [checks](evidence/_index.md)
reconstruct the transitions and verify the constants. The analytic
argument remains on paper.

**Dependency roles.** The cited papers provide historical
comparisons and motivation. Sections 2 through 7 give the
derivation including the separation and sampling estimates.

## How to verify

First check the ordered digit multiplicities in (3) and (4).
Use the product of the word sets before expanding the Fejér
kernel in (5). Verify the two tests in (7), the bad-run
estimate (9) and the moment sampling bounds (10) and (11).
The final rounding losses are included in (13).

## Roadmap

For another base one needs bounds on the allowable carries,
a finite energy witness and a placement with both savings
in (13).
