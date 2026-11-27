---
name: theory/g0_cycles/L2493_small_pencil_coefficient_supplier
desc: >-
  L2493: dyadic normalization does not force a small nonleading coefficient in the consecutive pencils.
tags: []
sources: []
id: L2493
statement: >-
  For every primitive positive-label unit source with all values
  greater than one, one of the nonzero nonleading coefficients of the
  two pencils T0,T1 of L2486, specialized to a=3, A=2^E and P=P_0
  from L2487, has odd part strictly smaller than D=2^E-3^K.
status: refuted
tier: 0
depends_on: [L2486, L2487]
created: 2026-10-27T12:01:00Z
updated: 2026-10-27T12:01:00Z
---

# theory/g0_cycles/L2493_small_pencil_coefficient_supplier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2493_small_pencil_coefficient_supplier/_refutation|_refutation]]: Argument for L2493, with its hypotheses and limitations explicit.

***

The [refutation](_refutation.md) uses the exact unit normalization
of an offset-five seventeen-cycle. **Standing:** author-recorded
refutation, tier 0. Its minimum exceeds three as well as one.

**Dependency roles.** [[theory/g0_cycles/L2486_consecutive_norm_pencil_content/_index|L2486]] defines the two pencils and
[[theory/g0_cycles/L2487_cyclic_added_norm_consumer/_index|L2487]] defines the actual prefix polynomial. The full coefficient
lists are recomputed exactly, with extra interpolation checks.

## Roadmap

The proposed individual-coefficient supplier is refuted. A bounded
matching-dependent combination would need an additional size theorem;
unrestricted coefficient Bezout only recomputes the source gcd.

**Evidence.** Exact witnesses and finite countertests are checked by
`uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/cyclic_norms/evidence/main.py`
from the repository root. The [[research/g0_cycles/shared_integer_values/cyclic_norms/evidence/_index|evidence contract]]
states the finite scope; the computation does not prove a uniform exclusion.
