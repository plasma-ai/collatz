---
name: theory/g0_cycles/L2073_joint_word_denominator
desc: "Two reduced conductors give the exact ordinary-source denominator; clearing their product alone does not impose unit forcing."
tags: []
sources: []
id: L2073
statement: |
  Let f be a positive exponent word of length t and total a, with
  2^a>3^t, and let R be an odd set of reversed letters. Let H>=1,
  f_i>=H+1 for i in R, and B=2^H. Let xbar and v be the unique cyclic
  solutions of xbar'=(3xbar+1)/2^f and v'=epsilon(3v-1)/2^f,
  where epsilon=-1 on R and +1 elsewhere. Write q=den(xbar),
  d=den(v), D=2^a-3^t, M=2^a+3^t, G_den=qd and
  G_H=gcd(D,B+1)gcd(M,B-1). Then gcd(q,d)=1, qd is prime to 6,
  and X=((B+1)xbar+(B-1)v)/2, Y=((B+1)xbar-(B-1)v)/(2B)
  reconstruct one positive odd-denominator rational ordinary source
  with constant half-height H and literal positive exponents.
  Every ordinary phase has reduced denominator
  delta=q/gcd(q,B+1) times d/gcd(d,B-1).
  Thus the source is integral exactly when q divides B+1 and d divides B-1.
  At reversal outputs put z=(xbar+v)/2 and let A_j be the total
  of the block through the next reversal. Every u_j=qd*z_j/2^A_j
  is a positive odd integer coprime to qd, even for a nonintegral source.
  The height-normalized core (G_H/qd)u_j has denominator exactly delta.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T02:00:00Z
updated: 2026-10-27T02:23:44Z
---

# theory/g0_cycles/L2073_joint_word_denominator

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2073_joint_word_denominator/_proof|_proof]]: Proof of L2073: Two reduced conductors give the exact ordinary-source denominator; clearing their product alone does not impose unit forcing.

***

The [proof](_proof.md) supplies the stated result.

**Verification.** Author-recorded, tier 0. No independent review or
formal verification is asserted. The
[[research/g0_cycles/global_large_reversal_returns/joint_conductors/evidence/_index|exact evidence]]
regenerates the named examples and checks the finite consequences;
it does not certify the infinite theorem by enumeration.

## Roadmap

The exact unit-source test is proved. Exclusion of all words passing
both divisibilities is open. The
[[research/g0_cycles/global_large_reversal_returns/joint_conductors/_index|joint-conductor sketch]]
keeps this distinction and the remaining arbitrary-word gap explicit.
