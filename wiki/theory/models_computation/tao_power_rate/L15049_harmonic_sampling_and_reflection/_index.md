---
name: theory/models_computation/tao_power_rate/L15049_harmonic_sampling_and_reflection
desc: |
  Centered harmonic sums have an exact increment for three
  offsets. Reflection preserves all Fourier magnitudes but
  changes the growth. Even a continuous density with fast
  Fourier decay can have divergent centered samples.
tags: []
sources: []
id: L15049
statement: |
  With Haar probability on Z_3 let R_j^(d)(y)=3^j P(dY=y mod 3^j)
  for d in {1,-1,5}, Y=sum_(i>=1) 3^(i-1) 2^(-s_i) and s_i the
  partial sums of iid gaps with P(g)=2^(-g). For a level-j
  density f of mean one put G(f)=lim_X sum_(0<x<=X odd)(f(x)-1)/x.
  Then G(R_(j+1)^(d))-G(R_j^(d)) equals ln(4/3)/2 minus
  d sum_(x>0 odd) R_j^(d)(x)/(x(3x+d)), plus (3/2) R_j^(5)(-1)
  only for d=5. For d=-1 the ratio G(R_j^(-1))/(3/2)^j is bounded
  with liminf at least 4/3. The d=1 successive L^1 differences
  at j>=1 are at least (2/3) 2^(-j). There exists a continuous
  nonnegative density f on Z_3 with Fourier coefficients at
  conductor 3^j of size O(3^(-j)/ln j) for j>=2, whose conditional
  means f_j satisfy G(f_j)=c ln ln j+O(1) for some c>0.
  [map: geometric Syracuse offsets and Haar sampling]
status: proved
tier: 0
depends_on: [L13779]
created: 2026-12-24T21:53:40Z
updated: 2026-12-24T21:53:40Z
---

# theory/models_computation/tao_power_rate/L15049_harmonic_sampling_and_reflection

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15049_harmonic_sampling_and_reflection/_proof|_proof]]: Reindex the odd harmonic sum at a finite cutoff. The shift
of cutoff has a fixed cost. A disjoint family of ternary
cylinders places small weights on many small representatives.

***

**Fourier magnitudes alone miss the concentration on small
positive odd representatives.**

## Statement

Use $G$ and $R_j^{(d)}$ above. The function $G$ acts on densities
constant on residue classes modulo $3^j$. Its defining sum
uses increasing positive odd integers. For the continuous
example the conditional means converge uniformly. The implied
Fourier constant is uniform over all primitive characters at
the indicated depth.

## What it says

Replacing $Y$ by $-Y$ preserves all the norms, entropies and
Fourier magnitudes, including the magnitudes of the transforms
of the differences. Yet the harmonic sums grow exponentially
for the reflected law, whereas their increments for $d=1$
are bounded above by $\ln(4/3)/2$. Even the continuous example,
which uses no Syracuse recurrence, has unbounded samples.

## What it does not give

The example does not obey the positive offset recursion.
No bound on the centered sums for the positive law follows
from this comparison.

## What was on file and what is new

[[research/kills_and_linear_floor/open_leads|Item 9 on divergent orbits]]
uses the cutoff $3^j$ and reports the cumulative estimate with
bounded error. L13797 controls a different, absolutely summable
weight. Here the infinite centered sum gives an exact difference,
with a boundary term at offset five. The continuous example
tests a uniform hypothesis on the Fourier coefficients.

**The search behind "new".** On 2026-12-24 the ledger, theory,
research and library were searched for digamma, harmonic sampling,
positive sampling, reflection and 3-adic Fourier. No literature
search was made.

## Standing

Proved, tier 0, recorded by Plasma AI. Working notes gave the
offset identity, reflection and a cylinder construction. An
Astra reader independent of the notes and the card author
checked the cutoff and proposed disjoint cylinders. A separate
Astra reader checked their count and the harmonic remainder.
The card author derived the formulas and the continuous example.
The upper estimate for the reflected law uses a tier-0 input.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779 (b)]]
bounds the maximum density at each depth. Only the reflected
upper bound needs this input.

## How to verify

See [[theory/models_computation/tao_power_rate/L15049_harmonic_sampling_and_reflection/_proof|the cutoff calculation and construction]].
In particular check the odd inverse at $-1$ when $d=5$ and
the order of summation over the gaps.

## Roadmap

The positive sampling question in item 9 requires information
about the specific positive arguments of the density.
