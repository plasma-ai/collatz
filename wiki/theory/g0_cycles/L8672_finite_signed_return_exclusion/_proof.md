---
name: theory/g0_cycles/L8672_finite_signed_return_exclusion/_proof
desc: Exact reachable closure and minimum-anchor propagation certify every possible reflection from eligible critical seeds.
created: 2026-10-28T08:32:06Z
updated: 2026-10-28T08:32:06Z
---

# theory/g0_cycles/L8672_finite_signed_return_exclusion/_proof

Every odd-reflection closed walk has a critical vertex $-a$ with
$0<3a<B$, and all its vertices have valuation $v_3(B)$, by L8671.
There are finitely many critical seeds for each fixed $t$. Generate the
entire graph reachable from all critical seeds by both allowed edges.
The implementation records every reached vertex and expands all its
successors. A state-count or bit cutoff raises failure in the return
checker. For $t\le20$ no cutoff is reached, so the generated sets are
closed, not truncated searches for cycles of bounded length.

Keep only seeds with the necessary ternary valuation. Propagate at each
vertex the least positive magnitude of a seed reaching it along
unreflected edges. Initially the label of $-a$ is $a$; an unreflected
edge copies a smaller label to its endpoint. These positive integer
labels decrease finitely often on a finite graph. At termination they
are exactly the minimum reachable seed magnitudes: each propagated
label has a real path, and induction along any finite path gives the
opposite inequality. Any finite unreflected path from a critical seed
stays positive after its first edge, so its reflected endpoint is negative.

Check every reflected edge from every labeled vertex. Its endpoint
magnitude is smaller than the stored minimum. Therefore it is smaller
than every eligible seed magnitude reaching that vertex, proving the
statement for all finite unreflected paths, including arbitrary laps
around any unreflected cycle. The computation uses exact integers.

The complete reachable graph sizes at $t=1,\ldots,20$ are

```text
0, 0, 4, 3, 23, 18, 119, 135, 431, 518,
1853, 1597, 7111, 8202, 29287, 32661, 118385, 93680, 469889, 525575.
```

`difference_graph.py` constructs the graph;
`return_monotonicity.py` performs the least-anchor check. Both are retained
under `wiki/research/g0_cycles/shared_integer_values/cyclic_algebra/evidence/util/`.
The default and quick entry points recompute the whole finite scope and
fail if any counterexample or cutoff occurs. These counts alone are
not certificates; successful closure and edge comparisons are required.

To exclude an odd-reflection closed walk, start at a critical vertex on
it. Follow the walk until the next reflection. The inequality gives a
new, smaller critical magnitude. Its valuation remains $v_3(B)$, since
every vertex of the walk has that valuation. Iterate through successive
reflections. A finite closed walk would give a cyclic strict decrease of
positive integers, impossible. Finally, the actual connected two-sheet
unit system maps to such a walk by L8671.
