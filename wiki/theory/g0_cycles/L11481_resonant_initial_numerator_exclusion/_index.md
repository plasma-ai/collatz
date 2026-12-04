---
name: theory/g0_cycles/L11481_resonant_initial_numerator_exclusion
desc: "An exact initial-numerator obstruction excludes the resonant BOD barycenter identity."
tags: []
sources: []
id: L11481
statement: "Let W be a nonempty word over {1,3}, of length B, with at most one 3 in each phase-zero block of four letters. Put S_i=sum(W[:i]), z_i=T_(W[:i])(0), T_e(x)=(3x+1)/2^e. Let 0<=A<B and assume |(B-A)log2(3)-(S_B-S_A)-18|<101/100. Let g be a nonempty word over {1,3}, G=sum(g), such that 13g is admissible in some four-letter block phase. On the odd binary cylinder with literal word 13g, form Y=(25/6)(X+1)-1; assume every exponent forced by its residue modulo 2^(G+4) belongs to {1,3} and the entire forced prefix is admissible in a common block phase. Then (2^18*z_B-z_A)/(2^18-1) != T_g(-1/4)."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T03:06:16Z
updated: 2026-12-04T04:12:38Z
---

# theory/g0_cycles/L11481_resonant_initial_numerator_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11481_resonant_initial_numerator_exclusion/_proof|_proof]]: Full argument, finite obligations and verification scope for the resonant numerator exclusion.

***

Let W be a nonempty word over {1,3}, of length B, with at most one 3 in each phase-zero block of four letters. Put S_i=sum(W[:i]), z_i=T_(W[:i])(0), T_e(x)=(3x+1)/2^e. Let 0<=A<B and assume |(B-A)log2(3)-(S_B-S_A)-18|<101/100. Let g be a nonempty word over {1,3}, G=sum(g), such that 13g is admissible in some four-letter block phase. On the odd binary cylinder with literal word 13g, form Y=(25/6)(X+1)-1; assume every exponent forced by its residue modulo 2^(G+4) belongs to {1,3} and the entire forced prefix is admissible in a common block phase. Then (2^18*z_B-z_A)/(2^18-1) != T_g(-1/4).

Standing: author-recorded, tier 0. This is a finite-word implication with
explicit literal-cylinder and source-phase hypotheses, not a theorem
excluding positive integer cycles. No external theorem or independent
verification is claimed.

The proof uses eleven rejecting local prefixes and five initial residues
modulo 256. The complete lower-prefix numerator is retained. A successful
finite checker verifies these local obligations; it does not establish
the surrounding carrier or source hypotheses.

[[theory/g0_cycles/L11481_resonant_initial_numerator_exclusion/_proof|The proof record]]
holds the full derivation and names its application. From the repository root, run

    uv run --no-sync python wiki/research/g0_cycles/dyadic_hole_lifting/actual_transport/cluster_residuals/mixed_words/evidence/main.py

**Area and role.** [[theory/g0_cycles/_index|The cycle chapter]] frames
the target. The [[research/g0_cycles/dyadic_hole_lifting/actual_transport/cluster_residuals/mixed_words/_index|mixed-word reduction]]
uses this implication only for its resonant genuine H/L case, retaining
actual units and enough separation to supply the literal precision.

## Roadmap

The stated word implication is closed at author standing. [[theory/g0_cycles/L11482_conditional_long_mixed_word_exclusion/_index|L11482]]
provides the separate long H-word exclusion conditionally on its Matveev
statement premise. Other support patterns, aligned forms, source interfaces
and the integral full-return supplier remain open in the linked reduction.
