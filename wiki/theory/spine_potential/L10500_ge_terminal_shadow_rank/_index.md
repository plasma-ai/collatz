---
name: theory/spine_potential/L10500_ge_terminal_shadow_rank
title: "Terminal shadow and rational-rank nonvanishing"
desc: "A sharper real error after a residual fit and a rational-rank criterion for nonvanishing on the integral kernel."
tags: []
sources: []
id: L10500
statement: |
  Put p=243,q=128,R=115,rho=p/q, and let n,d,s be nonnegative integers.
  For a nonzero integral polynomial
  P=sum_(i=0)^d c_i X^i set Y_n=sum c_i y_(n+i),
  r_n=sum c_i epsilon_(n+i), and E=max(sum c_i^+,sum c_i^-).
  On an infinite positive ordinary recurrence q y_(j+1)=p y_j+R epsilon_j,
  epsilon_j in {0,1}, put C=lim rho^(-j)y_j. If s consecutive residuals
  r_n,...,r_(n+s-1) vanish, then q^s divides Y_n and
  |Y_n-C rho^n P(rho)|<rho^(-s) E.
  The same error bound holds with C_N=rho^(-N)y_N for a finite integral
  prefix when n+d+s<=N. Moreover, for d>=1,s>=1 and integral states
  through n+d+s, if Hhat[j,i]=epsilon_(n+j+i), 0<=j<=s,0<=i<d, has full row rank
  over Q, then Y_n is not identically zero on the integral residual
  kernel K={c in Z^(d+1): r_n=...=r_(n+s-1)=0}.
  Consequently every rank(K) independent integral family in K contains
  a member with nonzero Y_n.
status: proved
tier: 0
depends_on: ["L10493"]
created: 2026-10-28T20:06:14Z
updated: 2026-10-28T20:26:43Z
---

# Terminal shadow and rational-rank nonvanishing

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10500_ge_terminal_shadow_rank/_proof|_proof]]: A sharper real error after a residual fit and a rational-rank criterion for nonvanishing on the integral kernel.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
has no independent verification or Lean warrant.

The [[research/spine_potential/ge_bin_source_forms/_index|source-form sketch]] explains this statement's role
in the open GE_bin problem.

## Roadmap

The terminal estimate and rank criterion are proved. A sufficiently inexpensive spanning family remains open; the sign selection route seeks only one useful member.

## How to verify

Read the exact statement and its proof. The
[[research/spine_potential/ge_bin_source_forms/evidence/_index|shared finite evidence]]
replays the retained witnesses. It is not a universal supplier theorem.
From the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/ge_bin_source_forms/evidence/main.py
~~~
