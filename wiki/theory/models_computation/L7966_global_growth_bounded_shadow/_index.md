---
name: theory/models_computation/L7966_global_growth_bounded_shadow
desc: |
  L7966: Global exponential pure growth does not imply a bounded real shadow error.
tags: []
sources: []
id: L7966
statement: |
  For every infinite binary word b_0,b_1,..., put K_n=sum_{j<n}b_j
  and P_n=3^K_n/2^n. If P_n>=2^(n/10) for all n>=0, then the
  convergent real shadow error epsilon_n=(P_n/3) sum_{j>=n}(b_j/P_j)
  is bounded uniformly in n.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T21:14:19Z
updated: 2026-10-27T21:14:19Z
---

# theory/models_computation/L7966_global_growth_bounded_shadow

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7966_global_growth_bounded_shadow/_refutation|_refutation]]: A symbolic all-prefix exponential-growth word whose exact real shadow errors are unbounded.

***

**Standing.** Refuted at author standing, tier 0, by an explicit infinite
symbolic word. No independent or formal verification is claimed.

The [refutation](_refutation.md) uses the concatenation
1^(4j) 0 1 0^j for j=1,2,... . It has the stated growth at every
prefix but unbounded error even at starts of odd runs. This is a
statement about symbolic words. It is not a divergent positive-integer
Collatz orbit, nor a refutation of FAST.

**How to verify.** The proof gives the infinite construction. Run
`uv run --no-sync python wiki/research/record_depth_duality/evidence/main.py`
from the repository root for exact identities on finite native prefixes
for both signs at three and plus-five. Each finite realization may have
its own starting integer.

## Roadmap

The symbolic implication is refuted. The
[[research/record_depth_duality/fast|FAST argument]] still needs a
fixed-source arithmetic input or justified uniform future expansion.
