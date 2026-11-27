---
name: theory/models_computation/burst_compression/L4469_bounded_order_pade_barrier/_proof
title: "Bounded local Pad\u00e9 orders lose the saving: proof"
desc: "A surviving ternary denominator defeats every fixed finite choice of normalized bounded-order forms, even after the evaluated gcd."
tags: []
sources: []
created: 2026-10-27T20:58:32Z
updated: 2026-10-27T20:58:32Z
---

# Bounded local Padé orders lose the saving: proof

***

Write $Q_k=q^{kM}R_k$, $R_0=1$. Vanishing at degrees $M+1$ through
$M+n$ is precisely

$$\sum_{k=1}^n R_kq^{-ki+k(k+1)/2+C_{M+i-k}-C_{M+i}}=-1,
\qquad 1\le i\le n.\tag{1}$$

Only $2n$ local bits enter. Under the statement's finite-choice condition,
the vectors $R$ range over a finite set. Delete zero final entries and write
$d=\max\{k:R_k\ne0\}\le N$. Degree zero cannot satisfy the prescribed
vanishing, so $d\ge1$. Set

$$a_\ell=q^{\binom\ell2+C_\ell},\qquad
U_\ell=\sum_{k=0}^{\min(d,\ell)}R_k
q^{k(M-\ell)+k(k+1)/2+C_{\ell-k}-C_\ell}.$$

Then $[X^\ell]QF=a_\ell U_\ell$. We always have
$0\le C_\ell-C_{\ell-k}\le k$. The finite set of coefficients $R_k$
has bounded 2- and 3-adic valuations at its nonzero entries.

For $\ell=M-r$ with sufficiently large fixed $r$, the $k=0$ term is
the unique term of smallest 2-adic valuation. Thus $U_\ell\ne0$,
and $P$ has degree $M-r_*$ for a bounded $r_*\ge0$.
For $\ell=M+t$ with sufficiently large fixed $t$, the $k=d$ term is
the unique term of smallest 2-adic valuation. Thus the first nonzero
remainder index is $M+t_*$ for a bounded $t_*>0$.
For bounded offsets, nonzero $U_\ell$ range over a finite set and their
valuations are uniformly bounded.

Put

$$D_\ell=3\binom\ell2+3C_\ell+7\ell,\qquad
E_\ell=2\binom\ell2+2C_\ell+5\ell.$$

At the 3-adic place, $a_\ell z^\ell$ has valuation $-E_\ell$.
For $\ell=M-r$, the valuation inequality for the finite sum defining
$U_\ell$ gives the global bound

$$v_3(a_\ell z^\ell U_\ell)
\ge -E_M+r(2M-r+4-2d)-O_N(1).\tag{2}$$

Indeed $E_M-E_{M-r}=r(2M-r+4)+2(C_M-C_{M-r})$, and the
$k$-th term of $U_\ell$ has valuation at least $-2dr-O_N(1)$.
Among bounded offsets, consecutive nonzero terms have valuation gaps
$2M+O_N(1)$. For offsets outside a sufficiently large fixed range,
(2) is larger than the valuation of the highest nonzero numerator term:
$r(2M-r+4-2d)$ is increasing on the required range except possibly
within a fixed distance of its far endpoint, where it is of order $M^2$.
Therefore this highest term uniquely dominates $P(z)$ for large $M$, and

$$v_3(P(z))=-M^2+O_N(M).$$

The final nonzero term of $Q(z)$ uniquely dominates at 3, giving
$v_3(Q(z))=-2dM+O_N(1)$. Hence the reduced denominator of $P(z)/Q(z)$
contains $3^{M^2-O_N(M)}$. This survives every evaluated gcd and proves
the claimed lower bound on height.

At 2, the first nonzero remainder term has bounded offset $t_*$ and
valuation $D_{M+t_*}+O_N(1)$. Later terms obey
$v_2(U_{M+t})\ge-3dt-O_N(1)$. For offsets in a fixed range the
successive $D$-gaps grow like $3M$; beyond that range this global bound
is already larger than the first nonzero valuation and grows further.
Thus the first nonzero term uniquely dominates the evaluated remainder:

$$v_2(Q(z)F_\epsilon(z)-P(z))=3M^2/2+O_N(M).$$

Finally $Q(z)$ is a two-adic unit for large $M$, and $P(z)/Q(z)$ is odd.
Its primitive denominator $B$ is odd, so reduction to $A/B$ does not alter
the error valuation. Subtracting the height bound proves the negative
quadratic margin $3/2-\log_2 3<0$.

This proof does not cover unbounded $n$, nor arbitrary $M$-dependent
choices of free parameters in singular systems. Such systems are retained
as singular in the finite evidence, not declared impossible. The theorem
is a barrier for the stated construction, not an integer orbit exclusion.
