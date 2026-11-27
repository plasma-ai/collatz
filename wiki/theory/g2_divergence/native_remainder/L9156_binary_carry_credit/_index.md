---
name: theory/g2_divergence/native_remainder/L9156_binary_carry_credit
title: L9156 A binary original pays a positive normalized carry
desc: The first source switch has an explicit valuation price and forces positive carry at all later clocks; rational exit comparisons expose the missing upper payment.
tags: []
sources: []
id: L9156
statement: |
  Let S(z)=3z/2 on even integers and S(z)=(z+1)/2 on odd integers.
  Suppose one ordinary integer r>=2 has an infinite native word made of
  M_0=1101110 and M_1=1110110, where 1 denotes the even branch. Put
  q=128, p=243, lambda=p/q, z_i=S^(7i)(r), c_i=172-36s_i,
  R_i=(13z_i-c_i)/128, and fix Y(t)=S^t(R_0). Let
  M(t)=3^O(0,t)/2^t, G(t)=Y(t)/M(t), F_i=R_i/lambda^i,
  K_i=5i-O(0,7i), B_i=3^K_i Y(7i)-R_i.
  Then 2<=R_0<r, R_0<=F_i<R_0+172/115, and B_i>=0.
  The first change of source symbol occurs at the finite index
  m=floor(v2(115r+c_0)/7). For delta=(252/115)lambda^(-m-1),
  B_i/lambda^i>delta for i>=m+1. More strongly,
  G(t)-F_i>delta for every t>=7(m+1) and every i>=0.
  The synchronized carry recurrence is
  128B_(i+1)=243B_i+3^K_(i+1)E_i-(2c_i-c_(i+1)),
  where E_i is the actual seven-step output deposit. No bound on K_i
  or on the upper carry is assumed or concluded.
  For t=7i+h, 0<=h<7, put K=5i-O(0,t),
  B=2^h 3^K Y(t)-R_i and a=(c_i-128B)/13. If the rational
  2-adic integer a first leaves the binary native language after L legal
  initial bits, with L finite, then v2(Y(t))<=L-7-h.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T20:43:00Z
updated: 2026-10-28T21:03:33Z
---

# L9156 A binary original pays a positive normalized carry

[[theory/g2_divergence/native_remainder/_index|..]]

[[theory/g2_divergence/native_remainder/L9156_binary_carry_credit/_proof|_proof]]: The first source switch has an explicit valuation price and forces positive carry at all later clocks; rational exit comparisons expose the missing upper payment.

***

The [[theory/g2_divergence/native_remainder/L9156_binary_carry_credit/_proof|proof]]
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
