---
name: theory/models_computation/L9913_guarded_ge_clock_floor
title: "The guarded 243/128 clock stays positive"
desc: "An open nonterminal positivity condition for one actual-root guarded block reserve."
tags: []
sources: []
id: "L9913"
statement: "For the partial map 128u'=243u-d, d in {8,9}, on positive integers, let s(u), B(u), r(u) be the actual inverse root, depth and switch count. At each root s run L9908's period check with K=bitlen(s)^2. For every nonterminal u whose root check ends by period failure, bitlen(u^100)-200B(u)+105r(u)+100bitlen(s(u))^2>=1."
status: "open"
depends_on: ["L9910"]
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T21:45:32Z
---

# The guarded 243/128 clock stays positive

[[theory/models_computation/_index|..]]

***

**Statement.** For the partial map 128u'=243u-d, d in {8,9}, on positive integers, let s(u), B(u), r(u) be the actual inverse root, depth and switch count. At each root s run L9908's period check with K=bitlen(s)^2. For every nonterminal u whose root check ends by period failure, bitlen(u^100)-200B(u)+105r(u)+100bitlen(s(u))^2>=1.

**Standing.** Open. No all-input proof or ordinary counterexample is
established. Finite tests are explicitly insufficient for this statement.

**Dependency roles.** [[theory/models_computation/L9910_guarded_root_reserve/_index|L9910 supplies the total guarded natural reserve and proves that this is exactly its remaining payment condition]].
If proved, this floor would exclude GE_bin. Its necessity for that
bare exclusion is unknown. No implication from one of the three guarded
floors to either other floor is asserted, and even all three exclusions
leave the full-unit rank construction open.

**How to inspect.** Read the [[research/models_computation/nonlinear_divisibility_reserves/inverse_history/root_reserves|root-reserve construction and the quantitative stopping gap]].
The [[research/models_computation/nonlinear_divisibility_reserves/inverse_history/evidence/_index|finite native tests]] exercise the
construction and guard logic; they do not establish the open floor.

## Roadmap

Prove a compatible actual-root weighted-length inequality, or replace the
explicit root credit with one having a proved sufficient bound. A fixed-switch
constant or separate endpoint realizers do not supply uniformity.
