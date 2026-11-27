---
name: theory/g0_cycles/unit_support/L7858_fixed_template_finiteness
desc: |
  Every fixed nontrivial weight-one local template has only finitely many integer completions on a fixed ordinary word.
tags: []
sources: []
id: L7858
statement: |
  Fix a finite ordinary odd word a_0,...,a_(l-1), all a_i>=1, and its affine state functions n_i(X). Put R_i(X)=(3n_i(X)+1)/(3n_i(X)).
  For every nonzero h in Z^l, the rational function T_h(X)=1/(product R_i(X)^h_i-1) is polynomial if and only if h is plus or minus the indicator of one nonempty contiguous interval. Every such polynomial is linear.
  Consequently, if sum h_i=1 and h is not a coordinate vector, only finitely many integer N at which T_h is defined give an integer T_h(N).
status: proved
tier: 0
depends_on: [L7857]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T12:24:17Z
---

# theory/g0_cycles/unit_support/L7858_fixed_template_finiteness

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7858_fixed_template_finiteness/_proof|_proof]]: Self-contained author proof, with explicit domain and limitations.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has not been independently reviewed.

The hypotheses fix the word and the weight vector before varying the integer starting value. The theorem does not bound templates chosen from an entire unknown cycle, cycle lengths, or the exceptional start for each word.

The proof writes $R_i(X)=(X+b_{i+1})/(X+b_i)$ with distinct $3$-adic valuations $v_3(b_i)=-i$. A split-polynomial argument forces every polynomial completion to be linear. A Bézout identity then bounds the denominator values of every other fixed template at its integral outputs.

The seven-row word $(1,1,2,2,1,1,1)$ at $2375$ gives a five-factor escape from its triple fixed point: $3\cdot3214483+1=2\cdot4821725$. The proof classifies all sixteen positive eligible starts for this template in its complete word class, and distinguishes sixteen additional ineligible unit pairs.

## Roadmap

The completion and eligibility definitions are supplied by [[theory/g0_cycles/unit_support/L7857_signed_ratio_completion/_index|L7857]]. This rules out a finite catalogue of fixed local templates as a uniform supplier on all large starts; it does not rule out cycle-dependent weights in [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/_index|the active generation sketch]].

The shared [[theory/g0_cycles/unit_support/L7856_integer_neighbor_count/_index|integer-count construction]] owns the [exact evidence](../L7856_integer_neighbor_count/evidence/_index.md). Its finite tests do not replace the universal proof or imply cycle-forced growth.
