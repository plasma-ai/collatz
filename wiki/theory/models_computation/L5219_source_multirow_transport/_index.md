---
name: theory/models_computation/L5219_source_multirow_transport
title: "L5219: exact multirow source transport"
desc: "Exact multirow source transport; exact scope at author standing."
tags: []
sources: []
id: "L5219"
statement: "Let n_i be an integer cycle of T_s(n)=n/2 for even n and (3n+s)/2 for odd n, with nonzero odd s, cyclic parity q_i, period p and 0<k=sum(q_i)<p. Put r=p-k, (Pv)_i=v_(i-1), Q=diag(q_i), and B=P-Q. For integer v,c and y=n^t v+s c, with actual parity e, the updates v_next=(B+eI)v and c_next=((1+2e)c+e-q^t v)/2 are integral and represent T_s(y). Moreover det(zI-B)=z^r(z+1)^k-1, so B^r(B+I)^k=I and both coefficient matrices are unimodular. Coefficient return alone does not imply scalar or label return."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-27T18:11:15Z"
updated: 2026-10-27T18:13:17Z
---

# L5219: exact multirow source transport

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5219_source_multirow_transport/_proof|_proof]]: Exact multirow source transport.

***

**Standing.** Author-recorded tier 0. The
[[theory/models_computation/L5219_source_multirow_transport/_proof|complete argument]] states the exact scope. No independent
verification or cycle-exclusion result is claimed.

This identity allows more than two source references without losing actual parity or the scalar forcing term.

[[research/models_computation/finite_binary_carry_surgery/source_coefficient_dynamics|The source-construction analysis]] explains which
selection step this result constrains and which repairs remain outside it.

## Verification

From the repository root run

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/evidence/main.py

The common entry point reconstructs all fixtures and declared finite
classes with exact integer or rational arithmetic. The helper
`evidence/util/source_transport_checks.py` under the linked research owner
contains the entry calls; its sibling modules contain the input formulas
and active checks. It reads no cached success output. Universal statements
are warranted here by the written argument, not by the finite tests.

## Roadmap

No obligation remains for the stated author-level result. Supplying a
smaller nonterminal integer cycle from an arbitrary complete unit source
is open and is not part of this claim.
