---
name: theory/g0_cycles/L2823_ordinary_transfer_isolation
desc: "An explicit logarithmic hypothesis and finite prefix exclude every two-position clock transfer on a hypothetical nontrivial ordinary cycle."
tags: []
sources: []
id: L2823
statement: |
  For a positive exponent word w of counts (K,A), put D=2^A-3^K>0
  and g=D/gcd(D,d), where d is a positive odd forcing admitting w.
  If g>2^(A-K)3^floor(K/2), no nonidentity same-count admitted word
  can differ from w only in a cyclic interval of at most floor(K/2)
  positions. If g/2^A >= (sqrt(3)/2)^K, no transfer of any h>=1 clock
  units from one exponent to another, retaining positive exponents,
  is admitted at forcing d. Assume additionally that every nontrivial
  ordinary positive cycle of minimum at least 33000 satisfies
  A ln 2-K ln 3 > exp[-13.3(0.46057+ln K)]. Under this explicit
  logarithmic hypothesis, both exclusions hold for every hypothetical
  nontrivial ordinary positive cycle. The exact finite prefix excludes
  K<1024 by following every odd start below 330750 to 1. The statement
  does not exclude changes of counts or arbitrary simultaneous edits
  at more than two distant positions.
status: proved
tier: 0
depends_on: [L2786]
created: 2026-10-28T23:34:10Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2823_ordinary_transfer_isolation

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2823_ordinary_transfer_isolation/_proof|_proof]]: An explicit logarithmic hypothesis and finite prefix exclude every two-position clock transfer on a hypothetical nontrivial ordinary cycle.

***

**Standing.** Author-recorded proof, tier 0. No independent examination
or Lean warrant is claimed. The ordinary corollary is conditional on the logarithmic estimate in the statement; the algebraic isolation criteria are unconditional.

The [[theory/g0_cycles/L2823_ordinary_transfer_isolation/_proof|proof gives the exact reduction and scope]].
The [[research/g0_cycles/nonaffine_words/source_constraints/evidence/_index|shared executable evidence checks its finite inputs and literal controls]].
The [[research/g0_cycles/nonaffine_words/source_constraints/_index|whole-source sketch keeps ordinary coverage open]].

## Roadmap

The stated algebraic isolation criteria and conditional ordinary corollary are closed at author standing (tier 0; no independent review or Lean formalization). Discharging unrestricted ordinary-source coverage in [[research/g0_cycles/nonaffine_words/source_constraints/_index|the whole-source sketch]] remains open.
