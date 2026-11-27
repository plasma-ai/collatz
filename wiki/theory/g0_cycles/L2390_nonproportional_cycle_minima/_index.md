---
name: theory/g0_cycles/L2390_nonproportional_cycle_minima
desc: "A minimum bound for cycles with unequal exponent slopes and its whole-target averaging consequence."
tags: []
sources: []
id: L2390
statement: |
  Let two positive rational cycles of the odd map mx+1, m>=3 odd,
        have counts (K,A),(k,a) and minima X,Y. Then
        abs(a*K-A*k)*ln(2) <= k*K/(m*min(X,Y)). For the map mx-1,
        assuming m*min(X,Y)>1, replace the right side by
        k*K*(-ln(1-1/(m*min(X,Y)))). If gcd(K,A)=1, k<K and
        X>k*K/(m*ln(2)) in the plus case, at least one target phase is
        below X; hence the whole target cannot consist of nonnegative
        mass-one averages of source phases.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T23:58:51Z
---

# theory/g0_cycles/L2390_nonproportional_cycle_minima

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2390_nonproportional_cycle_minima/_proof|_proof]]: A minimum bound for cycles with unequal exponent slopes and its whole-target averaging consequence. Proof and exact scope.

***

The bound uses literal cycle identities but does not require
      ordinary integrality. Its averaging consequence concerns every
      phase of a target simultaneously. A single target phase may still
      lie inside the convex hull of the source, as the proof's exact
      counterexample shows.

**Standing.** Author-recorded proof, tier 0. No independent verification or
Lean warrant is claimed.

**Verification.** Read [_proof.md](_proof.md). From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/primitive_parity_bridge/evidence/main.py`. The
[[research/g0_cycles/primitive_parity_bridge/evidence/_index|evidence page]] states the finite checks and
their limits; the written argument carries the universal quantifiers.

## Roadmap

The stated result is complete at author standing. The
[[research/g0_cycles/primitive_parity_bridge/_index|ordinary parity-bridge sketch]] still needs a supplier
of a nontrivial literal shorter integer orbit or a source exclusion.
