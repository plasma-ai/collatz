---
name: theory/g0_cycles/L8684_uniform_padding_fold
desc: "L8684: One affine chart folds every padding of the actual four-step return, with an exact exceptional factor at 43."
id: L8684
statement: >-
  Put P_a(X)=[3^(a+4)(X+1)+2^(a+1)]/2^(a+8), a>=0. The chart H(X)=(40X-3)/43 satisfies H P_a=T_(1^(a+3),5) H. For a closed list of N actual R_B returns with padding sum A, put k=4N+A, e=8N+A, D=2^e-3^k>0 and write its numerator as C. Then C+D=258J with J as in the proof, and the target numerator is 240J-D. If the actual source is an ordinary unit integer cycle of least odd period 2k, all its values are at least five, and 43 does not divide D or 43 divides X+1 at an anchor, the target is a nontrivial positive ordinary integer unit cycle of period at most k. The only missed integral-source branch has v_43(J)=v_43(D)-1. Also 43 divides D exactly when A=8N modulo 21.
status: proved
tier: 0
depends_on: ["L8678"]
created: 2026-10-28T15:30:00Z
updated: 2026-10-28T15:40:29Z
---

# theory/g0_cycles/L8684_uniform_padding_fold

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8684_uniform_padding_fold/_proof|_proof]]: One affine chart folds every padding of the actual four-step return, with an exact exceptional factor at 43.

***

The [proof](_proof.md) gives the full statement's argument.
**Dependency role.** [[theory/g0_cycles/L8678_localized_return_descent/_index|L8678 supplies the closed localized integrality and strict-period consumer]].

**Standing.** Author-recorded, tier 0. No independent review or proof of L526 is asserted.

## How to verify

Read the argument and run the [[research/g0_cycles/shared_integer_values/closed_padding_folds/evidence/_index|exact affine, classification and norm-factor evidence]].
It reconstructs its witnesses from retained inputs and uses explicit failure checks, including under Python optimization.

## Roadmap

The stated result is complete at author standing. The [[research/g0_cycles/shared_integer_values/closed_padding_folds/_index|whole-source and compatible-decoder suppliers]] remain separate open obligations.
