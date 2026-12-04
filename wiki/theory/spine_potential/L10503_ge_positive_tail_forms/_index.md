---
name: theory/spine_potential/L10503_ge_positive_tail_forms
title: "Positive weighted tails certify nonvanishing"
desc: "A rational sign certificate for an integer auxiliary polynomial, with the complete terminal-shadow consumer and its zero-line exclusions."
tags: []
sources: []
id: L10503
statement: |
  Put rho=243/128, and let n,s be nonnegative integers.
  For a nonzero P(X)=sum_(i=0)^d c_i X^i in Z[X],
  define T_j(beta)=sum_(i=j)^d c_i beta^(i-j).
  The identity P(X)=T_0(beta)+(X-beta)sum_(j=0)^(d-1)T_(j+1)(beta)X^j
  holds for every beta. On positive states 128y_(j+1)=243y_j+115epsilon_j,
  epsilon_j in {0,1}, if every T_j(3/2)>=0, then P(rho)>0 and
  Y_n=sum_i c_i y_(n+i)>0. Alternatively, nonnegative T_j(rho)
  and the explicit condition P(rho)>0 suffice.
  Under either of these tail hypotheses, for an infinite positive
  ordinary source y_0, if sum_i c_i epsilon_(n+j+i)=0 for 0<=j<s, then
  128^s<=Y_n<(y_0+1)rho^n P(rho)+rho^(-s)E(P),
  E(P)=max(sum_i max(c_i,0),sum_i max(-c_i,0)).
  Consequently no such infinite source can admit, at arbitrarily large s,
  nonzero P of degree at most 2s fitting s residuals at n=0,
  with all T_j(3/2)>=0 and max_i|c_i|<=32^s.
status: proved
tier: 0
depends_on: ["L10500"]
created: 2026-10-28T20:06:14Z
updated: 2026-10-28T20:26:43Z
---

# Positive weighted tails certify nonvanishing

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10503_ge_positive_tail_forms/_proof|_proof]]: A rational sign certificate for an integer auxiliary polynomial, with the complete terminal-shadow consumer and its zero-line exclusions.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
has no independent verification or Lean warrant.

The [[research/spine_potential/ge_bin_source_forms/_index|source-form sketch]] explains this statement's role
in the open GE_bin problem.

## Roadmap

Nonvanishing and the sufficient price consumer are proved. Existence of suitably priced forms at unbounded scales is open; no whole-target proof is claimed.

## How to verify

Read the exact statement and its proof. The
[[research/spine_potential/ge_bin_source_forms/evidence/_index|shared finite evidence]]
replays the retained witnesses. It is not a universal supplier theorem.
From the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/ge_bin_source_forms/evidence/main.py
~~~
