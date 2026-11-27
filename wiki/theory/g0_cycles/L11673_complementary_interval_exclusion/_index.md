---
name: theory/g0_cycles/L11673_complementary_interval_exclusion
desc: "Complementary interval eliminants bound the complete common divisor and conditionally exclude a specified three-block family."
tags: []
sources: []
id: L11673
statement: |
  Let s,p>0 be coprime, 0<c<s, and label v_j=j*p mod (s+p) by B_0=(1,2) on [0,c), B_1=(2,1) on [c,s), B_2=(2,3) on [s,s+p). For their concatenation W, put D=2^(3s+5p)-3^(2s+2p) and G=gcd(abs(D),C(W)). Then G divides both nonzero integers R_0=9^c(-13)^p-8^(p+c) and R_1=9^(s-c)(-9)^p-52^p8^(s-c); G<2*3^s*26^p. If an ordinary positive nontrivial source has the retained original-period floor K>=1636 and the explicit logarithmic bound Lambda>=A^(-13.3), no such W is its word. The conclusion is restricted to this family.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T21:34:55Z
---

# theory/g0_cycles/L11673_complementary_interval_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11673_complementary_interval_exclusion/_proof|_proof]]: Complementary interval eliminants bound the complete common divisor and conditionally exclude a specified three-block family.

***

**Statement.** Let s,p>0 be coprime, 0<c<s, and label v_j=j*p mod (s+p) by B_0=(1,2) on [0,c), B_1=(2,1) on [c,s), B_2=(2,3) on [s,s+p). For their concatenation W, put D=2^(3s+5p)-3^(2s+2p) and G=gcd(abs(D),C(W)). Then G divides both nonzero integers R_0=9^c(-13)^p-8^(p+c) and R_1=9^(s-c)(-9)^p-52^p8^(s-c); G<2*3^s*26^p. If an ordinary positive nontrivial source has the retained original-period floor K>=1636 and the explicit logarithmic bound Lambda>=A^(-13.3), no such W is its word. The conclusion is restricted to this family.

**Standing.** Author-recorded proved statement, tier 0. The
[proof](_proof.md) gives the exact scope.
Any logarithmic estimate is an explicit hypothesis; no independent
review or Lean warrant is claimed.

**Evidence.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/rotation_eliminants/evidence/main.py`.
The [[research/g0_cycles/nonaffine_words/rotation_eliminants/evidence/_index|exact replay]] checks the stated finite
domains and induction constants, not the external logarithmic theorem.

## Roadmap

The stated result has no remaining proof obligation at its author
standing. The [[research/g0_cycles/nonaffine_words/rotation_eliminants/_index|source-coverage sketch]] keeps its
limited consequence for L526 separate from the unrestricted supplier.
