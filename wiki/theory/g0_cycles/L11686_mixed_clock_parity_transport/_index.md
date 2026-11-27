---
name: theory/g0_cycles/L11686_mixed_clock_parity_transport
desc: "A mixed outgoing clock gives nonvanishing even trinomials and exact odd-coefficient transport with the full clock price."
tags: []
sources: []
id: L11686
statement: |
  For the positive word numerators of L11683, suppose a_i=1 and a_j>=2 and let k be arbitrary. Then N=C_i+C_j-2C_k has v2(N)=1. Moreover 3N/2=C_(i+1)+2^(a_j-1)C_(j+1)-2^a_k C_(k+1) is odd and has the same core6 as N. The displayed term magnitudes sum to 1+2^(a_j-1)+2^a_k, bounding the collected coefficient norm even when phase indices repeat, and the full divisor is preserved.
status: proved
tier: 0
depends_on: [L11683]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T08:04:40Z
---

# theory/g0_cycles/L11686_mixed_clock_parity_transport

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11686_mixed_clock_parity_transport/_proof|_proof]]: A mixed outgoing clock gives nonvanishing even trinomials and exact odd-coefficient transport with the full clock price.

***

**Statement.** For the positive word numerators of L11683, suppose a_i=1 and a_j>=2 and let k be arbitrary. Then N=C_i+C_j-2C_k has v2(N)=1. Moreover 3N/2=C_(i+1)+2^(a_j-1)C_(j+1)-2^a_k C_(k+1) is odd and has the same core6 as N. The displayed term magnitudes sum to 1+2^(a_j-1)+2^a_k, bounding the collected coefficient norm even when phase indices repeat, and the full divisor is preserved.

**Standing.** Author-recorded proof, tier 0. No independent review or Lean warrant is claimed.

The [proof](_proof.md) retains the full divisor and states where ordinary integrality enters.

**Evidence.** Run `uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/phase_certificates/evidence/main.py`. The [[research/g0_cycles/nonaffine_words/phase_certificates/evidence/_index|exact replay]] states its finite coverage and dependencies.

## Roadmap

The stated result has no remaining obligation at its author standing. The [[research/g0_cycles/nonaffine_words/phase_certificates/_index|whole-source sketch]] retains the open ordinary-source size and literal-descent requirements.

**Dependency roles.** [[theory/g0_cycles/L11683_odd_phase_admission_ideal/_index|L11683 supplies the full-divisor odd-combination consumer]].
