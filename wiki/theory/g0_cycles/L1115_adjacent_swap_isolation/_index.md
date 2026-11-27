---
name: theory/g0_cycles/L1115_adjacent_swap_isolation
desc: "A narrow integer interval can contain no two bounded parity paths related by one cyclic adjacent swap."
tags: []
sources: []
id: L1115
statement: |
  Let m>=3 be odd, f in {-1,1}, and T have branches x/2 and
  (m*x+f)/2. Let I be an interval of integers of diameter W>=1,
  let N>=2 and L=floor(log2 W). If m^(L+1)W+2^L<2^N and
  W<2^(N-2), no two N-step paths whose N+1 states lie in I
  have parity words obtained from one another by swapping opposite
  bits at a single cyclically adjacent pair of positions. In particular
  the bounded 3x+1 family (N,K,B)=(35,20,3700) has no such edge.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T22:04:04Z
---

# theory/g0_cycles/L1115_adjacent_swap_isolation

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1115_adjacent_swap_isolation/_proof|_proof]]: A narrow integer interval can contain no two bounded parity paths related by one cyclic adjacent swap.

[[theory/g0_cycles/L1115_adjacent_swap_isolation/evidence/_index|evidence/]]: Checks all cyclic adjacent swaps of the named long path and six controls, all canonical interval lifts, and absence of every swap edge in the complete 192-start (35,20) family.

***

**Standing.** Author-recorded proof, tier 0. The exact argument is in
[_proof.md](_proof.md). No independent review or Lean warrant is claimed.

A cyclic adjacent swap includes the last/first pair. Two rotations of
a word are not silently treated as different orbits. The assertion is
about a local operation on bounded integer paths, not a cycle exclusion.
It retains both forcing signs and every stated odd multiplier.

The (35,20) case blocks a proposed charge from the exceptional path in
[[theory/g0_cycles/L1112_bounded_survival_counterexamples/_index|L1112's
bounded decay counterexample]]. This is the application motivating the
case, not an extra premise of the interval theorem.

## Evidence

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1115_adjacent_swap_isolation/evidence/main.py
```

Run from the repository root. The checker constructs all 20 distinct
swapped words of the 2290-to-242 path and all 192 starts of its bounded
cell, checks canonical lifts and intermediate bounds, and preserves the
literal sign and multiplier controls. It takes seconds.

## Roadmap

The stated obstruction is proved at author standing. It defeats charging
that long path by one admissible adjacent swap. It does not rule out
nonlocal operations or charges whose image leaves the bounded family.
[[research/g0_cycles/phase_sensitive_cycle_counting/branching|The cycle
argument states the remaining zero-class charge problem]].
