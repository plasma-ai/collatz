---
name: theory/models_computation/fixed_source_rigidity/L11314_fixed_source_branch_flow
title: "L11314: Fixed-source branch flow and positive sections"
desc: "An exact two-series equation characterizes one positive ordinary survivor and retains each finite terminal monomial."
tags: []
sources: []
id: "L11314"
statement: "For coprime integers p>q>1, c=p-q and an ordinary integer s>=1, the equation z(A(z^q)-A(z^p))+B(z^q)-B(z^p)=z^(s+1) has a solution A,B in `z C[[z]]` if and only if s admits an infinite integral binary path q y_(j+1)=p y_j+c e_j. The solution is unique, with A=sum_(e_j=0) z^((y_j+e_j)/q) and B=sum_(e_j=1) z^((y_j+e_j)/q), both 0/1 series. Each finite prefix has right side z^(s+1)-z^(y_L+1), and the infinite solution satisfies the positive section equations (P) and (Q) in the proof."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-30T00:45:26Z"
updated: 2026-10-30T00:52:49Z
---

# L11314: Fixed-source branch flow and positive sections

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11314_fixed_source_branch_flow/_proof|_proof]]: Complete author argument for fixed-source branch flow and positive sections.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean verification is claimed.

For coprime integers p>q>1, c=p-q and an ordinary integer s>=1, the equation z(A(z^q)-A(z^p))+B(z^q)-B(z^p)=z^(s+1) has a solution A,B in `z C[[z]]` if and only if s admits an infinite integral binary path q y_(j+1)=p y_j+c e_j. The solution is unique, with A=sum_(e_j=0) z^((y_j+e_j)/q) and B=sum_(e_j=1) z^((y_j+e_j)/q), both 0/1 series. Each finite prefix has right side z^(s+1)-z^(y_L+1), and the infinite solution satisfies the positive section equations (P) and (Q) in the proof.

Read [_proof.md](_proof.md) for the complete argument and its hypotheses.


## Roadmap

The stated result is complete at author-recorded scope. The
[[research/models_computation/source_arithmetic_tools/rigidity/functional_survivors/_index|fixed-source functional sketch]]
distinguishes it from the unresolved useful-height and native-intersection
problems. No source-uniform shift, time or term-count height bound follows.

The [[research/models_computation/source_arithmetic_tools/rigidity/functional_survivors/evidence/_index|finite evidence]]
checks the listed identities and controls; it does not replace the all-orders
proof. From the repository root:

    uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/rigidity/functional_survivors/evidence/main.py
