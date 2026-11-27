---
name: theory/g0_cycles/L13129_literal_power_prefix_return
desc: "Literal power-prefix identities preserve the full divisor; convex returns strictly lower the original maximum."
tags: []
sources: []
id: L13129
statement: |
  Let x_i be one primitive positive odd 3x+c cycle with odd c>0, clocks a_i>=1,
  length K, total A and D=2^A-3^K>0. Put P_i(t)=sum_(s<t) a_(i+s).
  Choose integers n_i and q>0 with sum n_i=q and
  sum_i n_i 2^P_i(t)=q 2^B_t for 0<=t<=K, where all B_t are integers, B_0=0, B_K=A and
  b_t=B_(t+1)-B_t>=1. If gcd(q,D)=1, or q divides sum_i n_i x_i,
  then b closes at the same forcing c in positive odd integers, with
  q C(b)=sum_i n_i C_i. Its phase t is sum_i n_i 2^P_i(t)x_(i+t)/(q 2^B_t).
  If all n_i>=0 and at least two distinct phases have positive coefficients,
  the target maximum is strictly smaller than max x_i. For an ordinary
  nontrivial source this is a nonconstant target of smaller original primitive
  (K,maximum).
status: proved
tier: 0
depends_on: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T13:00:13Z
---

# theory/g0_cycles/L13129_literal_power_prefix_return

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13129_literal_power_prefix_return/_proof|_proof]]: Literal power-prefix identities preserve the full divisor; convex returns strictly lower the original maximum.

***

**Statement.** Let x_i be one primitive positive odd 3x+c cycle with odd c>0, clocks a_i>=1,
length K, total A and D=2^A-3^K>0. Put P_i(t)=sum_(s<t) a_(i+s).
Choose integers n_i and q>0 with sum n_i=q and
sum_i n_i 2^P_i(t)=q 2^B_t for 0<=t<=K, where all B_t are integers, B_0=0, B_K=A and
b_t=B_(t+1)-B_t>=1. If gcd(q,D)=1, or q divides sum_i n_i x_i,
then b closes at the same forcing c in positive odd integers, with
q C(b)=sum_i n_i C_i. Its phase t is sum_i n_i 2^P_i(t)x_(i+t)/(q 2^B_t).
If all n_i>=0 and at least two distinct phases have positive coefficients,
the target maximum is strictly smaller than max x_i. For an ordinary
nontrivial source this is a nonconstant target of smaller original primitive
(K,maximum).

**Standing.** Author-recorded proof, tier 0. No independent review or Lean warrant is claimed.

The [proof](_proof.md) gives the argument and its scope.
The [[research/g0_cycles/nonaffine_words/source_selection/continuation/_index|source-selection sketch]] keeps ordinary source coverage open.

**How to verify.** Run
`uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/source_selection/continuation/evidence/main.py`
from the repository root. The [[research/g0_cycles/nonaffine_words/source_selection/continuation/evidence/_index|evidence account]] states the exact finite domains and limitations. Computation does not prove L526.

## Roadmap

The stated conditional construction or theorem has no remaining obligation at author standing. Its use to exclude every ordinary source remains open.
