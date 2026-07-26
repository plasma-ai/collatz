---
name: g2_divergence/b2/L433_tao_grade_axioms/evidence
desc: |
  Machine evidence for L433: exact-arithmetic certification of the
  composition algebra (fold vs closed form), stabilization to the
  last-m-blocks value, pointwise beta-scaling of the offset
  functionals and the beta = 3 collapse, unit support with the
  deterministic post-odd-step value, the Abel-summation identity
  behind the log-density bracket, and the descent threshold algebra
  behind Syracuse-gap totality.
tags: []
sources: []
created: 2026-07-23T22:27:15Z
updated: 2026-07-23T22:27:15Z
---

# g2_divergence/b2/L433_tao_grade_axioms/evidence

[[g2_divergence/b2/L433_tao_grade_axioms/_index|..]]

[[g2_divergence/b2/L433_tao_grade_axioms/evidence/main.py|main.py]]: Exact
verifier (exit 0 = green, ~0.1 s): the composition algebra (C)/(R) fold
against its closed form on random words at four unit betas, stabilization
(S) to the last-m-blocks value independent of theta_0, pointwise
beta-scaling F_m^beta = beta F_m^1 over all bounded gap tuples with the
beta = 3 collapse into 3 Z/3^m, unit support with the deterministic
post-odd-step phase, the L3 Abel-summation identity on a synthetic member
with certified rational tail majorant, and the L2 descent threshold
s >= 2 C1 + 2 with a worst-case even-tail run. No floats.

***

One entry point. `main.py` re-runs the load-bearing computations of
the derived lemmas in exact integer/rational arithmetic (no floats):
the fold (C)/(R) against its closed form on random words at four unit
betas; the stabilization identity (S) -- last-m-blocks value,
independent of theta_0; F_m^beta = beta F_m^1 pointwise over all gap
tuples of bounded sum plus the beta = 3 collapse into 3 Z/3^m; unit
support after any word with a one and the deterministic post-odd-step
value beta 2^(-1) mod 3; the L3 Abel identity on a synthetic member
with nonzero counting error, with a certified rational majorant for
the n^(-3/2) tail; and the L2 threshold identity s/2 + C1 <= s - 1
iff s >= 2 C1 + 2 with a worst-case even-tail descent run. Runtime
~0.05 s (--quick) / ~0.1 s (default); deterministic; exit 0 iff every
check passes.
