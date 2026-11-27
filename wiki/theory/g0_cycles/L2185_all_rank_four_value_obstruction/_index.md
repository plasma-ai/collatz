---
name: theory/g0_cycles/L2185_all_rank_four_value_obstruction
desc: >-
  L2185: a primitive positive rational unit cycle defeats every balanced
  four-value core test at arbitrary ranks and every signed test of arity
  at most three; a balanced six-value combination detects it.
tags: []
sources: []
id: L2185
statement: >-
  There is a primitive positive rational cycle of 3y_i+1=2^e_i*y_(i+1)
  with K=15601 distinct values greater than one, E=sum e_i=24727,
  and common reduced denominator q>1 of bit length 24712, such that
  every nonzero y_i+y_j-y_k-y_l, with arbitrary ranks and repetitions
  allowed, has two-prime core at least one. The same holds for every
  nonzero signed sum of at most three values, with repetitions allowed.
  Here core(x)=abs(x)/(2^v_2(x)*3^v_3(x)). In the retained orbit order,
  x=y_15600+y_25+y_20-y_0-y_11-y_29 has core strictly between
  1352/1000000 and 1353/1000000; all six states are among the forty
  least values. Thus uniform balanced four-value coverage of all
  primitive positive rational unit cycles above one is false, while
  increasing the arity rejects this witness.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T02:06:36Z
---

# theory/g0_cycles/L2185_all_rank_four_value_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2185_all_rank_four_value_obstruction/_proof|_proof]]: Complete integer-key and smooth-modulus coverage for the retained all-rank obstruction, with signed small-arity and six-value checks.

***

The [computed proof](_proof.md) partitions all candidates by their exact
two-prime smooth part and covers both partitions with integer arithmetic.
The word and complete replay are retained in the shared
[[research/g0_cycles/shared_integer_values/adaptive_arity/evidence/_index|evidence]].
The default run checks every claimed absence; its reduced run does not.

**Standing.** Author-recorded exact computed result, tier 0. No independent
review or formalization is claimed. Two implementations and small brute-force
comparisons are author checks, not an independent verification tier.

**Scope.** This refutes the arbitrary-rank balanced four-value supplier in
the [[research/g0_cycles/shared_integer_values/adaptive_arity/_index|adaptive
shared-value argument]]. It does not refute L526, arbitrary adaptive arity,
unbalanced arity four, or every fixed arity. The least signed tuple arity
of this witness is only located in {4,5,6}. No all-rank classification of
unbalanced arity four or arity five is claimed.

## Roadmap

The six-value repair and L2187's prefix alternative reject this rational
witness. The uniform integer-cycle application still needs a global
argument for the exact-zero branch at small denominator, including one.
