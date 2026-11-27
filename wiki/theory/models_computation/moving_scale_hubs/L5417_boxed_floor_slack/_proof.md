---
name: theory/models_computation/moving_scale_hubs/L5417_boxed_floor_slack/_proof
title: "A certified strict increase of the boxed predecessor exponent: argument"
desc: "Exact argument, quantifiers, and limitations for the claim."
created: "2026-10-26T20:59:22Z"
updated: 2026-10-26T21:08:04Z
---

# A certified strict increase of the boxed predecessor exponent: argument

***


Put \(\theta=41/64\), \(\varepsilon=1/32768\), and \(r=511/512\).
Use the min-normalized positive rational class vector \(c_m\) and all
54 rows of
[[theory/g2_divergence/b1/L149_kl_ladder_rung4/_index|L149]].
For each shift \(s\), regenerate its denominator-\(2^{48}\) lower
weight \(w(s)\) at \(\lambda=2^\theta\) by the retained integer-root
routine, and verify \(w(s)\le2^{-\theta t(s)}\) by the exact integer
soundness test. These are regenerated feasible weights, not an assumption
that a displayed decimal is exact.

Every retardation satisfies \(0<t(s)<54\). The exact comparison

\[
2\cdot511^{512}<512^{512}
\]

gives \(r<2^{-1/512}<2^{-\varepsilon t(s)}\), since
\(54<64\). Hence

\[
w'(s)=r w(s)\le2^{-(\theta+\varepsilon)t(s)}.                       \tag{1}
\]

For each class, compute

\[
\sum_{(s,g)\text{ in its row}}
  w'(s)\min(c_g,c_{g+27},c_{g+54})-c_m.
\]

All 54 exact rational values are positive. The retained evidence imports
L149's vector and row definition by repository path, regenerates the rows,
checks every old soundness inequality, and checks every new row. The minimum
relative margins are approximately \(0.0026052185\) before scaling and
\(0.0006470052\) afterwards; only the exact inequalities are used.

Lemma H4 of L149 now applies to \(\lambda'=2^{\theta+\varepsilon}\)
with its unchanged retardation floor \(1/32\) and full base interval
\([0,54]\). Its class constant is
\(\Delta'=(\lambda')^{-54}/c_{\max}\).
The
[[theory/models_computation/moving_scale_hubs/L5400_boxed_predecessor_exit_floor/_index|fertile non-cycle seed]]
and its path to \(b\), bounded by \(64b\), are unchanged. They give
the root constant

\[
\Delta'(3/64)^{\theta+\varepsilon}
  =2^{-60(\theta+\varepsilon)}3^{\theta+\varepsilon}/c_{\max}.
\]

The ratio to the former irrational root constant is
\(2^{-60\varepsilon}3^\varepsilon>1/2\), because
\(60\varepsilon<1\). The retained rational \(c\) is a lower bound
on that former constant, so \(c/2\) is valid here.

The seed, box concatenation and compression from the unshortcut map to
\(T\) preserve the target \(b\equiv2\pmod3\), exactly as in L5400.
No cycle exclusion for \(b\) is assumed. This proves the stated count.
The infinite box construction and induction remain mathematical dependencies;
the finite certificate replay does not independently verify their proofs.
