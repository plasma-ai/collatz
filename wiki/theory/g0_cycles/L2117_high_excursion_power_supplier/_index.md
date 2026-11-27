---
name: theory/g0_cycles/L2117_high_excursion_power_supplier
desc: "L2117: a compressed primitive rational excursion has integer U, minimum above 3^140 and spread above 1+N^9, but no fourth power containing A."
tags: []
sources: []
id: L2117
statement: |
  Use A(Y)=(531441Y+607537)/131072, B(Y)=(59049Y+70025)/65536,
  their literal paired paths, and W=(6487Y-70025)/288. Suppose a
  primitive positive rational source arises from an odd-length closed
  macro word of length N, has ordinary normalized half differences U
  and nonconstant absolute half height, and satisfies min W>3^140 and
  max W/min W>1+N^9 at its macro boundaries. Then a cyclic factor of
  length at most N is R^4 for a nonempty macro word R containing A.
status: refuted
tier: 0
depends_on: []
created: 2026-10-26T15:56:48Z
updated: 2026-10-26T15:56:48Z
---

# theory/g0_cycles/L2117_high_excursion_power_supplier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2117_high_excursion_power_supplier/_refutation|_refutation]]: Two cube-free run prefixes give a large primitive rational excursion without fourth powers; compressed arithmetic certifies its minimum, spread and missing integrality.

[[theory/g0_cycles/L2117_high_excursion_power_supplier/evidence/_index|evidence/]]: Compressed exact drift, minimum, spread, prime-denominator and separated-context certificates, with finite cube and fourth-power controls.

***

The [refutation](_refutation.md) gives a compressed word of the same
near-critical counts used in L2114. Its expanding and contracting parts
use separate Thue-Morse run alphabets, with one distinct delimiter.
Its source is primitive and has ordinary U, but its unit sum coordinate
is nonordinary: modulo seven, its centered conductor is zero and its
centered numerator is two.

This refutes a long-power supplier from rational closure, U, a large
minimum and a large excursion. It does not refute that supplier on
ordinary unit sources, nor the original half-cell selector. B itself
still occurs to powers up to seventeen, and powers of words containing
A with exponent two or three are not excluded.

The absence of a long power does not defeat every reduction. The same
word contains two separated equal blocks of physical weight exceeding
one fiftieth of its total. Thus
[[theory/g0_cycles/L2116_macro_context_rigidity/_index|L2116 conditionally excludes ordinary closure of this non-power example by its separated contexts]].
The modulo-seven certificate proves this particular source is nonordinary
without that external premise.

**Standing.** Author-recorded refutation, tier 0. The construction,
inequalities and binary-word argument are explicit; no independent review
or Lean verification is asserted.

**How to verify.** Read the refutation and run
`uv run --no-sync python -O wiki/theory/g0_cycles/L2117_high_excursion_power_supplier/evidence/main.py`.
The input integers are retained in its assets. The enormous word is never
expanded: modular affine products take a number of steps proportional to
the binary length of the two prefix lengths.

## Roadmap

The rational long-power implication is refuted. A new supplier must use
ordinary unit closure or find reductions beyond long consecutive powers.
The [excursion reduction analysis](../../../research/g0_cycles/coupled_height_excursions/excursion_reductions.md)
states the remaining large-spread, short-context case.
