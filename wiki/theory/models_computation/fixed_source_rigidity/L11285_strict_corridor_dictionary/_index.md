---
name: theory/models_computation/fixed_source_rigidity/L11285_strict_corridor_dictionary
title: "L11285: strict corridor for an ordinary binary survivor"
desc: "Exact correspondence with a rational-power band, retaining positive integer sources and the boundary exception."
tags: []
sources: []
id: L11285
statement: "Let p>q>=2 be coprime and c=p-q. An infinite path of positive ordinary integers q*y_(j+1)=p*y_j+c*e_j, e_j in {0,1}, exists if and only if some real xi>0 satisfies ||xi*(p/q)^j||<1/p for every j>=0. For each such path xi=(y0+(c/p)*sum_(j>=0)e_j*(q/p)^j)/q and y0=floor(q*xi). Conversely the nearest integers h_j give e_j=[xi*(p/q)^j-h_j<0] and y_j=q*h_j-e_j. Confinement to the closed band <=1/p is equivalent to confinement to the open band for a full positive orbit: any boundary encounter escapes the closed band in finitely many steps. Thus absence of these integer paths is equivalent to: for every xi>0 and every N>=0, some j>=N has ||xi*(p/q)^j||>1/p. No equivalence with a bare limsup lower bound is asserted."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T07:00:00Z
updated: 2026-10-29T07:24:30Z
---

# L11285: strict corridor for an ordinary binary survivor

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11285_strict_corridor_dictionary/_proof|_proof]]: Exact correspondence with a rational-power band, retaining positive integer sources and the boundary exception.

***

**Standing.** Author-recorded tier 0. The argument is not independently verified.

## How to verify

Read the self-contained [_proof.md](_proof.md), including its scope and content calculations.
The finite checks run from the repository root:

    uv run --no-sync python wiki/research/models_computation/source_arithmetic_tools/rigidity/evidence/main.py --quotient-only

The [[research/models_computation/source_arithmetic_tools/rigidity/evidence/_index|evidence page specifies the checked finite domains]]. Finite checks supply no eventual source bound.

## Roadmap

The dictionary is proved at author scope. Excluding the strict corridor remains open at the native ratios, with their initial cosets retained. The [[research/models_computation/source_arithmetic_tools/rigidity/survivor_intersections|integer-intersection analysis explains the limits of repetition and real-band arguments]].
