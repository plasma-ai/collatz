---
name: theory/g0_cycles/L2490_strict_cyclic_norm_supplier
desc: >-
  L2490: a uniform strict cyclic norm bound on positive unit sources with minimum at least three remains open.
tags: []
sources: []
id: L2490
statement: >-
  For every primitive word e_i>=1 of length K, with E=sum e_i,
  D=2^E-3^K>0 and all closed literal-unit values
  P_j(3)/D>=3, the cyclic certificate of L2487 satisfies C_cyc<D.
status: open
depends_on: [L2487]
created: 2026-10-27T12:01:00Z
updated: 2026-10-27T15:04:44Z
---

# theory/g0_cycles/L2490_strict_cyclic_norm_supplier

[[theory/g0_cycles/_index|..]]

***

This is the unresolved supplier, not a theorem. The hypothesis
uses the same closed rational source at all phases. Primitive means
that no nonzero rotation fixes the word.

**Dependency role.** [[theory/g0_cycles/L2487_cyclic_added_norm_consumer/_index|L2487]] defines the certificate and proves that
an integer source would force D to divide it. Therefore this bound would
exclude every nontrivial positive integer cycle and imply L526. It is
not claimed to be strictly weaker than that target, or equivalent to it.

The stronger version with every value above one also passes the retained
finite tests. The requirement of a minimum cannot be omitted: (1,3) has
values (5/7,11/7), D=7 and C_cyc=7. The nineteen-state counterexample
to [[theory/g0_cycles/L2491_cyclic_norm_exact_gcd/_index|L2491]] has minimum 143/125; it refutes exact gcd identification
on the broader class, not this bound or a minimum-three exact identity.

For the stated domain, put g=gcd(D,P_0(3)). The assertion g<D for
every word is equivalent to L526: g=D gives odd integer values at
every phase and the positive labels are their actual valuations;
conversely a nontrivial integer cycle supplies such a primitive word.
If H denotes this card's strict bound restricted to words with g<D,
then this card is precisely the conjunction of L526 and H. H includes
foreign factors, surplus powers at true closure primes, and products
exceeding D without being divisible by D. It is not just a foreign-root
nondivisibility condition. The implication L526 implies H is unknown.

## Roadmap

The [[research/g0_cycles/shared_integer_values/cyclic_norms/_index|whole-target sketch]] combines the nonzero
consumer with the missing estimate. [[theory/g0_cycles/L2488_foreign_factor_cover_restrictions/_index|L2488]] restricts foreign
factor covers and [[theory/g0_cycles/L2489_literal_phase_derivative_forcing/_index|L2489]] forces a simple phase at a ramified
closure prime. Neither controls the full integer size. A proof must
address genuine closure cancellation as well as foreign factors and
prime-power surplus.

The [[research/g0_cycles/shared_integer_values/balanced_returns/_index|balanced-return construction]]
adds actual source changes at true closure primes and a separate
stabilized certificate. Its strict supplier L2500 also remains open;
its finite successes do not prove the present bound.

**Evidence.** Exact witnesses and finite countertests are checked by
`uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/cyclic_norms/evidence/main.py`
from the repository root. The [[research/g0_cycles/shared_integer_values/cyclic_norms/evidence/_index|evidence contract]]
states the finite scope; the computation does not prove a uniform exclusion.
