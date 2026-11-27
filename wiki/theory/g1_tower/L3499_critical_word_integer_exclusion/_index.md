---
name: theory/g1_tower/L3499_critical_word_integer_exclusion
title: Critical depth-shift words have no positive integer realizer
desc: |
  An elementary count of distinct divisible orbit values excludes every parity-rounded critical depth shift.
tags: []
sources: []
id: L3499
statement: |
  For c in Z let d_j=max(4,c+floor(log2(j+1))), S_0=0,
  S_(j+1)=S_j+d_j, a=log2(3/2), and let E_j be the largest integer
  at most a S_j congruent to j modulo 2. Put g_j=E_(j+1)-E_j.
  Then g_j is positive and odd. The formal tape concatenating
  1^d_j 0^g_j has finite attained discounted future maxima and its depths
  tend to infinity along present-dominated times. It has no positive integer
  shortcut 3x+1 realizer. In fact, a hypothetical infinite realizer with
  bank N=x_0+1 would satisfy N>3J+1 for every positive integer J.
status: proved
tier: 0
depends_on: [L3480]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T03:31:25Z
---

# Critical depth-shift words have no positive integer realizer

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3499_critical_word_integer_exclusion/_proof|_proof]]: An elementary count of distinct divisible orbit values excludes every parity-rounded critical depth shift.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
review or Lean proof is claimed.

**Dependency role.** [[theory/g1_tower/L3480_nonlinear_orbit_certificate/_index|L3480 supplies the same-bank finite word identity]] used at every run start.

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/prefix_profiles/_index|paid prefix construction]] states the
role and limits of this result in the L527 argument. Its
[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/prefix_profiles/evidence/_index|portable evidence]] checks finite
instances and original-bank controls; the infinite statement rests on the proof.

## Roadmap

The stated proposition has no remaining proof gap at its recorded standing.
The separate supplier of inexpensive certificates on arbitrary H1 words remains open.
