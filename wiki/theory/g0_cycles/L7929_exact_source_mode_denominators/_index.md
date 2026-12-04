---
name: theory/g0_cycles/L7929_exact_source_mode_denominators
desc: "The reduced denominators of the two unit-scaled source modes are exactly the complementary conductor factors of the native forcing."
tags: []
sources: []
id: L7929
statement: |
  Let d be a positive odd integer prime to 3 and let positive odd
  integers x_i form a literal 3x+d cycle with 2t positive exponents e_i
  of total 2a, where gcd(x_0,d)=1. Set D=2^a-3^t>0, M=2^a+3^t,
  h_i=sum_(j<t)e_(i+j)-a, ell_i=max(-h_i,0), r_i=max(h_i,0),
  P_i=2^ell_i*x_i, Q_i=2^r_i*x_(i+t), S_i=P_i+Q_i and U_i=P_i-Q_i.
  At every phase the reduced positive denominators satisfy
  den(S_i/d)=gcd(d,D) and den(U_i/d)=gcd(d,M), and d divides D*M.
  Consequently both unit-scaled modes are ordinary integers exactly when
  d=1. Primitivity, odd t and nonconstant absolute height are not required.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T10:45:01Z
updated: 2026-10-28T10:45:01Z
---

# theory/g0_cycles/L7929_exact_source_mode_denominators

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L7929_exact_source_mode_denominators/_proof|_proof]]: The reduced denominators of the two unit-scaled source modes are exactly the complementary conductor factors of the native forcing.

***

The [proof](_proof.md) uses the two modes of the same ordinary source.
Separate rational profiles cannot be substituted for that hypothesis.

**Standing.** Complete author-recorded proof, tier 0; no independent review.

**How to verify.** Read the denominator argument and run the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/affine_prefix/evidence/_index|exact source reconstruction and complementary-denominator checks]].

## Roadmap

The denominator statement is proved. It distinguishes native controls from
the joint unit antecedent, but does not prohibit finite tests or nonlinear
transfer between conductors. The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/affine_prefix/_index|detached rectification sketch]]
retains the source-conditioned unit supplier as an open obligation.
