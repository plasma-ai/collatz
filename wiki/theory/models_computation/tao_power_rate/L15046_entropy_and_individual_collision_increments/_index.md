---
name: theory/models_computation/tao_power_rate/L15046_entropy_and_individual_collision_increments
desc: |
  Memorylessness gives an elementary positive floor for every
  collision increment. Even a finite lower limit of the mean
  increment controls every moment below two.
tags: []
sources: []
id: L15046
statement: |
  Let g_i be independent with P(g_i=g)=2^(-g) for g>=1,
  s_i=sum_(k<=i) g_k and Y=sum_(i>=1) 3^(i-1) 2^(-s_i) in Z_3.
  Write Y_n=Y mod 3^n, R_n(x)=3^n P(Y_n=x mod 3^n),
  M_n(p)=int R_n^p for Haar probability, D_n=int R_n ln R_n,
  Delta_n=M_n(2)-M_(n-1)(2), n>=1. In nats D_n-D_(n-1)
  = H(g_1 given Y_n)-ln(4/3) decreases to H(g_1 given Y)-ln(4/3).
  For every n>=1, Delta_n >= (3/4) log_2(4/3)^2 and
  (1-3^(p-1)/(2^p-1)) M_(n-1)(p) <= Delta_n^(p/2) for 1<p<2.
  For phi_r(x)=4^r x+(4^r-1)/3, boundedness in n of
  int R_n(x)R_n(phi_r(x)) for r=1,...,k implies bounded M_n(p)
  for 1<=p<=1.92 if k=3 and for 1<=p<=1.99 if k=5.
  [map: geometric Syracuse offset]
status: proved
tier: 0
depends_on: []
created: 2026-12-24T21:53:40Z
updated: 2026-12-24T21:53:40Z
---

# theory/models_computation/tao_power_rate/L15046_entropy_and_individual_collision_increments

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15046_entropy_and_individual_collision_increments/_proof|_proof]]: Split the first gap at one, bound binary entropy by the square
root of a product and isolate the mixed terms before taking
fractional powers.

[[theory/models_computation/tao_power_rate/L15046_entropy_and_individual_collision_increments/evidence/_index|evidence/]]: Check the two contraction factors and replay the unequal-gap identity exactly.

***

**Every new trit leaves a definite collision contribution from
unequal first gaps.**

## Statement

Use $Y_n,R_n,M_n,D_n,\Delta_n$ as above, with $R_0=1$.
The entropy identity, the floor and both moment inequalities
are finite-level arguments. In particular for $1<p<2$ and
$f(p)=3^{p-1}/(2^p-1)$,
$$
 \sup_n M_n(p)\le
 \frac{(\liminf_{n\to\infty}M_n(2)/n)^{p/2}}{1-f(p)}.
$$
When the lower limit is finite the densities converge in every
such $L^p$ and $H(g_1\mid Y)=\ln(4/3)$.

## What it says

The lower estimate needs no prior mixing or absolute continuity.
For the upper estimate, a subsequence of bounded individual
increments suffices. An upper bound on their averages alone
does not in general bound every increment.

## What it does not give

These inequalities alone do not bound the correlations.
The cutoffs three and five are sufficient, with no optimality
claim. The observations sample the geometric law rather than
a specified positive orbit.

## What was on file and what is new

L1159 splits off unequal first gaps. L13779 proves convergence
of the increments and all the indicated moment conclusions.
L14028 Section 4 gives the finite factor $8/3$. L14028 and
L15035 quantify the error in the linear asymptotic.
L14210 already uses the doubling relation. Here conditioning on
a binary question gives a uniform explicit lower bound, and
subadditivity gives the finite-depth upper comparison.

**The search behind "new".** On 2026-12-24 the ledger, theory,
research and library were searched for collision growth, unequal
first gaps, entropy increment, conditional entropy and Syracuse
density. No literature search was made.

## Standing

Proved, tier 0, recorded by Plasma AI. Working notes supplied
the entropy identity, a qualitative argument for a positive
floor and the finite correlation test. An independent Astra
reader derived the binary estimate and the direct moment
comparison. A second Astra reader independent of the writers
and the card author checked both. The card author derived the
proof below, including the constants and the countable entropy
limit. No other claim is required.

## How to verify

See [[theory/models_computation/tao_power_rate/L15046_entropy_and_individual_collision_increments/_proof|the entropy and moment proof]].
From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15046_entropy_and_individual_collision_increments/evidence/main.py
```

## Roadmap

For bounds on the correlations themselves see
[[theory/models_computation/tao_power_rate/L15047_affine_correlations_of_syracuse_densities/_index|the maximal product bound]].
The distinction between Haar samples and fixed integers matters
for [[research/kills_and_linear_floor/open_leads|the ninth lead]].
