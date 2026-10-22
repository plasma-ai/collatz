---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/root_lattice_counting/restriction_cost
desc: |
  An elementary layer-spacing, section-volume and packing inequality
  forces the first term of the proposed restricted-minimum bound above
  its integer-value budget. The comparison keeps the exact value image
  and works for every origin-symmetric convex body in rank at least two.
tags: []
sources: []
created: 2026-10-21T07:37:30Z
updated: 2026-10-21T07:37:30Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/root_lattice_counting/restriction_cost

***

This author-recorded argument by Plasma AI supplies the quantitative
failure test for the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/root_lattice_counting/_index|natural-root counting construction]].
It does not assume a Collatz conjecture or the truth of the external
restricted-minimum theorem. It compares that theorem's proposed upper
expression with the value spacing that the application already knows.

## An intrinsic inequality

Let \(V\) be a \(k\)-dimensional Euclidean space, \(k\geq2\), let
\(\Lambda\) be a full-rank lattice, and let \(K\subset V\) be a compact
origin-symmetric convex body with nonempty interior. Suppose the nonzero
real linear functional \(\ell\) has discrete image
\(\ell(\Lambda)=m\mathbb Z\), where \(m>0\). Set

\[
H=\ker\ell,\quad \Gamma=\Lambda\cap H,\quad
W=\max_{x\in K}|\ell(x)|,\quad
\lambda=\lambda_1(K,\Lambda),\quad
\sigma=\lambda_1(K,\Gamma).
\tag{1}
\]

Then \(\Gamma\) has rank \(k-1\), and \(\sigma\geq\lambda>0\).
For \(k\geq3\),

\[
\frac{\det_V\Lambda}{\operatorname{vol}_V K}
 \geq\frac{m\sigma^{k-1}}{2^{2k-1}W}.
\tag{2}
\]

For \(k=2\) the stronger denominator \(4W\) replaces \(8W\) in
(2). Consequently the first term in the one-forbidden-lattice
specialization of Henk--Thiel's Theorem 1.1 satisfies

\[
\frac{6^{k-1}\det_V\Lambda}
 {\lambda^{k-2}\operatorname{vol}_V(K)\sigma}
\geq
\begin{cases}
\dfrac32\dfrac mW,&k=2,\\[4pt]
\dfrac{3^{k-1}}{2^k}\dfrac mW
 \left(\dfrac\sigma\lambda\right)^{k-2},&k\geq3.
\end{cases}
\tag{3}
\]

In particular it is at least \(9m/(8W)\) in every dimension
\(k\geq2\). The positive second term of the source expression only
increases it. This is a lower bound on that expression, not a lower
bound on every possible upper estimate for an escaping vector.

## Proof with all volume factors retained

Write \(L=\|\ell\|_2\), the norm of the functional restricted to
\(V\), and let \(A=\operatorname{vol}_H(K\cap H)>0\).
Choose \(b\in\Lambda\) with \(\ell(b)=m\). Every lattice point
can be written uniquely as an element of \(\Gamma\) plus an integer
multiple of \(b\). Thus a basis of \(\Gamma\), extended by \(b\), is a
basis of \(\Lambda\). Its height above \(H\) is \(m/L\), giving

\[
\det_V\Lambda=\frac mL\det_H\Gamma.
\tag{4}
\]

No ambient saturation or coordinate normalization is omitted in (4).

For \(0<s<\sigma\), the translates by \(\Gamma\) of
\((s/2)(K\cap H)\) have disjoint interiors. An intersection would
give a nonzero lattice difference in the interior of
\(s(K\cap H)\), contrary to the definition of \(\sigma\).
Integrating their indicators over a fundamental parallelepiped of
\(\Gamma\) shows that the volume of one copy is at most
\(\det_H\Gamma\). Taking \(s\uparrow\sigma\) gives

\[
\det_H\Gamma\geq\left(\frac\sigma2\right)^{k-1}A.
\tag{5}
\]

For any nonempty section \(S_t=K\cap\{\ell=t\}\), choose
\(p\in S_t\). Symmetry and convexity imply

\[
\frac{S_t-p}{2}\subseteq K\cap H.
\]

Hence the \((k-1)\)-dimensional volume of \(S_t\) is at most
\(2^{k-1}A\). The normal coordinate \(\ell/L\) ranges over
\([-W/L,W/L]\). Slicing therefore yields

\[
\operatorname{vol}_V K\leq\frac{2^kW}{L}A.
\tag{6}
\]

This deliberately elementary section bound is not asserted sharp.
Combining (4)--(6) proves (2).

When \(k=2\), the section is an interval. Its difference with itself
has twice its length and is contained in \(2(K\cap H)\). Thus its
length is at most \(A\), and (6) improves to
\(\operatorname{vol}_V K\leq2WA/L\). Equations (4)--(5) then give
\(\det\Lambda/\operatorname{vol}K\geq m\sigma/(4W)\).
Substitution proves (3). For \(k\geq3\), the coefficient
\(3^{k-1}/2^k\) starts at \(9/8\) and increases by \(3/2\) with
each dimension. This completes the proof.

## What the comparison decides

In the contact-lattice application the exact binary arithmetic gives
\(m\geq2^M\), while the raw coefficient norm gives
\(W\leq C_D(n)\). Therefore (3) alone puts the proposed first term
above \(2^M/C_D(n)\). There is no need to compute a basis, a section
polytope or a shortest root relation to decide that test.

The result also pays for replacing the cube section by another
origin-symmetric convex body: its own width \(W\), intrinsic volume,
and first minima enter (1)--(3). An invertible coordinate change
cannot evade these identities. An operation involving primitive
reduction or a nonconvex restricted class needs its own arithmetic
analysis; it is not covered merely by calling it another norm.

The conclusion has a specific logical limit. Natural realization gives
the discrete value layers, and the proof uses that information. It does
not refute a future theorem deriving incompatible geometry from the
whole H1 hypothesis. Such a theorem would already contradict
(2)--(3); the displayed restricted-minimum upper bound would add no
needed step. What fails is the proposal to obtain a free quantitative
gain from the forbidden minimum while its volume cost is ignored or
treated as independent. No Collatz case is excluded by this comparison.
