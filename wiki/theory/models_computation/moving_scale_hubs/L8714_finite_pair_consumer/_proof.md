---
name: theory/models_computation/moving_scale_hubs/L8714_finite_pair_consumer/_proof
title: Finite potential, heavy components and exponent margin
desc: A subcritical additive power pays remote and light costs while preserving the complete first-exit consumer.
created: 2026-10-28T00:18:24Z
updated: 2026-10-28T00:18:24Z
---

# Finite potential, heavy components and exponent margin

Put \(p=\log_2(12/5)\), \(\beta=5/4\). Exact comparisons give
\[
 12^4>32\cdot5^4,\qquad12^{16}<2^{21}5^{16},\qquad\beta<p<21/16.
\]
For \(A=2^k\), \(J=\lceil3k/5\rceil\),
\[
 A^{8/5}\le H_A=2^J A<2A^{8/5},\qquad
 t^J\le A^{-3p/5}\le A^{-3/4}.
\]
The tail bound in [[theory/models_computation/moving_scale_hubs/L8713_complete_pair_potential/_index|L8713]] gives
\[
 0\le Q_A-F_A\le\frac{t}{1-t}A^2t^J\le\frac57 A^\beta.
\]

## Exact finite identity

Let \(J'=J_{2A}\in\{J,J+1\}\). The first \(J\) terms of \(F_{2A}\)
split into old and newborn sources to give
\(\mu(F_A-E_A)+\widehat B_A\). The remaining terms are
\[
 X_A=\sum_{j=J}^{J'}t^jK_{2A,j}.
\]
Since \(K_{2A,j}\le(2A-1)^2<4A^2\),
\[
 F_{2A}=\mu(F_A-E_A)+\widehat B_A+X_A,\qquad
 0\le X_A\le4(1+t)A^2t^J\le\frac{17}{3}A^\beta. \tag{1}
\]
This bound allows every relevant source to survive and merge.

## Light and remote costs

Put \(m=\lfloor A^{1/4}\rfloor\) and \(V_f=L_f+N_f\) at a completed
destination. If \(V_f\le m\), then
\(2L_fN_f+N_f^2\le V_f^2\le mV_f\). At most \(2A-1\) sources occur, so
\[
 0\le\widehat B_A-\widehat B_A^H
 \le\frac{2Am}{1-t}\le\frac{24}{7}A^\beta,\qquad
 0\le E_A-E_A^H\le Am\le A^\beta.
\]
The complete birth tail beyond \(J-1\) is at most
\[
 \frac{t^J}{1-t}(3A^2-2A)\le\frac{36}{7}A^\beta.
\]
This gives \(0\le B_A-\widehat B_A^H\le(60/7)A^\beta\).
The light cutoff is imposed after transport; small old atoms can merge.

## Conditional boundedness

Suppose \(\widehat B_A^H\le\mu E_A^H+C A^\beta\) eventually on dyadic
scales. Equation (1) and \(E_A^H\le E_A\) imply
\[
 F_{2A}\le\mu F_A+(C+191/21)A^\beta. \tag{2}
\]
With \(C'=C+191/21\), starting at any eligible \(A_0\) gives
\[
 F_{2^rA_0}\le\mu^r\left(F_{A_0}
                    +\frac{C'A_0^\beta}{\mu-2^\beta}\right).
\]
Since \(\Phi(A)^2\le E_A\le F_A\), this yields
\(\Phi(A)=O(A^{p/2})\) with \(p/2<21/32\).
[[theory/models_computation/moving_scale_hubs/L5299_first_entry_fibre_consumer/_index|L5299]]
then contradicts an unbounded orbit of one fixed positive integer.
Its lower count consists of distinct boxed predecessors of a fixed fertile
point on that orbit; there is no density or parity-word transfer.

Equivalently up to its constant, the hypothesis is
\(B_A\le\mu E_A+C''A^\beta\). One direction uses the \(60/7\) remainder;
the other uses \(\widehat B_A^H\le B_A\) and \(E_A-E_A^H\le A^\beta\).
Neither version is proved here. The reductions hold for the controls too,
but the boundedness consumer uses the plus-map boxed floor and would require
a uniform plus-map supplier.
