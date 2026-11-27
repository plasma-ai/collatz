---
name: theory/spine_potential/paid_excursion/L9022_whole_prefix_copy_price
desc: "An exact original-source price for copying a complete live parity prefix through an affine gadget."
tags: []
sources: []
id: L9022
statement: |
  Let U be the actual live native-three prefix of length t from one
  positive integer m, with F_U(s)=lambda*s+eta=(P*s+B)/Q, Q=2^t.
  If a distinct positive integer m' admits this same U and
  F_U(m')=a F_U(m)+c for integers a,c, then
  m'-m=(a-1)(m+eta/lambda)+c/lambda,
  2^t divides m'-m, and P divides (a-1)B+Qc.
  Consequently 2^t<=|a-1|(m+t/3)+|c|. Fixed finite sets of affine
  gadgets cannot make distinct complete-prefix copies at unbounded
  live lengths along one fixed m. If 2^t>m and M distinct such new
  sources are ancestors of z, then z>=m+M*2^t.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T17:05:38Z
---

# theory/spine_potential/paid_excursion/L9022_whole_prefix_copy_price

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L9022_whole_prefix_copy_price/_proof|_proof]]: Author proof of L9022 with complete native admission and scope.

***

Author-recorded result. No independent verification is asserted.
Read [the proof](_proof.md); the uniform source price and L529 remain open.

## Verification

Run `uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/paid_ancestry/evidence/main.py` from the repository root.
The [[research/spine_potential/paid_excursion/paid_ancestry/evidence/_index|evidence owner specifies the finite coverage and its limitations]].

## Roadmap

The [[research/spine_potential/paid_excursion/paid_ancestry/transport|transport analysis]] keeps changed-prefix and
conditional weak-payment constructions open. This source price rules out
free repeated copying of the same whole prefix, not arbitrary ancestry growth.
