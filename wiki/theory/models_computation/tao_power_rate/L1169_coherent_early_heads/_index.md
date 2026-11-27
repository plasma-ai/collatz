---
name: theory/models_computation/tao_power_rate/L1169_coherent_early_heads
title: 'L1169: an actual family of coherent early heads'
desc: Before any fixed split alpha below log_2(3)/2, reached dyadic-frequency heads stay exponentially close to
  the uncancelled height law.
tags: []
sources: []
id: L1169
statement: Let sigma=log_2 3 and fix 0<alpha<sigma/2 and 2alpha<s<sigma. At ambient conductor n, k=floor(alpha n),
  r=floor(sn), xi=2^r, define c_k(A)=E[e(-xi Y_k/3^n)1_(A_k=A)] and p_k(A)=P(A_k=A). There exist C,c>0 such that
  sum_A|c_k(A)-p_k(A)|<=C exp(-cn) for all sufficiently large n. Consequently sum_A|c_k(A)|^2 is Theta(k^(-1/2));
  these are actual heads started at c_0, so uniform exponential decay of their unweighted energy at such splits
  is false.
status: proved
tier: 0
depends_on: []
created: '2026-10-24T19:38:39Z'
updated: 2026-10-24T19:49:20Z
---

# L1169: an actual family of coherent early heads

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L1169_coherent_early_heads/_proof|_proof]]: A finite fractional moment and an exact low-height phase lift prove a reachable early-head obstruction.

***

## Statement

For every fixed 0<alpha<(log_2 3)/2, choose 2alpha<s<log_2 3.
At k=floor(alpha n) and xi=2^floor(sn), use the actual head Y_k at
ambient conductor n from
[[theory/models_computation/tao_power_rate/notation|the offset-size conventions]].
Its height coefficients and the geometric-sum law obey

    ||c_k-p_k||_1<=C exp(-cn),
    ||c_k||_2^2=Theta(k^(-1/2)).

Here C,c depend on alpha,s, not n. The start is c_0=1_{A=0}; these
vectors are reached by the actual law.

## Standing and verification

**Proved, author-recorded (tier 0).** The
[complete proof](_proof.md) combines exact dyadic cancellation below
height floor(sn), a finite half moment of the contracting real sum, and
a geometric-sum Chernoff estimate. No independent review or Lean proof
is retained. Finite word enumeration and phase recursion are compared in
the [[research/models_computation/tao_power_rate/reached_energy|reached-energy tests]];
no floating data are premises of the asymptotic statement.

This excludes early unweighted energy contraction for reached inputs,
strengthening the scope of the unrelated generic high-input obstruction
in L1163. It does not refute (H), a later split, or the conditional
[[theory/models_computation/tao_power_rate/L1168_reached_energy_observation/_index|late observation criterion]].

## Roadmap

No gap remains in this early-head argument. A later estimate must retain
enough conductor to contract the surviving head, or prove a suitable
head/tail pairing. A diagonal weight bounded below by exp(-o(n)) on
these heights cannot make the early energy exponentially small.
