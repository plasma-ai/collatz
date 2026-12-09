---
name: theory/models_computation/fixed_source_rigidity/L11284_binary_primitive_remainder_height
title: "L11284: a binary-specific primitive remainder height supplier"
desc: "The open quantitative step after useful nonzero pairs and cofinal degree balance; all denominators and content are already charged."
tags: []
sources: []
id: L11284
statement: "For each triple (p,q,c0) in {(9,8,0),(243,128,106),(2187,2048,0)}, suppose one u0 in Z_(>0) has an infinite integer path q u_(j+1)=p u_j+c0+e_j with binary e_j. Put c=p-q and y_j=c u_j+c0. There exist C(y0)>0 and epsilon>0 such that at infinitely many normal orders n>=2 of H_n=(y_(i+j+1)), some primitive useful remainder obtained by the full source-zero-module construction of L11283 satisfies ||A||_1+||P||_1 <= C(y0)(q^2/p)^(n-1)exp(-epsilon n). Clearing, full integer content, all degrees and the actual endpoint y_(2n-1) are part of that primitive pair. The source y0 is unchanged as n varies."
status: open
depends_on: ["L11283"]
created: 2026-10-29T04:26:09Z
updated: 2026-12-09T06:46:49Z
---

# L11284: a binary-specific primitive remainder height supplier

[[theory/models_computation/fixed_source_rigidity/_index|..]]

***

**Standing.** Open; no tier and no independently confirmed claim of a strictly
weaker keystone. This conditional height statement would exclude the
corresponding positive integer language. Conversely, language termination
makes the conditional statement vacuous; its qualitative truth is therefore
equivalent to that restricted-language termination assertion. Neither
direction identifies it with the full Collatz conjecture.

**Dependency roles.** [[theory/models_computation/fixed_source_rigidity/L11283_cofinal_useful_module_pairs/_index|L11283 supplies the cofinal useful pairs and exact primitive bill]].
For d<=n-1 and beta<1 its bill would satisfy

    1 <= B/q^(2n-2)
      <= (p y0+c) C(y0) exp(-epsilon n),

which is impossible for unbounded n. No unconditional contradictory
integer is demanded at an arbitrary finite native source.

## How to verify

Check this conditional implication, the complete L11283 bill, and the
[[research/models_computation/source_arithmetic_tools/rigidity/module_height|failed endpoint-aware determinant estimate]].
From the repository root, run:

    uv run --no-sync python wiki/research/models_computation/source_arithmetic_tools/rigidity/evidence/main.py

The [[research/models_computation/source_arithmetic_tools/rigidity/evidence/_index|exact evidence describes its finite domains and controls]].
The argument is author-recorded; computation does not verify an asymptotic bound.

## Roadmap

Prove binary-specific cancellation or primitive-content control at one
unchanged source, uniform in the selected normal orders. A direct useful
row may replace the basis differential if it retains a nonzero value and
the same complete price. Source-shift transport and effective normal-order
spacing remain separate obligations for stronger uniform consumers.
