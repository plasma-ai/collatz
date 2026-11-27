---
name: theory/g0_cycles/L11662_signed_carry_language_descent
desc: "An eight-state word relation preserves the full conductor and lowers maximum on a concatenation language."
tags: []
sources: []
id: L11662
statement: |
  For u,v>=0 and w>=4 let S(u,v,w)=(1,2^[u+1],5,1^[v],4,1^[w+3],2) and T(u,v,w)=(1,2^[u],3,1^[v+2],2,5,1^[w],3,1), where n^[r] means r repeated letters. Any cyclic concatenation of these S-blocks and the corresponding T-blocks has equal counts (K,A) and satisfies 4C(T)-C(S)=D=2^A-3^K. If D>0 the two words have identical full conductor. At every admitting positive odd forcing d, their literal cycles satisfy max(T)<max(S). If the source presentation is primitive, the target is nonconstant and has lower original lexicographic rank (primitive odd period, maximum). There are primitive such sources with unbounded period, number of runs and normalized minimum.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T17:34:28Z
---

# theory/g0_cycles/L11662_signed_carry_language_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11662_signed_carry_language_descent/_proof|_proof]]: Exact argument and limitations of L11662.

***

**Statement.** For u,v>=0 and w>=4 let S(u,v,w)=(1,2^[u+1],5,1^[v],4,1^[w+3],2) and T(u,v,w)=(1,2^[u],3,1^[v+2],2,5,1^[w],3,1), where n^[r] means r repeated letters. Any cyclic concatenation of these S-blocks and the corresponding T-blocks has equal counts (K,A) and satisfies 4C(T)-C(S)=D=2^A-3^K. If D>0 the two words have identical full conductor. At every admitting positive odd forcing d, their literal cycles satisfy max(T)<max(S). If the source presentation is primitive, the target is nonconstant and has lower original lexicographic rank (primitive odd period, maximum). There are primitive such sources with unbounded period, number of runs and normalized minimum.

**Standing.** Author-recorded proof, tier 0. No independent review or Lean warrant is claimed.

The [[theory/g0_cycles/L11662_signed_carry_language_descent/_proof|argument]] gives the exact hypotheses and scope.

**Evidence.** Run `uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/signed_carry_transducer/evidence/main.py`. The [[research/g0_cycles/nonaffine_words/signed_carry_transducer/evidence/_index|replay contract]] distinguishes finite witness checks from the written general argument.

## Roadmap

The stated result is proved at tier 0. The [[research/g0_cycles/nonaffine_words/signed_carry_transducer/_index|ordinary-source sketch]] retains its separate coverage gap.
