---
name: theory/g0_cycles/L8649_paired_unit_transport
desc: "Positive exact transport for aligned paired words, including changing block multiplicities; one elementary move preserves ordinary native input order."
tags: []
sources: []
id: L8649
statement: |
  Let B_s=1^s22 for s in {0,1,2}, and define rho(we)=3rho(w)+2^A(w), rho(empty)=0. If two n-label words a,b have the same label sum and every cumulative sum of a is at most the corresponding sum of b, then a can be transformed to b by adjacent moves 01->10, 02->11, 11->20, 12->21. The respective numerator decreases are 126,378,252,756, each multiplied in context P,Q by 2^A(P)3^K(Q); their sum is exactly rho(a)-rho(b). For a single such move in any common context, two positive odd ordinary inputs X<Y following the respective native exponent words have their outputs in the same order.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T03:35:48Z
updated: 2026-10-30T03:35:48Z
---

# theory/g0_cycles/L8649_paired_unit_transport

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8649_paired_unit_transport/_proof|_proof]]: Proof of complete positive unit transfer accounting and its single-move ordinary order bound.

***

**Standing.** Proved at author tier 0. No independent review
or Lean verification is asserted. The exact argument is in
[_proof.md](_proof.md).

The theorem concerns aligned complete blocks. It supplies a complete positive
accounting on its dominance class, but it does not supply ordinary inputs
to the intermediate words. The
[[theory/g0_cycles/L8650_native_transfer_interpolation/_index|native interpolation supplier is refuted]]
even when both endpoints have ordinary paired pasts. Arbitrary excursion
endpoints can also lie inside blocks.

**Area frame.** [[theory/g0_cycles/_index|The cycle chapter frames the ordinary-source exclusion problem]].
The [[research/g0_cycles/nonone_returns/commutator_sources/_index|commutator-source account]] explains the role and limits of this result.

## How to verify

From the repository root, run the shared exact evidence:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/nonone_returns/commutator_sources/evidence/main.py
```

Its [[research/g0_cycles/nonone_returns/commutator_sources/evidence/_index|evidence account]] states the input domains,
arithmetic, runtime, and the distinction between a witness check and an
infinite mathematical argument.

## Roadmap

The stated result is complete at author standing. The native realization
and payment step for one ordinary closed source remains open; this result
does not settle that step or exclude every paired source.
