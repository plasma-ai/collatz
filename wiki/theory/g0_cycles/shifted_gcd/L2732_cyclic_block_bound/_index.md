---
name: theory/g0_cycles/shifted_gcd/L2732_cyclic_block_bound
title: "L2732: Cyclic run and block bounds"
desc: "L2732: Cyclic run and block bounds."
tags: []
sources: []
id: L2732
statement: "For a positive rational unit cycle with the notation of L2731, let rho=G/(2q), alpha=log_2(3), lambda=E-K alpha>0 and F=2^E/D. Split the word into m blocks 1^(a_i-1),(1+b_i), a_i,b_i>=1. Then rho < m F 2^(-K/(sum_(j=0)^(m-1) alpha^j)) <= m F 2^(-K/C_m), where C_m=sum_(j=0)^(m-1)(8/5)^j. If E/K<2, rotate to a maximum of S_j-jE/K and let L be the initial run of ones; then L>=H, m<K/H, U_0=2^L c for a positive odd integer c, and rho c < m F 2^(-L-1)."
status: proved
tier: 0
lean: Collatz.L2732.claim
depends_on: [L2731]
created: 2026-10-27T10:24:13Z
updated: 2026-11-25T01:24:40Z
---

# L2732: Cyclic run and block bounds

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L2732_cyclic_block_bound/_proof|_proof]]: Author-recorded argument for L2732, with its hypotheses and limitations.

***

[[theory/g0_cycles/shifted_gcd/L2731_cyclic_denominator/_index|L2731 supplies the common integer phase lattice and its closing equation]]. The [proof](_proof.md) uses the full cyclic inverse, rather than contraction of a permitted prefix. The geometric growth of C_m is the exact loss when the number of blocks grows.

**Standing.** Author-recorded, tier 0. The declaration named in the `lean:` field,
`Collatz.L2732.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide). The Lean
proof uses L2731. No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, so the tier stays as recorded.

**How to verify.** Read the argument on this card and its companion page, where present. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|the shared exact evidence]] states the exact finite checks and their single command; those checks do not prove an open uniform assertion.

## Roadmap

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/_index|the shifted-gcd research sketch]] records the remaining global obligation and the tested repairs. The stated result is complete at author standing; it does not settle the global target.
