---
name: theory/g0_cycles/L721_clipped_fixed_word_partitions
desc: |
  Matching finite upper families and incompatible bases attain object and explicit-letter minima in the fixed DIP/BUDGET grammar.
tags: []
sources: []
id: L721
statement: |
  For the fixed L369 numerical cell, safe PINCH complement X_h,
  strict DIP/BUDGET tests and exact-word support grammar defined in
  _proof.md, let h be in {50,54,55}. Assume every x in X_h has a legal
  pointwise certificate within 3000 odd-to-odd blocks. Let n_*(x) be
  its first legal depth, b(x)=c_(n_*(x))(x)+1, breaking ties as DIP.
  Repeatedly choose a remaining point of largest b, remove all remaining
  points in its class modulo 2^b, and let I be the chosen points.
  Among complete disjoint clipped exact-word families covering X_h,
  the minimum orbit-object count is |I| and the minimum total number
  of explicitly stored valuation letters is sum_(x in I)n_*(x).
  One family attains both minima. On the retained h50 and h54 domains
  with 332 and 581384 candidates the respective minima are
  (153 objects, 6953 letters) and (27960 objects, 1362548 letters).
  At h55, with 3841302 candidates, the minima are 122317 objects and
  6045462 letters. Every complete fixed-word family there has at least
  86911 singleton orbit objects, maximum prefix depth at least 177,
  and maximum modulus exponent at least 261. The retained families
  attain both latter maxima; their singleton counts are 103896 and
  102337, with no singleton optimum asserted. These counts exclude
  the fixed PINCH part. No storage, runtime or other-grammar optimum
  is asserted. [map: odd-to-odd shortcut T]
status: proved
tier: 0
depends_on: [L369]
created: 2026-09-13T08:08:00Z
updated: 2026-09-13T13:21:26Z
---

# theory/g0_cycles/L721_clipped_fixed_word_partitions

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L721_clipped_fixed_word_partitions/_proof|_proof]]: Author proof of L721, with explicit definitions and premise scope.

[[theory/g0_cycles/L721_clipped_fixed_word_partitions/evidence/_index|evidence/]]: Default evidence entry for L721, forwarding to the retained complete checker and exact witnesses.

***

**Standing.** Author-recorded proof, tier 0. No independent whole-statement examination or new tier is supplied.

The minima count orbit objects covering X_h, excluding the fixed PINCH
part. The h55 singleton floor is a lower bound; neither constructed singleton
count is claimed minimal. They do not optimize singleton count, serialized bytes, discovery work
or compulsory retained-witness traversal. The
[[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/symbolic_prefix_certificates/clipped_partitions/_index|clipping method and exact products]]
explain those distinctions. [[theory/g0_cycles/L369_corner_slice_2e58/_index|L369 supplies the fixed
constants and sound finite predicates at tier 0 (author-recorded)]]; its held
2^58 exclusion already contains these instrument slices. This result
increases no height.

The pointwise certifiability hypothesis is satisfied on these retained
domains: with the fixed floor and PINCH predicate, X_50 and X_54 are subsets
of X_55, and the [[theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/h55_inputs/_index|complete h55 input record supplies DIP/BUDGET witnesses for every member]]
at depth at most 177, below 3000. The general statement keeps the hypothesis
explicit; the retained finite inputs discharge it.

The [proof](_proof.md) fixes the definitions and implication scope.

## Evidence

The default driver checks every retained h50/h54/h55 upper/basis package,
the h55 isolated-vertex and depth witnesses, and the separate consumer.
It also checks the frozen h55 alternative against the same basis, its
reversible input binding, both actual production consumers, and the capped
family with its nonzero residual. --quick checks h50 and structural controls. The conditional graph and clipping proof is mathematical; finite graph controls are author diagnostics, not a proof of every graph.

Run the default complete check from the repository root:

```sh
uv run --no-sync python collatz/theory/g0_cycles/L721_clipped_fixed_word_partitions/evidence/main.py
```

## Roadmap

The stated scoped conclusion is proved as recorded. Its method and remaining research questions are linked above; those questions are outside this proposition.
