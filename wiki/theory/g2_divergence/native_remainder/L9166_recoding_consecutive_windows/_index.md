---
name: theory/g2_divergence/native_remainder/L9166_recoding_consecutive_windows
title: L9166 The 17/32 recoding pays consecutive native windows
desc: Every literal anchor of the known recoded output has a common two-unit count cone and an explicit finite height and product waiting time.
tags: []
sources: []
id: L9166
statement: |
  Let S(z)=3z/2 on even integers and S(z)=(z+1)/2 on odd integers.
  Let one ordinary r>=2 have an infinite binary source word with blocks
  M_0=1101110, M_1=1110110 under S. Put z_i=S^(7i)(r), s_i its
  source symbols, and W_i=(17z_i-60+20s_i)/32. For the one fixed
  ordinary output W(0)=W_0, its literal orbit W(t)=S^t(W_0) satisfies
  W(7i)=W_i and has infinitely many consecutive qualifying L9154
  windows with b=c=2 and C=92, starting at any literal anchor a>=0.
  Specifically, with V=W(a), let T be the least nonnegative integer
  satisfying V^3*27^T<=2^92*32^T. Choose the first N>=max(77,T)
  for which W(a+N) is odd. Then N<=max(77,T)+5 and (a,N)
  qualifies. Repeat from a+N on this same output. Hence W is divergent
  H2 and 2<=W_0<r. This is a statement about W, not the designated
  remainder (13r-c_0)/128 or an arbitrary H2 source.
status: proved
tier: 0
depends_on:
  - L9154
  - L9158
created: 2026-10-28T23:20:00Z
updated: 2026-10-28T23:36:24Z
---

# L9166 The 17/32 recoding pays consecutive native windows

[[theory/g2_divergence/native_remainder/_index|..]]

[[theory/g2_divergence/native_remainder/L9166_recoding_consecutive_windows/_proof|_proof]]: Two zeros per aligned block bound every shifted count prefix; positive-three height contraction and a gain threshold pay every restart.

***

The [[theory/g2_divergence/native_remainder/L9166_recoding_consecutive_windows/_proof|proof]]
pays height again at each literal restart and keeps one original output.

**Standing.** Author-recorded, tier 0, using the author-recorded L9154
consumer and L9158 recoding. No independent or formal verification is
claimed. Binary extraction and the designated remainder's estimate remain
open; the output need not lie in the binary source language.

**How to verify.** Read the proof and run the
[[research/g2_native_remainder/reduced_shadow_renewal/evidence/_index|finite phase controls]]:

    uv run --no-sync python wiki/research/g2_native_remainder/reduced_shadow_renewal/evidence/main.py

**Research role and roadmap.** The
[[research/g2_native_remainder/reduced_shadow_renewal/recodings|recoding argument]]
prices one-time phase selection and delayed entry separately.
