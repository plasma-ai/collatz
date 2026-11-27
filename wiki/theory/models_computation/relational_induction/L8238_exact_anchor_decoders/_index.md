---
name: theory/models_computation/relational_induction/L8238_exact_anchor_decoders
title: "Exact integer, dyadic-band and ternary-crossing word decoders"
desc: "Exact integer, dyadic-band and ternary-crossing word decoders."
id: L8238
statement: >-
  For E(x)=x/2 and O(x)=(3x+1)/2 write T_Q(x)=(3^q x+c_Q)/2^L. An odd signed numerator N over 2^d admits the exact integer-anchor, dyadic unit-band and post-clearance ternary-crossing decoders specified in the proof: enumerating the odd count (and the stated dyadic or ternary parameters), reconstructing the unique native parity word from its residue, and checking the full integer carry equality is necessary and sufficient. The first decoder uses O(d^2) elementary arithmetic steps per integer anchor and the second O(d^3) per unit band. Ternary screening is finite at each fixed positive anchor band and crossing depth when the incoming leading coefficient is at most the original coefficient; no sufficient bound on either band or depth is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T21:58:31Z
updated: 2026-10-27T22:06:56Z
---

# Exact integer, dyadic-band and ternary-crossing word decoders

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8238_exact_anchor_decoders/_proof|_proof]]: Author proof of L8238, including its exact arithmetic scope.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
verification or formalization is claimed.



**Scope.** For E(x)=x/2 and O(x)=(3x+1)/2 write T_Q(x)=(3^q x+c_Q)/2^L. An odd signed numerator N over 2^d admits the exact integer-anchor, dyadic unit-band and post-clearance ternary-crossing decoders specified in the proof: enumerating the odd count (and the stated dyadic or ternary parameters), reconstructing the unique native parity word from its residue, and checking the full integer carry equality is necessary and sufficient. The first decoder uses O(d^2) elementary arithmetic steps per integer anchor and the second O(d^3) per unit band. Ternary screening is finite at each fixed positive anchor band and crossing depth when the incoming leading coefficient is at most the original coefficient; no sufficient bound on either band or depth is asserted.

**Consumer.** [[research/models_computation/relational_induction/refill_calculus/_index|The refill calculus]] uses this result
at its displayed scope. Complete positive coverage and a decreasing trace
for relational induction remain open.

## Evidence

From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/relational_induction/refill_calculus/evidence/main.py
```

[[research/models_computation/relational_induction/refill_calculus/evidence/_index|The exact evidence specification]] distinguishes
finite certificates, algorithm oracles and calibrations of universal prose
proofs. Its default run includes every declared computational obligation.

## Roadmap

The displayed proposition is complete at author standing. The linked
research identifies the additional coverage and trace obligations; none is
asserted here.
