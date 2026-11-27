---
name: theory/models_computation/guarded_mod8/L1205_natural_live_label_small_value_comparison/diagnostics
desc: "Counterexamples to shortcut comparisons and finite stress tests of the exact detour partition."
tags: []
sources: []
created: 2026-10-24T15:00:00Z
updated: 2026-10-24T15:00:00Z
---

# theory/models_computation/guarded_mod8/L1205_natural_live_label_small_value_comparison/diagnostics

## Killed excursions can have a positive linear mean

For a word w let Z(w) be the sum of squared lengths of its maximal zero
runs, including boundary runs. It has the natural representation

    N0 = [[1,1,1], [0,1,2], [0,0,1]],
    N1 = [[1,0,0], [0,0,0], [0,0,1]],
    u = (1,0,0), c = (0,0,1)^T.

All three components are singletons with 0/1 internal products; the
middle component is killed by 1. Counting zero intervals gives exactly

    Z(w) = number of zeros + 2 sum_{h>=2} number of occurrences of 0^h.

For L fair independent digits this implies

    E Z(w) = 3L/2 - 2 + 2^(1-L).

In particular the total of all squared zero-run lengths is not o(L)
on typical uniform words. Only the tail after a sufficiently large fixed
run-length cutoff has arbitrarily small linear expectation. Killed
excursions of bounded length contribute to a genuine positive detour
coefficient and cannot all be treated as negligible error.

This does not refute L1205: Z on the digits below the leading 1 has
Z(5)=1 and Z(T(5))=Z(8)=9, although both integers are prime to 3 and
the source is guarded. Its weak-descent hypothesis fails.

## Matching low digits does not match a global coefficient

Let V_both count zero positions whose prefix and suffix both have even
popcount, counting the leading 1 in the prefix. Two parity-tracking
components with a crossing at a zero represent this value by natural
matrices. For total popcount odd it vanishes. On words conditioned to
even total popcount its typical linear coefficient is 1/4.

The deterministic matched-family constructor and seed 19 in
`wiki/research/models_computation/guarded_mod8_termination/evidence/util/comparison_checks.py`
produce a witness at the seventh trial with 32 random U/W blocks following
a six-block prefix. The full parity word has length 400; endpoint bit
lengths are 1236 and 1239, and their values are 308 and 0. The checker
constructs both exact integers, iterates the entire finite segment,
checks primality to 3 and exclusion of E4 including the endpoint, and
checks matching modulo 2^24. It does not use stored success output.

This refutes an endpoint-coefficient assertion based only on shared low
digits. The repaired proof minimizes over reachable global configurations.
No weak-descent assertion about V_both is made.

The classes of odd guarded units modulo 24 provide another caution:
1,5,11,13,17,19 have balanced nonzero residues modulo 3, while all their
T images are 2 modulo 3. A claim that this conditioned configuration
law is preserved by the odd step is false. The proof uses an explicit
finite-state steering argument instead of such a law.

## Exact finite stress tests and their limits

The [[research/models_computation/guarded_mod8_termination/evidence/_index|research evidence]]
runs `comparison_checks.py` and `decomposition_checks.py` with exact integer
and rational arithmetic. The former checks the zero-run matrix formula,
interval count and expectation on all 2,047 words of lengths 0 through 10;
the mod-3 example; all 96 carry-forcing patterns from all three incoming
carries; both cycle controls; and the matched positive witness above.

The latter compares direct matrix products with a separately implemented
sum over long sojourns and short detours. One fixture has three survivable
singleton components separated by two killed components. Another has a
two-state permutation component, a killed singleton, an unambiguous
branching reset component and an acyclic singleton. Initial and final
vectors have positive nonconstant entries. For each fixture, all 15 middle
words of length at most three are placed between fixed repeated markers
and followed by suffix 01. The checks cover two-detour paths in the first
fixture, interval recovery in a five-element monoid in the second, and
all choices of first top and last low unbroken marker copies. The exact
fixture matrices and marker words are in the checker.

These fixtures need not satisfy guarded weak descent. They test the
finite identity used inside the proof, not its dynamical hypotheses or
its infinite probability estimates. A mismatch with direct evaluation,
an ambiguous interval recovery, a failed witness iterate, or a wrong
carry is an executable failure. Checks remain active under optimized
Python. No SAT search, DRAT result or Lean proof is supplied.
