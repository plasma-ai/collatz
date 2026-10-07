---
name: research/models_computation/cf_spectral_family_l494/doors/pin_the_aperiodic_rate
desc: |
  Dormant door: supply the missing comparison mechanism between the
  periodic CF-approximant spectral data and the aperiodic m = 3
  survival growth. L494 deliberately claims NO inequality in either
  direction between any r_E or envelope R(p,q) and the Lyapunov
  rate; the numeric proximity of the 12/19 and 41/65 brackets to
  the certified aperiodic window is exact data, not a limit
  theorem. Routes: slope-continuity, renormalization, common
  windows.
tags: []
sources: []
status: dormant
created: 2026-07-23T17:20:00Z
updated: 2026-10-07T20:51:07Z
---

# research/models_computation/cf_spectral_family_l494/doors/pin_the_aperiodic_rate

[[research/models_computation/cf_spectral_family_l494/doors/_index|..]]

***

**Dormant.** The claim's boundary is explicit: the m = 3
survival growth is the top Lyapunov-type exponent of the two-matrix
cocycle driven by the aperiodic Sturmian word of slope theta', and
no single finite integer matrix in the construction has it as a
Perron root. The periodic family of L494 sits numerically close to
the certified aperiodic window of
[[theory/models_computation/L497_m3_survival_growth_floor/_index|L497]]
and
[[theory/models_computation/L498_m3_survival_upper_bound/_index|L498]] --
the 12/19 and 41/65 brackets versus [19/10, r3] -- but L494 proves
no interlacing, no continuity-in-slope, and no convergence of
r_E^(1/q) to the aperiodic rate. Whoever opens this door must
supply the comparison mechanism itself.

**What passing through would yield.** A certified two-sided squeeze
of the aperiodic rate by exactly algebraic periodic data at
arbitrary CF depth -- replacing the window's fixed rational
endpoints with a convergent family of algebraic brackets, and
turning the spectral family from exact periodic data with no proved
link to the aperiodic rate into the computing arm of the survival
growth-rate bounds.

**Routes left standing.**

- **Continuity or monotonicity in slope.** Prove that the truncated
  spectral radius (or a suitable normalization r_E^(1/q)) is
  monotone or Lipschitz along the Stern-Brocot path to theta', so
  the convergent brackets transfer to the aperiodic limit. The
  obstruction is that Q(p/q, E) changes discontinuously with the
  block; any workable statement must control a whole window of
  blocks at once.
- **Sturmian renormalization.** Use the substitution structure of
  Sturmian words (Ostrowski/CF renormalization of the driving word)
  to relate the cocycle over slope theta' to the periodic cocycles
  at its convergents, with explicit error matrices at the
  renormalization boundaries.
- **Common window refinement.** Run the window-partition machinery
  of [[theory/models_computation/L497_m3_survival_growth_floor/_index|L497]]
  at window length q: the periodic block w(p/q) is one of the L497
  interval blocks' near neighbors, and the column-sum floor over
  all windows already bounds the aperiodic count from below (the
  upper half of the window is L498's endpoint relaxation, not a
  window bound). Sharpening that floor toward the periodic Perron
  data per window would tie the two layers together without a limit
  theorem.
