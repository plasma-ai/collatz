---
name: theory/g2_divergence/L4339_primitive_prefix_pullback_content/_proof
title: Full primitive content under prefix pullback — proof
desc: |
  Exact argument, full coefficient accounting and control scope.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Full primitive content under prefix pullback — proof

***

The leading coordinate being odd implies that A, c and A' are odd. First
divide both coordinates of F by the full local content c. If a prime
dividing A' divided the second resulting coordinate, it would divide
\(2^TB'\), contrary to \(\gcd(A',B')=1\) and the oddness of A'. Thus

\[
 \gcd(a_TA',E_TA'+2^TB')=\gcd(a_T,E_TA'+2^TB').
\]

Modulo a_T, the second coordinate equals \(2^T(A'y+B')\), by the prefix
identity. Since a_T is odd, multiplication by \(2^T\) preserves its gcd.
This proves the formula, including every prime power. Division gives both
displayed primitive coordinates; no coordinate is replaced by its value at z.

The proof also covers a zero evaluated row: in that case
\(h=a_T\), and the primitive row is a signed copy of \((1,-z)\).
It does not prove nonzero evaluation.

## The content congruence has a short zero direction

Forcing \(h=a_T\) means \(A'y+B'\equiv0\pmod{a_T}\). The vector
\((1,-y)\) satisfies this with exact zero evaluation. Every nonzero
evaluation in the congruence has absolute value at least a_T, so

\[
 \max(|A'|,|B'|)\ge \frac{a_T}{y+1}.
\]

A homogeneous short-vector argument may therefore find only the zero line.
A large coefficient-kernel dimension does not remove this issue: many of
its vectors may have zero two-coordinate image. A useful supplier must pay
for a representative outside that line and keep its entire c and h.

For ternary prefixes \(a_T=3^{O_T}\), so h is three-primary. For quinary
prefixes it is five-primary, and for the signed map the same proof applies
with the signed deposit. None of these statements restricts the primes in c.
The evidence checks 1515 complete-coordinate identities in these three
settings; the proof is the elementary gcd argument above.
