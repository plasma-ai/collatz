---
name: theory/models_computation/sparse_transport/L8077_formal_independence_evaluation_failure
title: "L8077: Formal independence does not ensure evaluated independence"
desc: "Formal independence does not ensure evaluated independence."
tags: []
sources: []
id: "L8077"
statement: "There is an infinite binary formal series E with E(2/3)=-1 in Q_2 and two coprime integer pairs (P,Q),(P2,Q2), each of degree at most 8 and with QE-P and Q2E-P2 of order at least 12, such that P Q2-P2 Q=X^12(3X-2) is nonzero while P(2/3)=-Q(2/3), P2(2/3)=-Q2(2/3), Q(2/3)=5/729 and Q2(2/3)=1/81. Thus formal independence and pairwise coprimality do not imply evaluated independence or nonzero rational-target error."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T20:00:37Z
---

# L8077: Formal independence does not ensure evaluated independence

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L8077_formal_independence_evaluation_failure/_proof|_proof]]: Proof of formal independence does not ensure evaluated independence.

***

There is an infinite binary formal series E with E(2/3)=-1 in Q_2 and two coprime integer pairs (P,Q),(P2,Q2), each of degree at most 8 and with QE-P and Q2E-P2 of order at least 12, such that P Q2-P2 Q=X^12(3X-2) is nonzero while P(2/3)=-Q(2/3), P2(2/3)=-Q2(2/3), Q(2/3)=5/729 and Q2(2/3)=1/81. Thus formal independence and pairwise coprimality do not imply evaluated independence or nonzero rational-target error.

## Standing and verification

The argument is complete at author-recorded tier 0. No independent review or formal verification is asserted. The [proof](_proof.md) states the scope. [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/windows/_index|The exact window evidence checks the numerical certificates, unchanged originals and controls]].

## Roadmap

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/window_selection|The window-selection sketch states the remaining quantitative supplier and full positive exit gap]]. No further obligation remains for this stated lemma.
