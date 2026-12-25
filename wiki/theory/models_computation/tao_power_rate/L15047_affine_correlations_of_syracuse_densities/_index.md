---
name: theory/models_computation/tao_power_rate/L15047_affine_correlations_of_syracuse_densities
desc: |
  The integral of the largest product along an affine shift
  grows at most linearly in the shift index. Its correlation
  recursion admits a finite harmonic bound that cannot be
  locally bounded anywhere on the reachable set.
tags: []
sources: []
id: L15047
statement: |
  Use R_j of L13779 with Haar probability dx on Z_3. Put
  phi_r(x)=4^r x+(4^r-1)/3 and U_j(x)=R_j(x)R_j(phi_r(x))
  for r>=1 integral. Then int sup_(j>=0) U_j dx << 1+r and
  sum_(i>n) ||U_i-U_(i-1)||_1 <<_A 4^r n^(-A) for n>=1,A>0.
  From (m,b) in Z x Z_3 take all g,h>=1 with m'=m+h-g
  and b'=(2^m'+2^h b-1)/3 in Z_3. Let K sum the values at
  (m',b') with weights 3*2^(-g-h). On the descendants including
  the root (2r,(4^r-1)/3) there exists a finite V>=1 with KV=V,
  but every finite V>=1 with KV<=V is unbounded on every nonempty
  relative open set (discrete m and ternary b).
  [map: geometric Syracuse offset]
status: proved
tier: 0
depends_on: [L13756, L13779, L15034]
created: 2026-12-24T21:53:40Z
updated: 2026-12-24T21:53:40Z
---

# theory/models_computation/tao_power_rate/L15047_affine_correlations_of_syracuse_densities

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15047_affine_correlations_of_syracuse_densities/_proof|_proof]]: Interpolate one product from a pair of distinct first gaps.
Compare the harmonic integral on reachable shifts with nearby
shifts that reach equal arguments in two steps.

***

**A bound can exist at every reachable point and still
fail on every open neighborhood.**

## Statement

For each integer $r\ge1$ use the shifts, products, topology and
positive summation operator of the statement above. Each product
uses the same depth on both sides. The maximum estimate takes
the supremum inside the integral. For the bound on $K$ one
may rescale the correlation of the two limiting densities.

## What it says

The mixed correlation converges with absolutely summable
differences and a quantitative tail. At $r=3^j$ the shift fixes
every class modulo $3^j$, so even the single-depth integrals
are unbounded jointly in $j,r$. The linear estimate replaces
the exponential dependence from isolating one pair of gaps.

## What it does not give

There is no obstruction here to a function that grows near
the shifts leading to the diagonal. The correlation estimate
does not apply to an individual integer in place of Haar measure.

## What was on file and what is new

L15034 bounds the sum of the products with different first
gaps. L13779 controls the tail of the maximal density.
Here the integrable product is maximal in depth, and the
obstruction holds even if the bound is defined only on
reachable points.

**The search behind "new".** The ledger, theory, research and
library were searched on 2026-12-24 for different first gaps,
affine correlation, translated product, diagonal reaching and
Syracuse density. No literature search was made.

## Standing

Proved, tier 0, recorded by Plasma AI. Working notes proposed
the obstruction for locally constant functions. Two Astra
readers independent of the notes and the card author derived
the maximal estimate and the reachable-set argument, with a
second reading of the transition signs and density argument.
The card author derived both parts below. The input statements
were read at tier 0 without rederiving their proofs.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756 (E3)]]
bounds the first norm of the density differences.
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779 (a)]]
gives convergence, the weak square tail and growth on the diagonal.
[[theory/models_computation/tao_power_rate/L15034_different_first_gaps_in_a_collision/_index|L15034]]
bounds a product with the two specified gaps in a power above one.

## How to verify

Read [[theory/models_computation/tao_power_rate/L15047_affine_correlations_of_syracuse_densities/_proof|the maximal estimate and recursion]].
Check the inverse substitution at each slope and the distinction
between a dense set of shifts and the shifts actually reached.

## Roadmap

The estimate gives more than the bounded correlations sufficient
in L15046. It supplies no control at the positive integer samples
in [[research/kills_and_linear_floor/open_leads|item 9]].
