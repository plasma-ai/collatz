---
name: theory/spine_potential/paid_excursion/L12956_native_energy_carry_supplier
title: "L12956: Native positive-source energy-to-carry comparison"
desc: "Native positive-source energy-to-carry comparison."
tags: []
sources: []
id: L12956
statement: |
  For every ordinary positive integer m with sigma(m)=infinity, there
  exist h0, a nondecreasing sequence of finite widths K_h and C_m<infinity
  such that the source-one carry systems are feasible at (h,K_h), the
  weights are always u_j=j+1, and eventually

      P_h=(eta_h^2-omega_h^2)_+ <= C_m I_h,
      I_h=sum_(j=0)^K_(h+1) h_(h+j)/(j+1)^2.

  Here omega_h^2 is the full release from (h,K_h) to (h,K_(h+1)), and
  eta_h^2 is the full cost of adding row h at that new width. The initial
  energy, all finite initial increments, every actual source after rational
  clearing, every selected column and endpoint are retained. The widths and
  constant may depend on this m but the original and weights never change.
status: open
depends_on: [L12953, L12951, L6001]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T02:29:55Z
---

# L12956: Native positive-source energy-to-carry comparison

[[theory/spine_potential/paid_excursion/_index|..]]

***

This statement is open. No upper estimate or independent verification is asserted.

[[theory/spine_potential/paid_excursion/L12953_hilbert_energy_and_carry_accounting/_index|L12953 bounds the total overlapping carry mass and telescopes the paid energy]]; [[theory/spine_potential/paid_excursion/L12951_critical_tight_source_consumer/_index|L12951 turns bounded polynomial energy into survivor exclusion]]; [[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_index|L6001 identifies survivor exclusion with L529]].

## Verification

[[research/spine_potential/paid_excursion/overlapping_relations/compactness/evidence/_index|The exact finite evidence]] retains and reconstructs the original-source witnesses and controls. It does not decide an asymptotic supplier or independently verify the analytic proof.

## Roadmap

The missing input couples the projected source denominator to full overlap and width release using admission by one unchanged ordinary positive integer. Bessel and unprojected carry size do not supply it. The universal statement is a whole-target contradiction supplier, not a strictly weaker keystone. [[research/spine_potential/paid_excursion/overlapping_relations/compactness/_index|The complete proof sketch and remaining arithmetic gap]] explain its use.
