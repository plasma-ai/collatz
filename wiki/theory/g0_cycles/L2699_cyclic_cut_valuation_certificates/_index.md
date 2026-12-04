---
name: theory/g0_cycles/L2699_cyclic_cut_valuation_certificates
desc: "Both cyclic arcs give an exact cut determinant; full U and first-mismatch valuations give sufficient ordinary-S exclusion inequalities."
tags: []
sources: []
id: L2699
statement: |
  Let x be the positive primitive rational unit orbit of a positive
  exponent word of length 2t and total 2a, D=2^a-3^t>0,
  M=2^a+3^t. Define h_i as the sum of the next t exponents minus a,
  and U_i=2^max(-h_i,0)*x_i-2^max(h_i,0)*x_(i+t), with cyclic
  indices. Assume this entire unoriented U is integral.
  For distinct phases i,j let A be the cyclic arc from i
  to j and B its complement. Put
  J=rho(A)*(2^sum(B)-3^|B|)-rho(B)*(2^sum(A)-3^|A|).
  Then J=M*z with nonzero integer z and x_j-x_i=z/D.
  If their maximal common forward exponent context has total c,
  and the minimum of their first unequal exponents is b, then
  v_2(z)=c+b. If all phases are ordinary integers, z/(D*2^(c+b))
  is a nonzero odd integer and, writing v=v_3(z),
  z/(D*2^(c+b)*3^v) is a nonzero integer coprime to six.
  Therefore either strict inequality |z|<D*2^(c+b) or
  |z|<D*2^(c+b)*3^v excludes an ordinary unit source.
status: proved
tier: 0
depends_on:
- L2691
created: 2026-10-27T21:55:03Z
updated: 2026-10-27T21:55:03Z
---

# theory/g0_cycles/L2699_cyclic_cut_valuation_certificates

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2699_cyclic_cut_valuation_certificates/_proof|_proof]]: Affine cyclic cancellation, entire-M divisibility and exact first-mismatch integer spacing.

***

The [proof](_proof.md) retains both complete arcs and their actual order.
**Standing:** author-recorded, tier 0. It proves a sufficient certificate,
with no assertion that suitable cuts always exist.

**Dependency roles.**
[[theory/g0_cycles/L2691_modular_transport_conductor/_index|L2691 supplies the full same-source denominator split]],
which turns the entire U hypothesis into M-divisibility of J.
The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/_index|shared evidence]]
reconstructs the cut on native near-sources, retained full-U sources,
large-context examples, and sign/multiplier controls.

## Roadmap

The certificate theorem is closed. Supplying a strict cut from every
admitted globally least ordinary source is the open step in
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/ordered_cuts|the source-conditioned cut sketch]].
The full ordinary-U half-target implication is not proved.
