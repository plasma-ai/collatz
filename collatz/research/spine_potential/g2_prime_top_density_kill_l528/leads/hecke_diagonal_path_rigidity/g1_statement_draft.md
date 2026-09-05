---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/hecke_diagonal_path_rigidity/g1_statement_draft
title: G1 receiver and entropy-transport statement draft
desc: |
  Exact tier-0 interface after the diagonal receiver falls: a false literal form and the obligations for an asymmetric repair.
tags: []
sources: []
created: 2026-07-31T07:15:00Z
updated: 2026-07-31T08:20:00Z
---

# G1 receiver and entropy-transport statement draft

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/hecke_diagonal_path_rigidity/_index|..]]

***

**Ladder label:** Candidate statement, tier 0.  No theorem is asserted.

**Direction:** weaker-but-informative.  Even with G1 and the separately open G2,
the route could exclude only the empirically-positive-entropy, finite-place
recurrent subface of an L528/L529 enemy.  It would say nothing about
zero-entropy enemies or enemies outside the recurrence hypothesis.

## Conventions

Let
\[
T(x)=
\begin{cases}
x/2,&x\equiv0\pmod2,\\
(3x+1)/2,&x\equiv1\pmod2
\end{cases}
\]
and let \(x_k=T^k(n)\), \(w_k=x_k\bmod2\).  Put
\[
d_k=v_2(x_k+1).
\]
Following L527, \(k\) is **pd** when
\[
3d_k\ge 3d_{k+t}-2t\qquad\text{for every }t\ge0.
\]
The bounded-depth pd-recurrence condition (the negation face priced by L528)
is
\[
(\mathrm{PD}_V)\qquad
\exists V\in\mathbb N\ \forall K\ \exists k\ge K:
       k\text{ is pd and }d_k\le V.
\]

For \(N\ge1\), set
\[
\nu_N=\frac1N\sum_{k=0}^{N-1}\delta_{\sigma^kw}
\]
on the one-sided full shift.  For a probability \(\nu\), write
\(H_\ell(\nu)\) for the Shannon entropy of its length-\(\ell\) cylinder
partition.  A subsequence \(N_j\to\infty\) has **positive empirical word
entropy** when \(\nu_{N_j}\to\nu\) weak-* and
\[
h_\nu(\sigma)
=\lim_{\ell\to\infty}\frac{H_\ell(\nu)}{\ell}
>0.
\]
Equivalently for this convergent subsequence,
\[
\lim_{\ell\to\infty}\lim_{j\to\infty}
   \frac{H_\ell(\nu_{N_j})}{\ell}>0.
\]
This order of limits is load-bearing; a large finite \(H_{12}\) is only a
probe statistic and does not imply it.

## Literal diagonal G1-D (conclusion impossible; implication unresolved)

Let
\[
R=\mathbb Z[1/6],\quad
X=\Delta PGL_2(R)\backslash
\bigl(PGL_2(\mathbb R)\times PGL_2(\mathbb Q_2)\times
PGL_2(\mathbb Q_3)\bigr)
\]
and
\[
g_k=
\begin{pmatrix}
3^{a_k}/2^k&\rho_k/2^k\\0&1
\end{pmatrix}
\]
embedded diagonally, where
\(\rho_{k+1}=3\rho_k+2^k\) at an odd shortcut step and is unchanged at
an even step.  The literal statement suggested by the lead is:

> **G1-D.**  If \(x_k\to\infty\), \((\mathrm{PD}_V)\) holds for some \(V\),
> and \(w\) has positive empirical word entropy along \(N_j\), then a
> subsequence of
> \[
> \mu_{N_j}=\frac1{N_j}\sum_{k<N_j}
>       \delta_{(\sigma^kw,\,\Gamma\Delta(g_k))}
> \]
> converges to a probability with positive entropy in the \(X\)-coordinate
> and quantitative \(\mathbb Q_2\)-recurrence.

**Receiver obstruction, not a refutation of the implication.**
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/hecke_diagonal_path_rigidity/receiver_dichotomy|receiver_dichotomy]] (Theorem B(i)) proves
\(g_k\in GL_2(R)\), hence \(\Gamma\Delta(g_k)=\Gamma\) for every \(k\).
Every \(\mu_N\) therefore has Dirac \(X\)-marginal and zero \(X\)-entropy,
so the conclusion is impossible for this receiver.  But no divergent orbit
satisfying the antecedent is known.  Without an inhabited antecedent this does
not refute the universal implication G1-D; it proves only that the proposed
receiver cannot establish it.  Establishing or excluding such an antecedent is
exactly part of the open Collatz problem.

## Repaired G1-A (the precise statement a rebuilt route would have to prove)

Write
\[
A_0=\begin{pmatrix}1/2&0\\0&1\end{pmatrix},\qquad
A_1=\begin{pmatrix}3/2&1/2\\0&1\end{pmatrix}.
\]
The rational prefix matrices satisfy
\[
g_{k+1}=A_{w_k}g_k.
\]
Thus a right action on a left quotient must encode the **inverse** prefix:
with \(h_k=g_k^{-1}\),
\[
h_{k+1}=h_kA_{w_k}^{-1}.
\]
Using \(g_k\) itself in a right skew product would reverse the multiplication
order and is not the recorded Collatz path.

Before this statement is meaningful, fix an **asymmetric receiver package**
\[
\mathcal R=(X,\widehat B_0,\widehat B_1,\mathcal K_V,\mathsf h_X)
\]
with:

1. \(X=\Gamma\backslash G\) as above and
   \(\widehat B_0,\widehat B_1\in G\) explicitly specified asymmetric
   local lifts of \(A_0^{-1},A_1^{-1}\), or an explicitly conjugate coding,
   not both diagonal images of elements of \(PGL_2(R)\);
2. the right skew product
   \[
   F(w,\Gamma g)=(\sigma w,\Gamma g\widehat B_{w_0}),
   \]
   which is well-defined on left cosets;
3. named asymmetric inverse-prefix points \(\widehat h_k\in G\) and the
   exact coding identity
   \[
   \Gamma\widehat h_k
   =\Gamma\widehat B_{w_0}\cdots\widehat B_{w_{k-1}},
   \]
   together with a proved dictionary from
   \(2^kx_k=3^{a_k}n+\rho_k\) and the pd condition to returns of
   \(\Gamma\widehat h_k\) to named sets \(\mathcal K_V\);
4. a specified homogeneous/fiber entropy functional
   \[
   \mathsf h_X(\mu)
   :=h_\mu(F\mid\pi_\Sigma^{-1}\mathcal B_\Sigma),
   \]
   or a different explicitly defined coarse-Lyapunov entropy if that is what
   G2 consumes.  Positive entropy of the symbolic marginal alone does not
   count.

For \(y_0=(w,\Gamma e)\), write
\[
\mu_N^{\mathcal R}=\frac1N\sum_{k<N}\delta_{F^ky_0}.
\]
The candidate statement is:

> **G1-A (entropy/tightness/recurrence transport).**  For every \(n\ge1\)
> such that
>
> 1. \(T^k(n)\to\infty\);
> 2. \((\mathrm{PD}_V)\) holds for some \(V\); and
> 3. \(\nu_{N_j}\to\nu\) along some \(N_j\to\infty\) with
>    \(h_\nu(\sigma)>0\);
>
> there is a further subsequence \(N_{j_r}\) and an
> \(F\)-invariant **probability** measure \(\mu\) on
> \(\Sigma\times X\) such that
> \[
> \mu_{N_{j_r}}^{\mathcal R}\xrightarrow{w^*}\mu,\qquad
> \pi_{\Sigma*}\mu=\nu,\qquad
> \mathsf h_X(\mu)>0,
> \]
> and \(\mu\) is quantitatively recurrent in the receiver's
> \(\mathbb Q_2\) direction; in particular, for a specified compact
> \(K_V\subseteq\mathcal K_V\),
> \[
> \mu(\Sigma\times K_V)>0.
> \]

This is the exact theorem-shaped gap.  It includes three independent proof
obligations that the former prose blurred together:

* **Receiver obligation:** construct \(\mathcal R\) without the diagonal
  collapse, without the unipotent erasure (for every place set containing
  \(2\), a left quotient erases the unipotent coordinate —
  [[research/spine_potential/g2_prime_top_density_kill_l528/leads/hecke_diagonal_path_rigidity/receiver_dichotomy|receiver_dichotomy]]
  Theorem A — so avoiding the diagonal collapse alone is not sufficient),
  and with the covolume/integrality pairing broken (Theorem C: any receiver
  whose covolume is the \(S\)-height of \(\det g_k\) and whose short
  vector is the orbit's integrality vector inherits total escape of mass),
  while retaining a proved finite-place integrality dictionary.
* **Entropy obligation:** symbolic entropy must become
  \(\mathsf h_X(\mu)>0\), not merely remain positive on the base.
* **Mass/recurrence obligation:** cofinal bounded-depth pd times have no
  stated lower density.  Cofinality alone does not imply
  \(\mu(\Sigma\times K_V)>0\) for ordinary Cesàro empirical measures and does
  not imply tightness on noncompact \(X\).  G1-A must prove a new
  cofinal-to-frequency/non-escape theorem, or its hypothesis must be honestly
  strengthened to positive lower frequency:
  \[
  \liminf_{N\to\infty}\frac1N
  \#\{k<N:k\text{ pd and }d_k\le V\}>0.
  \]
  That strengthened version is strictly weaker against L528 and must be
  labeled as such.

## Mandatory escape-of-mass fence

Weak-* convergence on a noncompact quotient is naturally convergence in the
space of finite subprobability measures unless tightness is proved.  Entropy is
not upper-semicontinuous for free when mass escapes.  The relevant published
interface is the escape-of-mass-costs-entropy family, not a theorem already
matching G1-A:

* M. Einsiedler, S. Kadyrov, A. Pohl,
  [*Escape of mass and entropy for diagonal flows in real rank one
  situations*](https://arxiv.org/abs/1110.0910).
* S. Kadyrov, A. Pohl,
  [*Amount of failure of upper-semicontinuity of entropy in noncompact rank
  one situations, and Hausdorff
  dimension*](https://arxiv.org/abs/1211.3019).

Those papers concern invariant diagonal dynamics on specified homogeneous
quotients.  Applying them to the word-driven empirical path requires checking
their exact hypotheses; no such match is asserted here.

## Mandatory \(e^*\)-ceiling rider

**Verbatim scope carried:** the hecke \(e^*\)-ceiling binds **ONLY** the
subexponential-height half of the face — the residual is exp-height —
\[
e^*=0.5768507.
\]
No entropy-ceiling sentence in G1-A applies outside that
subexponential-height half.  In particular, the finite entropy values printed
by the probe do not extend this ceiling to the exp-height residual.

## Probe verdict attached to the statement

The finite probe is **Computational evidence about the hypothesis pattern
only**:

* all five required high-excursion ascent words survived the frozen
  \(L=12\) entropy nondegeneracy tooth;
* all five survived the bounded-depth-return tooth;
* all five separated ascent drift from full-to-1 drift using L31's
  shortcut-side floor;
* the diagonal receiver itself was killed exactly.

Therefore the scalar statistics do not pre-kill a future asymmetric G1-A, but
they provide no evidence for it.  The diagonal receiver cannot establish G1-D;
the implication itself is unresolved because its antecedent may be empty.  The
route remains unbuilt on G1-A.
