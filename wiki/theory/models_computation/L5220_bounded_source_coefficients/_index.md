---
name: theory/models_computation/L5220_bounded_source_coefficients
title: "L5220: the bounded raw coefficient exception"
desc: "The bounded raw coefficient exception; exact scope at author standing."
tags: []
sources: []
id: "L5220"
statement: "Let q be a binary cyclic word of length p with 0<k=sum(q)<p, r=p-k, (Pv)_i=v_(i-1), and B=P-diag(q). Fix a binary word u with Z zeros and O ones such that rO-kZ is nonzero. For an integer vector v, the coefficient trajectory under repeated u, using B for zero and B+I for one without rebasing, is bounded if and only if (B^2+B+I)v=0. This rational kernel has dimension two when 6 divides 2p-k and dimension zero otherwise. Every coefficient trajectory from this kernel has at most six values, even for arbitrary branch sequences; no scalar closure or height conclusion is included."
status: "proved"
tier: 0
depends_on: ["L5219"]
created: "2026-10-27T18:11:15Z"
updated: 2026-10-27T18:13:17Z
---

# L5220: the bounded raw coefficient exception

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5220_bounded_source_coefficients/_proof|_proof]]: The bounded raw coefficient exception.

***

**Standing.** Author-recorded tier 0. The
[[theory/models_computation/L5220_bounded_source_coefficients/_proof|complete argument]] states the exact scope. No independent
verification or cycle-exclusion result is claimed.

The restriction is on raw coefficient transport. It does not exclude adaptive integer row rewrites or a change of winding.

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
