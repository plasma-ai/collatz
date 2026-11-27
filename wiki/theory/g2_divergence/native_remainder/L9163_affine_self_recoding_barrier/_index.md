---
name: theory/g2_divergence/native_remainder/L9163_affine_self_recoding_barrier
title: L9163 A bounded universal affine self-recoding cannot contract
desc: An isolated late input pulse forces slope at least one for same-clock two-deposit recodings, even with bounded history-dependent carry.
tags: []
sources: []
id: L9163
statement: |
  Let q>=2 be a power of two, p odd with q<p<2q, and c_0,c_1 distinct
  integers with Delta=|c_0-c_1|<q. Each binary tape has its unique
  2-adic integral coding q*x_(i+1)=p*x_i+c_(s_i).
  Suppose a universal recoding of every such tape has outputs in the
  same two-deposit class at the same block clock, with
  Y_i=alpha*x_i+beta_i. Assume alpha>0 is dyadic; the dyadic beta_i
  are uniformly bounded in real absolute value and have a common bounded
  power-of-two denominator; beta_0 is determined by a finite source
  prefix; and all Y_i are 2-adic integers. The beta_i may depend on
  history, rather than being one intercept per future context.
  Then alpha>=1. The conclusion concerns this universal recoding
  mechanism, not the existence of a positive ordinary infinite tape.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T23:20:00Z
updated: 2026-10-28T23:36:24Z
---

# L9163 A bounded universal affine self-recoding cannot contract

[[theory/g2_divergence/native_remainder/_index|..]]

[[theory/g2_divergence/native_remainder/L9163_affine_self_recoding_barrier/_proof|_proof]]: Two rational endpoints and a late isolated pulse force every positive universal self-recoding slope to be at least one.

***

The [[theory/g2_divergence/native_remainder/L9163_affine_self_recoding_barrier/_proof|proof]]
uses constant and single-pulse rational inputs required by universality.
It applies to the binary length-seven, length-three and length-eleven
source dictionaries. It does not apply to an output alphabet of 21 deposits.

**Standing.** Author-recorded, tier 0; no independent or formal verification.
The analytic pulse argument gives the all-depth result. Finite strategy
games are controls, not its proof.

**How to verify.** Read the proof and run the
[[research/g2_native_remainder/reduced_shadow_renewal/evidence/_index|exact controls]]:

    uv run --no-sync python wiki/research/g2_native_remainder/reduced_shadow_renewal/evidence/main.py

**Research role and roadmap.** The
[[research/g2_native_remainder/reduced_shadow_renewal/recodings|recoding repair]]
retains the larger-alphabet consistency gap and the original price.
