---
name: theory/g0_cycles/L8664_short_boundary_sign
desc: "L8664: Short binary and ternary boundary residues do not force the literal source sign."
id: L8664
statement: >-
  Let a positive integer word e have length K, total E, D=2^E-3^K>0,
  E<2K and prefix sums S_j<=ceil(Ej/K). Suppose every value of its
  rational unit cycle is greater than one. Put
  C=sum_(j<K)3^(K-1-j)2^S_j, xi=C/D,
  B=(sum_(j<K)3^(K-1-j)2^ceil(Ej/K))/D,
  b=ceil(log_2 B)+ceil(log_2 K)+2 and h=ceil(log_3 B).
  Let u be the least nonnegative integer simultaneously congruent to xi
  modulo 2^b and modulo 3^h, using the invertible rational denominator.
  Then u>xi.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T05:01:44Z
updated: 2026-10-28T05:01:44Z
---

# theory/g0_cycles/L8664_short_boundary_sign

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8664_short_boundary_sign/_refutation|_refutation]]: A complete capped word has two genuine integer boundary paths at 41 but a rational fixed point above 5361.

***

The [refutation](_refutation.md) supplies a complete word with
(K,E)=(306,485) and u=41<xi. Its two integer boundary paths are anchored
at the same integer 41. The failed ingredient is the unobserved middle
matching.

**Standing.** Author-recorded refutation, tier 0. The full residue-sign
assertion using 2^(E+1) remains open.

## How to verify

Reconstruct the displayed word and exact rational residues. The
[[research/g0_cycles/shared_integer_values/literal_matching/evidence/_index|evidence]]
also constructs three companions and checks the full rational cycles,
all caps, actual boundary paths and first rejecting binary precisions.

## Roadmap

The stated short-boundary assertion is false. The
[[research/g0_cycles/shared_integer_values/literal_matching/transport|full matching repair]]
retains every intermediate integer and successor relation.
