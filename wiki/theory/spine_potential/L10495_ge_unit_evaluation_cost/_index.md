---
name: theory/spine_potential/L10495_ge_unit_evaluation_cost
title: "Unit evaluation and the forced integral correction"
desc: "Small initial real evaluation is explicit; fitting actual digits forces a separately paid integer correction."
tags: []
sources: []
id: L10495
statement: |
  For every d>=1, with p=243,q=128,rho=p/q, there is V_d in Z[X], degree
  at most d, with q^d V_d(rho)=1, coefficients |c_i|<=121 for i<d,
  |c_d|<=136, and ||V_d||_1<=121d+136. For finite ordinary integer states
  q y_(j+1)=p y_j+115epsilon_j, with bits epsilon_j and y_0=106 mod115,
  write Y_0(V)=sum_i V_i y_i. For s>=1, a polynomial P=V_d+(qX-p)Q,
  Q in Z[X], of degree at most d fitting s zero digit residuals obeys
  115||Q||_1 >= q^s-|Y_0(V_d)|. Such an integral correction need not exist
  without an additional feasibility hypothesis: y_0=1114111, word 11,
  d=s=1 is a counterexample. The proposed bound ||Q||_1<=121(d+s)+136
  also fails at d=13,s=4 on the source y_0=44845516219039159071969236150648831
  with 18-digit prefix 111100000010110001.
status: proved
tier: 0
depends_on: ["L10493", "L10494"]
created: 2026-10-28T16:55:00Z
updated: 2026-10-28T17:02:14Z
---

# Unit evaluation and the forced integral correction

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10495_ge_unit_evaluation_cost/_proof|_proof]]: Small initial real evaluation is explicit; fitting actual digits forces a separately paid integer correction.

***

**Standing.** Author-recorded, tier 0. The complete [proof](_proof.md) has no independent verification or Lean warrant.

The [[research/spine_potential/ge_bin_source_forms/_index|source-form argument]] explains the role of this statement.

## Roadmap

Exact tiny evaluation is not the supplier. A source-conditioned joint choice of evaluation numerator, orbit value and affordable integral lift is still needed.

## How to verify

Read the proof and its exact hypotheses. The [[research/spine_potential/ge_bin_source_forms/evidence/_index|shared evidence]] checks finite identities, controls and retained witnesses; it does not prove a universal form supplier. From the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/ge_bin_source_forms/evidence/main.py
~~~
