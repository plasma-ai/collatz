---
name: theory/g0_cycles/L8672_finite_signed_return_exclusion
desc: "L8672: Complete signed-difference graphs certify saturated anchor decrease and exclude odd-reflection cycles for separations one through twenty."
id: L8672
statement: >-
  For each integer 1<=t<=20, put B=2^t-1. On nonzero odd integers,
  when 3z+B is nonzero let b=v_2(3z+B) and allow z->(3z+B)/2^b;
  also allow its negative when b>=t+1, calling that edge reflected.
  For every positive odd a with 3a<B and v_3(a)=v_3(B), every finite
  sequence of unreflected edges from -a followed by one reflected
  edge to -d has 0<d<a. Consequently this graph has no closed walk
  with an odd number of reflected edges. In particular, a connected
  positive unit integer cycle with gcd(K,E)=2 and common grouped odd
  forcing part 2^t+1 cannot have 1<=t<=20.
status: proved
tier: 0
depends_on: [L8671]
created: 2026-10-28T08:32:06Z
updated: 2026-10-28T08:32:06Z
---

# theory/g0_cycles/L8672_finite_signed_return_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8672_finite_signed_return_exclusion/_proof|_proof]]: Exact reachable closure and minimum-anchor propagation certify every possible reflection from eligible critical seeds.

***

The [proof](_proof.md) reduces all periods to complete finite reachable
graphs, then applies exact integer computation. The reductions use
[[theory/g0_cycles/L8671_two_sheet_signed_difference/_index|L8671's critical
vertex and necessary ternary valuation]].

**Standing.** Author-recorded computational proof, tier 0. This is a
finite list of separation parameters, with no period cutoff. No
uniform claim in $t$ follows.

## How to verify

Run the [[research/g0_cycles/shared_integer_values/cyclic_algebra/evidence/_index|evidence
entry point]]. Its quick mode includes the full $t\le20$ check. Every
graph cutoff fails certification. A separate parity-component check is
also run for $t\le18$.

## Roadmap

The finite scope is complete at author standing. The
[[theory/g0_cycles/L8674_saturated_anchor_return/_index|uniform return inequality]]
remains open.
