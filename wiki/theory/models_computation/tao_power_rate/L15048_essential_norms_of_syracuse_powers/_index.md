---
name: theory/models_computation/tao_power_rate/L15048_essential_norms_of_syracuse_powers
desc: |
  On ternary Haar space, the essential norm of every power of
  the geometric gap transfer equals its norm on the constant
  one. The same norm persists on functions of mean zero.
tags: []
sources: []
id: L15048
statement: |
  On complex L^p(Z_3) for Haar probability, 1<p<infinity, put
  Tf(y)=sum_(g>=1, 2^g y=1 mod 3) 3*2^(-g) f((2^g y-1)/3).
  For every n>=1 the norm and essential norm of T^n are both
  ||T^n 1||_p, also for the restriction to the mean-zero
  subspace. The spectral and essential spectral radii on
  both spaces equal 1 for p<=2 and
  (3^(p-1)/(2^p-1))^(1/p) for p>2.
  [map: geometric Syracuse offset]
status: proved
tier: 0
depends_on: [L13779]
created: 2026-12-24T21:53:40Z
updated: 2026-12-24T21:53:40Z
---

# theory/models_computation/tao_power_rate/L15048_essential_norms_of_syracuse_powers

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15048_essential_norms_of_syracuse_powers/_proof|_proof]]: Minkowski on each residue gives the upper estimate. A normalized
sum of characters almost invariant under integer translations
and doubling supplies the reverse estimate against every compact map.

***

**A compact correction cannot make any fixed power contract
on the mean-zero subspace.**

## Statement

The essential norm is the distance in operator norm to compact
operators on the indicated space. Use the geometric operator
$T$ above. The norm identities hold separately for each $n$.
The radius formulas use L13779.

## What it says

The worst norm can be approached by functions that average to
zero on every class at the preceding ternary depth. In particular
the one-step norm to the power $p$ is $(1+2^p)/3$. At $p=2$
the squared norm at depth $n$ grows linearly.

## What it does not give

The approximating functions can depend on the desired accuracy
and on $n$. This does not control iterates of one prescribed
starting density, or estimates with errors measured in a
different topology.

## What was on file and what is new

L1175 uses dyadic frequencies to obstruct contraction of relative
entropy. L14211 treats operators on integer arrival sets with
counting measure. Here a residue-by-residue norm computation
and dyadic frequencies give equality modulo compact operators
on Haar space at every fixed depth.

**The search behind "new".** On 2026-12-24 the ledger, theory,
research and library were searched for essential norm, essential
spectral radius, dyadic packet and Lasota-Yorke. No literature
search was made.

## Standing

Proved, tier 0, recorded by Plasma AI. Working notes supplied
a one-step example. An Astra reader derived the fixed-power
formula. A separate Astra reader independent of the writers
and the card author checked the norm proof. The card author
derived the argument below including the restriction to mean
zero. The asymptotic input was read at tier 0.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779 (a) and (b)]]
give the moment growth used for the radii and the linear
growth at two. The finite norm proof is self-contained.

## How to verify

In [[theory/models_computation/tao_power_rate/L15048_essential_norms_of_syracuse_powers/_proof|the proof]], check that every translation
after splitting the output into residue classes is an ordinary
integer. Take the limit on each branch before summing.

## Roadmap

The obstruction concerns this choice of norm. Compare
[[research/models_computation/tao_power_rate/conditional_entropy|the joint law with the total gap retained]].
