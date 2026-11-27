---
name: theory/spine_potential/L11959_dyadic_band_horizon_windows
desc: "Exact source-bit compression preserves the horizon and certifies 84 complete finite future-band comparisons."
tags: []
sources: []
id: L11959
statement: |
  With the notation of L11956 and kappa=(1+3^q)/2^(1+q),
  u_t(K)=kappa^t for 0<=t<=K. For E=2^K+a, 0<=a<2^K,
  T^K(E)=3^o+rho with o=o_K(a) and rho=T^K(a) in [0,3^o).
  Starting from (0,0), branch to (o,x_even/2) and
  (o+1,(3x_odd+1)/2), where {x_even,x_odd}={rho,rho+3^o}.
  At level j, storing (o,rho mod 2^(M+K-j)) with its exact multiplicity
  suffices to recover the first M future parities of every original in B_K.
  For q=1/4, every pair 30<=K<=36, 1<=s<=12 satisfies the comparison
  of L11958. This finite assertion makes no claim about other bands or ages.
status: proved
tier: 0
depends_on: ["L10866"]
created: 2026-10-29T07:10:00Z
updated: 2026-10-29T07:27:25Z
---

# theory/spine_potential/L11959_dyadic_band_horizon_windows

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L11959_dyadic_band_horizon_windows/_proof|_proof]]: Complete author argument for L11959 at its stated scope.

***

**Standing.** Proved, author tier 0. No independent review or formal verification is claimed.

The complete argument is [[theory/spine_potential/L11959_dyadic_band_horizon_windows/_proof|the author proof]].

**Dependencies.**

- [[theory/spine_potential/L10866_exact_inherited_image_transfer/_index|L10866]]: Exact source-bit transfer and binomial horizon counting.

**Significance.** [[research/spine_potential/late_source_green/band_renewal/_index|The complete band-renewal sketch]] locates this claim, its controls, and the remaining global comparison.

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/band_renewal/evidence/_index|the exact evidence scope]], then run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/band_renewal/evidence/main.py
```

## Roadmap

The stated claim is resolved at author standing. [[theory/spine_potential/L11958_uniform_band_future_comparison/_index|The global actual-future comparison]] and the adaptive cut supplier remain open.
