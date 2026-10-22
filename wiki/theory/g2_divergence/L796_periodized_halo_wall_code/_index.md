---
name: theory/g2_divergence/L796_periodized_halo_wall_code
desc: |
  L796: periodizing one finite digit halo gives a finite unit-carrier
  construction of its Toeplitz determinant modulo 2^q, initialized only
  by the empty matrix. Binary precision refinement also recovers exact
  zero. Geometry grows with wall height, independently of conductor/order.
tags: []
sources: []
id: L796
statement: |
  Given integers theta_(n-m),...,theta_(n+m), m>=0, and q>=1,
  put N=m+1 and P=2m+1. Repeat this halo as an auxiliary P-periodic
  sequence, placing its original Toeplitz matrix at auxiliary center m.
  Unit-carrier exploration from the empty-matrix row on the finite
  cylinder -1<=r<P, c modulo P, finds every parity-unit matrix by
  L795. The L793 updates use only checked unit inversions modulo 2^q.
  L792 computes entries in the finite framed parity-zero components.
  If t is the first all-zero parity row, the terminal region is handled
  by a Schur complement from unit row t-1 when N-t<q, and by
  determinant divisibility by 2^(N-t) when N-t>=q. Consequently the
  target determinant modulo 2^q is computed without a nonunit division,
  without a seed inverse beyond the empty one, and without the original
  sequence's period, conductor or multiplicative order. Every remaining
  determinant has order less than q. For binary input digits, applying
  the same construction at p=N^2+q+2 bits uniquely recovers the exact
  signed determinant and hence (S mod 2^q,min(v_2(S),q),[S=0]).
  All arithmetic and control can be expanded into bounded-degree binary
  circuit cells with fixed alphabet and graph radius one. The graph,
  working precision, halo radius m and latency grow with N; this is not
  a fixed-radius code or a bounded scalar tile on the ordinary wall
  plane. Auxiliary periodization preserves the one target matrix only,
  and does not relocate any original physical window or force nonzero
  witness coverage.
status: proved
tier: 0
depends_on: [L789, L792, L793, L795]
created: 2026-10-21T00:13:43Z
updated: 2026-10-21T00:13:43Z
---

# theory/g2_divergence/L796_periodized_halo_wall_code

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L796_periodized_halo_wall_code/_proof|_proof]]: An auxiliary halo period bounds the unit graph; connectivity and zero
geometry make its finite exploration complete. Terminal rank bounds
and binary precision refinement finish every target determinant.

[[theory/g2_divergence/L796_periodized_halo_wall_code/evidence/_index|evidence/]]: Empty-state periodized-halo construction reproduces both first-pair
signs, then checks exhaustive small binary halos, deterministic larger
halos, signed residue inputs and every finite/terminal branch.

***

**Standing.** Complete author argument by Plasma AI, tier 0, with the
listed dependencies at tier 0. The [proof](_proof.md) establishes the
finite auxiliary geometry, termination, unit-only arithmetic and precision
refinement. The [evidence](evidence/_index.md) constructs the first-pair
outputs from the empty state, without any determinant or Gaussian solve
inside the unit-graph exploration.

For the row-8 collision, every auxiliary cylinder has period 17, determined
by the 17 supplied digits. This is unrelated to the source period 12 or
the target order 1705. The four exact q=8 symbols are (41,0,false),
(15,0,false), (30,1,false), (8,3,false). Their digit inputs are generated
by L789 from the transported source and the independent carry strip.
The construction supplies its missing frame arithmetic with a growing
coordinate graph; it does not infer separation merely from a period.

The [[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/_index|research sketch]]
states its interface to rung-path gluing and the remaining physical-cover
obligation. Repeating a halo is a device for certifying one determinant.
The auxiliary wall away from that halo is not asserted to be the actual
rung wall, and auxiliary seam positions are never used as physical-window
addresses.

**Dependency roles.**
[[theory/g2_divergence/L795_unit_wall_connectivity/_index|L795]]
supplies finite auxiliary unit connectivity and zero-component geometry;
[[theory/g2_divergence/L793_compact_unit_frame_carrier/_index|L793]]
supplies the unit steps constructing all reachable inverse carriers;
[[theory/g2_divergence/L792_unit_frame_inverse_completion/_index|L792]]
fills finite zero squares and supplies the unit Schur formula;
[[theory/g2_divergence/L789_reciprocal_carry_strip/_index|L789]]
supplies the division-free small determinant and binary exact-symbol
precision argument, as well as corrected first-pair digits. All these
inputs remain at author standing.

**How to verify.** From the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L796_periodized_halo_wall_code/evidence/main.py
```

## Roadmap

The finite-halo arithmetic code is complete at author standing. A fixed
ordinary-wall substitution and a theorem forcing enough certified nonzero
halos in the actual eligible windows remain open. This result supplies no
uniform floor, event inventory, or L528 consequence.
