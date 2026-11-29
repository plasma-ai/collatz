---
name: theory/g0_cycles/L1090_full_tail_head_nonvanishing
title: "Actual full-tail heads cannot vanish"
desc: "Nonvanishing of every transformed head from the actual rational cycle, in coprime and noncoprime cells."
tags: []
sources: []
id: L1090
statement: "Let 2<=K<A and 0=q_0<...<q_(K-1)<A define the actual rational shortcut-map cycle y_i. Set C_i=floor(Ai/K), C_K=A, g=gcd(A,K), choose 1<=h<K and u with Ah-Ku=g, and let Uv_i=2^(C_(i+1)-C_i)v_(i+1) cyclically. With a_i=2^(q_i-C_i), v_i=a_i y_i, S=2^(-min_i(q_i-C_i)), M=2^u U^(-h), b=2S(1-M)a and x=2S(1-M)v, put Q=(sum_i b_i 3^(K-1-i)2^C_i)/(2^A-3^K). Then Q=x_0 and each head (3Q+b_0)3^j+sum_(i=1)^j b_i3^(j-i)2^C_i equals 2^C_(j+1)x_(j+1) and is nonzero, for 0<=j<K, using C_K=A and x_K=x_0."
status: proved
tier: 0
lean: Collatz.L1090.claim
depends_on: []
created: 2026-10-24T00:00:00Z
updated: 2026-11-24T18:27:42Z
---

# Actual full-tail heads cannot vanish

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1090_full_tail_head_nonvanishing/_proof|_proof]]: Proof of the stated claim, with its exact scope and inputs.

[[theory/g0_cycles/L1090_full_tail_head_nonvanishing/evidence/_index|evidence/]]: Entry point for the relevant shared exact checks; finite coverage is stated explicitly.

***

## Statement

Let 2<=K<A and 0=q_0<...<q_(K-1)<A define the actual rational shortcut-map cycle y_i. Set C_i=floor(Ai/K), C_K=A, g=gcd(A,K), choose 1<=h<K and u with Ah-Ku=g, and let Uv_i=2^(C_(i+1)-C_i)v_(i+1) cyclically. With a_i=2^(q_i-C_i), v_i=a_i y_i, S=2^(-min_i(q_i-C_i)), M=2^u U^(-h), b=2S(1-M)a and x=2S(1-M)v, put Q=(sum_i b_i 3^(K-1-i)2^C_i)/(2^A-3^K). Then Q=x_0 and each head (3Q+b_0)3^j+sum_(i=1)^j b_i3^(j-i)2^C_i equals 2^C_(j+1)x_(j+1) and is nonzero, for 0<=j<K, using C_K=A and x_K=x_0.

## Standing and scope

Author-recorded proof, tier 0. The argument is in [_proof.md](_proof.md).
The declaration named in the `lean:` field, `Collatz.L1090.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are retained,
so the card is author-recorded (tier 0).

This is an actual-orbit identity. It holds for rational and negative cycles too, so it is not an integer-cycle exclusion.

## Evidence

From the repository root, run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1090_full_tail_head_nonvanishing/evidence/main.py
```

The checker re-executes the transforms checks described in
[[research/g0_cycles/integer_cycle_divisibility/evidence/_index|the shared exact-evidence contract]].
These are author checks, not independent verification. Their finite coverage
does not replace any unbounded deduction in the proof.

## Roadmap

The stated claim has no remaining mathematical obligation. The
[[research/g0_cycles/integer_cycle_divisibility/_index|whole-cycle sketch]] still lacks an integer-preserving
reduction for unrestricted words; this claim does not supply that reduction.
