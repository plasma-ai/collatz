---
name: theory/spine_potential/L10493_ge_finite_nonvanishing
title: "Finite nonvanishing certificates for binary carry forms"
desc: "Exact residual valuation and source-congruence certificates, with the complete real height consumer."
tags: []
sources: []
id: L10493
statement: |
  Put p=243,q=128,R=115 and let n,d,s be nonnegative integers. For ordinary integer states q y_(j+1)=p y_j+R epsilon_j,
  epsilon_j in {0,1}, and nonzero P(X)=sum_(i=0)^d c_i X^i in Z[X], write
  Y_n=sum_i c_i y_(n+i), r_n=sum_i c_i epsilon_(n+i), and
  E=max(sum_i max(c_i,0),sum_i max(-c_i,0)). If r_n,...,r_(n+s-1)=0,
  then q^s divides Y_n. If also t=v2(r_(n+s))<7 and all states used through
  n+d+s+1 are integral, v2(Y_n)=7s+t. If every state is 106 mod115, put
  t0=(106 P(1) q^(-s)) mod115 in {0,...,114} and m=min(t0,115-t0).
  Then |Y_n|>=m q^s; in particular m>0 certifies nonvanishing.
  For an infinite positive ordinary survivor, C=lim rho^(-j)y_j lies in
  (y_0,y_0+1), and |Y_n-C rho^n P(rho)|<E, rho=p/q. Thus a certificate
  of a nonzero Y_n with this real upper bound at most its stated lower
  bound is impossible.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T16:55:00Z
updated: 2026-10-28T17:02:14Z
---

# Finite nonvanishing certificates for binary carry forms

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10493_ge_finite_nonvanishing/_proof|_proof]]: Exact residual valuation and source-congruence certificates, with the complete real height consumer.

***

**Standing.** Author-recorded, tier 0. The complete [proof](_proof.md) has no independent verification or Lean warrant.

The [[research/spine_potential/ge_bin_source_forms/_index|source-form argument]] explains the role of this statement.

## Roadmap

Nonvanishing is available at arbitrary coefficient height. The open selection problem must pay that height and the unchanged source simultaneously.

## How to verify

Read the proof and its exact hypotheses. The [[research/spine_potential/ge_bin_source_forms/evidence/_index|shared evidence]] checks finite identities, controls and retained witnesses; it does not prove a universal form supplier. From the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/ge_bin_source_forms/evidence/main.py
~~~
