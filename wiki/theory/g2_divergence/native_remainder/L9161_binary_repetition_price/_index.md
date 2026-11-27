---
name: theory/g2_divergence/native_remainder/L9161_binary_repetition_price
title: L9161 A repeated block forces an original-height price
desc: Congruent repeated binary blocks give a linear factor-complexity lower bound and exclude a full Thue-Morse code for one ordinary source.
tags: []
sources: []
id: L9161
statement: |
  Let p=243,q=128 and let positive integers u_i satisfy
  q u_(i+1)=p u_i+d_i with d_i in {106,107}.
  If equal length-m digit blocks start at i<j, then q^m divides u_j-u_i.
  If P(m) is the number of distinct length-m factors of the infinite digit
  word, then q^m<lambda^P(m)(u_0+1), lambda=p/q, and
  liminf P(m)/m>=log(q)/log(lambda).
  For a Thue-Morse digit word and m=2^k, P(m)<=4m; already its
  length-5m positive ordinary prefix requires
  u_0+1>(q^5/p^4)^m. Since q^5>p^4, no fixed positive ordinary
  u_0 has the full Thue-Morse code.
  This does not exclude arbitrary binary words.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T20:43:00Z
updated: 2026-10-28T21:03:33Z
---

# L9161 A repeated block forces an original-height price

[[theory/g2_divergence/native_remainder/_index|..]]

[[theory/g2_divergence/native_remainder/L9161_binary_repetition_price/_proof|_proof]]: Congruent repeated binary blocks give a linear factor-complexity lower bound and exclude a full Thue-Morse code for one ordinary source.

***

The [[theory/g2_divergence/native_remainder/L9161_binary_repetition_price/_proof|proof]]
records the stated conditional scope.

**Standing.** Author-recorded, tier 0. No independent examination or formal
verification is claimed. This result does not prove L528 or supply an
infinite chain of native returns.

**Research role.** The
[[research/g2_native_remainder/transported_defects/_index|transported-defect argument]]
explains how this result changes the source-payment problem and what remains
unproved.

**How to verify.** Read the proof and run the
[[research/g2_native_remainder/transported_defects/evidence/_index|exact finite controls]]:

    uv run --no-sync python wiki/research/g2_native_remainder/transported_defects/evidence/main.py

The executable checks the stated finite witnesses and arithmetic identities.
The analytic proof, rather than a finite search, supports the infinite
conditional statements.

## Roadmap

The stated result is closed at author standing. The research argument retains
the original-dependent renewal and future-height obligations.
