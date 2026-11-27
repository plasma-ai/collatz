---
name: theory/g2_divergence/native_remainder/L9164_fixed_remainder_recoding_barrier
title: L9164 Bounded carry cannot universally repair the 13/128 recoding
desc: Constant rational inputs force the original remainder intercept, and an arbitrarily late switch then forces a four-one output block.
tags: []
sources: []
id: L9164
statement: |
  Let S(z)=3z/2 on even 2-adic integers and S(z)=(z+1)/2 on odd ones.
  In the binary source class 128*z_(i+1)=243*z_i+c_(s_i), with
  c_0=172 and c_1=136, there is no universal recoding of every source
  tape with Y_i=(13/128)z_i+beta_i satisfying all of the following:
  all beta_i are dyadic and uniformly bounded in real absolute value;
  beta_0 is determined by a finite source prefix; all Y_i are 2-adic
  integers; and Y_(i+1)=S^7(Y_i) follows actual native blocks with
  exactly five even-branch letters in every seven steps. History-dependent
  carries are allowed. For every finite initial-prefix depth d, the
  forced failure has a positive ordinary finite-cylinder witness with
  source code 0^(d+1)10 and its originally paid remainder output.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T23:20:00Z
updated: 2026-10-28T23:36:24Z
---

# L9164 Bounded carry cannot universally repair the 13/128 recoding

[[theory/g2_divergence/native_remainder/_index|..]]

[[theory/g2_divergence/native_remainder/L9164_fixed_remainder_recoding_barrier/_proof|_proof]]: The two constant tapes determine the initial intercept, after which the actual late-switch output cannot be altered by carry choices.

***

The [[theory/g2_divergence/native_remainder/L9164_fixed_remainder_recoding_barrier/_proof|proof]]
allows all 21 native five-one deposits. Its special-slope obstruction
does not assume a single carry per future context.

**Standing.** Author-recorded, tier 0. No independent examination or formal
verification. This obstruction does not refute the fixed remainder's
weaker count/height/product window supplier or a recoding restricted to
one unknown positive ordinary tape.

**How to verify.** Read the proof and run the
[[research/g2_native_remainder/reduced_shadow_renewal/evidence/_index|exact finite controls]]:

    uv run --no-sync python wiki/research/g2_native_remainder/reduced_shadow_renewal/evidence/main.py

**Research role and roadmap.** The
[[research/g2_native_remainder/reduced_shadow_renewal/recodings|larger-alphabet repair]]
still has no arbitrary-depth slope bound or shrinking construction.
