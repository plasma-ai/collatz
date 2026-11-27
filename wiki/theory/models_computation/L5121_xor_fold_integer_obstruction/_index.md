---
name: theory/models_computation/L5121_xor_fold_integer_obstruction
title: "L5121: every nonidentity contiguous XOR fold loses positive integrality"
desc: "Inputs 1, 4, and 8 defeat every contiguous parity-sum window of width greater than one."
tags: []
sources: []
id: L5121
statement: "For the shortcut Collatz map, let Q be the 2-adic parity itinerary, Phi its inverse, and M_k the sliding XOR of k consecutive bits. For every integer k>1, H_k=Phi composed with M_k composed with Q fails to map all positive integers into the positive integers. Explicitly H_k(1)=0 for k=0 mod 4, H_k(1)=-1 for k=2 mod 4, H_k(4)=1/3 for k=3 mod 4, and H_k(8)=7/3 for k=1 mod 4 and k>=5."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T08:11:11Z
updated: 2026-10-26T08:11:11Z
---

# L5121: every nonidentity contiguous XOR fold loses positive integrality

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5121_xor_fold_integer_obstruction/_proof|_proof]]: Three eventually periodic itineraries give the obstruction for all widths by their residues modulo four.

***

The [parity-word proof](_proof.md) gives an exact witness at every width
k>1. It is an author-recorded elementary proof, tier 0. It neither rules
out other block rules nor refutes a cycle-restricted integer transfer for
every odd-width rule.

The [[research/models_computation/integer_geometry_transfers/folding|quotient sketch]]
uses these folds because they commute with the shortcut map and are onto
the 2-adic domain. This result isolates the missing positive-integer
transfer even though the literal unit offset and successors are preserved.

## Verification

Read the general proof; it does not rely on a finite width cutoff.
The shared exact check supports its formulas at widths 2 through 21:

    uv run --no-sync python wiki/research/models_computation/integer_geometry_transfers/evidence/main.py

Run from the repository root. The checker is author evidence, not an
independent verification of the unbounded quantifier.

## Roadmap

The stated XOR-family obstruction is closed at author standing. Any
replacement must supply integer preservation on its actual domain and the
two other transfers in the linked cycle-shortening sketch.
