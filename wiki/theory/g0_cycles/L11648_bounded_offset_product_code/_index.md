---
name: theory/g0_cycles/L11648_bounded_offset_product_code
desc: "Equal-clock product codes with even offsets bounded by 32 cannot encode a nontrivial ordinary cycle."
tags: []
sources: []
id: L11648
statement: |
  Let T(x)=oddpart(3x+1) on positive odd integers. Suppose nonempty finite cyclic sequences x_j,z_j,a_j,b_j of positive odd integers and even integers c_j, with |c_j|<=32, satisfy z_j=T(x_j), x_(j+1)=T(z_j), a_(j+1)=T(a_j), b_(j+1)=T(b_j), and x_j=a_j b_j+c_j. Write e_j=v2(3x_j+1), f_j=v2(3z_j+1), u_j=v2(3a_j+1), v_j=v2(3b_j+1). If u_j+v_j=e_j+f_j at every cyclic row, then the source cycle is the ordinary fixed point: every x_j=z_j=1. No bound on the source height or on the length of the cyclic code is assumed.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T07:45:29Z
---

# theory/g0_cycles/L11648_bounded_offset_product_code

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11648_bounded_offset_product_code/_proof|_proof]]: Valuation and resonance reduction to a finite ordinary convergence input.

***

**Statement.** Let T(x)=oddpart(3x+1) on positive odd integers. Suppose nonempty finite cyclic sequences x_j,z_j,a_j,b_j of positive odd integers and even integers c_j, with |c_j|<=32, satisfy z_j=T(x_j), x_(j+1)=T(z_j), a_(j+1)=T(a_j), b_(j+1)=T(b_j), and x_j=a_j b_j+c_j. Write e_j=v2(3x_j+1), f_j=v2(3z_j+1), u_j=v2(3a_j+1), v_j=v2(3b_j+1). If u_j+v_j=e_j+f_j at every cyclic row, then the source cycle is the ordinary fixed point: every x_j=z_j=1. No bound on the source height or on the length of the cyclic code is assumed.

**Standing.** Author-recorded proof with a finite convergence input, tier 0.
Read [_proof.md](_proof.md). No independent review or Lean warrant is claimed.
Unordered factor closure is covered by doubling the code so that the
factors close in order; this changes no rank assertion because the theorem
makes no descent claim.

**Scope.** This excludes a stated code class, not a positive nontrivial
ordinary cycle without such a code. Source-relative unbounded offsets
and unequal clocks are outside its hypotheses.

**Verification.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/source_admission/evidence/main.py`.
It recomputes the finite input that every odd start through 16639 reaches
1, plus the exact offset arithmetic and literal extremal rows.

The [[research/g0_cycles/nonaffine_words/source_admission/product_graph|source-relative product graph]]
removes the obstructed hypotheses and identifies its still-open closed-state
and original-period requirements. The
[[theory/g0_cycles/_index|cycle chapter]] provides the target setting only.

## Roadmap

The stated code obstruction is complete at author standing. Uniform
coverage by any repaired code remains open in the linked research.
