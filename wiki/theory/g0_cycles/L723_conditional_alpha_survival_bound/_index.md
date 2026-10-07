---
name: theory/g0_cycles/L723_conditional_alpha_survival_bound
desc: |
  An inverse-square-root moment gives an explicit geometric upper bound on alpha-test survival under L620(C) only.
tags: []
sources: []
id: L723
statement: |
  Assume L620(C)'s independent geometric phase law, read with
  h_0=1+g for L620's delay g and h_i (i>=1) L620's inter-crossing
  runs: all h_i for i>=0 and delta_j for j>=1 are independent and
  have probability 2^-k at each integer k>=1. Put q=2/3, D_0=0,
  D_j=sum_(i=1)^j delta_i, E_j=sum_(i=0)^(j-1)h_i, and
  alpha_nu=sum_(j=0)^(nu-1)2^D_j(2^delta_(j+1)-1)q^E_(j+1).
  For every integer nu>=1, Pr[alpha_nu<=1] is at most
  min(1,(79/50)(43213/50000)^(nu-1)). In particular alpha eventually
  exceeds 1 almost surely under that law. This is a conditional
  exponential upper bound on alpha-test survival; it asserts neither
  an exact exponent nor finite integer coverage. [map: odd-to-odd crossing profiles]
status: proved
tier: 0
depends_on: [L620]
created: 2026-09-13T08:08:00Z
updated: 2026-10-07T20:43:16Z
---

# theory/g0_cycles/L723_conditional_alpha_survival_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L723_conditional_alpha_survival_bound/_proof|_proof]]: Author proof of L723, with explicit definitions and premise scope.

[[theory/g0_cycles/L723_conditional_alpha_survival_bound/evidence/_index|evidence/]]: Default evidence entry for L723, forwarding to the retained complete checker and exact witnesses.

***

**Standing.** Author-recorded proof, tier 0. No independent whole-statement examination or new tier is supplied.

The proof is conditional on [[theory/g0_cycles/L620_corner_crossing_survival_density/_index|L620(C)'s geometric
independence law at tier 0]]. It consumes no reported dynamic-programming
values, no thresholded finite exclusion, and no conclusion about every
individual phase. The declared L620 dependency records only the phase-law
premise for applying this moment argument to crossing profiles. The bound
is an implication from the independence hypothesis stated above; it does
not establish that hypothesis. The [[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/symbolic_prefix_certificates/phase_scope|phase-scope argument]]
explains the finite-coverage gap. L620's repaired-statement examination is
separate evidence with its own exact subject and verdict; this theorem
does not change that standing. On 2026-10-07 the statement's premise
was corrected from L620(C)'s law "for all h_i, i>=0" to that law read
with h_0=1+g for L620's delay g, the identification L620's proof
makes (E_1 = 1+g, E_(nu+1) = E_nu + h_nu; L620's proof page, notation
paragraph and Lemma C), since L620(C) states the law of g, not of h_0.

The [proof](_proof.md) fixes the definitions and implication scope.

## Evidence

The shared exact driver checks the rational bounds on the two geometric moments. The probability estimate and continuity argument are proved in _proof.md; the finite controls do not verify the assumed law or numerical DP provenance.

Run the default complete check from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L723_conditional_alpha_survival_bound/evidence/main.py
```

## Roadmap

The stated scoped conclusion is proved as recorded. Its method and remaining research questions are linked above; those questions are outside this proposition.
