---
name: theory/models_computation/fixed_source_rigidity/L11320_survivor_counts_and_footprint
title: "L11320: Exact source counts and the logarithmic orbit footprint"
desc: "Weighted cylinder counting and late unique extension retain one ordinary source, whose infinite orbit gives a logarithmic lower count."
tags: []
sources: []
id: "L11320"
statement: "For coprime p>q>1 and binary recurrence q y_next=p y+(p-q)e, let R_n be the 2^n least source residues modulo M=q^n. For integer X>=1, N(X,n)=sum_(r in R_n)c_X(r), with c_X(0)=floor(X/M) and c_X(r)=max(0,1+floor((X-r)/M)) for r>0. When M>X it counts exactly the residues in [1,X], each having at most one extending child below X. If s>=1 has an infinite ordinary path, then N(X,n)>=floor(log_(p/q)((X+1)/(s+1)))+1 for all X>=s and all n."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-30T00:45:26Z"
updated: 2026-10-30T00:52:49Z
---

# L11320: Exact source counts and the logarithmic orbit footprint

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11320_survivor_counts_and_footprint/_proof|_proof]]: Complete author argument for exact source counts and the logarithmic orbit footprint.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean verification is claimed.

For coprime p>q>1 and binary recurrence q y_next=p y+(p-q)e, let R_n be the 2^n least source residues modulo M=q^n. For integer X>=1, N(X,n)=sum_(r in R_n)c_X(r), with c_X(0)=floor(X/M) and c_X(r)=max(0,1+floor((X-r)/M)) for r>0. When M>X it counts exactly the residues in [1,X], each having at most one extending child below X. If s>=1 has an infinite ordinary path, then N(X,n)>=floor(log_(p/q)((X+1)/(s+1)))+1 for all X>=s and all n.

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
