---
name: theory/g0_cycles/L8687_previous_label_decoder
desc: "L8687: One increasing localized chart per preceding padding label cannot cover all 25 fixed-odd-length transitions."
id: L8687
statement: >-
  Put P_a(X)=[3^(a+4)(X+1)+2^(a+1)]/2^(a+8) and T_e(x)=(3x+1)/2^e, with words read in temporal order. There exist five charts h_a(X)=lambda_a X+mu_a for a=0,1,2,3,4, with lambda_a>0, lambda_a and mu_a in Z[1/6], and h_a(X)>0 for every X>=5, such that for every ordered pair (p,a) there is a positive-exponent unit word w_pa of exactly a+4 odd steps satisfying h_a P_a=T_(w_pa) h_p. No bound is imposed on the word's exponent sum or the charts' dyadic clock differences.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T15:30:00Z
updated: 2026-10-29T11:56:08Z
---

# theory/g0_cycles/L8687_previous_label_decoder

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8687_previous_label_decoder/_refutation|_refutation]]: One increasing localized chart per preceding padding label cannot cover all 25 fixed-odd-length transitions.

***

The [refutation](_refutation.md) gives the full statement's argument.
**Standing.** Author-recorded, tier 0. No independent review or proof of L526 is asserted.

## How to verify

Read the argument and run the [[research/g0_cycles/shared_integer_values/closed_padding_folds/evidence/_index|exact affine, classification and norm-factor evidence]].
It reconstructs its witnesses from retained inputs and uses explicit failure checks, including under Python optimization.

## Roadmap

The stated result is complete at author standing. The [[research/g0_cycles/shared_integer_values/closed_padding_folds/_index|whole-source and compatible-decoder suppliers]] remain separate open obligations.

[[theory/g0_cycles/L11800_borrowed_clock_previous_label/_index|L11800 removes the fixed odd-count and odd-cut restrictions]]
and refutes the larger nonconstant previous-label class. It leaves
actual-source dependence and multiple charts outside its obstruction.
