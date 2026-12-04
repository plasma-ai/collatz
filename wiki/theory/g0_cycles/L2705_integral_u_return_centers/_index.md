---
name: theory/g0_cycles/L2705_integral_u_return_centers
desc: "Integral signed return states impose an integral relation between the paired physical centers but do not make the centers integral."
tags: []
sources: []
id: L2705
statement: |
  In every primitive positive rational unit source of totals (2t,2a),
  3^t<2^a<4^t, nonconstant absolute half-height, entire integer U and
  minimum physical phase greater than one, let i<j<i+t be a proper
  return to the same signed state (h_i,U_i)=(h_j,U_j). Let A and B
  be its paired physical arcs, of common length l=j-i and common
  exponent total c. If 2^c>3^l, then both physical return centers
  rho(A)/(2^c-3^l) and rho(B)/(2^c-3^l) are integers.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T23:50:10Z
updated: 2026-10-27T23:57:30Z
---

# theory/g0_cycles/L2705_integral_u_return_centers

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2705_integral_u_return_centers/_refutation|_refutation]]: The return words (1,3,1) and (1,1,3) have centers 31/5 and 19/5 inside a primitive full-U source of minimum above one.

***

The [explicit paired return](_refutation.md) has centers 31/5 and 19/5,
although its signed return value is 21. Clearing the denominator of the
closed source still leaves both centers nonintegral.
**Standing:** author-recorded refutation, tier 0.

**Coordinates.** Physical indices are modulo 2t. Put
h_i=sum_(j=i)^(i+t-1)e_j-a, ell_i=max(-h_i,0), r_i=max(h_i,0),
H_i=abs(h_i) and U_i=2^ell_i*x_i-2^r_i*x_(i+t).
For a word W, rho(W)=sum_(j<|W|)3^(|W|-1-j)*2^(sum_(k<j)W_k).

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/_index|shared evidence]]
reconstructs the full closed source and both return numerators exactly.

## Roadmap

The integral-center shortcut is false. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/full_phase_carries|return-based leastness repair]]
needs a new divisibility or compensation argument; the signed state
alone supplies only one integral linear relation between its centers.
