---
name: theory/g0_cycles/L2370_harmonic_mass_event_charge
desc: "A complete-source lower charge at an eligible reversal, without an upper bound after actual conductor cancellation."
tags: []
sources: []
id: L2370
statement: |
  For a positive rational paired source in the multiplier-three
  conventions of L2368, put B=2^H, u_i=S_i/[f(B+1)],
  w_i=W_i/[f(B-1)], Q=2^a/3^t>1, and L=sum_i 1/u_i over one
  normalized half word. Then u_i*L>6(B-1)*abs(w_i)/(B+1) at every
  phase. If w_i<0 and an eligible reversal of exponent ell>H has
  3*w_(i+1)>=1, then
  u_i*L>2(B-1)(2^ell-3)/(3(B+1))
  >=2(B-1)(2^(H+1)-3)/(3(B+1)).
  This is a necessary lower bound; no uniform upper bound is asserted.
status: proved
tier: 0
depends_on: ["L2368"]
created: 2026-10-27T20:45:00Z
updated: 2026-10-27T20:57:03Z
---

# theory/g0_cycles/L2370_harmonic_mass_event_charge

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2370_harmonic_mass_event_charge/_proof|_proof]]: Exact argument and scope for L2370.

***

The charge retains the complete ordinary sum identity. It holds for positive
rational sources too, so it does not use the actual cancellation needed by
the primitive-sum branch. A large primitive rational control defeats an
upper bound based only on positive phase size and coarse gcd guards.

**Dependency roles.** [[theory/g0_cycles/L2368_contextual_numerator_rigidity/_index|L2368 defines the paired word and its complete signed and unsigned numerators]].


**Standing.** Author-recorded, tier 0. No independent verification or solution
of E_min is asserted.

**How to verify.** Run
`uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/evidence/main.py`.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/evidence/_index|The evidence contract separates reconstructed finite inputs from the written uniform arguments]].

## Roadmap

The stated result has no remaining mathematical obligation. Its extension to
arbitrary actual-height sources is not proved.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/_index|The complete-source sketch identifies the missing uniform supplier and primitive-sum obligation]].
