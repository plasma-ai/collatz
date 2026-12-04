---
name: theory/models_computation/unit_return_trace/L8140_repeated_word_height
title: "Ordinary height forced by a repeated contracting word"
desc: "Let a_1,...,a_r be positive integers, A=sum a_i and 2^A>3^r. If a positive odd integer n realizes J>=2 consecutive copies of this exact valuation word under T(n)=oddpart(3n+1), then either T^r(n)=n or n>2^(A(J-1)+1)."
id: "L8140"
statement: "Let a_1,...,a_r be positive integers, A=sum a_i and 2^A>3^r. If a positive odd integer n realizes J>=2 consecutive copies of this exact valuation word under T(n)=oddpart(3n+1), then either T^r(n)=n or n>2^(A(J-1)+1)."
status: "proved"
depends_on: []
tier: 0
created: "2026-10-28T00:06:08Z"
updated: 2026-10-28T00:12:00Z
---

# Ordinary height forced by a repeated contracting word

[[theory/models_computation/unit_return_trace/_index|..]]

[[theory/models_computation/unit_return_trace/L8140_repeated_word_height/_proof|_proof]]: Argument, exact scope, and limitations for the stated claim.

***

Let a_1,...,a_r be positive integers, A=sum a_i and 2^A>3^r. If a positive odd integer n realizes J>=2 consecutive copies of this exact valuation word under T(n)=oddpart(3n+1), then either T^r(n)=n or n>2^(A(J-1)+1).

The fixed-point alternative is retained, including the terminal word. Equal total exponents without equal words do not suffice. [[research/models_computation/unit_return_trace/height_depth/repeated_words|The full 2767 path exhibits the intercept defect above 1025]].

## Evidence and standing

Author-recorded tier 0; no independent review or Lean proof is asserted.

[_proof.md](_proof.md) gives the argument.

[[research/models_computation/unit_return_trace/height_depth/evidence/_index|The executable evidence states the finite scope, exact witnesses, and replay command]].

## Roadmap

The stated proof or refutation is complete at author level. [[research/models_computation/unit_return_trace/height_depth/_index|The height and depth sketch records what remains needed for cycle exclusion]].
