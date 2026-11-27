---
name: theory/models_computation/fixed_source_rigidity/L11290_solenoid_saturation
title: "L11290: binary survivor graphs have full multiplicative saturation"
desc: "The exact dyadic solenoid graph retains the ordinary-integer leaf, while adjoining the second multiplication by unweighted saturation fills the entire solenoid."
tags: []
sources: []
id: L11290
statement: "For (p,q) in {(9,8),(243,128),(2187,2048)}, c=p-q and S_2=(R x Q_2)/diagonal Z[1/2], let X be the graph classes of R(e)=-(c/p)*sum e_j*(q/p)^j in R and V(e) of the same sum in Q_2, e_j in {0,1}. Then X is compact, its coding identifies only the two constant endpoints, and (p/q)X=X. Its intersection with the image of R x {0}, away from zero, is nonempty exactly when the q-adic survivor set contains an ordinary integer other than 0,-1. Neither pX nor qX is contained in X, as shown by the rational witnesses in the proof. Moreover closure(union_(j in Z) q^j X)=S_2. Thus this saturation loses the binary restriction without assuming an ordinary positive survivor. No general source-sensitive dynamical rigidity theorem is refuted."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T07:00:00Z
updated: 2026-10-29T07:24:30Z
---

# L11290: binary survivor graphs have full multiplicative saturation

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11290_solenoid_saturation/_proof|_proof]]: The exact dyadic solenoid graph retains the ordinary-integer leaf, while adjoining the second multiplication by unweighted saturation fills the entire solenoid.

***

**Standing.** Author-recorded tier 0. The argument is not independently verified.

## How to verify

Read the self-contained [_proof.md](_proof.md), including its scope and content calculations.
The finite checks run from the repository root:

    uv run --no-sync python wiki/research/models_computation/source_arithmetic_tools/rigidity/evidence/main.py --quotient-only

The [[research/models_computation/source_arithmetic_tools/rigidity/evidence/_index|evidence page specifies the checked finite domains]]. Finite checks supply no eventual source bound.

## Roadmap

This saturation barrier is proved at author scope. A replacement must preserve the bounded real band and actual integer lift quantitatively. The [[research/models_computation/source_arithmetic_tools/rigidity/survivor_intersections|survivor analysis keeps the remaining ordinary-integer exclusion open]].
