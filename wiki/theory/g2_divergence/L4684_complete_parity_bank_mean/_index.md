---
name: theory/g2_divergence/L4684_complete_parity_bank_mean
title: Exact mean bound for complete parity banks
desc: All parity words give explicit first moments, which bound a finite odd-step progression without selecting a persistent original.
tags: []
sources: []
id: L4684
statement: |
  For all binary words w of length h>=1, write the shifted shortcut
  branch map as z -> (3^O(w)*z+E_w)/2^h. Then sum_w 3^O(w)=4^h
  and sum_w E_w=h*4^(h-1). Let N>=2^h positive integer starting states
  form an arithmetic progression with odd nonzero step, and suppose
  their shifted values z are at most Z. Their mean shifted value after
  h actual shortcut steps is at most (1+2^h/N)*(Z+h/4).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T23:40:00Z
updated: 2026-10-27T23:43:51Z
---

# Exact mean bound for complete parity banks

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4684_complete_parity_bank_mean/_proof|_proof]]: All parity words give explicit first moments, which bound a finite odd-step progression without selecting a persistent original.

***

The statement and [proof](_proof.md) are author-recorded, tier 0.
No independent verification or resolution of L528 is asserted.



**Area frame.** [[theory/g2_divergence/_index|The divergence chapter fixes ordinary positive originals and their complete futures]].

## How to verify

Read the proof, including its hypotheses and limitations. The
[[theory/g2_divergence/L4680_original_center_transport/evidence/_index|shared exact original-center evidence]]
checks finite instances, primitive factors, whole-word guards and native controls.
It does not evaluate any hypothetical divergent orbit.

## Roadmap

The stated result is complete at author standing.
[[research/g2_original_source_carry/center_accounting|The coupled original-source continuation charge remains open]].
