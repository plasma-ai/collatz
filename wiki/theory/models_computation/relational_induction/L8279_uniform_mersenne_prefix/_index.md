---
name: theory/models_computation/relational_induction/L8279_uniform_mersenne_prefix
desc: "A uniform incoming-word classification for three actual terminal exponent families, with one paid repair and two precise obstructions."
id: L8279
statement: "For (a,c,b0)=(159,19,278),(239,35,40),(103,59,466), let b=b0+486t with t>=0, n=(1024*2^b-1024-3c)/729 and v=2^(b+1)-1. Then n is a positive integer congruent to a modulo 256. There is one finite native word P, independent of t, with a positive integer predecessor p_b<n satisfying T_P(p_b)=v for every t if and only if a=103. In that case P=OOOE and p_b=(27n+3)/32 work. The actual source word F_a EE O^b and supplier word P O^(b+1) then meet, where F_103=OOOEOOOO. The nonexistence assertion for a=159,239 concerns only one fixed incoming word at this specified v, not parameterized words, exponent splits, different phases or eventual co-orbiting."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T13:27:12Z
updated: 2026-10-29T13:27:12Z
---

# theory/models_computation/relational_induction/L8279_uniform_mersenne_prefix

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8279_uniform_mersenne_prefix/_proof|_proof]]: Original exponent congruences, the paid OOOE repair, and a complete short-word reduction for two uniform-prefix failures.

***

The [proof](_proof.md) reduces nonexistence to at most six odd letters
and length at most nine, then uses a complete finite exact check.
The result is author-recorded at tier 0, without independent review.

The
[[research/models_computation/relational_induction/original_price_clauses/progression_returns/terminal_boundary|terminal construction]]
explains the ordinary original provenance and the failed certificate
boundary that this particular incoming repair addresses.

## Roadmap

The stated fixed-word classification is closed. Finite exponent splits,
parameterized prefixes and different target phases are not excluded;
complete original-priced coverage remains open.
