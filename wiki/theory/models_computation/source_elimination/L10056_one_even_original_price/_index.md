---
name: theory/models_computation/source_elimination/L10056_one_even_original_price
desc: "The complete one-even inverse minimum pays a continuing boundary at its own rank but cannot newly beat a fixed original price during persistent two-block continuation."
tags: []
sources: []
id: L10056
statement: "Let rho be the canonical rank of L10050 and F_1(z) the least h+1 over positive odd heads reaching z by a native word with at most one even letter, with value infinity if empty. Every odd x=4 modulo 9 has a positive canonical donor h=2^s*(2x+1)/3^s-1, s=v3(2x+1)>=2, of rank h+1<rho(x)=x+1, reaching x by O^s E. If a positive original n follows A=1101110 or B=1110110 to an odd endpoint y, then F_1(y)=(9n+13)/8 for A and (27n+35)/16 for B, both greater than n+1. If a positive integer n has an infinite native word in {A,B}^omega and F_1(n)>=R=rho(n), then F_1(T^t(n))>=R for every t>=0."
status: proved
tier: 0
depends_on: [L5268, L10050]
created: 2026-10-28T20:13:47Z
updated: 2026-10-28T20:21:08Z
---

# theory/models_computation/source_elimination/L10056_one_even_original_price

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10056_one_even_original_price/_proof|_proof]]: The complete one-even inverse minimum pays a continuing boundary at its own rank but cannot newly beat a fixed original price during persistent two-block continuation.

***

The [proof](_proof.md) retains the full original price at every physical
source clock. This is an author-recorded conditional obstruction, tier 0;
it does not assert that a positive infinite survivor exists.

**Dependency roles.**
[[theory/models_computation/source_elimination/L5268_complete_even_budget_minimum/_index|L5268 supplies the complete inverse recurrence, including partial odd runs]],
and [[theory/models_computation/source_elimination/L10050_native_meeting_cells/_index|L10050 supplies canonical rank and the original-price payment condition]].

Run `uv run --no-sync python -O wiki/research/models_computation/native_quotient/evidence/main.py --part incoming`.
The all-phase tests prescribe an extra block, so their final even endpoint
really has the required next odd value. A hidden additional E at a finite
exit is not covered by this obstruction.

## Roadmap

The stated one-even obstruction is proved at author scope. More incoming
even letters and actual exits remain available to the
[[research/models_computation/native_quotient/_index|general original-priced supplier]].
