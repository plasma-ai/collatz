---
name: theory/models_computation/L5208_balanced_integer_seam_graph
title: "L5208: complete bounded integer seam graphs"
desc: "All balanced lengths and repetitions are decided by a finite integer graph; a positive-winding loop gives literal maximum descent without a rational transfer."
tags: []
sources: []
id: L5208
statement: "Let T_{m,s}(n)=n/2 for even n and (mn+s)/2 for odd n, with positive odd m and odd s. Let (n_i) be a positive integer cycle of displayed period p, maximum M, and nonzero weight E=sum_i (ell*(n_i mod 2)-kappa), where ell>0 and 0<=kappa<=ell are integers. Choose either the strict states (i,x), 1<=x<n_i, or the global-height states (i,x), 1<=x<M. In either variant allow a matching-parity literal step, insertion of any positive-length zero-weight literal output path entirely in [1,M-1], and deletion of any positive-length zero-weight source path; every move must end at a state. All distinct move endpoints and shortest positive representatives are computable from finite words and bounded functional graphs without a path-length cutoff. A closed walk with positive source winding q emits a nonempty positive integer cycle of the same map, with maximum below M and weight qE. Such a walk exists exactly when an SCC contains a source-advancing edge. For m=3,s=1,ell=2,kappa=1, any such output is nonterminal."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T11:10:00Z
updated: 2026-10-27T13:43:36Z
---

# L5208: complete bounded integer seam graphs

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5208_balanced_integer_seam_graph/_proof|_proof]]: All balanced lengths and repetitions are decided by a finite integer graph; a positive-winding loop gives literal maximum descent without a rational transfer.

***

An SCC is a strongly connected component. The graph retains the actual
integer label at every seam. Its number of
vertices is sum_i(n_i-1) in the strict variant and p(M-1) in the
global-height variant; no bound polynomial in the bit length is claimed.
A match in the global-height variant must also end below M.
Inserted internal labels may exceed the source label held at that seam,
but must all remain below the source maximum.

**Standing.** Author-recorded tier 0. The [proof](_proof.md) establishes
completeness for this move class and its conditional descent, not the
existence of a successful walk on every hypothetical unit source.

For 3x+1 use ell=2, kappa=1. The terminal cycle has weight zero,
whereas every positive nonterminal integer cycle has positive weight.
The native controls instead use (ell,kappa)=(1,1) for the fixed cycle
of 3x-1 and (5,2) for the length-five terminal cycle of 5x+1.

## Verification

From the repository root run

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/evidence/main.py

The [[research/models_computation/finite_binary_carry_surgery/integer_seams|integer seam fixtures]] include an exact
failure of all pair moves and a successful longer-block repair at the
same offset, with the four native controls and complete endpoint tests.
They do not supply a unit countercycle.

The [[research/models_computation/finite_binary_carry_surgery/global_height_seams|global-height calibration]]
has a literal descent at offset 119 where the entire strict graph has no
advancing SCC. It shows why seam order is an additional restriction, not
an established classification of all finite integer surgery.

## Roadmap

[[theory/models_computation/L5212_balanced_seam_supplier/_index|L5212 records the open unit supplier]].
[[theory/models_computation/L5209_minimal_cycle_seam_rank/_index|The minimal-cycle rank]]
explains why the defining edge equalities alone cannot force a loop.
