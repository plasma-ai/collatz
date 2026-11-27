---
name: theory/models_computation/L7738_rapid_run_height_budget/_proof
title: "A natural rank for sufficiently rapid run-length changes: proof"
desc: "Author-recorded derivation with exact integer guards and scope limitations."
tags: []
sources: []
created: "2026-10-28T07:00:00Z"
updated: 2026-10-28T07:27:03Z
---

# A natural rank for sufficiently rapid run-length changes: proof

***

This proves [[theory/models_computation/L7738_rapid_run_height_budget/_index|the stated claim]] at author standing.


Write $g(A)=(81A+65)/64$ for $A\equiv15\pmod{64}$ and
$h(A)=A/2$ for even $A$. Tops are ordinary positive integers representing
the native integer $4A$. The $g$ word is literally $001111$, and $h$ is
one even step. A **raw exit** is an odd top not congruent to $15$ modulo
$64$; it need not represent a native orbit reaching one.

For a word $W$, its affine triple $(a,d,c)$ means $W(A)=(aA+c)/d$.
All denominators are powers of two and all multipliers are odd. If an
intermediate rational top has negative $2$-adic valuation, every later
letter keeps that valuation negative. Hence final integrality forces all
earlier guards. Positive offsets preserve positivity, and native block
boundaries $4A\ge4$ preserve the halt guard. This concerns one fixed
integer source, not changing realizers of successive word segments.

The triples of $H$ and $J$ are respectively
$(531441,524288,1029665)$ and $(43046721,33554432,100442225)$.
Write $\lambda_X=a_X/d_X$ and $r_X=c_X/(a_X-d_X)$.
Both $r_H,r_J$ are less than $144$, so

\[
X(A)+144\le\lambda_X(A+144),\qquad X=H,J.
\]

If $J^m$ is enabled, the exact transformed numerator is divisible by
$2^{25m}$:

\[
2^{25m}\mid9492289A+100442225
 < 2^{24}(A+144).
\]

It follows that $\ell(A)\ge25m-24$. The untruncated proposed rank
is at least $m>0$ at every enabled source.

The exact inequality $3^{1020}<2^{1617}$ gives
$\lambda_H\lambda_J^{63}<2^{23}$. For $k=\lceil m/63\rceil$,

\[
\lambda_H\lambda_J^m
 \le(\lambda_H\lambda_J^{63})^k<2^{23k}.
\]

Thus $\ell(H(J^m(A)))\le\ell(A)+23k$. If $m'\ge m+k$,
the untruncated rank falls by at least $k$. Truncation at zero preserves
strict decrease because the source rank is positive. This is a genuine
natural-number rank on the specified augmented states.

The added guard matters. Literal sources for $m=67,m'=68$ give equal
ranks $1835$, and $m=80,m'=81$ gives an increase $2173\to2178$.
The exact source witnesses are retained with the evidence. A quadratic
penalty in $m$ cannot simply replace the linear one while relying only
on $J^m$ being enabled: positive cylinder representatives have bit
length $O(m)$, so such a penalty becomes unbounded below. Arbitrary
run changes require a different certificate.
