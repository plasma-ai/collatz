---
name: theory/models_computation/L9563_maximum_class_charge_obstructions
desc: "Native odd runs refute uniform fixed-lag contraction of capped-maximum interval widths, and actual crossing classes refute single-class domination."
tags: []
sources: []
id: L9563
statement: |
  For the positive shortcut Collatz map use the capped-maximum classes
  of L9560 and put u_m(N)=N-b_m,N(N) when the cap class is nonempty.
  For each fixed integer ell>=1 and rho<1, arbitrarily large caps N have
  u_ell(N)>rho*u_0(N). Thus a uniform fixed-lag contraction from time zero
  is false. Also at N=131072,m=51, the two active intervals from classes
  125252 and N cover (N/2,N], but neither covers that block alone.
  Neither assertion refutes contraction after a logarithmic initial allowance
  or a cofinal logarithmic cutoff bound.
status: proved
tier: 0
depends_on: ["L9560"]
created: 2026-10-28T13:15:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/models_computation/L9563_maximum_class_charge_obstructions

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9563_maximum_class_charge_obstructions/_proof|_proof]]: Native odd runs refute uniform fixed-lag contraction of capped-maximum interval widths, and actual crossing classes refute single-class domination.

***

Author-recorded theorem, tier 0. The [[theory/models_computation/L9563_maximum_class_charge_obstructions/_proof|proof]] gives the argument.

The [[research/record_depth_duality/escaping_images/cutoff_windows/_index|cutoff-window sketch]] states the conditional consumer and the exact remaining inputs. Its [[research/record_depth_duality/escaping_images/cutoff_windows/evidence/_index|executable evidence]] checks native witnesses and finite tests; it supplies no asymptotic premise or independent verification.

## Roadmap

The stated obstructions to fixed-lag interval-width contraction and single-class domination are closed at author standing (tier 0; no independent review or Lean formalization). Finding an alternative multi-class or variable-lag mechanism for [[theory/models_computation/L9562_cofinal_logarithmic_escape/_index|L9562]] in [[research/record_depth_duality/escaping_images/cutoff_windows/_index|the cutoff-window sketch]] remains open.
