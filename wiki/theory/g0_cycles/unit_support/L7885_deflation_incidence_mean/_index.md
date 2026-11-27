---
name: theory/g0_cycles/unit_support/L7885_deflation_incidence_mean
desc: |
  First deflations preserve the balanced source mean on the coprime branch unless every source row has odd nonfundamental Pell index.
tags: []
sources: []
id: L7885
statement: |
  Let 3n_i+1=2^a_i*n_(i+1) be a nontrivial positive ordinary cycle
  of k distinct pairwise-coprime odd states, with A=sum a_i. Adjoin one
  deflation ratio per nonfundamental source row: its first square split for
  even Pell index and its fundamental reduction for odd index. If at least
  one source row is fundamental or has even index, the q added away-prime
  valuation columns are independent modulo the original span. The enlarged
  matrix has rank k+q-1 and kernel Q*(1,...,1,0,...,0). Every prime-balanced
  multiset of accepted integer weight-one products in the augmented generators
  has length kt and dyadic exponent total At for a positive integer t.
  If all k rows have odd nonfundamental index, the source support already
  has at least 2k+2 primes; no kernel conclusion for that case is asserted.
status: proved
tier: 0
depends_on: [L7884]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T23:06:53Z
---

# theory/g0_cycles/unit_support/L7885_deflation_incidence_mean

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7885_deflation_incidence_mean/_proof|_proof]]: Exact argument, boundary hypotheses and literal controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is
complete at its stated scope and has no independent verification warrant.
It does not prove a positive-cycle exclusion or a source-forced supply of
accepted rows.

**How to verify.** Read the proof and run the shared exact evidence from the
repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7884_signed_pell_deflation/evidence/main.py

The elementary identities and literal witnesses are unconditional. The
executable separately labels its complete support-closure computations as
conditional on L7856 section 3; that premise is not used in this proposition.

## Roadmap

The stated result is complete at author standing. Its application and the
remaining supplier are in
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/deflation_completion|the product and deflation analysis]].
[[theory/g0_cycles/unit_support/L7888_pell_index_junctions/_index|L7888 treats further all-odd first-layer cases]]
using valuation anchors and neighboring index primes; arbitrary mixed
indices, shared primes and later generations remain outside these results.

**Dependency roles.** [[theory/g0_cycles/unit_support/L7884_signed_pell_deflation/_index|L7884]] supplies the literal reductions and their lost-prime law.
