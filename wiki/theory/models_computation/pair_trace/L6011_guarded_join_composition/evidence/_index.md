---
name: theory/models_computation/pair_trace/L6011_guarded_join_composition/evidence
desc: "Complete finite source pools certify long first gains and losing branches; exact words test guarded composition and fractional-carry repairs."
tags: []
sources: []
created: 2026-10-26T14:00:00Z
updated: 2026-10-26T14:13:10Z
---

# theory/models_computation/pair_trace/L6011_guarded_join_composition/evidence

[[theory/models_computation/pair_trace/L6011_guarded_join_composition/_index|..]]

[[theory/models_computation/pair_trace/L6011_guarded_join_composition/evidence/main.py|main.py]]: ...

***

From the repository root run:

~~~sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6011_guarded_join_composition/evidence/main.py
~~~

Both modes perform all checks, normally below one minute. Dependencies
are the standard library and the repository tools harness. Arithmetic
is integer or rational. Inputs resolve relative to the entry point;
there are no output files. Any exhausted orbit or search cap fails,
including under Python optimization.

The [exact inputs](assets/_index.md) hold the complete improving-source
lists for the first edges from 81 and 511, the two displayed affine
carry profiles, and the losing-branch inverse maxima. These are
witnesses selected to test long unequal-count joins, not a random
sample or a density estimate. The checker recomputes their trajectories
and all stated maxima from the mathematical definitions.

## Why the finite pools cover all inverse lengths

At a positive endpoint x, every source y with clock c satisfies
cy<=x, since the affine carry is nonnegative. Thus a gain over 3/2
at 122 or 767 can only come from sources through 81 or 511,
respectively. The program completes every orbit in those pools and
checks that each reaches 1. The eventual trivial cycle does not
contain these endpoints. This certifies the whole improvement lists,
without an inverse-depth bound. The same argument with c>=1 gives
complete inverse maxima at 769 and 1363 by checking all positive
sources up to the endpoint. All candidate orbits must actually close;
the 10,000-step guard is a failure condition, not a stopping premise.

The 27 prefix is checked against completed sources through 29,
using physical height below 30 through time 58. It remains tight
across all inverse lengths, then has the strict gain at time 59.

## Additional checked clauses and limits

The program replays the two arithmetic families, the full added
conductor in the 81-to-27 composition, four admissible repetitions
of each affine family with actual word checks, the twofold height
bounds, and the numerator-one halving exception. It checks the exact
39-symbol witness and its failure to compose with itself twice.

The fractional-carry checks locate the first fractional and negative
carry in both long witnesses, certify the two entire losing branches,
and test a negative-carry state whose only future inverses double.
The search allowing skipped eligible odd inverses fully exhausts
budgets below four for 81 and below three for 511, then produces
the retained witnesses at those budgets. Repeated-state dominance
and terminal multiples of three are used; exhausting a 200,000-state
cap would fail. No universal policy budget is asserted.

Other checks cover the all-odd source-zero implication through inverse
length 14, four positive CRT lifts, the count-versus-length example,
source 27's full-conductor lifts, 2400 run-sibling identities, and
the dead-side identity on a small complete pool. The source-zero and
valuation arguments at arbitrary lengths require their written proofs.
The 3x-1 positive fixed-point cycle and the 5x+1 positive cycle are
retained controls. No unbounded choice theorem or convergence result
is certified by these finite checks.
