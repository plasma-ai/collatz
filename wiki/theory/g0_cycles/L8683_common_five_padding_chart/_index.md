---
name: theory/g0_cycles/L8683_common_five_padding_chart
desc: "L8683: No one positive localized affine chart separately decodes all five padding types zero through four."
id: L8683
statement: >-
  There exist alpha>0 and alpha,s in Z[1/6] such that the same
  affine chart H(X)=alpha(X+1)-s conjugates each P_a=R_B L^a,
  a=0,1,2,3,4, to a literal positive-exponent unit word of length
  a+4 and exponent sum a+8, where R_B(X)=(81X+83)/256 and
  L(X)=(3X+1)/2.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T11:35:00Z
updated: 2026-10-28T11:49:59Z
---

# theory/g0_cycles/L8683_common_five_padding_chart

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8683_common_five_padding_chart/_refutation|_refutation]]: No one positive localized affine chart separately decodes all five padding types zero through four.

***

The [refutation](_refutation.md) gives the exact scope.
The [[research/g0_cycles/shared_integer_values/cyclic_return_decoders/_index|return-decoder sketch]] explains its role in literal period descent.

**Standing.** Author-recorded, tier 0. No independent review or proof of L526
is asserted. The uniform source and decoder suppliers remain open.

## How to verify

Read the argument and run the [[research/g0_cycles/shared_integer_values/cyclic_return_decoders/evidence/_index|exact return, word and
control evidence]] from the repository root. The default command includes the
complete finite obstructions; the reduced mode does not check L8682.

## Roadmap

The stated counterexample is complete at author standing.
The [[research/g0_cycles/shared_integer_values/cyclic_return_decoders/_index|whole-target coverage and compatibility gaps]] are separate
obligations, not consequences of this result.
