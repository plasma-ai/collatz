---
name: theory/g0_cycles/L2570_native_parity_exchange_barrier
desc: "The full native modulus bounds single exchanges and burst edits; a qualified logarithmic bound excludes ordinary single exchanges."
tags: []
sources: []
id: L2570
statement: |
  For odd m>=3 and nonzero odd b, fix binary counts A,K and a target grid (1/q0)Z, and put D=2^A-m^K and R=abs(D)/gcd(abs(D),abs(b)*q0). If two distinct admitted periodic words of these counts differ by exchanging one zero and one one, then R is at most (m^floor(A/2)-2^floor(A/2))/(m-2). If instead their difference is confined to an arc of length ell and common arc weight k, then R is at most (2^(ell-k)-1)(m^k-2^k)/(m-2). Under the published logarithmic-measure input carried by L328, a nontrivial positive ordinary unit-forcing 3x+1 periodic word has no distinct ordinary word of the same counts obtainable by one zero-one exchange, at any distance. This excludes that local move, not simultaneous exchanges or the source cycle itself.
status: proved
tier: 0
depends_on: ["L328"]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T08:09:20Z
---

# theory/g0_cycles/L2570_native_parity_exchange_barrier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2570_native_parity_exchange_barrier/_proof|_proof]]: The full native modulus bounds single exchanges and burst edits; a qualified logarithmic bound excludes ordinary single exchanges.

***

**Standing.** Author-recorded, tier 0. The ordinary corollary inherits L328's published-source qualification; the elementary native thresholds are unconditional. No independent verification or promotion is asserted.

**Dependency role.** [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] supplies only the qualified effective logarithmic gap used in the ordinary corollary; the two elementary native thresholds do not require it.

The [proof](_proof.md) gives the hypotheses, derivation and limits. The
[[research/g0_cycles/higher_support_literal_descent/source_surgery/_index|source-surgery sketch]] uses this result at its stated scope;
ordinary-source nonemptiness remains open.

**Verification.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_surgery/evidence/main.py`.
The [[research/g0_cycles/higher_support_literal_descent/source_surgery/evidence/_index|evidence index]] specifies exact inputs and finite coverage.
The executable checks supplement the written argument; they do not certify the universal supplier.

## Roadmap

The stated result has no open mathematical clause. Extending it to a uniform
ordinary-source descent requires the separate supplier in the linked sketch.
