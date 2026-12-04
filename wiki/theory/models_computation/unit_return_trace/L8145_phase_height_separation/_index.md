---
name: theory/models_computation/unit_return_trace/L8145_phase_height_separation
title: "Phase separation and dyadic spread"
desc: "Phase separation and dyadic spread."
id: "L8145"
statement: "Let x be a primitive positive odd integer 3x+1 cycle with r phases, minimum h, maximum M, and outgoing exponents a_i. Equal forward factors of length l and total exponent E at distinct phases i,j imply 2^(E+1) divides x_i-x_j and a nonzero endpoint difference divisible by 2*3^l. With s=log_2(3), l*=min{l>=0:2*3^l>M-h}, Delta=log_2(M/h), and delta=l*log_2(1+1/(3h)), its r length-l* factors are distinct and r<=N(l*,Delta+delta), where N(l,w) counts positive exponent words whose walk js-prefix_sum has range at most w. Every positive rational dyadic 3x+1 cycle with h>=1025 has M/h>97/50."
status: "proved"
depends_on: []
tier: 0
created: "2026-10-28T02:56:41Z"
updated: 2026-10-28T02:56:41Z
---

# Phase separation and dyadic spread

[[theory/models_computation/unit_return_trace/_index|..]]

[[theory/models_computation/unit_return_trace/L8145_phase_height_separation/_proof|_proof]]: Exact argument, hypotheses, and limitations.

***

Let x be a primitive positive odd integer 3x+1 cycle with r phases, minimum h, maximum M, and outgoing exponents a_i. Equal forward factors of length l and total exponent E at distinct phases i,j imply 2^(E+1) divides x_i-x_j and a nonzero endpoint difference divisible by 2*3^l. With s=log_2(3), l*=min{l>=0:2*3^l>M-h}, Delta=log_2(M/h), and delta=l*log_2(1+1/(3h)), its r length-l* factors are distinct and r<=N(l*,Delta+delta), where N(l,w) counts positive exponent words whose walk js-prefix_sum has range at most w. Every positive rational dyadic 3x+1 cycle with h>=1025 has M/h>97/50.

The ordinary integer spacing is used in the factor-separation clause. The
spread clause uses the dyadic exponent alphabet and ordinary height, and
also holds for rational cycles. The two clauses must not be conflated.

## Evidence and standing

Author-recorded tier 0. [_proof.md](_proof.md) gives the argument
and its scope; no independent review or Lean warrant is asserted.
[[research/models_computation/unit_return_trace/word_boundaries/evidence/_index|The shared executable evidence reconstructs the exact inputs and states the finite coverage]].

## Roadmap

The stated argument is complete at author level.
[[research/models_computation/unit_return_trace/word_boundaries/_index|The complete cycle-exclusion sketch keeps the remaining lattice and literal-height compatibility gaps explicit]].
