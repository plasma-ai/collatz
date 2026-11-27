---
name: theory/models_computation/pair_trace/L7824_record_height_reductions/_proof
desc: "Proof of L7824 with complete source, interval and standing qualifications."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/pair_trace/L7824_record_height_reductions/_proof

***

For a first record \(z\) of \(y\), with clock \(h\),
\(2^{-y}h^2\le J_z\) and \(z=hL_\tau(y)\le hBy\). Thus the
noncyclic-predecessor bound on \(J_z\) implies
\(z\le\sqrt{4/3}By2^{y/2}\). Every value in a prefix whose last input
is noncyclic is reached before that input or at its successor; its
maximum is the initial source or a record of this kind. The record 2
causes no exception: its only odd predecessor is cyclic source 1.
This proves the first implication, including first entry to a cycle.
The path from the minimum of a cycle to its first maximum is also
distinct. Applying full \(J\) at that maximum proves the cycle bound.

For the converse, under the specified height hypothesis, a source
\(y\ge64\) recording \(z\) through a noncyclic predecessor has
\(z\le2^{y/2}\). Positive carry gives \(h\le z/y\), so
\(2^{-y}h^2\le y^{-2}\). The self-source term obeys the same bound.
The complete record contribution from \(y<64\), reconstructed through
the first repeat for each of these finitely many sources, has maximum
\(2977/4096\) over \(z\ge3\), at \(z=8\); its largest recorded endpoint
is 4616. Therefore

\[
J_z<\frac{2977}{4096}+\frac1{63}<\frac43.
\]

Here the original trace is
\(\mu_M(x)=\sum_{T^M(y)=x}L_M(y)^{-2}\), with
\(L_M(y)=2^MT^M(y)/3^{O_M(y)}\).
For the modulus claim, a source exceeding \(N\) at a first hit has a
distinct prefix and contributes at least \(B^{-2}y^{-2}\) to the trace
at that time. The strict inequality in the definition of \(F_\epsilon\)
rules this out. Its minimum exists since \(\epsilon(N)\to0\).
Conversely a source with maximum at most \(X\) gives no tail there,
and every other source contributes at most \(y^{-2}\). Dominated
convergence yields the stated modulus from any finite-valued \(F\).

These implications do not prove that a prescribed rate is logically
stronger than L529. Under L529, simulation to a repeated integer value
computes each source maximum, including any nontrivial cycle. It also
computes a modulus by completing a finite set of sources and using the
unchanged original tail. The particular exponential rate and the
converse to its consequence remain unproved here.
