---
name: theory/models_computation/moving_height_blocks/L9751_floor_minimum_source_operator
desc: |
  L9751: Minimum-original dominance survives an internal-floor guard and gives an ordinary-descent consumer.
tags: []
sources: []
id: L9751
statement: |
  For fixed R>=1 define mu_j^R(z), z>1 odd, as the least original
  x>1 whose first j native 3x+1 block endpoints are all >=x, end at z,
  and have every pre-edge odd iterate >=x/R; use infinity for an empty
  set, mu_0^R(z)=z, and mu_j^R(1)=infinity. If m_B(y) is the minimum
  pre-edge value of the actual block from y, then
  mu_(j+1)^R(z)=min{mu_j^R(y): B(y)=z, mu_j^R(y)<=z,
  mu_j^R(y)<=R*m_B(y)}. It suffices to consider y<=P_j(z), where
  P_0(U)=U and P_(i+1)(U)=3^bitlength(P_i(U))-2. For any fixed J>=1,
  mu_J^1(z)=infinity for every odd z>1 is equivalent to every odd
  original descending internally by completion of block J, and implies
  Collatz by strong induction. Neither this emptiness nor D16 is proved.
status: proved
tier: 0
depends_on: [L9743, L9749]
created: 2026-10-28T09:45:00Z
updated: 2026-10-28T09:56:53Z
---

# theory/models_computation/moving_height_blocks/L9751_floor_minimum_source_operator

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9751_floor_minimum_source_operator/_proof|_proof]]: Proof of L9751, with its precise native scope and remaining limitations.

***

**Standing.** Author-recorded, tier 0. The complete argument is in
[_proof.md](_proof.md). No independent or formal verification is asserted.

[[theory/models_computation/moving_height_blocks/L9743_minimum_source_bellman/_index|L9743 supplies the original-label dominance and cap cutoff]].
[[theory/models_computation/moving_height_blocks/L9749_internal_floor_source_windows/_index|L9749 supplies polynomial fixed-endpoint queries at fixed J,R]].
The minimum label always belongs to one attained native history. This
operator never splices different sources or boundary numbers.

**Evidence.** The [[theory/models_computation/moving_height_blocks/evidence/_index|shared evidence entry point]] checks the
finite obligations with exact arithmetic. From the repository root, run
`uv run --no-sync python wiki/theory/models_computation/moving_height_blocks/evidence/main.py --construction-only`.
Finite examples do not establish the universal quantifiers by themselves.

## Roadmap

[[theory/models_computation/moving_height_blocks/L9738_sixteen_block_descent/_index|D16 remains open]].
