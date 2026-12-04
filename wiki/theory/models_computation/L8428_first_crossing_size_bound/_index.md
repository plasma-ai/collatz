---
name: theory/models_computation/L8428_first_crossing_size_bound
desc: "An input-size bound at the first multiplier crossing, with a complete finite exclusion of nondecreasing ordinary paths through 970 odd steps."
tags: []
sources: []
id: L8428
statement: "For the shortcut 3x+1 map, suppose a positive ordinary integer x>1 has a first prefix W with multiplier 3^K/2^N<1. If K>=1 and the endpoint is at least x, then N=bit_length(3^K) and x<=floor(K*3^K/(3*(2^N-3^K))). Every such first crossing with K<=970 strictly lowers x, including the immediate even case K=0. No bound on K for arbitrary sources is asserted."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T04:10:00Z
updated: 2026-10-28T04:12:46Z
---

# theory/models_computation/L8428_first_crossing_size_bound

[[theory/models_computation/_index|..]]

[[theory/models_computation/L8428_first_crossing_size_bound/_proof|_proof]]: The first-crossing prefix inequalities bound the carry, reducing the range through 970 odd steps to a complete ordinary-input check.

[[theory/models_computation/L8428_first_crossing_size_bound/evidence/_index|evidence/]]: Exact input bounds through 970 odd steps and every odd ordinary first crossing through input 100,000, with native controls.

***

The [proof](_proof.md) bounds the affine carry using the defining
prefix inequalities of a first multiplier crossing. It uses no
template-count restriction or external logarithm estimate. Its
finite corollary combines exact power gaps with all odd ordinary
inputs from three through 100,000, recomputed by the
[evidence](evidence/_index.md).

For 1<=K<=970, the largest input bound is 99,729, attained at
K=306. At K=971 the bound is 330,587, outside that input check.
The result gives no upper bound on K for a hypothetical
nondecreasing first crossing and does not establish that every
ordinary orbit has a first crossing.

At the minimum of a hypothetical nonterminal integer cycle,
the first multiplier crossing exists within the period and cannot
descend. Thus that particular crossing must have at least 971 odd
steps. This is a finite consequence, not a cycle exclusion or a
claim of a new general period record.

**Standing.** Author-recorded, tier 0. The finite remainder is part
of the proof and is rerunnable; no independent examination is
claimed.

```sh
uv run --no-sync python wiki/theory/models_computation/L8428_first_crossing_size_bound/evidence/main.py
```

## Roadmap

No obligation remains for the stated finite range. A bound on K for
arbitrary sources is open in the
[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/source_selection/first_crossing|first-crossing analysis]].
