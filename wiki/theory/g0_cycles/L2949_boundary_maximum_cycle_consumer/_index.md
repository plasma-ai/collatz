---
name: theory/g0_cycles/L2949_boundary_maximum_cycle_consumer
desc: "A finite boundary graph exactly represents strict-maximum integer cycles at arbitrary clocks and lap counts; source-local nonemptiness does not supply a cycle."
tags: []
sources: []
id: L2949
statement: |
  Let c and M be positive odd integers with M>c, let d>=1 and let
  ell_0,...,ell_(d-1) be nonnegative integers, with phase indices modulo d.
  At phase j take integer vertices u with
  floor(c/2^ell_j)+1<=u<=floor((M+c-2)/(2*3^ell_j)).
  For such a vertex put n=3^(ell_j+1)u-c>0 and k=v_2(n).
  Draw an edge to phase j+1 precisely when
  u_next=(n/2^k+c)/2^(ell_(j+1)+1) is an integer in that phase's interval.
  A directed cycle in this finite graph exists if and only if there is
  a cyclically phased positive odd integer 3x+c cycle, all of whose states
  satisfy c<x<M, whose repeated block pattern consists of ell_j exact
  exponent-one rows followed by an arbitrary positive-exponent row.
  The graph permits any number of pattern laps and any total exponent;
  each edge fixes its final exponent as k+1. Equivalently its cyclic
  kernel is nonempty, or it has a nonzero nonnegative integer circulation.
  If c=1, M is the maximum of a nontrivial positive ordinary binary cycle,
  and its free edges are every source-one edge and optionally one source-two
  edge, with ell_j the source twos before free edge j, every vertex interval
  is nonempty. No cyclic-kernel nonemptiness is asserted from that last fact.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T19:10:21Z
updated: 2026-10-28T19:10:21Z
---

# theory/g0_cycles/L2949_boundary_maximum_cycle_consumer

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2949_boundary_maximum_cycle_consumer/_proof|_proof]]: Exact forced-run reconstruction proves the maximum graph equivalence, and source parity proves nonempty local intervals.

***

**Standing.** Complete author-recorded proof, tier 0. The existence of a
graph cycle is a hypothesis of the consumer, not a proved ordinary supplier.

The [_proof.md](_proof.md) gives the exact integer reconstruction,
converse, finite-graph equivalences and local interval lemma.
The target pays its own full determinant by its actual integer rows;
the old source determinant and total clock need not be retained.

The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/maximum_returns|maximum-return tests]]
retain both acyclic native examples with nonempty intervals and successful
smaller-maximum cycles. They delimit the missing source-forcing implication.

**How to verify.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/evidence/main.py`.
It rebuilds the declared complete finite graphs and checks their exact cycle
witnesses or escape ranks. No finite test proves ordinary nonemptiness.

## Roadmap

The graph equivalence and interval lemma are complete at author standing.
The ordinary source-forced kernel and nonbinary source coverage remain open.
