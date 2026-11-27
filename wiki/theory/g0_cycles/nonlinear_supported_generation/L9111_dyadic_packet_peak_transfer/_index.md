---
name: theory/g0_cycles/nonlinear_supported_generation/L9111_dyadic_packet_peak_transfer
desc: "Two literal dyadic packets preserve integer endpoints and strictly decrease the maximum, including a primitive doubled-period target."
tags: []
sources: []
id: L9111
statement: |
  Let u,v,H be either u=(1,1,1,2,3), v=(1,2,1,1,3),
  H(x)=(5x+1)/4, or u=(1,1,1,1,1,1,5,2) repeated twice,
  v=(1,1,1,2,1,1,2,1,1,2,1,2,2,1,3,4), H(x)=(5x-3)/8.
  Suppose x_0,...,x_N is a positive ordinary accelerated Collatz
  segment with exact exponent word u, all x_i>=5, and H(x_0),H(x_N)
  are odd integers. Following word v from H(x_0) gives a literal
  positive ordinary odd segment ending at H(x_N), with all states>1
  and maximum strictly below max_i x_i. The peak margin is at least
  9/64 in the first case and 1549707/65536 in the second. The second
  target word is primitive of length 16. Consequently any closed
  compatible cover of one actual ordinary source cycle by these and
  other packets with the same endpoint and strict peak properties
  gives a nontrivial ordinary target cycle of smaller maximum.
  No universal covering or prime-support preservation is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T17:30:58Z
updated: 2026-10-28T17:30:58Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9111_dyadic_packet_peak_transfer

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9111_dyadic_packet_peak_transfer/_proof|_proof]]: Exact dyadic matching, intersection-of-denominators integrality, and two affine maximum certificates.

***

**Standing.** Author-recorded conditional theorem, tier 0. The
[proof](_proof.md) supplies the identities and exact inequalities. The
ordinary witnesses are open windows; neither is an ordinary cyclic source.
No independent review or proof of L526 is claimed.

The [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/_index|closed-source sketch]]
separates the matching construction from ordinary source-forced selection
and the stronger support requirement.

## How to verify

Read the proof and run the
[[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/evidence/_index|literal windows, controls and exact affine certificates]]
from the repository root:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/evidence/main.py

## Roadmap

The stated implication is closed at author standing. Source-forced compatible
closed coverage and payment of all target primes remain open. The doubled
target decreases maximum, not primitive period or a formal character rank.
