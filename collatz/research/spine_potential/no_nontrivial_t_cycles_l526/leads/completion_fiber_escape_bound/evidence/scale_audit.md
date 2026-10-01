---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/completion_fiber_escape_bound/evidence/scale_audit
title: Scale audit of the corrected escape estimate
desc: |
  Audit prose for the corrected escape estimate's reach, not the truth
  of a uniform fiber theorem: for L = 2^b - 1 with b >= 18 the
  guaranteed exponent is too weak whenever s <= 32 b(b-1), so the
  Fourier triangle argument fails below a modulus bit-length computed
  exactly by scale_audit.py at the corner's cube dimension — a
  large-modulus regime absent from the survey sketch's pricing, which
  a fixed-k decomposition alone would not remove.
tags: []
sources: []
created: 2026-08-01T01:47:30Z
updated: 2026-08-01T01:47:30Z
---

# Scale audit of the corrected escape estimate

***

This note audits only the reach of the estimate, not the truth of a uniform
fiber theorem.

Let `B_L=1+min{t:8*4^t >= L*3^t}`.  The verified block argument gives

`sum ||jv_i/L||^2 >= floor(s/B_L)/64`,

so the normalized cube character is at most
`exp(-floor(s/B_L)/32)`.  Summing the `L-1` nonprincipal characters by the
triangle inequality gives a bounded multiple of the principal fiber only if

`floor(s/B_L)/32 >= log(L-1)`.

Take `L=2^b-1`.  For every `b>=18`,

`8*4^(2b)/(L*3^(2b)) < 8*(8/9)^b <= 8*(8/9)^18 < 1`,

so `B_L>2b` and the guaranteed exponent is strictly less than `s/(64b)`.
Also `L-1>2^(b-1)` and `log 2>1/2`, hence `log(L-1)>(b-1)/2`.  Therefore
whenever `s<=32b(b-1)`, the corrected escape guarantee is too weak to prove
the relative fiber bound by this Fourier triangle argument.

For the corner's maximal cube dimension
`s=120287136981023372109`, the first such `b` is computed exactly by
`scale_audit.py`.  This exposes a large-modulus regime absent from the survey
sketch's “few hundred bits” pricing.  A fixed-`k` decomposition would not by
itself remove this second gap; the proof also needs a different large-modulus
argument or a theorem restricting the realized `L` to below this scale.
