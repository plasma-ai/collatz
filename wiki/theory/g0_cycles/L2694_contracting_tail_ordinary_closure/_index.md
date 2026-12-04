---
name: theory/g0_cycles/L2694_contracting_tail_ordinary_closure
desc: "Four connector paths exclude ordinary closure with an arbitrary ordered tail in a contracting coefficient envelope."
tags: []
sources:
- G. Rhin, Approximants de Padé et mesures effectives d'irrationalité (1987), Proposition, p. 160, display (7).
id: L2694
statement: |
  Let P be any of the four second-coordinate prefixes listed in the proof,
  A=(1,2), M=(1,2,1,1,1,9), Z=(1,1,3), and v=P A^n M W Z,
  where n>=0 and W is a positive exponent word, possibly empty, of
  length L and total s. Write rho(W) for its affine numerator.
  If 5s>=9L and 0<=rho(W)/2^s<=4, set t=len(v), a=sum(v)+3
  and D=2^a-3^t. Whenever D>0, no integer Y satisfies v(Y)=8Y+1,
  where an exponent e acts by Y -> (3Y+1)/2^e. In particular no
  compatible paired source with these words and seam is an ordinary unit
  source. The proof uses Rhin's published all-height bound with exponent 13.3.
status: proved
tier: 0
depends_on:
- L2693
created: 2026-10-27T19:40:49Z
updated: 2026-10-27T19:48:21Z
---

# theory/g0_cycles/L2694_contracting_tail_ordinary_closure

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2694_contracting_tail_ordinary_closure/_proof|_proof]]: Connector-dependent affine elimination, an arbitrary ordered tail, and four complete integer remainders.

***

The [proof](_proof.md) gives the complete argument and exact evidence obligations. **Standing:** author-recorded, tier 0, using the published Rhin inequality. Its source statement is checked in the library; its original proof is not reverified here.

The full ordinary-U half-target implication remains open. The connector and tail hypotheses are part of the statement; no coverage of unrestricted ordinary sources is asserted.

## Roadmap

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/return_envelopes|The joint-return proof sketch]] identifies the missing source-dependent coefficient or coverage theorem and keeps this result separate from target acceptance.
