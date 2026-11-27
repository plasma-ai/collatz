---
name: theory/models_computation/relational_induction/L8265_postprefix_center_recharge
desc: "An arbitrary two-center valuation recharge occurs after the true shared prefix; certified instances refute both scalar ranks."
id: L8265
statement: "For every r>=1 there is an integer q>=3 with v2(567*9^q+17)=3r+5. Set n=14*8^q-5, b=3q+3, h=6*8^q-5, W0=OOE and W1=OEO. Then b=floor(log2 n), h=n-2^b, the shared b-letter prefix is W0^q W1, and the source has native prefix W0^q W1^2 W0^r, with maximal consecutive copy counts q,2,r. Every source point in this prefix is at least its original n. At the split p=T^b(n) the pair (v2(p+5),v2(p+7)) is (1,4); the following W1 ends at z with pair (3r,1). At r=2,q=385 the original head has a finite first-arrival certificate of length 7121 and its whole orbit avoids this displayed source prefix. Thus neither the sum nor the maximum of these two valuations is nonincreasing on all unpaid post-prefix states with certified original heads."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T02:41:11Z
---

# theory/models_computation/relational_induction/L8265_postprefix_center_recharge

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8265_postprefix_center_recharge/_proof|_proof]]: A power-of-nine congruence places an unbounded recharge precisely after the original top-bit split.

[[theory/models_computation/relational_induction/L8265_postprefix_center_recharge/evidence/_index|evidence/]]: Four exact original-input recharge witnesses, complete head certificates and exhaustive comparison with their displayed source prefixes.

***

The price is the original n throughout. The universal family proves
physical nonpayment. Absence of a merger with the entire head orbit is
claimed only for the finite certified instances in the evidence, including
the r=2 counterexample. No universal convergence of these heads is assumed.

## Roadmap

The [proof](_proof.md) constructs q by an exact power-of-nine congruence,
computes the native block guards, locates the change at the genuine
top-bit boundary, and verifies the original-price inequality throughout.
The finite computational part constructs the head's complete certificate
and replays every letter against every source point of the displayed
prefix. Its [evidence](evidence/_index.md) requires no retained success log.

[[research/models_computation/relational_induction/top_bit_trace/word_carries|The original-carry interface retains the complete head terminal equation across this recharge]].
[[theory/models_computation/relational_induction/L8266_original_head_two_run_bound/_index|The two-run budget remains open and is not refuted by these rank failures]].

Standing is author-recorded, tier 0. There is no independent review or
Lean warrant, and no counterexample to convergence.
