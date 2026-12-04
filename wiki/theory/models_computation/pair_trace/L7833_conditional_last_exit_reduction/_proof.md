---
name: theory/models_computation/pair_trace/L7833_conditional_last_exit_reduction/_proof
desc: "Complete argument and precise limits for L7833."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/pair_trace/L7833_conditional_last_exit_reduction/_proof

***

## Conditional counting contradiction

Let \(H=N^A\), and let \(X_N(A)\) count original \(y\le N\)
whose orbit ever exceeds \(H\). Partition this set by whether the
first exceedance occurs by time \(k=\log_2N\). L7831 bounds its
first part by \(2N^{2-A}\); the second part is \(P_N(A)\).
If \(a\) is on a divergent orbit, every actual integer ancestor of
\(a\) also has unbounded orbit, and therefore belongs to the escape
set. The explicitly assumed lower bound gives

\[
c_aN^\gamma\le X_N(A)\le2N^{2-A}+CN^{\gamma'}.
\]

Both exponents on the right are smaller than \(\gamma\). Along
the assumed unbounded dyadic sequence this is a contradiction.
The deduction assumes the stated thickness premise; it does not prove it.

## Last-exit fibers

For each escaping source, let \(p\le N\) be its last orbit value
at most \(N\) before the first value above \(H\). Let
\(\Lambda_N(A)\) be the set of possible \(p\), equivalently those
\(p\le N<Tp\) whose following excursion exceeds \(H\) before
returning to \([1,N]\). Define

\[
\mathcal T_N(p)=\{y\le N:\text{ the orbit reaches }p
                  \text{ with all prior values at most }H\}.
\]

Each such source subsequently follows \(p\)'s same high excursion.
It belongs to precisely this first-high-hit fiber, so these fibers
partition the escape set:
\(X_N(A)=\sum_{p\in\Lambda_N(A)}|\mathcal T_N(p)|\).
A repeat before the first high hit is impossible, since it would trap
that source in a bounded cycle.

Suppose the original \(a\le N\) has at least \(c_aN^\gamma\)
ancestors reaching it while staying in \([1,N]\). If \(a\)'s
orbit exceeds \(H\), follow it to its own last exit \(p\).
Each confined ancestor follows the same segment from \(a\) to
\(p\), and reaches \(p\) before exceeding \(H\). Consequently
\(|\mathcal T_N(p)|\ge c_aN^\gamma\). A uniform smaller
exponent for these fibers at infinitely many scales gives the same
contradiction without bounding the number of last exits.

## Qualification of the intended supplier

The [[theory/g2_divergence/b1/L83_asymptotic_size_floor/_index|recorded L83(c) effective confined-tree extraction]] carries both
uncertified numerical linear-program data and unresolved printed-index
versus contextual-reading qualifications. Neither is discharged by this
conditional deduction. An appropriately warranted positive thickness
exponent could be substituted, but none is imported here at a stronger
standing than its source. The confinement premise is needed for the
single-fiber conclusion; the first counting contradiction only needs
ordinary ancestors.

Infinitely many scales must not be silently replaced by every sufficiently
large scale with uniform constants. The latter, together with a uniform
bound \(c(N/a)^\gamma\) for confined ancestors, would compare with
\(CN^{\gamma'}\) whenever the orbit of \(a\) exceeds \(N^A\),
and hence impose a polynomial height bound of order
\(a^{A\gamma/(\gamma-\gamma')}\). No such rate is assumed by
the fixed-measure paid-escape consumer.

## Verification

Author-recorded conditional proof. The actual-return tests and the
missing quantitative bounds are retained in the
[[research/spine_potential/reachable_pair_potential/return_boundary|return-tree and stopped-law account]].
No external thickness proof or numerical feasible vector is independently
verified here. No strict weakening relative to L529 is claimed.
