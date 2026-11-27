---
name: theory/models_computation/fixed_source_rigidity/L11311_cheap_source_reading_precision
title: "L11311: the exact precision of a cheap source reading"
desc: "Cheap contacts identify one effective source residue, which may lose binary precision relative to the full prefix."
tags: []
sources: []
id: "L11311"
statement: "Let p be odd and q>=2 be a power of two, with p>q, and fix a binary prefix of length R+k and its least realizing integer residue s_* modulo M=q^(R+k). For lambda in its integer contact kernel write q^R Phi^(s)(lambda)=s alpha(lambda)+gamma(lambda). Let S>=1 and let C be any selected collection of rows of l1 norm at most M/[p^R(S+1)]. If alpha vanishes on C then gamma does too. Otherwise let a0=min_{lambda in C, alpha!=0}v2(alpha), M0=M/2^a0 and s0=s_* modulo M0 in [0,M0). Then M0 is an integer greater than S, and the common integer zeros in [1,S] of all rows in C form {s0} if 1<=s0<=S and the empty set otherwise. In particular the full prefix modulus is read only when a0=0."
status: "proved"
tier: 0
depends_on: ["L11310"]
created: "2026-10-29T22:04:17Z"
updated: 2026-10-29T22:09:38Z
---

# L11311: the exact precision of a cheap source reading

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11311_cheap_source_reading_precision/_proof|_proof]]: Complete author argument, with the original-source and finite-scope limitations retained.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean proof is claimed.

Cheap contacts identify one effective source residue, which may lose binary precision relative to the full prefix.

Read [[theory/models_computation/fixed_source_rigidity/L11311_cheap_source_reading_precision/_proof|the complete argument]]. The
[[research/models_computation/source_arithmetic_tools/rigidity/geometric_rows/_index|source-sensitive acquisition sketch]] distinguishes
this proposition from the remaining original-source rigidity problem.

**Dependency role.** [[theory/models_computation/fixed_source_rigidity/L11310_finite_geometric_consumer/_index|L11310]] supplies the strict finite real upper bound.

## Roadmap

The stated proposition is complete. Its finite controls are replayed by
the [[research/models_computation/source_arithmetic_tools/rigidity/geometric_rows/evidence/_index|focused evidence]], whose finite scope
does not certify an unbounded acquisition statement. The general useful-row
supplier, uniform shifts and transfers to other orbit classes remain open.

    uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/rigidity/geometric_rows/evidence/main.py
