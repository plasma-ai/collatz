---
name: theory/g0_cycles/L2343_fixed_sum_pairing_graph
desc: "For each fixed integral sum cycle, a finite deterministic pair graph captures all positive ordinary odd-reversal returns, including repeated sum circuits."
tags: []
sources: []
id: L2343
statement: |
  Fix H>=1, B=2^H, and a primitive positive odd integer cycle
  S_0,...,S_(n-1) of oddpart(3S+B+1), rotated to its minimum.
  Take as vertices all positive odd sigma with
  S_0/[B(B+1)]<sigma<S_0/(B+1), and set l=S_0-B*sigma.
  Run the literal ordinary 3x+1 trajectories through one complete sum
  circuit. At a sum exponent alpha permit only exponent pair
  (alpha,alpha), or (alpha+H,alpha-H) with alpha>H followed by swapping
  coordinates. A surviving circuit defines an edge from sigma to its
  returned sigma, labeled by its reversal count. The graph is finite
  with outdegree at most one. Every closed positive ordinary paired return
  over this sum cycle with odd total reversal count traverses a directed
  cycle with odd reversal count an odd number of times. Conversely every
  directed cycle with odd reversal count constructs such a return. This
  characterizes existence over arbitrarily many sum circuits. A returned
  literal word need not have primitive period 2t;
  original primitive rank, residual guards and global leastness must be
  checked separately.
status: proved
tier: 0
depends_on: ["L2339"]
created: 2026-10-27T02:00:00Z
updated: 2026-10-27T08:39:33Z
---

# theory/g0_cycles/L2343_fixed_sum_pairing_graph

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2343_fixed_sum_pairing_graph/_proof|_proof]]: The complete finite state set, literal transitions, and reconstruction over arbitrarily many sum circuits.

***

**Dependency roles.** [[theory/g0_cycles/L2339_full_ordinary_kernel_conductor/_index|The positive half-word reconstruction gives the necessary closed-return cone]]. The [proof](_proof.md) checks the finite state set, literal transitions and both directions of the correspondence.

**Standing.** Author-recorded, tier 0. This decides pairing over one specified sum cycle. It neither classifies all sum cycles nor proves uniform graph acyclicity or contraction.

**How to verify.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/evidence/main.py`.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/evidence/_index|The evidence contract]] separates the universal prose arguments from finite checks.
The evidence checks complete state sets over the retained finite sum-loop sample and an inhabited forcing-59 analogue. The latter has sum loop $(1121,1829,2891)$ and a one-reversal edge from $\sigma=133$ to itself at $H=2$.

**Outgoing representation.** [[theory/g0_cycles/L2346_outgoing_sum_repetition_bound/_index|Outgoing odd residues]] give at most $2^{h-1}$ candidates at a high cut for forcing one, where $h$ is the primitive sum word's high-letter count. The same inverse grid defines a partial function. Its smaller state description still gives no uniform acyclicity conclusion.

## Roadmap

The fixed-loop criterion is proved. [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/sum_height|An unbounded sum-cycle supplier]] is still needed for a uniform exclusion; finiteness of each separate graph supplies no such conclusion.
