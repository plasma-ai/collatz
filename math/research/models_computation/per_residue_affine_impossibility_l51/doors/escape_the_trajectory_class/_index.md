---
name: research/models_computation/per_residue_affine_impossibility_l51/doors/escape_the_trajectory_class
desc: |
  Open door: the certificate shapes this claim does not cover --
  trajectories genuinely nonlinear in n (the polynomial ladder is
  closed at every degree by L90; beyond-polynomial shapes remain),
  keys of growing modulus, targets that do not factor through Q>=0
  (lexicographic pairs, ordinal values), and non-per-step schemes
  (macro-step or amortized measures over T-segments, where
  in-segment strictness relaxes to weak and the welding mechanism
  is exactly what loosens). Candidates, not survivors.
tags: []
sources: []
status: open
created: 2026-07-23T17:30:00Z
updated: 2026-09-05T00:54:50Z
---

# research/models_computation/per_residue_affine_impossibility_l51/doors/escape_the_trajectory_class

[[research/models_computation/per_residue_affine_impossibility_l51/doors/_index|..]]

***

The claim's boundary is the trajectory class, and each face of that
boundary is a live escape route for a would-be termination
certificate:

- **Nonlinear magnitude.** Per-residue POLYNOMIAL trajectories of
every degree and modulus are closed by
[[theory/models_computation/L90_polynomial_trajectory_impossibility/_index|L90]]
(this claim is its
  degree-1 case); what remains is genuinely non-polynomial
  magnitude dependence -- exponential-in-v_2 terms, mixed
  magnitude/2-adic functionals, and the like.
- **Growing modulus.** The statement fixes one modulus M for the
  whole tail. Keys whose modulus grows with n (e.g. keyed on
  n mod 2^(v_2(n)+1)) leave the covered class; the rate-collapse
  mechanism needs infinitely many n per class, which a growing key
  denies.
- **Non-numeric targets.** Values in Q_{>=0} is a normalization
  only for measures factoring through an ordered subfield.
  Lexicographic pairs (affine in n first, 2-adic data second) and
  ordinal-valued measures are NOT covered unless their trajectory
  factors through the affine form. Any development here must still
  survive
  [[theory/models_computation/L41_trajectory_forcing_kill/_index|L41]]'s
  forcings: non-monotone, non-periodic, strictly
  descending along every segment chain.
- **Non-per-step schemes.** Macro-step and amortized measures over
  T-segments relax the in-segment constraints from strict to weak
  while keeping segment-boundary decrease. The boundary trajectory
  phi still satisfies phi(n) > phi(T(n)), so this claim and L41
  apply verbatim to phi at the segment level; what such schemes buy
  is interior freedom -- the strictness-welding along the c-phase
  rows is exactly what relaxes -- and whether weak interior rows
  admit a certificate for some NON-affine phi is open.

Every candidate above must consume unbounded 2-adic data or genuine
nonlinearity, and the sign of the +1 must enter essentially (the
mirror system D' of L42 has immortal encoding orbits, so any
purported certificate shape that would apply verbatim to D' is
refuted before it starts). The door stays open: these are
candidates, not survivors, and nothing on this page rules them out.
