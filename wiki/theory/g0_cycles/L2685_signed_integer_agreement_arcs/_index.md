---
name: theory/g0_cycles/L2685_signed_integer_agreement_arcs
desc: "Every boundary-agreement arc of an ordinary periodic target has one nonzero integer difference parameter bounded by both source endpoints at every vertex."
tags: []
sources: []
id: L2685
statement: |
  Let an ordinary positive primitive forcing-f source, f positive odd, have
  word length 2t and sum 2a, with normalized P,Q,ell,r,H,alpha as in the
  proof. Let R_i be an ordinary positive t-periodic target in the same
  strip: q_i=v_2(R_i)<=H_i, 0<R_i<P_i+Q_i and
  2^alpha_i*R_(i+1)=3R_i+f*2^q_i. If q=ell on L consecutive
  edges starting at s, then for C_j=3^j*2^(sum_(k=j)^(L-1)alpha_(s+k))
  there is one nonzero integer z with R_(s+j)-P_(s+j)=C_j*z and
  -P_(s+j)<C_j*z<Q_(s+j) at every j=0,...,L. Such an integer sign
  can exist only if all C_j<Q_(s+j), or all C_j<P_(s+j).
  For agreement with r, exchange P and Q. In particular
  2^(sum_arc alpha)<S_s and 3^L<S_(s+L), where S=P+Q.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T12:20:09Z
updated: 2026-10-27T12:20:09Z
---

# theory/g0_cycles/L2685_signed_integer_agreement_arcs

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2685_signed_integer_agreement_arcs/_proof|_proof]]: Every boundary-agreement arc of an ordinary periodic target has one nonzero integer difference parameter bounded by both source endpoints at every vertex.

***

The [proof](_proof.md) gives the complete argument.

**Standing.** Author-recorded, tier 0; no independent verification.

**Scope.** This is a necessary pruning law. It neither proves an accepting residue exists nor replaces ordinary source integrality with rational size data.

Run the shared exact witness checks from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/main.py
```

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/_index|evidence owner]] states the finite coverage. The mathematical proof, rather than the finite checks, carries any universal conclusion.

## Roadmap

The interval law is complete. [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/agreement_pruning|The joint arc and endpoint construction]] leaves the compatibility across height resets and the full target residue open.
