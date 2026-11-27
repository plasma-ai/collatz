---
name: theory/models_computation/relational_induction/L8277_guarded_block_returns
desc: "An exact native return for every repetition count of one mixed-state escape, with two decreasing guarded returns."
id: L8277
statement: "For T(x)=x/2 on even positive integers and (3x+1)/2 on odd ones, let u+1=2^(3q)z with q>=1 and z positive odd, and assume 3^(2q+2)z=183 modulo 256. Put D=EEEEOOEO and Z=(3^(2q+5)z+179)/256. Then T_((OEO)^q D)(9u+2)=Z. Let H_q be the native length-eight word at residue 183*3^(q-2)-1 modulo 256, interpreting the negative exponent by modular inversion, and write its affine data as (3^h_q,C_q,256). Then T_(O^(3q) H_q)(u)=3^(q+h_q-5)Z+(C_q-3^h_q-179*3^(q+h_q-5))/256. The exponent is nonnegative, the offset integral, and H_q,h_q,C_q have period 64 in q. For q=1 this endpoint equals Z; for q=2 and q=3 it equals 9Z-5. Moreover the literal composite words in the proof give T_F(9u+2)=9T_G(u)+2 with 0<T_G(u)<u on u=110412735 modulo 536870912 for q=2 and on u=2007019007 modulo 4294967296 for q=3. No complete coverage of other guards is asserted."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T13:27:12Z
updated: 2026-10-29T13:27:12Z
---

# theory/models_computation/relational_induction/L8277_guarded_block_returns

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8277_guarded_block_returns/_proof|_proof]]: Native block formulas, periodic suffix selection and exact contracting returns at their full guards.

***

The [proof](_proof.md) gives exact word formulas and the complete guards.
It is author-recorded at tier 0, without independent review.
The [shared evidence](../../../../research/models_computation/relational_induction/original_price_clauses/progression_returns/evidence/_index.md)
checks the 64 suffixes, the literal identities and actual original lifts.

## Roadmap

The stated local returns are proved. They supply decreasing edges in
[[research/models_computation/relational_induction/original_price_clauses/progression_returns/_index|the original-priced construction]],
whose complete guard coverage and global trace remain open.
