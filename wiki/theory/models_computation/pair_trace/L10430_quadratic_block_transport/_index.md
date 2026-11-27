---
name: theory/models_computation/pair_trace/L10430_quadratic_block_transport
desc: "Actual four-suffix propagation gives an exact signed quadratic forcing and a summable fair error."
tags: []
sources: []
id: L10430
statement: |
  Use L10429. The state of m in M_n is z_n(m)=(x_n(m),3^{o_n(m)+1}),
  and its phase r/q is t_n(m). Regard mu_n as the measure
  sum_{m in M_n}mu_n(m)delta_{z_n(m)} on states, whose phase image is
  L10429's mu_n, and for a signed measure nu on states let F_nu(t) be
  the nu-mass of the states whose phase lies in (0,t]. Let
  Ev(r,q)=((r+q*(r mod 2))/2,q) and Od(r,q)=((3r+1+3q*(1-(r mod 2)))/2,3q)
  act on measures by pushforward, and let J=(Ev+Od)/2,
  J_p=(Ev+c*Od)/(1+c), c=3^{1/4}, eta_n=(J_p^2-J^2)mu_n,
  H_n=F_{J^2 mu_n}, V_n=F_eta_n and
  Gamma_n=kappa^{2n+4} integral_0^1 (2H_n V_n+V_n^2)dt/t^3.
  Then E_{n+2}<=kappa^4 E_n+Gamma_n+(15/2)kappa^{2n+4}.
  If D_old is the depth-(n+2) pair sum of precisely the original M_n,
  with its actual later weights and centers, then
  0<=D_{n+2}-D_old<=(16/9)kappa^{2n+4}.
  Consequently either D_old<=D_n+e_n, or
  Gamma_n<=[1-kappa^4+a/(n+1)]E_n+e_n with 0<=a<4/9,
  implies L529 when sum_n (e_n)_+ is finite. Neither premise is asserted.
status: proved
tier: 0
lean: Collatz.L10430.claim
depends_on: [L10429, L10427, L529]
created: 2026-10-28T15:30:00Z
updated: 2026-11-23T20:33:20Z
---

# theory/models_computation/pair_trace/L10430_quadratic_block_transport

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10430_quadratic_block_transport/_proof|_proof]]: Actual four-suffix propagation gives an exact signed quadratic forcing and a summable fair error.

***

The fair and fresh-source terms are paid at all depths. The signed arithmetic forcing is still unpaid; several stronger local payments are false.

**Dependency roles.** [[theory/models_computation/pair_trace/L10429_ordered_pair_energy/_index|L10429 supplies the exact pair kernel and retained terminal boundary]]; [[theory/models_computation/pair_trace/L10427_integer_energy_consumer/_index|L10427 supplies the integer record and occupation consumer]].

The [proof](_proof.md) gives the argument.

## Standing and verification

Author-recorded, tier 0. The declaration named in the `lean:` field,
`Collatz.L10430.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide). Its proof
imports the Lean modules of L10429 and L10427, and its statement imports the
statement module of L529 to state the conclusion of the conditional
consequence. No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, so the card stays at tier 0
and no independent review is asserted. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/evidence/_index|The executable evidence]] distinguishes finite certificates from analytic deductions.

## Roadmap

The stated proposition is closed at author standing. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/_index|The consuming argument]] identifies the remaining arithmetic estimate and its tested repair.
