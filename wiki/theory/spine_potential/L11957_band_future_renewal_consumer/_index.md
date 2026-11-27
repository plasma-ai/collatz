---
name: theory/spine_potential/L11957_band_future_renewal_consumer
desc: "A contracting comparison with the complete future of every destination band closes an ordinary-time induction."
tags: []
sources: []
id: L11957
statement: |
  Fix 0<q<=1, kappa=(1+3^q)/2^(1+q), and the bands and u of L11956.
  Set Y_E=T^K(E) and J(y)=floor(log_2 y). Suppose Base(K0):
  sup_(K<=K0,t>=0)u_t(K)<=U0, and for every K>K0 there is A_K>=0 with
  A_K kappa^K<=delta<1 such that, for every s>=1,
  sum_(E in B_K)lambda_(K+s)(E)^q
   <= A_K sum_(E in B_K)lambda_K(E)^q u_s(J(Y_E)).
  Then u_t(K)<=max(1,U0) for all K,t, hence L529 and the polynomial
  bounds of L11956. Every destination future in the displayed inequality
  is retained.
status: proved
tier: 0
depends_on: ["L11956", "L11959"]
created: 2026-10-29T07:10:00Z
updated: 2026-10-29T07:27:25Z
---

# theory/spine_potential/L11957_band_future_renewal_consumer

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L11957_band_future_renewal_consumer/_proof|_proof]]: Complete author argument for L11957 at its stated scope.

***

**Standing.** Proved, author tier 0. No independent review or formal verification is claimed.

The complete argument is [[theory/spine_potential/L11957_band_future_renewal_consumer/_proof|the author proof]].

**Dependencies.**

- [[theory/spine_potential/L11956_uniform_band_moment_consumer/_index|L11956]]: A uniform positive-band multiplier moment forces polynomial repetition and excursion bounds; nonuniform per-band boundedness is equivalent to nondivergence.
- [[theory/spine_potential/L11959_dyadic_band_horizon_windows/_index|L11959]]: Exact source-bit compression preserves the horizon and certifies 84 complete finite future-band comparisons.

**Significance.** [[research/spine_potential/late_source_green/band_renewal/_index|The complete band-renewal sketch]] locates this claim, its controls, and the remaining global comparison.

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/band_renewal/evidence/_index|the exact evidence scope]], then run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/band_renewal/evidence/main.py
```

## Roadmap

The stated claim is resolved at author standing. [[theory/spine_potential/L11958_uniform_band_future_comparison/_index|The global actual-future comparison]] and the adaptive cut supplier remain open.
