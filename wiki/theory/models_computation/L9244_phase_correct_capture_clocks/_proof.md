---
name: theory/models_computation/L9244_phase_correct_capture_clocks/_proof
title: "Proof: Phase-correct clocks and the limits of formal absorption"
desc: "The literal index map is conjugate to the shortcut microclock after a phase correction; convergent pairs need not absorb formally."
tags: []
sources: []
created: 2026-10-28T11:10:00Z
updated: 2026-10-28T11:10:00Z
---

# Proof: Phase-correct clocks and the limits of formal absorption

***

Substitute \(F_p(x)=3x+3-p\) in each of the four table rows. Its parity
selects exactly the displayed branch of \(T'\), giving
\(T'(F_p(x))=F_{p'}(x')\). Also \(T'(2x+2)=3x+3\).
Iteration to a complete-letter boundary proves the formula in the statement.

For \(y_v=3^k y_u+d\), \(d\in\mathbb Z[1/3]\), direct substitution gives

| Parities of \((y_u,y_v)\) | \(k'\) | \(d'\) |
| --- | --- | --- |
| even, even | \(k\) | \(3d/2\) |
| odd, odd | \(k\) | \((d+1-3^k)/2\) |
| even, odd | \(k-1\) | \((d+1)/2\) |
| odd, even | \(k+1\) | \((3d-3^{k+1})/2\) |

The complete paths to the first synchronous meeting for \((10,90)\) are

\[
10,15,8,12,18,27,14,21,11,6,9,5,3,2,3,2,3,2,3,2,3
\]

and

\[
90,135,68,102,153,77,39,20,30,45,23,12,18,27,14,21,11,6,9,5,3.
\]

Starting with \(k=2,d=0\), the recurrence gives \(k=1,d=-6\) at time
20. Before then equality does not hold, so formal absorption cannot hold.
After then equal parities keep \(k=1\) forever, so formal absorption still
cannot hold. Both paths have reached the terminal cycle \(2,3\). This proves
the claimed distinction without an inference from sampled probabilities.
