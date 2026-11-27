---
name: research/g0_cycles/higher_support_literal_descent/grouped_runs
desc: "Grouping long V blocks with heavy V_1 runs removes the two-prime dictionary obstruction on an unbounded source class; mixed V_2 and reset coverage remain open."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# research/g0_cycles/higher_support_literal_descent/grouped_runs

***

The target remains L526, with rank fixed as (primitive odd period,
maximum). The [[theory/g0_cycles/L2534_grouped_heavy_run_descent/_index|grouped-run descent]]
supplies a literal lower-rank target whenever a least source is a
cyclic word of $V_1$ and $V_r$, $r\ge3$. It preserves ordinary
integrality even when seven or seventeen divides the full determinant
and the source cut points miss the residue class of the elementary
inverse dictionary. Its all-parameter proof is author-recorded.

## Why the regrouping matters

For common affine maps $h$ on units of matching shapes, the fixed
points satisfy $h(z_u)=z_t$. Thus two target words determine $h$.
Insisting on the original $V_1,V_3$ cuts requires the same map to
conjugate both individual units. A dictionary on larger units does
not have that additional commutation requirement.

Instead cut immediately before each $V_r$, $r\ge3$, and absorb the
following run of $V_1$ blocks into the unit. The map
$h(x)=(299x-301)/288$ works on every $V_rV_1^j$, with $r\ge3$,
$j\ge0$. It need not commute at the internal $V_1$ boundaries.
Its two tail regimes use a different affine map
$g(x)=(299x-391)/162$ that conjugates $V_1$ to $(1,2,2)$.
The prefix and final $(1,3)$ attach that internal conjugacy to $h$.
This is exactly the freedom lost by insisting on one map at every
original block boundary.

The same-cell target equations close before integrality is asserted.
All boundary coefficients have denominators supported on two and
three; intersection with the target determinant lattice then makes an
ordinary source produce an ordinary target. No single-prime repair or
assumed target divisibility replaces that argument.

## Remaining sketch

Choose the least hypothetical ordinary nontrivial source in the fixed
rank. [[theory/g0_cycles/L2531_dyadic_block_maximum_descent/_index|The first block dictionary]]
handles all $V_r$ blocks with $r\ge2$; the grouped-run dictionary
handles the complementary no-$V_2$ grammar with arbitrary $V_1$ runs.
The union does not cover a word containing $V_1,V_2$ and a block
$V_r$, $r\ge3$, nor reset insertions or arbitrary exponent words.

The remaining construction must accommodate such mixed tails while
retaining every literal seam, ordinary integrality and strict descent.
The formula $(299x-301)/288$ does not itself decode $V_3V_2$ or
$V_3(2)$ to same-shape target words. This failure is scoped to that
formula. A finite-state system of different boundary maps, with
verified transition words and a proof of cyclic coverage, is a possible
extension; its coverage is open. The full supplier remains equivalent
to the cycle statement by leastness and vacuity, with no strictly
weaker keystone classification asserted.
