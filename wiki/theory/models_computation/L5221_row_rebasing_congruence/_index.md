---
name: theory/models_computation/L5221_row_rebasing_congruence
title: "L5221: the full integer row-rebasing congruence"
desc: "The full integer row-rebasing congruence; exact scope at author standing."
tags: []
sources: []
id: "L5221"
statement: "Let q be a binary cyclic word of length p with 0<k=sum(q)<p and D=2^p-3^k>0. Put B=P-diag(q) and R=2B-I. For D>1 set w_0=1 and w_(i+1)=(1+2q_i)2^(-1)w_i modulo D, and tau(v)=sum(w_i v_i). Then delta is in R Z^p exactly when tau(delta)=0 modulo D, and tau((B+eI)v)=(1+2e)2^(-1)tau(v). For any actual integer source at nonzero odd offset s, (v,c)->(v+R eta,c-q^t eta) preserves its represented label. For a unit source the canonical pairs v=tau e_0, c=y-n_0 tau give a finite extension of every bounded literal integer orbit graph. A given output cycle of length l and odd count o lifts to a closed certificate after the order of 3^o 2^(-l) modulo D/gcd(D,tau) traversals. This supplies no new output cycle."
status: "proved"
tier: 0
depends_on: ["L5219"]
created: "2026-10-27T18:11:15Z"
updated: 2026-10-27T18:13:17Z
---

# L5221: the full integer row-rebasing congruence

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5221_row_rebasing_congruence/_proof|_proof]]: The full integer row-rebasing congruence.

***

**Standing.** Author-recorded tier 0. The
[[theory/models_computation/L5221_row_rebasing_congruence/_proof|complete argument]] states the exact scope. No independent
verification or cycle-exclusion result is claimed.

The congruence permits exact row re-pairing and arbitrary winding while exposing why unrestricted normalization alone is not a cycle supplier.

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
