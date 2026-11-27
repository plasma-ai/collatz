---
name: theory/models_computation/pair_trace/L10692_carry_credited_cut_identity
desc: "A positive carry loss can be credited exactly, leaving a summable cut remainder and a conditional signed-time consumer."
tags: []
sources: []
id: L10692
statement: |
  Use the actual positive shortcut source laws, energies and rows of L10432.
  For each fixed integer M>=2, let V_n be the cross energy after the ideal
  fair split B^2, with phases (t+j)/4 and weights 1/4, and let A_n^fair
  be the actual fair packet cross energy. Both carry the factor kappa^(2n+4).
  Set C_n=V_n-A_n^fair, I_n=V_n-kappa^4 E_n^[M],
  and Rhat_n^[M]=R_n^[M]-C_n. Then C_n>=0, 0<=I_n<=u_n,
  u_n=(15/2)kappa^(2n+4), g_n=I_n-C_n, and
  E_(n+2)^[M]-E_n^[M]=Rhat_n^[M]+I_n-L_n^[M].
  The corrected parity sums Bhat_(r,K)=sum_(j<K)Rhat_(r+2j)^[M]
  are bounded above for r=0,1 if and only if E_n^[M] is bounded.
  For What_K=sum_(r=0)^1 sum_(j<K)(K-j)Rhat_(r+2j)^[M],
  liminf (What_K)_+/K^(11/9)=0 is equivalent to zero lower limit of
  sum_(r=0)^1 sum_(j=1)^K E_(r+2j)^[M]/K^(11/9).
  If this condition holds for every M, no positive integer orbit diverges,
  and every original finite source interval has finite coefficient stopping.
  If all canonical sources m<=M reach 1, sum_n(R_n^[M])_+ is finite;
  in particular sum_n(Rhat_n^[47])_+<4730649.
status: proved
tier: 0
lean: Collatz.L10692.claim
depends_on: [L10427, L10429, L10430, L10432, L10435, L6001]
created: 2026-10-28T17:24:00Z
updated: 2026-11-23T20:33:20Z
---

# theory/models_computation/pair_trace/L10692_carry_credited_cut_identity

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10692_carry_credited_cut_identity/_proof|_proof]]: A positive carry loss can be credited exactly, leaving a summable cut remainder and a conditional signed-time consumer.

***

The corrected debt retains the literal carry payment. It is different from the raw debt: B_(r,K)=Bhat_(r,K)+sum_(j<K)C_(r+2j). A bound on the latter carry sum is not supplied by its positivity.

**Dependency roles.** [[theory/models_computation/pair_trace/L10432_source_cut_energy_identity/_index|L10432 supplies the complete fixed-cut recurrence and its diagonal]]; [[theory/models_computation/pair_trace/L10427_integer_energy_consumer/_index|L10427 supplies the distinct-integer occupation lower bound]]; [[theory/models_computation/pair_trace/L10435_fixed_cut_complete_companion_bound/_index|L10435 supplies the all-horizon raw bound for the sixteen sources through 47]].

The [proof](_proof.md) gives the complete argument.

## Standing and verification

Author-recorded, tier 0. The declaration named in the `lean:` field,
`Collatz.L10692.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide). Its proof
imports the Lean proofs of
[[theory/models_computation/pair_trace/L10432_source_cut_energy_identity/_index|L10432]]
and
[[theory/models_computation/pair_trace/L10435_fixed_cut_complete_companion_bound/_index|L10435]],
through them the vocabulary and lemmas of
[[theory/models_computation/pair_trace/L10427_integer_energy_consumer/_index|L10427]],
[[theory/models_computation/pair_trace/L10429_ordered_pair_energy/_index|L10429]]
and
[[theory/models_computation/pair_trace/L10430_quadratic_block_transport/_index|L10430]],
and the Lean proof of
[[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_index|L6001]],
which turns the absence of divergent orbits into finite coefficient stopping. No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, so the card stays at tier 0 and no independent review is
asserted. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/evidence/_index|The exact evidence record]] states the finite domains and analytic completion.

## Roadmap

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/carry_credit|The consuming argument]] keeps the proved boundary estimate separate from the arbitrary-source time estimate and gives the next attempted repair.
