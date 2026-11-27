---
name: theory/g0_cycles/L2491_cyclic_norm_exact_gcd
desc: >-
  L2491: exact identification of the cyclic norm gcd with the source gcd is false above minimum one.
tags: []
sources: []
id: L2491
statement: >-
  For every primitive positive-label literal-unit source with D>0
  and all values greater than one, the certificate of L2487 satisfies
  C_cyc=gcd(D,P_0(3)).
status: refuted
tier: 0
depends_on: [L2487]
created: 2026-10-27T12:01:00Z
updated: 2026-10-27T12:01:00Z
---

# theory/g0_cycles/L2491_cyclic_norm_exact_gcd

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2491_cyclic_norm_exact_gcd/_refutation|_refutation]]: Argument for L2491, with its hypotheses and limitations explicit.

***

The [refutation](_refutation.md) supplies one primitive source
with an extra factor five in the cyclic gcd. **Standing:** author-recorded
refutation, tier 0. The source minimum is below three, so the example
does not refute an identity restricted to minimum at least three.

**Dependency role.** [[theory/g0_cycles/L2487_cyclic_added_norm_consumer/_index|L2487]] supplies the exact certificate being
compared, not an equality theorem.

## Roadmap

The stated equality is refuted. The strict estimate [[theory/g0_cycles/L2490_strict_cyclic_norm_supplier/_index|L2490]] remains
open; removing surplus prime powers is insufficient by itself to exclude
complete cancellation of the true denominator.

**Evidence.** Exact witnesses and finite countertests are checked by
`uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/cyclic_norms/evidence/main.py`
from the repository root. The [[research/g0_cycles/shared_integer_values/cyclic_norms/evidence/_index|evidence contract]]
states the finite scope; the computation does not prove a uniform exclusion.
