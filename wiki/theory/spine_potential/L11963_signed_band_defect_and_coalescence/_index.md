---
name: theory/spine_potential/L11963_signed_band_defect_and_coalescence
desc: "The exact signed defect retains both complete futures; a same-time domination boundary pays every later comparison."
tags: []
sources: []
id: L11963
statement: |
  Fix q>0 and set z=3^q, Y_E=T^K(E), J(y)=floor(log_2 y),
  mu_K=sum_(E in B_K) z^o_K(E)/(1+z)^K delta_(Y_E),
  nu_K=sum_(E in B_K) z^o_K(E)/(1+z)^K beta_(J(Y_E)).
  Both are fixed probability laws on positive integers. Using phi_s as
  in L11962 and their positive-sign Fourier transforms H_(K,s),V_(K,s),
  FF(K,A) is equivalent to, for all s>=1,
  Re sum_(k=1..2^s-1)phi_s(k)(H_(K,s)(k)-A V_(K,s)(k))<=A-1.
  If P_q^b mu_K<=A P_q^b nu_K pointwise and FF holds at 0<=s<b,
  then FF holds at every future s. The largest pointwise ratio
  R_b(K)=max_y (P_q^b mu_K)(y)/(P_q^b nu_K)(y) is nonincreasing
  and eventually constant. Its eventual value is the maximum weighted
  ratio of the same-time merger classes described in the proof.
status: proved
tier: 0
depends_on: ["L11959", "L11962"]
created: 2026-10-29T07:10:00Z
updated: 2026-10-29T07:27:25Z
---

# theory/spine_potential/L11963_signed_band_defect_and_coalescence

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L11963_signed_band_defect_and_coalescence/_proof|_proof]]: Complete author argument for L11963 at its stated scope.

***

**Standing.** Proved, author tier 0. No independent review or formal verification is claimed.

The complete argument is [[theory/spine_potential/L11963_signed_band_defect_and_coalescence/_proof|the author proof]].

**Dependencies.**

- [[theory/spine_potential/L11959_dyadic_band_horizon_windows/_index|L11959]]: Exact source-bit compression preserves the horizon and certifies 84 complete finite future-band comparisons.
- [[theory/spine_potential/L11962_fourier_absolute_norm_obstructions/_index|L11962]]: Primitive fixed-block sup-norm contraction and complete absolute Fourier control lose the arithmetic needed by a fixed positive source.

**Significance.** [[research/spine_potential/late_source_green/band_renewal/_index|The complete band-renewal sketch]] locates this claim, its controls, and the remaining global comparison.

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/band_renewal/evidence/_index|the exact evidence scope]], then run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/band_renewal/evidence/main.py
```

## Roadmap

The stated claim is resolved at author standing. [[theory/spine_potential/L11958_uniform_band_future_comparison/_index|The global actual-future comparison]] and the adaptive cut supplier remain open.
