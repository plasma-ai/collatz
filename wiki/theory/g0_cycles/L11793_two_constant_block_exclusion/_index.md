---
name: theory/g0_cycles/L11793_two_constant_block_exclusion
desc: "L11793: Uniform exclusion of every mixed pair of constant-padding blocks."
id: L11793
statement: "For a nonnegative integer a put P_a(X)=[3^(a+4)(X+1)+2^(a+1)]/2^(a+8), and compose padding words in temporal order. For every 0<=a<=2, b>=3 and r,s>=1, the unique fixed point of the word a^r b^s, when positive, is not an integer. Consequently a closed ordinary unit return source all of whose canonical values are at least five cannot have at most two cyclic maximal constant-padding blocks, or a word obtained by repeating or rotating such a word. The proof consumes Rhin's published 1987 Proposition, display (7), with exponent 133/10 for heights at least two."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T05:11:14Z
updated: 2026-10-29T05:11:14Z
---

# theory/g0_cycles/L11793_two_constant_block_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11793_two_constant_block_exclusion/_proof|_proof]]: Repeated-block cancellation, logarithmic separation and an exhaustive finite remainder.

***

**Conventions.** The statement defines the canonical maps explicitly; exponents on words mean concatenation.
The [proof](_proof.md) gives the uniform tail and the complete finite reduction.
It consumes the [[../library/rhin_1987_pade_effective_measures/proposition|published logarithmic lower bound]], whose proof is not reproduced here.

**Area frame.** The [[theory/g0_cycles/_index|cycle chapter]] places this restricted source exclusion within the open integer-cycle problem.

**Standing.** Author-recorded, tier 0. No independent review or proof of L526 is claimed.

## How to verify

Read the proof and run the [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/source_restrictions/evidence/_index|exact constants and finite remainder replay]].
The finite check covers 188667 parameter tuples, including all 24911 with positive denominator; the proof excludes the infinite tail.

## Roadmap

The stated theorem is complete at author standing. The [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/source_restrictions/_index|arbitrary-switching supplier]] remains open: total exponent and cancellation size are not bounded by one chosen low-run length.
