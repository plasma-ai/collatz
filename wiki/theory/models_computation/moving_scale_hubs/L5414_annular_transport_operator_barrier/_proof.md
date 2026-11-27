---
name: theory/models_computation/moving_scale_hubs/L5414_annular_transport_operator_barrier/_proof
title: "The annular transport operator barrier: argument"
desc: "Mersenne excursions force large supported low-boundary fibres without assuming divergence."
created: 2026-10-26T18:54:43Z
updated: 2026-10-26T18:54:43Z
---

# The annular transport operator barrier: argument

***

## 1. A finite excursion with a comparatively small root

For integers \(t\ge2\), put

\[
b_t=3\cdot2^{t-1}-1,\qquad
A_t=2^{\lfloor\log_2((3^t-1)/4)\rfloor}.
\]

The ordinary starting integer \(2^t-1\) has the exact initial path

\[
T^j(2^t-1)=3^j2^{t-j}-1,\qquad 0\le j\le t.
\]

The points before the last are odd. Thus \(b_t\equiv2\pmod3\) and
its orbit reaches \(3^t-1\ge4A_t\). Also
\((3^t-1)/8<A_t\le(3^t-1)/4\). With \(\sigma=\log_3 2\),
this gives \(b_t\le C A_t^\sigma\) for an absolute constant \(C\).
These are finite path identities and say nothing about the later orbit.

## 2. Box predecessors become supported entrance points

Write \(A=A_t\), \(D=A/2\), \(C_0=2^{40}\), \(B_0=9330\),
and \(X=(D-1)/C_0\). For all sufficiently large \(t\),
\(X\ge64b_t\). L5400 supplies at least \(c(X/b_t)^\theta\)
ordinary predecessors of \(b_t\) with their entire paths below \(X\).

Use exactly the inverse construction in L5412's proof: compress a
sterile start to a fertile point on its path, and apply at most five
specified fertile inverse steps. It produces distinct odd fertile
integers \(v\), with paths to \(b_t\) below \(C_0X=D-1\), and with
binary mantissa in \([3/2,31/16]\). The number of distinct outputs is
at least

\[
J=\frac{c(X/b_t)^\theta}
        {B_0(2+\lfloor\log_2 X\rfloor)}.
\]

This bound includes the proved collision multiplicity of the construction;
it does not presume injectivity or a fertile subfloor.

Multiply each \(v\) by the unique power of two that puts its top \(y\)
below \(D\). Then

\[
3A/8\le y\le31A/64<A/2.
\]

Different odd \(v\)'s give different \(y\)'s. The path \(y\to b_t\)
stays below \(D\). Each \(y\) is fertile, so partition the outputs
according to \(y\pmod3\).

If \(y=2\pmod3\), set \(n=(8y-1)/3\). For large dyadic \(A\),
the endpoint \(3A/8\) is divisible by three and cannot be this \(y\).
It follows that \(n\ge A\). We also have \(n=1\pmod4\) and
\(3n<4A-1\), so \(n\in\mathcal N_A\). Its first steps are

\[
n,\quad4y,\quad2y,\quad y.
\]

The first three values lie in \([A/2,2A)\), and the fourth is below
\(A/2\). Hence \(w_A(y)\ge1\), with **first** lower boundary exactly
\(y\). Its future reaches the same upper exit as \(b_t\).

If \(y=1\pmod3\), the value \(2y\) is \(2\pmod3\) and lies in
\([3(2A)/8,31(2A)/64]\). The same construction at height \(2A\)
gives \(w_{2A}(2y)\ge1\). Its path reaches \(b_t\) and then exits
\(4A\), because the finite excursion reaches that height.

At one of the two heights there are at least \(J/2\) supported lower
boundary values with one common upper exit. Since \(X\ge c_1 A\) and
\(b_t\le C A^\sigma\), this number is at least

\[
c_2 A^{\theta(1-\sigma)}/\log A.
\]

## 3. The operator consequence and its limit

For a deterministic grouping operator on finite sets, its squared
\(\ell^2\)-operator norm is its largest fibre cardinality. Cauchy--Schwarz
proves the upper bound; the indicator of a largest fibre attains it.
Section 2 therefore proves the stated lower bound for
\(\max(G(A_t),G(2A_t))\).

Every eventual estimate \(G(A)\le C A^\delta\) with
\(\delta<\nu=\theta(1-\sigma)\) contradicts this subsequence.
In particular \(\sigma<2/3\), since \(2^3<3^2\), so
\(\nu>41/192>1/5\). On the other hand
\(\log_3 4>5/4\), since \(4^4>3^5\), so the annular energy budget
\(41/32-\log_3 4\) is less than \(1/32\). Every arbitrary-input
power bound within that budget is thus refuted.

The test vector attaining the large norm is supported on the rare
constructed fibre. It is not the full first-dip vector \(w_A\).
Consequently this proof supplies no lower bound of order
\(A^{41/32}\) for the actual energy at these finite-excursion heights,
and does not refute its proposed subcritical upper estimate.

The construction uses the literal 3x+1 Mersenne path and L5400's
qualified boxed exponent. It is not transferred to 5x+1 or inferred
from an annealed law. Bounded cycles of 3x-1 remain compatible with
the original target.
