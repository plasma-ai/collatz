---
name: theory/g0_cycles/L2130_signed_cyclic_carry_identity
desc: "Exact signed carries express full-strip target integrality without imposing a nonnegative correction."
tags: []
sources: []
id: L2130
statement: |
  Let a positive ordinary 3x+d cycle, d a positive odd integer, have
  length 2t and exponent total 2a with D=2^a-3^t>0. Use the normalized
  coordinates P,Q,S=P+Q,U=P-Q, heights ell,r,H and positive word alpha
  of the coupled half-height construction. Put B_i=max(P_i,Q_i),
  b_i=d*2^ell_i when P_i>=Q_i and b_i=d*2^r_i otherwise, and
  C_i=2^alpha_i*B_(i+1)-3B_i-b_i. For every closed integer q with
  0<=q_i<=H_i and v_i=alpha_i+q_(i+1)-q_i>=1, let y be its unique
  rational literal forcing-d target, R_i=2^q_i*y_i, k_i=B_i-R_i,
  E_i=b_i+C_i-d*2^q_i, A_j=sum_(i<j)alpha_i, c_j=3^(t-1-j)*2^A_j,
  and N(q)=sum_j c_j*2^q_j. Then C_i>=0, all k_i are t-periodic,
  2^alpha_i*k_(i+1)=3k_i+E_i, and
  D*k_0=sum_i c_i*E_i=D*B_0-d*N(q).
  Also B_i-S_i<k_i<B_i. The conditions k_0 in Z, all k_i in Z,
  ordinary integrality of y, and D dividing d*N(q) are equivalent.
  No existence of an admissible q satisfying these conditions is asserted.
status: proved
tier: 0
depends_on: [L2100, L2123, L2128]
created: 2026-10-27T03:11:31Z
updated: 2026-10-27T03:11:31Z
---

# theory/g0_cycles/L2130_signed_cyclic_carry_identity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2130_signed_cyclic_carry_identity/_proof|_proof]]: Subtracting the literal target from the maximum path gives the complete signed forcing error and its exact cyclic divisibility test.

***

The [proof](_proof.md) keeps the full closing equation and all signed
corrections. A negative carry means the target exceeds the larger
normalized source coordinate at that phase; positivity only requires
the displayed open interval.

**Dependency roles.** [[theory/g0_cycles/L2100_coupled_height_decomposition/_index|L2100]]
supplies the coupled coordinates and their twist;
[[theory/g0_cycles/L2128_maximum_selector_forcing_error/_index|L2128]]
supplies the maximum-path error, also derived directly in the proof;
[[theory/g0_cycles/L2123_dyadic_strip_target_consumer/_index|L2123]]
supplies the literal target, its strip bound and the integrality consumer.

**Standing.** Author-recorded proof, tier 0. This is an exact
reformulation of target selection, not a weaker sufficient supplier.

From the repository root, the retained exact checks run with

```sh
uv run --no-sync python wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/evidence/main.py
```

## Roadmap

The identity is complete. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/_index|signed-carry selection argument]]
still needs one compatible integral cyclic carry from an ordinary
unit source. Nonnegative-carry completeness is refuted by L2131 at
general odd forcing; its unit specialization remains open.
