---
name: library/adamczewski_faverjon_2023_nishioka/theorem_2
desc: |
  A homogeneous relation at a regular algebraic point lifts with exact specialization.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-09-05T08:30:44Z
---

# library/adamczewski_faverjon_2023_nishioka/theorem_2

***

Source: [[library/adamczewski_faverjon_2023_nishioka/_index|Adamczewski–Faverjon (2023)]],
published Theorem 2 on p. 1012; Theorem 1.2 in arXiv:2210.14528v1.
Read status: **claims checked** in both versions; proofs not verified.

Fix an integer $q\ge2$ and let $f_1,\ldots,f_m\in\overline{\mathbb Q}[\![z]\!]$
satisfy the finite system

$$
\mathbf f(z)=A(z)\mathbf f(z^q),\qquad
A(z)\in\operatorname{GL}_m(\overline{\mathbb Q}(z)).
$$

Let $\alpha\in\overline{\mathbb Q}$ satisfy $0<|\alpha|<1$ in the complex
absolute value. Assume $\alpha$ is regular for this system: every
$A(\alpha^{q^j})$ is defined and invertible for all integers $j\ge0$.
The values are those of the functions in the complex unit disc.

For any homogeneous $P\in\overline{\mathbb Q}[X_1,\ldots,X_m]$ such that
$P(f_1(\alpha),\ldots,f_m(\alpha))=0$, there is a polynomial
$\widetilde P\in\overline{\mathbb Q}[z,X_1,\ldots,X_m]$, homogeneous in
$X_1,\ldots,X_m$, for which

$$
\widetilde P(z,f_1(z),\ldots,f_m(z))=0,
\qquad
\widetilde P(\alpha,X_1,\ldots,X_m)=P(X_1,\ldots,X_m).
$$

The specialization recovers the specified polynomial, not merely some
unrelated algebraic relation. Homogeneity is part of this stated version;
an application needing inhomogeneous relations must justify the appropriate
reformulation, rather than silently drop the condition.

The useful mechanism is to move a proposed exceptional value relation back
to the function field, where an independently proved description of the
functional relations could rule it out. The exact finite system, algebraic
coefficient field, and regular complex evaluation are prerequisites. Nothing
here supplies a representation of a Collatz seed as such a value. The
paper's proof uses relation matrices and first treats linear relations;
this page records statements only, not a verification of that argument.
