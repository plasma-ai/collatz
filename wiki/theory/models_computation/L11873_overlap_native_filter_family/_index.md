---
name: theory/models_computation/L11873_overlap_native_filter_family
desc: "A full-rank family of shifted constant-output filters removes simultaneous affine roots and pays an explicit native source floor."
tags: []
sources: []
id: L11873
statement: |
  For integers m,n>=1 and a positive integer binary native path of N=m+n steps, let integer
  filters c_l have degree less than n and constant output at starts 0,...,m.
  If their shifted coefficient matrix with rows x^j c_l, 0<=j<=m, has rank N,
  then g_0>min_l((8^m-2U_l)/(|c_l(9/8)|/8)-1) when all evaluations are nonzero.
  With coefficient height at most H>=1, evaluations may vanish and the bound
  is g_0>(8^m-2nH)/(H*((9/8)^n-1))-1. U_l is the absolute convolution norm
  defined in the proof. Two coprime filters of degree at most m+1 on 2m+2
  steps obey the first bound by a Bezout identity with multiplier degrees at most m.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T16:59:40Z
updated: 2026-10-29T17:07:27Z
---

# theory/models_computation/L11873_overlap_native_filter_family

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11873_overlap_native_filter_family/_proof|_proof]]: A full-rank family of shifted constant-output filters removes simultaneous affine roots and pays an explicit native source floor. Argument.

***

**Standing.** Author-recorded proof, tier 0. No independent review, E_9 exclusion or proof of L529 is asserted.

A full-rank family of shifted constant-output filters removes simultaneous affine roots and pays an explicit native source floor.

The complete argument is in [_proof.md](_proof.md). The
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/_index|overlap-filter research owner]] explains its role and the
remaining original-integer coverage obligation.

## How to verify

Read the precise statement and argument. The
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/evidence/_index|exact evidence owner]] replays the retained finite
inputs with integer and rational arithmetic. It does not prove a universal
coverage theorem.

## Roadmap

The stated finite result is complete at author standing. The related
all-integer supplier remains open as explained by the research owner.
