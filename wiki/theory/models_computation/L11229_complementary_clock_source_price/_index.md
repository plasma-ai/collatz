---
name: theory/models_computation/L11229_complementary_clock_source_price
title: "Complementary clock normalization and source price"
desc: "Constant and alternating labels give complementary term counts; the alternating identity pays its full coefficient 115 and yields a conditional source price."
tags: []
sources: []
id: "L11229"
statement: "Fix a positive integer chain 128t_(i+1)=243t_i-d_i, d_i in {8,9}, of length B from its inverse root s. Write epsilon_i=9-d_i, y_i=115t_i-9, and r for the switches among its B labels. For B>=1 set L=B-1 and Z_i=371y_i+128+115epsilon_i for 0<=i<=L. Then 128Z_i=243Z_(i-1)+128*115sigma_i, where sigma_i=2epsilon_(i-1)-1 at an equal-label transition and zero otherwise. If d=L-r>=1, the full signed tuple (243^L Z_0,-128^L Z_L,115sigma_j128^j243^(L-j)) has gcd 128^m0 243^ml, where m0 is its first nonzero transition index and ml=L minus its last. Its primitive outside-{2,3} product is exactly 115^d out(U)out(V), with U=Z_0/128^m0 and V=Z_L/243^ml, and its maximum M lies between M0=243^(L-ml)U and 2M0. Select the ordinary L11228 tuple when 8r<=5B, and this alternating tuple otherwise. Suppose an explicit finite C(H)>=1, independent of B and r, bounds every selected nonempty tuple by M<=C(H)2^(10m)P^(101/100), where H=bitlen(s), m is its number of correction terms, and P is its complete primitive outside-{2,3} product. Then (200-100ell)B-105r<=g(H)+100log2 s-12, with ell=log2(243/128), F(H)=log2(42665)+(100log2 C(H)+101)/102 and g(H)=100F(H)+12. The uniform estimate is a hypothesis, not a conclusion."
status: "proved"
tier: 0
depends_on: [L11228, L9907]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T02:06:55Z
---

# Complementary clock normalization and source price

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11229_complementary_clock_source_price/_proof|_proof]]: The exact alternating-label content and complete 115 coefficient price combine with the ordinary switch identity at a fixed root.

[[theory/models_computation/L11229_complementary_clock_source_price/evidence/_index|evidence/]]: Exact native replay of the complementary tuple, full gcd, coefficient product, endpoint dominance and source-price margins.

***

All logarithms in this claim have base two. For a nonzero integer a,
out(a) is its absolute value with all factors of two and three removed.
The maximum and outside-part product include both nonunit endpoints and
every correction term after division by the full integer gcd.

**Standing.** Author-recorded, tier 0. The proof establishes the exact
normalization and the conditional implication. It does not establish the
uniform inequality in the premise. Both tuple families belong to the
same ordinary positive history; the choice uses only its switch count.

[[theory/models_computation/L11228_exact_switch_content_source_price/_index|L11228 supplies the ordinary switch normalization and its general conditional price]].
The second normalization trades a smaller correction count on frequently
switching words for a coefficient of 115 at each correction. Its outside
part is charged once per term, not discarded as a constant. The larger
allowable factor 2^10 concerns this selected pair of families; it is not
a bound proved for either family and not a claim that the paired premise
is logically weaker than L11228's different premise.

[[theory/models_computation/L9907_integer_switch_clock/_index|L9907 supplies the invariant root and integer clock drop]].
Under the stated uniform premise, the resulting source credit gives a
floor for that clock on this restricted block language. No conclusion
about the other block languages or arbitrary Collatz originals follows.

**How to verify.** Read the proof and run
`uv run --no-sync python wiki/theory/models_computation/L11229_complementary_clock_source_price/evidence/main.py`.
The evidence reconstructs native complete histories for all 8190 words
through length 12 and checks the new exact normalization, coefficient
price and rational margins. The general result rests on the proof.

## Roadmap

The new identity and its conditional source-price implication are proved
at author standing. A uniform estimate for the selected full tuples is
open. A fixed number of local logarithms or a fixed-switch theorem does
not supply it.
