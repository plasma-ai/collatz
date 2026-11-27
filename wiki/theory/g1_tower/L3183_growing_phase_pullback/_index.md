---
name: theory/g1_tower/L3183_growing_phase_pullback
desc: Complete signed-phase cancellation gives an exact local affine form and full original-prefix pullback; the terminal recurrence contributes only a common coefficient factor.
tags: []
sources: []
id: L3183
statement: |
  Let r,k,L be positive integers, a>=3 odd, and eta in {-1,1}.
  Let rk consecutive macros have common length L and odd count O,
  deposits E_j, multiplier P=a^O and Q=2^L. For integers b_h
  satisfying sum_h b_h(E_(j+hk)-E_(hk))=0 for 1<=j<k, define
  S_j=sum_h b_h Y_(j+hk), D_j=S_(j+1)-S_j, and C=sum_h b_h E_(hk).
  Then QD_(j+1)=PD_j. If Ebar_m is the first-m-macro deposit,
  X=(P-Q)sum_h b_h P^(hk)Q^((r-1-h)k) and
  Z=(P-Q)sum_h b_h Q^((r-1-h)k)Ebar_(hk)+Q^((r-1)k)C satisfy
  Q^((r-1)k+1)D_0=XY_0+eta Z and
  Q^(rk)D_(k-1)=P^(k-1)(XY_0+eta Z).
  On integer endpoints Q^(rk) divides XY_0+eta Z. A complete prefix
  (s,o,E) pulls a local form Xy_s+V back to
  (a^o(a-2)X)M+eta(a^o+E)X+2^s V. Terminal and initial numerators
  have the same primitive direction after this pullback.
  [map: shortcut ax+eta in coordinates y=(a-2)x+eta]
status: proved
tier: 0
depends_on: []
created: 2026-10-26T12:16:26Z
updated: 2026-10-26T12:16:26Z
---

# theory/g1_tower/L3183_growing_phase_pullback

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3183_growing_phase_pullback/_proof|_proof]]: Summing the macro equations cancels deposit differences, and direct prefix substitution gives the same primitive initial and terminal affine direction.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) derives
the identities for arbitrary signed integer weights. They apply to the
complete integer kernel and do not select a small useful direction.

The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/prefix_content|primitive content calculation]]
separates local content from content introduced by the prefix. It also
explains why multiplying by the terminal factor is not a new primitive
precision gain. This supplies the algebraic interface of the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/_index|growing-phase proof sketch]].

## How to verify

Substitute the macro and prefix identities in the proof. The research
evidence checks finite image directions and their full contents.

## Roadmap

The identities have no open step. All-H1 occurrence, nonvanishing and
useful primitive height remain separate obligations.
