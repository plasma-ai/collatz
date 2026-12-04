---
name: theory/models_computation/unit_return_trace/L8151_mechanical_word_denominator
title: "A denominator divisor for mechanical exponent words"
desc: "A denominator divisor for mechanical exponent words."
id: "L8151"
statement: "Let m>=3 be odd, r>=2, 0<b<r, gcd(r,b)=1, t,d>=1, and a_j=t+d*(floor((j+1)b/r)-floor(jb/r)). Put A=sum a_j, D=2^A-m^r and C=sum_(j=0)^(r-1) m^(r-1-j)*2^(sum_(i<j)a_i). Then gcd(C,abs(D)) divides 2^d-1. For m=3 and d=1 or 2 the gcd is one. For m=3, no cyclic rotation of this word can be the exponent word of a positive integral 3x+1 cycle when d=1 or 2^d-1 is prime."
status: "proved"
depends_on: []
tier: 0
created: "2026-10-28T02:56:41Z"
updated: 2026-10-28T02:56:41Z
---

# A denominator divisor for mechanical exponent words

[[theory/models_computation/unit_return_trace/_index|..]]

[[theory/models_computation/unit_return_trace/L8151_mechanical_word_denominator/_proof|_proof]]: Exact argument, hypotheses, and limitations.

***

Let m>=3 be odd, r>=2, 0<b<r, gcd(r,b)=1, t,d>=1, and a_j=t+d*(floor((j+1)b/r)-floor(jb/r)). Put A=sum a_j, D=2^A-m^r and C=sum_(j=0)^(r-1) m^(r-1-j)*2^(sum_(i<j)a_i). Then gcd(C,abs(D)) divides 2^d-1. For m=3 and d=1 or 2 the gcd is one. For m=3, no cyclic rotation of this word can be the exponent word of a positive integral 3x+1 cycle when d=1 or 2^d-1 is prime.

This excludes an explicitly specified infinite subfamily. It does not
classify all words informally described as balanced and it does not
exclude arbitrary primitive words or their one-edit perturbations.

## Evidence and standing

Author-recorded tier 0. [_proof.md](_proof.md) gives the argument
and its scope; no independent review or Lean warrant is asserted.
[[research/models_computation/unit_return_trace/word_boundaries/evidence/_index|The shared executable evidence reconstructs the exact inputs and states the finite coverage]].

## Roadmap

The stated argument is complete at author level.
[[research/models_computation/unit_return_trace/word_boundaries/_index|The complete cycle-exclusion sketch keeps the remaining lattice and literal-height compatibility gaps explicit]].
