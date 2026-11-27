---
name: theory/g0_cycles/L2488_foreign_factor_cover_restrictions
desc: >-
  L2488: cyclic foreign factors have spaced zero phases, and two minimal cover patterns are impossible.
tags: []
sources: []
id: L2488
statement: >-
  Use the positive word and polynomials of L2487, and let p be a
  prime other than two or three. For a monic irreducible factor f of F1
  modulo p with f!=X-3 and degree d, let Z_f={j:f divides P_j modulo p}.
  Successive elements of nonempty Z_f have cyclic gaps at least d+1,
  so |Z_f|<=floor(K/(d+1)). If p divides C_cyc but does not divide
  gcd(D,P_0(3)), the active foreign factors cover every phase. When E<2K,
  no family of at most two foreign factors covers every phase, and no
  family of three irreducible quadratic foreign factors covers every phase.
status: proved
tier: 0
depends_on: [L2487]
created: 2026-10-27T12:01:00Z
updated: 2026-10-27T12:01:00Z
---

# theory/g0_cycles/L2488_foreign_factor_cover_restrictions

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2488_foreign_factor_cover_restrictions/_proof|_proof]]: Argument for L2488, with its hypotheses and limitations explicit.

***

The [proof](_proof.md) uses exact return polynomials and positive
labels. **Standing:** author-recorded, tier 0.

**Dependency role.** [[theory/g0_cycles/L2487_cyclic_added_norm_consumer/_index|L2487]] supplies the actual cyclic polynomial
transport. The finite checks factor F1 completely over each selected
finite field, so they include roots in extension fields.

These restrictions concern unwanted factors. They do not eliminate
true closure cancellation g=D, even if every foreign cover were excluded.
The boundary word (1,3), with E=2K, has a two-factor cover at p=7.

## Roadmap

The spacing and the stated cover exclusions are proved. Larger mixed
degree covers and their valuations remain part of the open arithmetic
estimate in [[theory/g0_cycles/L2490_strict_cyclic_norm_supplier/_index|L2490]], not a substitute for that estimate.

**Evidence.** Exact witnesses and finite countertests are checked by
`uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/cyclic_norms/evidence/main.py`
from the repository root. The [[research/g0_cycles/shared_integer_values/cyclic_norms/evidence/_index|evidence contract]]
states the finite scope; the computation does not prove a uniform exclusion.
