---
name: research/spine_potential/adjacent_pair_trace/arithmetic_correction/profile_descent
desc: Conditional integer descent, exact affine obstructions and the missing original-source selector.
tags: []
sources: []
created: 2026-10-26T16:17:00Z
updated: 2026-10-26T16:34:53Z
---

# research/spine_potential/adjacent_pair_trace/arithmetic_correction/profile_descent

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/_index|..]]

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/profile_descent/arithmetic_state_tests/_index|arithmetic_state_tests/]]: Finite arithmetic-state repair tests with exact constraints and explicit solver limitations.

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/profile_descent/evidence/_index|evidence/]]: Exact finite clocks, positive profile fixtures, carry optimality and independent-bit filter certificates.

***

## Target and whole argument

The target is the exclusion of divergent positive shortcut orbits, together
with the separate cycle obligation for the Collatz conjecture. For a
divergent source n, set A_t=3^O_t/2^t and L(n)=lim T^t(n)/A_t.
The [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|finite reciprocal bound]]
gives finite positive completion. Since L(n)>=n, a nonempty class of
divergent integer sources has a minimum completion. The same argument
applies to the class with bounded odd runs.

1. Fix a source with minimum completion in the class to be excluded.
2. Construct another positive integer divergent source in that class,
   with a strictly smaller completion, including every cost before the
   construction begins. This contradicts minimality.
3. [GAP 1] Select a proved operation whose exact domain contains that
   original source and whose full entry cost is below one. No universal
   selector is established. The all-source supplier is equivalent to the
   corresponding no-divergence target, by the minimum argument and
   vacuity; it is not a separately confirmed weaker keystone.
4. [GAP 2] Exclude nontrivial positive cycles separately to conclude C.
   None of the operations here discharges that obligation.

The acting tools at GAP 1 are an integer macro filter, a guarded profile
map, or a full-conductor unequal-count predecessor join. The latter retains
the separate moving-endpoint requirement in the
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/_index|inverse-spectrum sketch]].

## Links supplied

[[theory/spine_potential/L1545_guarded_two_depth_descent/_index|L1545 supplies original-source descent on a guarded whole two-depth grammar]].
The legal odd predecessors pay its first block. For depths {2,3} and
{2,4} the guard is automatic and the completion factors are 17/32 and
23/32. The output has bounded odd runs but can leave the input grammar.
Uncovered odd residues stay uncovered, and later entry still costs A_t.
The proof also excludes repeated constant affine contraction on the full
image alphabet with unchanged per-letter counts.

[[theory/spine_potential/L1550_integer_filter_completion_descent/_index|L1550 supplies strict integer source descent for every legal contracting paired filter]].
Integrality, together with the narrow bounded shadow interval, removes a
stronger real-valued threshold. Its non-unit completion ratio proves that
the resulting divergent output could not be obtained by a common-future
join. This remains conditional on an all-index actual input and output.

## Deciding failures and repairs left open

[[theory/spine_potential/L1546_previous_depth_clock_classification/_index|L1546 exhausts the one-previous-depth affine class with arbitrary fixed edge clocks]].
Its source progressions and equality cases are explicit. No strict gain
exists on the full {2,3,4} class at either first or second anchor;
equal paid factors return the original integer. Larger arithmetic state
or a smaller source-dependent domain is outside the theorem.

[[theory/spine_potential/L1547_bounded_offset_profile_obstruction/_index|L1547 defeats every bounded fixed-slope matching-count correction on the full noncontracting finite language]].
A long even run followed by depth-two blocks forces the offset past any
fixed bound. Actual-source domain restriction, changed counts and
unbounded or nonlinear corrections remain possible repairs, with no
universal construction supplied here.

[[theory/spine_potential/L1548_optimal_prefix_carry_counterexample/_index|L1548 refutes the proposed constant-four carry bound at a global finite-prefix optimum]].
It does not refute a bound conditioned on an actual infinite minimizing
orbit. [[theory/spine_potential/L1549_finite_uniform_filter_budget/_index|L1549 blocks uniform amplification on one fixed independent block language]],
while [[theory/spine_potential/L1551_synchronous_ratio_rigidity/_index|L1551 excludes fixed proportional synchronous divergent shadows]].
Tape-specific filters and changing substep profiles are outside those
obstructions. The next useful construction must exploit such extra
structure and still prove integrality for one positive source.

## Evidence and current standing

The [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/profile_descent/arithmetic_state_tests/_index|arithmetic-state tests]]
retain the finite first tests of past-depth and residue-state repairs,
with a separate reproducible entry point and explicit solver limitations.
They supply no universal nonexistence theorem.

Every claim is author-recorded, tier 0; no independent examination or
whole-target proof is asserted. The claim proof pages contain complete
arguments and dependency roles. The finite classifier in evidence/clocks.py
is part of L1546's proof; evidence/carry.py is the complete finite
certificate for L1548. The other finite checks support, rather than
replace, their all-parameter arguments.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/adjacent_pair_trace/arithmetic_correction/profile_descent/evidence/main.py
```

Python's standard library and the repository Checker harness suffice.
The default command runs the entire declared domain with exact integers
and rational numbers, one thread, normally under a minute. It recomputes
448 guarded histories, six complete clock censuses and all equality
identities, the noncontracting bounded-offset witness, all 28927 possible
better-clock sources for the carry witness, all 23 independent filter
phases, and the specified controls. The five named check groups must all
pass, including under python -O. No cached output is read. Optional
evidence/output/result.json is disposable and ignored.

The hypothetical divergent orbit is used only in the written conditional
operations. Finite positive words, independent formal tapes and arithmetic
progressions never replace that hypothesis. The 3x-1 and 5x+1 controls
are stated in the proofs, at each operation's actual scope.
