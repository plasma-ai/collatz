---
name: theory/g0_cycles/L1065_intercept_run_cycle_exclusion
desc: "One interval of raised mechanical intercepts has a three-term full-conductor norm certificate, excluding integer cycles uniformly in the interval length."
tags: []
sources: []
id: L1065
statement: |
  Let K>=2, gcd(A,K)=1 and Delta=2^A-3^K>0. Choose integers
  s,L with L>=1, 0<s and s+L<=K-1. For 0<=j<K put
  E_j=floor(jA/K)+1_[s,s+L)(Aj mod K), and put E_K=A.
  Assume every exponent e_j=E_(j+1)-E_j is positive. Then
  Delta does not divide rho(e)=sum_(j<K) 3^(K-1-j)*2^E_j.
  The same holds for every cyclic rotation of e. In particular,
  none of these words is a positive integer odd 3x+1 cycle.
  The interval length L is unbounded. Under hypothetical integer
  closure, K<A<2K, and admissibility is equivalent to
  1<=p<q<=A-K, where p=K-s-L and q=K-s. The normalized
  word polynomial is f=1-alpha^p+alpha^q, alpha^K=2.
  Its norm, L328's effective tail for K>=500, and the complete
  4,347,724-pair remainder in 305 coprime first-positive cells
  with K<500 exclude full conductor divisibility.
status: proved
tier: 0
depends_on: [L328, L1053]
created: 2026-10-24T20:30:00Z
updated: 2026-12-24T10:51:36Z
---

# theory/g0_cycles/L1065_intercept_run_cycle_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1065_intercept_run_cycle_exclusion/_proof|_proof]]: Admissibility, a three-term norm bound, an effective finite remainder, and the exact staircase rotation interface.

[[theory/g0_cycles/L1065_intercept_run_cycle_exclusion/evidence/_index|evidence/]]: Complete 4,347,724-pair finite proof remainder, literal interval reconstruction, exact tail constants, and integer controls for L1065.

***

The [proof](_proof.md) raises one interval in the permutation of
mechanical intercepts. It permits arbitrarily many changed prefixes,
while preserving a three-term polynomial. Admissibility constrains the
two nonconstant term positions; this constraint supplies the norm bound.
The finite computation is a complete remainder after an explicit tail,
not an extrapolation from a census.

**Standing.** Author-recorded proof, tier 0. The full-conductor interface
is [[theory/g0_cycles/L1053_coprime_cycle_norm_interface/_index|L1053]].
The only external estimate is the interface of
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]: its
normalization of Rhin's published Proposition is verified in the corpus;
Rhin's proof itself is consumed as published and is not re-derived here.
No unrefereed revision, independent review of this claim, or Lean proof
is imported.

The restriction is on the shape of the intercept set, not on its
cardinality. It differs from arbitrary temporal runs of changed
prefixes. More general staircases can have many terms or larger
coefficients. Neither that case nor noncoprime totals is settled here.
The [staircase appendix](_proof.md#the-staircase-interface) explains the
precise rotation invariant and the remaining dimension and height costs.
For three terms the appendix assumes amplitude one. By
[[theory/models_computation/ordered_phase_cover/L15012_three_jump_words_are_single_lift_words/_index|L15012 (tier 0, author-recorded)]]
that assumption is not needed in a coprime cell with $K<A<2K$ and
$\Delta>0$: every positive word whose normalized word polynomial has
exactly three nonzero terms is a rotation of a raised-intercept word.
These are also the words excluded by
[[theory/models_computation/L9723_three_jump_exclusion/_index|L9723]]
and
[[theory/models_computation/ordered_phase_cover/L10997_one_interval_exclusion/_index|L10997]].
The [[research/g0_cycles/uniform_gcd_cycle_exclusion/_index|full-target
sketch]] retains arbitrary-word coverage as an open link; L526 is open.

**Evidence.** From the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1065_intercept_run_cycle_exclusion/evidence/main.py
```

The entry point exhausts the finite proof remainder, verifies the exact
tail comparisons, reconstructs 47,453 admissible small literal words,
tests inadmissible interval endpoints, and preserves the sign and
multiplier controls. No open obligation remains in the stated exclusion
under the disclosed published input.

## Roadmap

The stated single-interval raised-intercept exclusion is closed at author standing (tier 0, inheriting L328's published-source qualification; no independent review or Lean formalization). Covering general staircases, noncoprime totals, and arbitrary words in [[research/g0_cycles/uniform_gcd_cycle_exclusion/_index|the full-target sketch]] remains open.
