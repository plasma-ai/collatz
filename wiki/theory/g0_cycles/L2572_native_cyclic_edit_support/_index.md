---
name: theory/g0_cycles/L2572_native_cyclic_edit_support
desc: "Ordinary grid spacing bounds shared parity blocks and forces a necessary support for a changed periodic word."
tags: []
sources: []
id: L2572
statement: |
  Let two distinct aligned literal mx+b periodic binary words have the same length A and weight K, where m and b are odd, and let all their phases lie on (1/q)Z for odd q. If B>=1 is the range of their combined phases after multiplication by q and L=floor(log2 B), their Hamming distance h satisfies h>=ceil(A/(L+1)); equal weights allow rounding the bound up to an even integer. On a positive cell with odd m>=3, the common shortcut maximum is at most b*2^(A-K)*(m^K-2^K)/((m-2)*(2^A-m^K)), so its q-scaled integer floor minus one supplies a source-computable range bound. The bound is necessary, not a target-existence assertion.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T08:09:20Z
---

# theory/g0_cycles/L2572_native_cyclic_edit_support

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2572_native_cyclic_edit_support/_proof|_proof]]: Ordinary grid spacing bounds shared parity blocks and forces a necessary support for a changed periodic word.

***

**Standing.** Author-recorded, tier 0.  No independent verification or promotion is asserted.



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
