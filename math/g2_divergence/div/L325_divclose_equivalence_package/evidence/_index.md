---
name: g2_divergence/div/L325_divclose_equivalence_package/evidence
desc: |
  Machine evidence for L325: exhaustive mod-3 congruence sweep,
  exact renormalization identities (I1)/(I2) on four reference
  orbits, the pointwise rational inequality behind the equivalence
  constants, the dyadic occupancy bracket, and the W-tame window
  ledger. Exact integer/Fraction arithmetic; exit 0 = green.
tags: []
sources: []
created: 2026-07-23T22:55:42Z
updated: 2026-07-24T04:28:55Z
---

# g2_divergence/div/L325_divclose_equivalence_package/evidence

[[g2_divergence/div/L325_divclose_equivalence_package/_index|..]]

[[g2_divergence/div/L325_divclose_equivalence_package/evidence/main.py|main.py]]: Deterministic
verifier (exit 0 = green; --quick ~0.3 s, full ~1 s): the exhaustive mod-3
congruence sweep (every odd seed to 2*10^5 in full mode, plus four deep
reference orbits), the renormalization identities (I1)/(I2) exact in Fractions
at every prefix with strict monotonicity of y_p, the pointwise inequality t(1 -
3t)/6 >= 0 behind the equivalence constants on a rational grid, the dyadic
occupancy bracket, and the W-tame window ledger at W = 0, 1, 5.

[[g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/_index|verify/]]:
Second-route check for L325 from the fresh-context adversarial round: a
certified log-bracket verification of the five-way equivalence constants 3 ln
P_p <= sum 1/x_j <= (18/5) ln P_p via two-sided rational enclosures of e^q
(Taylor + geometric tail) on 11 distinct real orbits x multiple prefixes and 6
adversarial synthetic lists incl. the boundary x = 1, with a negative control at
constant 3.4 refuted. Exit 0 = all attacks survived.

***

Run `python3 main.py --quick` (or full) from this folder; both modes
cover every check.
