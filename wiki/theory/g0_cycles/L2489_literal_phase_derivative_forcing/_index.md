---
name: theory/g0_cycles/L2489_literal_phase_derivative_forcing
desc: >-
  L2489: literal unit forcing prevents every phase derivative from vanishing at a ramified closure prime.
tags: []
sources: []
id: L2489
statement: >-
  Use L2487's positive word and phase polynomials. If p is a prime
  other than two or three with p dividing D, P_0(3) and K+1, then
  2^e_j P'_(j+1)(3)=3P'_j(3)+3^(K-1) modulo p for every j.
  In particular at least one P_j has a simple zero at three modulo p.
  For physical offset c the last forcing term is c*3^(K-1).
status: proved
tier: 0
depends_on: [L2487]
created: 2026-10-27T12:01:00Z
updated: 2026-10-27T12:01:00Z
---

# theory/g0_cycles/L2489_literal_phase_derivative_forcing

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2489_literal_phase_derivative_forcing/_proof|_proof]]: Argument for L2489, with its hypotheses and limitations explicit.

***

The [proof](_proof.md) retains the literal forcing term at every
phase. **Standing:** author-recorded, tier 0.

**Dependency role.** [[theory/g0_cycles/L2487_cyclic_added_norm_consumer/_index|L2487]] supplies the differentiable polynomial
identity and propagation of P_j(3)=0. The
[[research/g0_cycles/shared_integer_values/cyclic_norms/failed_variants|nineteen-state example]] shows why a simple
phase need not remove all excess valuation. Its offset-125 clearing
makes every physical derivative vanish modulo five.

## Roadmap

The nonvanishing constraint is proved. Controlling other residue roots
and cancellation between equal-valuation terms remains open; this lemma
alone does not prove [[theory/g0_cycles/L2490_strict_cyclic_norm_supplier/_index|L2490]].

**Evidence.** Exact witnesses and finite countertests are checked by
`uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/cyclic_norms/evidence/main.py`
from the repository root. The [[research/g0_cycles/shared_integer_values/cyclic_norms/evidence/_index|evidence contract]]
states the finite scope; the computation does not prove a uniform exclusion.
