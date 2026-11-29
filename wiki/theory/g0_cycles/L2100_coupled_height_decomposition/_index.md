---
name: theory/g0_cycles/L2100_coupled_height_decomposition
desc: "Periodic and antiperiodic decompositions of both normalized half coordinates using two positive exponent words."
tags: []
sources: []
id: L2100
statement: |
  Let w be a positive exponent word of length 2t and total 2a, with
  D=2^a-3^t>0 and M=2^a+3^t. Let x be its rational literal +1 cycle,
  h_i=sum_(j=0)^(t-1) w_(i+j)-a, H_i=|h_i|, m_i=min(h_i,0),
  S_i=2^(-m_i)(x_i+2^h_i x_(i+t)), U_i=2^(-m_i)(x_i-2^h_i x_(i+t)),
  alpha_i=w_i+m_(i+1)-m_i, and beta_i=alpha_i+H_(i+1)-H_i.
  Both alpha and beta are positive t-periodic words of total a.
  Choose s_i=sign(h_i) at nonzero heights and any antiperiodic signs at zero.
  For g=alpha,beta, let z^g be the unique t-periodic solution with forcing 1,
  and y^g the unique antiperiodic solution with forcing s_i.
  Then S_i=z^alpha_i+2^H_i z^beta_i and
  U_i=y^alpha_i-2^H_i y^beta_i. In particular,
  D S_0=rho(alpha)+2^H_0 rho(beta) and
  M U_0=-rho_s(alpha)+2^H_0 rho_s(beta).
  These identities do not require integrality of the rational source.
status: proved
tier: 0
lean: Collatz.L2100.claim
depends_on: []
created: 2026-10-26T06:48:30Z
updated: 2026-11-24T18:27:42Z
---

# theory/g0_cycles/L2100_coupled_height_decomposition

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2100_coupled_height_decomposition/_proof|_proof]]: Periodic and antiperiodic decompositions of both normalized half coordinates using two positive exponent words. Argument and limits.

[[theory/g0_cycles/L2100_coupled_height_decomposition/evidence/_index|evidence/]]: Exact finite checks and scope for L2100.

***

The [proof](_proof.md) gives the exact hypotheses and scope.
The [[research/g0_cycles/coupled_height_excursions/_index|coupled excursion argument]] uses this result at its indicated link.

**Standing.** Author-recorded, tier 0. The declaration named in the
`lean:` field, `Collatz.L2100.claim`, exists in the Lean corpus and passes the
axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, and the tier stays as
recorded. No independent verification is claimed.

**Evidence.** From the repository root run
`uv run --no-sync python wiki/theory/g0_cycles/L2100_coupled_height_decomposition/evidence/main.py`.
The [evidence specification](evidence/_index.md) separates finite checks from the mathematical argument.

## Roadmap

The scoped statement has a complete author argument.
Selection and global closure of a shorter positive integer target remain open in the linked research argument.
