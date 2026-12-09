---
name: theory/g0_cycles/L2562_aligned_center_incidence_obstruction
desc: "Mixed adjacent exponent levels obstruct aligned arithmetic centers above an exact integer threshold."
tags: []
sources: []
id: L2562
statement: |
  Let positive odd integers satisfy 2^a_j*x_(j+1)=m*x_j+b, with odd m>=3 and odd b. For two successive arithmetic s-phase centers choose adjacent odd integer neighbors, with the convention that an exact odd center and its upper neighbor are both allowed. If the s source exponents use both u and u+1, u>=1, and every successor phase exceeds s*(m+4), no positive-exponent literal edge joins the two chosen neighbors. For the ordinary 3x+1 map, a hypothetical nontrivial source has minimum at least 29, so this obstruction applies to mixed adjacent-level windows of sizes three and four.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2562_aligned_center_incidence_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2562_aligned_center_incidence_obstruction/_proof|_proof]]: Mixed adjacent exponent levels obstruct aligned arithmetic centers above an exact integer threshold.

***

**Standing.** Author-recorded, tier 0. The [[theory/g0_cycles/L2562_aligned_center_incidence_obstruction/_proof|complete scoped argument]] and exact executable evidence support this claim; no independent review or promotion is asserted.

**Verification.** Run `uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_completion/evidence/main.py`. The universal implications have written proofs; the finite witnesses and stated ranges are recomputed from exact inputs.

**Role and remaining gap.** The [[research/g0_cycles/higher_support_literal_descent/source_completion/_index|source-completion sketch]] still needs a source-conditioned nontrivial ordinary target of lower original primitive rank. This claim does not supply that input.

## Roadmap

The stated aligned-center obstruction is closed at author standing (tier 0; no independent review or Lean formalization). Supplying a source-conditioned nontrivial ordinary target of lower original primitive rank in [[research/g0_cycles/higher_support_literal_descent/source_completion/_index|the source-completion sketch]] remains open.
