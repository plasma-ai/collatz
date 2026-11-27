---
name: theory/g0_cycles/L1091_adjacent_transform_denominators
title: "Adjacent transforms recover the original denominator"
desc: "Exact reduced-denominator recovery from two adjacent Bezout transforms, with a counterexample to one-transform recovery."
tags: []
sources: []
id: L1091
statement: "For an anchored shortcut parity word with K<A<2K, let n=rho/(2^A-3^K), g=gcd(A,K), a=A/g, k=K/g and Q_h be the transform of L1090. If g=1 then den(Q_h)=den(n). If g>=2, take h=h_0 in 1,...,k-1 with ah_0=1 modulo k and u=(ah_0-1)/k; then den(n)=lcm(den(Q_h),den(Q_(h+k))). Thus denominator one is equivalent to both transformed quotients being integers. A single noncoprime transform need not preserve the reduced denominator."
status: proved
tier: 0
depends_on: ["L1090"]
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T10:57:39Z
---

# Adjacent transforms recover the original denominator

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1091_adjacent_transform_denominators/_proof|_proof]]: Proof of the stated claim, with its exact scope and inputs.

[[theory/g0_cycles/L1091_adjacent_transform_denominators/evidence/_index|evidence/]]: Entry point for the relevant shared exact checks; finite coverage is stated explicitly.

***

## Statement

For an anchored shortcut parity word with K<A<2K, let n=rho/(2^A-3^K), g=gcd(A,K), a=A/g, k=K/g and Q_h be the transform of L1090. If g=1 then den(Q_h)=den(n). If g>=2, take h=h_0 in 1,...,k-1 with ah_0=1 modulo k and u=(ah_0-1)/k; then den(n)=lcm(den(Q_h),den(Q_(h+k))). Thus denominator one is equivalent to both transformed quotients being integers. A single noncoprime transform need not preserve the reduced denominator.

## Standing and scope

Author-recorded proof, tier 0. No independent verification or Lean warrant
is asserted. The argument is in [_proof.md](_proof.md).

The pair repairs selected-prime information. It supplies no finiteness or uniform cycle exclusion.

## Evidence

From the repository root, run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1091_adjacent_transform_denominators/evidence/main.py
```

The checker re-executes the transforms checks described in
[[research/g0_cycles/integer_cycle_divisibility/evidence/_index|the shared exact-evidence contract]].
These are author checks, not independent verification. Their finite coverage
does not replace any unbounded deduction in the proof.

## Roadmap

The stated claim has no remaining mathematical obligation. The
[[research/g0_cycles/integer_cycle_divisibility/_index|whole-cycle sketch]] still lacks an integer-preserving
reduction for unrestricted words; this claim does not supply that reduction.

**Dependency roles.** [[theory/g0_cycles/L1090_full_tail_head_nonvanishing/_index|L1090 supplies the actual-orbit head identity]].
