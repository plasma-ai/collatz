---
name: theory/models_computation/fixed_source_rigidity/L11280_periodic_defect_rank_obstruction
title: "L11280: an initial defect can make a second source direction expensive"
desc: "Invertible period matrices give exact finite rank-two obstructions at a negative rational source, already excluded by one short row."
tags: []
sources: []
id: L11280
statement: "Let L>=2, b in {c0,c0+1}^L with c0>=0, and C[k,r]=b_((k+r) mod L) invertible over Q. Repeat b to length 4L and flip its first letter by delta=1-2(b0-c0). For D=3L and Gamma the L by (D+1) carry kernel, the prefix of length 3L has rational linear complexity L+1. Let d be the least positive denominator of C^(-1)e0. Every A in Gamma has d dividing a0. Put pi0=-sum_(j<L)b_j p^(L-1-j)q^j/(p^L-q^L) and sigma=pi0-delta/p for p>q>=2. Then sigma<0, and every A in Gamma with ||A||_(p/q)<d has f_sigma(A)=0. The row X^(L+1)-X belongs to Gamma and has f_s>0 for all s>=0. The retained binary periods at L=512 and 1024 have d>8^L; consequently two independent source-image directions cannot both have weight below 8^L at those scales for p/q=9/8."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T04:26:09Z
updated: 2026-10-29T04:26:09Z
---

# L11280: an initial defect can make a second source direction expensive

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11280_periodic_defect_rank_obstruction/_proof|_proof]]: Author proof of an initial defect can make a second source direction expensive.

***

Here f_s(A)=sum_i a_i u_i for the formal affine orbit from s and the
specified carry word. Its two-coordinate image is (A(p/q),f_0(A)).
Rational linear complexity is the shortest forward recurrence for the
specified finite prefix; a leading impulse requires length L+1.

**Standing.** Author-recorded tier 0. The two large witnesses are finite.
No asymptotic inverse-denominator lower bound or refutation of an eventual
rank-two statement with an unknown cutoff is asserted.

## How to verify

Read [_proof.md](_proof.md). The fourteen invertible period words and their
minimal denominators are retained in the shared evidence assets.
From the repository root, run:

    uv run --no-sync python wiki/research/models_computation/source_arithmetic_tools/rigidity/evidence/main.py

The [[research/models_computation/source_arithmetic_tools/rigidity/evidence/_index|exact evidence describes its finite domains and controls]].
The argument is author-recorded; computation does not verify an asymptotic bound.

## Roadmap

The stated finite obstruction and its positive-source repair are proved.
[[theory/models_computation/fixed_source_rigidity/L11281_positive_integer_row_escape/_index|Excluding a positive common source avoids demanding a needless second direction]].
