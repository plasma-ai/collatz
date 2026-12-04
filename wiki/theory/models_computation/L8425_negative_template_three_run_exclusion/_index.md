---
name: theory/models_computation/L8425_negative_template_three_run_exclusion
desc: "Integer pivots at negative unit templates and an effective logarithm bound exclude every positive nonterminal cycle with at most three template runs separated by zero runs."
tags: []
sources: []
id: L8425
statement: "Let T(n)=n/2 for even integers and T(n)=(3n+1)/2 for odd integers. Let P1,...,Pr, with 1<=r<=3, be finite prefixes, possibly empty, of periodic parity words read from arbitrary phases of the negative T-cycles through -1, -5 and -17. Let b1,...,br be nonnegative integers. Every positive integer T-cycle admitting the nonempty cyclic parity word P1 0^b1 ... Pr 0^br is the terminal cycle {1,2}; repeated presentations are allowed."
status: proved
tier: 0
depends_on: [L328]
created: 2026-10-28T02:32:17Z
updated: 2026-10-28T02:32:17Z
---

# theory/models_computation/L8425_negative_template_three_run_exclusion

[[theory/models_computation/_index|..]]

[[theory/models_computation/L8425_negative_template_three_run_exclusion/_proof|_proof]]: Native template divisibility, a uniform three-run tail, exact power-gap reduction, and complete integer-cycle remainder.

[[theory/models_computation/L8425_negative_template_three_run_exclusion/evidence/_index|evidence/]]: Exact phase-prefix generation, power-gap bounds, complete one-to-three-run integer remainders, and native control checks.

***

The templates may change at each run, and a run may wind around its
negative cycle arbitrarily many times. The conclusion concerns ordinary
positive integers and the literal unit offset. It does not assert that
every hypothetical integer cycle has at most three such runs.

The [proof](_proof.md) uses the actual source's divisibility
2^L dividing x-v at a matched negative phase v. The resulting positive
integer pivot forces an exponentially small full-period power gap.
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the effective lower bound for that gap]],
with its stated dependence on Rhin's published Proposition. A finite
exact reduction and exhaustive remainder leave only terminal repeats.
No external period floor is used.

**Standing.** Author-recorded, tier 0. The written reduction and exact
enumeration have author checks, not independent verification. The
imported logarithm theorem is consumed through L328 at its recorded
published-source scope; its proof is not reconstructed here.

**How to verify.** Read the normalization, integer-pivot, tail, and
finite-remainder arguments, then run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L8425_negative_template_three_run_exclusion/evidence/main.py
```

The entry point uses exact integer and rational arithmetic, takes less
than a minute, and has the same mathematical checks under `python -O`.
It reconstructs the complete finite remainder and all native controls.

## Roadmap

The stated family is closed, conditional only on the published input
consumed by L328. The
[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/template_pivots|template-pivot argument]]
retains the exact recurrence for arbitrary connectors and the unresolved
passage to an unbounded number of runs. Neither source coverage nor a
whole cycle-exclusion proof is claimed.
