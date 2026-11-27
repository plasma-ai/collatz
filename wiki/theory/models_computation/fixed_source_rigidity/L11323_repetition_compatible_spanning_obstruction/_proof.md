---
name: theory/models_computation/fixed_source_rigidity/L11323_repetition_compatible_spanning_obstruction/_proof
title: "L11323: Repetition-compatible spanning obstruction — proof"
desc: "The fixed signed quartic word meets the native GE repetition upper bound but still has exponential integral spanning height."
tags: []
sources: []
created: "2026-10-30T03:38:30Z"
updated: 2026-10-30T03:49:24Z
---

# L11323: Repetition-compatible spanning obstruction — proof

***

The [[theory/models_computation/fixed_source_rigidity/L11307_fixed_word_spanning_obstructions/_index|quartic norm construction]]
proves that this fixed integer-state word is not eventually periodic.
Its quartic integer norm Q(A) vanishes exactly at A=0. A homogeneous
four-state chain of length ell has 2^ell dividing its initial norm.
The same proof gives a squared root modulus t with 26/25<t<21/20 and

    |Q(sum_j lambda_j state_j)|
       <=10^12 t^(N-1) ||lambda||_1^4

when the row is supported in positions0,...,N-1. These are the precise
inputs used here; the word is a signed four-dimensional control.

Equal factors at a<b make state_b-state_a follow a homogeneous chain
for ell steps. This difference is nonzero. Otherwise the deterministic
state update would repeat from those two positions, making the digit
word eventually periodic. Apply the norm estimate with N=b+1 and the
two-term row having coefficients -1 at a and +1 at b. Since its l1 norm
is2, with C=16*10^12 one gets

    2^ell <= |Q(state_b-state_a)| <= C t^b.           (1)

Raising to the seventh power and using

    (21/20)^7 < 243/128

proves 128^ell<=C^7(243/128)^b. The displayed rational inequality can
be checked by the integer comparison 128*21^7<243*20^7. Thus the usual
necessary source-size inequality q^ell<=(s+1)(p/q)^b holds with one
fixed positive parameter s+1=C^7 at the native GE ratio. No sequence of
ordinary scalar states realizing the word is constructed or assumed.

The spanning estimate is L11307's bound with t replaced by the larger
21/20. It applies to every odd normal order, and those orders are
cofinal at each fixed shift for this nonperiodic word. Moreover

    log2(21/20)<3/40<log_128(243/128).

The first inequality follows from (21/20)^40<8; the second from
(243/128)^40>128^3. For any fixed shift and any cofinal sequence with
liminf k/N at least log_128(243/128), the logarithm of the displayed
lower bound divided by N has positive lower limit. Consequently a
subexponential integral spanning estimate is impossible on that sequence.

This disproves only a word-only subexponential repair that adds the
stated repetition upper condition. It does not disprove a paid positive
exponential bound for one useful native direction. In particular neither
this parameter s nor the quartic state vector satisfies the claimed
positive scalar original-source hypotheses. Those restrictions retain
information not present in (1).

The [[research/models_computation/source_arithmetic_tools/rigidity/type_refinements/limits|scope and continuation analysis]]
keeps that distinction and the unchanged ordinary-source supplier open.
