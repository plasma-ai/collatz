---
name: theory/models_computation/sparse_transport/L5165_mixed_cycle_prefix_compressor
title: "L5165: exact mixed-prime cycle-prefix compression"
desc: "Mixed binary and ternary prefix parameters collapse to finitely many residual pairs when their negative shadow enters a specified integer cycle."
tags: []
sources: []
id: L5165
statement: "Let H=2^j*v-1 with j>=1 and gcd(v,6)=1. Let 1<=k<=j, i>=0 and y=2^(j-k)*v/3^i-c0 be a positive odd integer, with positive c0 of power-of-three denominator. Put L=j-k. Extend S, the 3x-1 shortcut, to odd-denominator rationals using their binary parity. If the first L letters of S at c0 contain q odd letters and end at a positive integer c, then the first L letters of T at y agree with them, T^L(y)=3^(q-i)*v-c, and q0=q-i lies in [0,j-k-i]. At aligned clocks j and L the actual pair is X=3^j*v-1, Y=3^q0*v-c, X=A*Y+B with A=3^(j-q0), B=A*c-1. For c in the fifteen phases of the native S cycles through 1,5,17 this gives at most 15j residual pairs. Every realization of any residual pair is obtained by enumerating 1<=k<=j-q0, 0<=i<=j-q0-k, and all length j-k positive inverse T words from Y with exactly q0+i odd letters and an odd initial value y. Then c0=2^(j-k)*v/3^i-y is positive, has denominator exactly 3^i, and its S word ends at c. This finite parametrization does not assert capture by these cycles for every shadow, or selection of a smaller original-record partner."
status: proved
tier: 0
depends_on: [L5150]
created: 2026-10-26T21:30:00Z
updated: 2026-10-26T21:37:56Z
---

# L5165: exact mixed-prime cycle-prefix compression

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5165_mixed_cycle_prefix_compressor/_proof|_proof]]: Dyadic prefix agreement, the integrality bound and exhaustive positive inverse realization.

***

This replaces an arbitrary bound on offsets by exact binary and ternary
compatibility within a specified capture grammar. The positive integer y
is retained; its auxiliary rational shadow does not replace its orbit.

## Standing and verification

The [proof](_proof.md) is author-recorded, tier 0. No independent review
or formal verification is claimed. The
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/prefixes/_index|exact finite evidence]]
reconstructs every mixed-prime prefix for the successful residual phases
in the two stated evolved-source tests, and replays both coupled words.

## Roadmap

Compression and realization are proved. Transient shadows outside the
fifteen-phase capture grammar and general later compatible mergers remain
open in the [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/symbolic_prefixes|production sketch]].
