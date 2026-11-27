---
name: theory/spine_potential/paid_excursion/L12953_hilbert_energy_and_carry_accounting
title: "L12953: Exact source energy, width release and overlapping carry accounting"
desc: "Exact source energy, width release and overlapping carry accounting."
tags: []
sources: []
id: L12953
statement: |
  With one fixed original, fixed positive weights u_j, y_j=Gamma_j/u_j,
  f_(i,j)=h_(i+j)/u_j, q_h=y-proj_span(f_0,...,f_(h-1))y and d_h=||q_h||^2,
  the minimum normalized Hilbert energy is E_h=1/d_h while d_h>0. If p_h
  is the new row orthogonal to the old rows, zeta_h^2=<y,p_h>^2/||p_h||^2,
  then E_(h+1)-E_h=zeta_h^2/(d_h d_(h+1)) when p_h!=0 and d_(h+1)>0.
  Dependent rows cost zero; d_(h+1)=0 means source infeasibility.
  Widening feasible systems from K to K' releases
  omega_h^2=E_(h,K)-E_(h,K'), exactly the squared change of minima, and
  E_(h+1,K')=E_(h,K)-omega_h^2+eta_h^2. For u_j=j+1, arbitrary finite widths,
  nonnegative h_n and finite Gamma, I_h=sum_(j=0)^K_(h+1) h_(h+j)/(j+1)^2
  satisfies sum_(h>=h0)I_h<=2(Gamma-Gamma_h0). All source and endpoints are paid.
status: proved
tier: 0
depends_on: [L12951, L12949]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T02:29:55Z
---

# L12953: Exact source energy, width release and overlapping carry accounting

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L12953_hilbert_energy_and_carry_accounting/_proof|_proof]]: Exact source energy, width release and overlapping carry accounting.

***

The [complete author argument](_proof.md) is recorded at tier 0. It has no independent review or formal verification.

[[theory/spine_potential/paid_excursion/L12951_critical_tight_source_consumer/_index|L12951 consumes a uniformly bounded energy family]]; [[theory/spine_potential/paid_excursion/L12949_conserved_polynomial_rationality/_index|L12949 supplies the formal nonrational controls against a free reserve estimate]].

## Verification

[[research/spine_potential/paid_excursion/overlapping_relations/compactness/evidence/_index|The exact finite evidence]] retains and reconstructs the original-source witnesses and controls. It does not decide an asymptotic supplier or independently verify the analytic proof.

## Roadmap

The stated result is closed at author scope; the source-dependent upper supplier remains open. [[research/spine_potential/paid_excursion/overlapping_relations/compactness/_index|The complete proof sketch and remaining arithmetic gap]] explain its use.
