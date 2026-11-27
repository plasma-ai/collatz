---
name: theory/g0_cycles/L2455_rational_fold_residue_constraint
desc: "A finite rational fold must cover every denominator residue; exact periodic-input controls exclude specified denominators without state or multiplier bounds."
tags: []
sources: []
id: L2455
statement: |
  Let a,b be positive odd integers with gcd(a,3b)=gcd(b,6)=1.
  Consider normalized affine states sigma_s(x)=(a x+c)/(b 3^d),
  d integral and c/3^min(d,0) integral, with the forced literal
  shortcut-Collatz transitions. If a nonempty finite state set is
  closed under P=110 and Q=11010, its ordinary integrality guards
  modulo b cover every residue, and it has at least b states.
  No such finite state set exists when b belongs to
  {5,7,11,17,19,23,29,31,37,53,59,71,73,79,83,101,217,449,503,583}.
  These exclusions impose no upper bound on a, d, carries, state
  count or memory. They do not exclude other denominators or folds
  restricted to a proper context language.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T22:32:42Z
---

# theory/g0_cycles/L2455_rational_fold_residue_constraint

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2455_rational_fold_residue_constraint/_proof|_proof]]: The noncommuting normal rows force all denominator residues, and exact constant-block cycle periods contradict that quotient.

[[theory/g0_cycles/L2455_rational_fold_residue_constraint/evidence/_index|evidence/]]: Complete bounded-minimum ordinary cycle censuses, residue periods and the rational period-eighteen control.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) derives
the complete residue quotient and its periodic-input test. The
[evidence](evidence/_index.md) resolves every small starting value
needed for the stated denominators without an orbit-height cutoff.

This tests the rational-denominator repair of the
[[research/g0_cycles/integral_return_folding/finite_memory_folds|finite
fold supplier]]. It is a restriction on uniform finite P/Q state sets,
not an obstruction to all integer folds or ordinary source operations.
The proof also records a conditional ordinary minimum descent from
a finite fold whose state closes after several source turns.

## Roadmap

Other denominators and source-dependent or infinite state operations
remain open. The exclusion of this construction class does not settle
L526 or end the complete return-folding argument.
