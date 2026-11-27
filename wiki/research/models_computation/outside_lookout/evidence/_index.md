---
name: research/models_computation/outside_lookout/evidence
desc: |
  Re-runnable exact control cycles, abelian odometers and residuals,
  signed frame changes, and a finite integral frieze mutation graph.
tags: []
sources: []
created: 2026-10-26T04:57:36Z
updated: 2026-10-26T04:57:36Z
---

# research/models_computation/outside_lookout/evidence

[[research/models_computation/outside_lookout/_index|..]]

[[research/models_computation/outside_lookout/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/research/models_computation/outside_lookout/evidence/main.py
```

The driver uses Python integers, `fractions.Fraction` and the repository's
`Checker`. Its exact inputs are embedded, and it needs no network, source
PDF, generated output or private path. It completes in a few seconds or
less. It exits nonzero if any stated check fails; computational caps also
fail rather than returning an unfinished calculation as success.

The coverage is:

- Reconstruct the odd cycles of 3x-1 through 5 and 17, and 5x+1 through 13
  and 17, with exact valuations. Reconstruct their full shortcut cycles,
  where an odd step is `(m*x+c)/2` and an even step is `x/2`.
- Reconstruct the trivial odd 3x+1 cycle and the positive rational cycles
  through 19/5 and 5/7, including their actual 2-adic valuations. Recover
  each start independently by composition of its affine branches.
- Check signed unit determinants and complete cyclic frame products for
  every fixture. Check a negative frame entry on each nonconstant profile
  and the disjoint branch cones on the positive fixtures with values at
  least 1.
- For every subcritical fixture, stabilize each input `b+k*1` through the
  rational denominator, using both forward and reverse legal firing
  orders. Check final-state balance and the exact returning-input
  predicate. The two returning 5x+1 cycles are essential controls.
- Check both natural frieze orientations of the actual 7-to-11 step and
  the signed frame between the 11-to-17 and 17-to-13 steps. Check the
  peripheral failures at both 5x+1 control starts and both 3x-1 control
  starts after a column swap restores determinant one. Check the complete
  finite numerical mutation graph of the A3 seed `(3,5,3)` and its explicit
  path to a different all-one cluster.

These witnesses support the specific failures explained by the
[[research/models_computation/outside_lookout/abelian_stabilization|abelian
argument]] and the
[[research/models_computation/outside_lookout/frieze_mutation|frieze argument]].
The universal algebraic deductions are written there. The driver does not
prove a Collatz statement, certify a general source theorem, or replace
independent mathematical review.
