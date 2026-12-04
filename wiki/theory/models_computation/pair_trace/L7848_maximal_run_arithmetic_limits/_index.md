---
name: theory/models_computation/pair_trace/L7848_maximal_run_arithmetic_limits
desc: "Exact maximal runs have finite fixed-word fuel, but convergent families require unbounded return-block counts and defeat two local mixed-word budgets."
tags: []
sources: []
id: L7848
statement: |
  For the positive shortcut map, a maximal odd run from odd x has
  length v_2(x+1), followed by its exact halving run. For every r>=1 there
  are arbitrarily large noncyclic sources p whose first return to [1,p]
  requires exactly r such odd/even blocks, while its relative normalized
  trace loss is less than 10/p. One family is p=8^r*b-5 with
  9^r*b=2^h+5. All these sources reach a power of two.
  For W(x)=(9x+5)/8, integrality of r successive W words forces
  8^r to divide p+5. For E(x)=(3x+1)/4, every guarded E W^s segment
  between E inputs strictly decreases its input when s<=2, except p=1.
  The guarded word E W^3 instead sends the convergent source 36857 to 39361.
  Writing F(p)=v_2(p+1)+v_2(p+5), the complete E block from
  p=2^(h+2)-7 to q=3*2^h-5 has F(p)=2 and F(q)=h+2 for h>=3.
  Consequently no potential c*log(p)+d*F(p), with c,d>=0 not both zero,
  is nonincreasing on every positive maximal odd/even block.
  These are declared-class results, not a prohibition on nonlocal potentials.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T23:04:13Z
---

# theory/models_computation/pair_trace/L7848_maximal_run_arithmetic_limits

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7848_maximal_run_arithmetic_limits/_proof|_proof]]: Complete argument and precise scope for L7848.

***

The [complete argument](_proof.md) is author-recorded at tier 0.
No independent review or formal verification is claimed.



## Verification

Read the proof with its explicit scope. The
[[research/spine_potential/reachable_pair_potential/boundary_counts/returns/evidence/_index|return evidence provides the exact finite witnesses and reproduction command]].
Finite runs do not prove a universal decay estimate.

## Roadmap

The stated intermediate result is closed at author standing. The
[[research/spine_potential/reachable_pair_potential/boundary_counts/returns/_index|return-flow sketch retains the fixed-source arithmetic gap]].
L529 remains open.
