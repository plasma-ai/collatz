---
name: library/hare_morris_sidorov_theys_2011_finiteness_counterexample/finiteness_counterexample_statement_account
desc: |
  Theorem 1.1: the exact HMST matrix family, unevaluated parameter definition,
  and finiteness nonattainment, with selected Theorem 2.3 extremal-word clauses.
tags: []
sources: []
created: 2026-09-14T00:00:00Z
updated: 2026-09-14T10:55:37Z
---

# library/hare_morris_sidorov_theys_2011_finiteness_counterexample/finiteness_counterexample_statement_account

***

Kevin G. Hare, Ian D. Morris, Nikita Sidorov, and Jacques Theys, *An explicit
counterexample to the Lagarias-Wang finiteness conjecture*, **Theorem 1.1**,
equation **(1.1)**, file page 2, printed page 2 of the
[held PDF](hare_morris_sidorov_theys_2011_finiteness_counterexample.pdf).
The [source card](_index.md) records the holding and its prospective corpus
connections. This is an author-recorded, claims-checked statement account;
the source proofs have not been verified.

The first page visibly bears `arXiv:1006.2117v2 [math.OC] 11 Nov 2010` and,
separately, `Date: October 30, 2018`. Both markers identify the inspected
holding; their differing dates are unresolved. The holding has 27 file pages.
The locators used here have matching file and printed numbers on pages 1–5;
they are not the journal pagination recorded in the catalog. No alternate
edition or erratum has been compared.

## Joint spectral radius and the finiteness convention

In the Introduction (file/printed page 1), for a finite set
$\mathcal A=\{A_1,\ldots,A_r\}$ of real $d\times d$ matrices, the source defines

$$
\varrho(\mathcal A)
:=\limsup_{n\to\infty}
\max\left\{
\lVert A_{i_1}\cdots A_{i_n}\rVert^{1/n}:
 i_j\in\{1,\ldots,r\}\text{ for }1\le j\le n
\right\}.
$$

Here $d,r\ge1$ are integers and $\lVert\cdot\rVert$ is a matrix norm. The
source states that this quantity is independent of the norm. It distinguishes
this joint spectral radius $\varrho$ from the ordinary matrix spectral radius
$\rho$, for which it recalls Gelfand's formula
$\rho(B)=\lim_{k\to\infty}\lVert B^k\rVert^{1/k}$.

At the start of file/printed page 2, the **finiteness property** means that
there is a nonempty finite block from the set attaining the joint spectral
radius through its normalized spectral radius: for some integer $n\ge1$ and
indices $i_1,\ldots,i_n\in\{1,\ldots,r\}$,

$$
\varrho(\mathcal A)=\rho(A_{i_1}\cdots A_{i_n})^{1/n}.
$$

The abstract on file/printed page 1 describes this as attainment by a periodic
product. Thus the finite-block equality is the convention meant by periodic
attainment: repeat that block, with its growth measured per matrix factor by
$\rho(A_{i_1}\cdots A_{i_n})^{1/n}$. This is an explanation of the source's
convention using its recalled Gelfand formula, not a finite-time norm equality.

## The matrix family and Theorem 1.1

Immediately before Theorem 1.1 (file/printed page 2), the source defines

$$
A_0:=\begin{pmatrix}1&1\\0&1\end{pmatrix},
\qquad
A_1:=\begin{pmatrix}1&0\\1&1\end{pmatrix},
\qquad
\mathcal A_\alpha:=\{A_0,\alpha A_1\}
\quad(\alpha\in[0,1]).
$$

**Theorem 1.1.** Let $(\tau_n)_{n=0}^{\infty}$ be the integer sequence specified
by

$$
\tau_0:=1,\qquad \tau_1=\tau_2:=2,\qquad
\tau_{n+1}:=\tau_n\tau_{n-1}-\tau_{n-2}\quad(n\ge2).
$$

Let $(F_n)_{n=0}^{\infty}$ be the Fibonacci sequence specified by

$$
F_0:=0,\qquad F_1:=1,\qquad
F_{n+1}:=F_n+F_{n-1}\quad(n\ge1).
$$

The theorem defines a real number $\alpha_*\in(0,1]$ by equation (1.1):

$$
\alpha_*:=
\lim_{n\to\infty}
\left(\frac{\tau_n^{F_{n+1}}}{\tau_{n+1}^{F_n}}\right)^{(-1)^n}
=
\prod_{n=1}^{\infty}
\left(1-\frac{\tau_{n-1}}{\tau_n\tau_{n+1}}\right)^{(-1)^n F_{n+1}}.
$$

It asserts that this infinite product converges unconditionally and that
$\mathcal A_{\alpha_*}$ does not have the finiteness property. Both forms of
$\alpha_*$ above are source definitions; no numerical value or truncation
estimate is supplied by this account.

For an explicit quantifier expansion of the last sentence, put
$A_0^{(\alpha)}:=A_0$ and $A_1^{(\alpha)}:=\alpha A_1$, as on file/printed
page 2. For every integer $n\ge1$ and every word
$u=(u_1,\ldots,u_n)\in\{0,1\}^n$, the nonattainment conclusion is

$$
\rho\!\left(A_{u_n}^{(\alpha_*)}\cdots A_{u_1}^{(\alpha_*)}\right)^{1/n}
\ne \varrho(\mathcal A_{\alpha_*}).
$$

This expands “does not have the finiteness property” under the preceding
source definition. It covers every nonempty finite block, hence every
periodically repeated block in that convention. It does not say that the
joint spectral radius fails to exist, nor does it identify any corpus
supremum with a periodic or aperiodic growth rate.

## Word products and the selected Theorem 2.3 clauses

The word order in the preceding display is the source's convention in
(1.2) on file/printed page 2 and the explicit definitions on file/printed
page 4. For a nonempty finite word $u=(u_1,\ldots,u_n)$,

$$
A^{(\alpha)}(u):=
A_{u_n}^{(\alpha)}A_{u_{n-1}}^{(\alpha)}\cdots A_{u_1}^{(\alpha)}.
$$

For $x=(x_i)_{i\ge1}\in\Sigma:=\{0,1\}^{\mathbb N}$, let $\pi_n(x)$ be its
length-$n$ prefix and write
$A^{(\alpha)}(x,n):=A^{(\alpha)}(\pi_n(x))$ for $n\ge1$.
Unweighted $A(u)$ and $A(x,n)$ mean $\alpha=1$; Section 2 abbreviates
$\varrho(\mathcal A_\alpha)$ as $\varrho(\alpha)$.
The shift $T$ removes the first symbol, and periodicity is expressed as
$T^n x=x$ for some $n\ge1$ (file/printed page 3).

The following definitions are from Section 2 (file/printed pages 3–4).
Here a finite subword is a contiguous block of symbols. For a nonempty
finite word $u$, $|u|$ is its length, $|u|_1$ counts its
symbols equal to $1$, and $\varsigma(u):=|u|_1/|u|$. An infinite word is
**recurrent** if every finite subword occurs infinitely often. A finite or
infinite word is **balanced** if any two finite subwords of the same length
have one-counts differing by at most one. An infinite balanced word that is
not eventually periodic is called **Sturmian**.

The opening of **Theorem 2.1** (file/printed page 4) states that for balanced
$x$, the limit $\varsigma(x):=\lim_{n\to\infty}\varsigma(\pi_n(x))$ exists,
and defines, for $\gamma\in[0,1]$,

$$
X_\gamma:=\{x\in\Sigma:x\text{ is recurrent and balanced, and }
\varsigma(x)=\gamma\}.
$$

The remainder of Theorem 2.1 is not extracted here.

Write $\lVert\cdot\rVert_2$ for the matrix norm induced by the Euclidean
norm, denoted by triple bars in Section 2 of the source. For a fixed
$\alpha\in[0,1]$, a word $x\in\Sigma$ is **strongly extremal** for
$\mathcal A_\alpha$ if there exists $\delta>0$ such that

$$
\lVert A^{(\alpha)}(x,n)\rVert_2
\ge \delta\,\varrho(\alpha)^n
\qquad\text{for every integer }n\ge1.
$$

It is **weakly extremal** if

$$
\lim_{n\to\infty}
\lVert A^{(\alpha)}(x,n)\rVert_2^{1/n}
=\varrho(\alpha).
$$

The source states that these definitions are unchanged by replacing the norm
by another matrix norm. A number $r\in[0,1]$ is the **unique optimal 1-ratio**
of $\mathcal A_\alpha$ if every weakly extremal $x$ satisfies
$\varsigma(\pi_n(x))\to r$ (file/printed page 4).

The following are selected clauses of **Theorem 2.3**, file/printed pages 4–5;
write $r$ for its parameter-to-ratio function:

- There exists a continuous, nondecreasing surjection
  $r:[0,1]\to[0,\tfrac12]$ such that, for every $\alpha\in[0,1]$,
  $r(\alpha)$ is the unique optimal 1-ratio of $\mathcal A_\alpha$.
- For every $\alpha\in[0,1]$, every $x\in X_{r(\alpha)}$ is strongly extremal
  for $\mathcal A_\alpha$.
- Conversely, for $\alpha\in[0,1]$, if $x\in\Sigma$ is recurrent and strongly
  extremal for $\mathcal A_\alpha$, then $x\in X_{r(\alpha)}$.

The first two clauses are on page 4; the converse is at the top of page 5.
These are statements about the recurrent balanced sets just defined, with the
source's distinct strong and weak notions of extremality. The selected
converse retains recurrence and strong extremality; it does not assert
membership for every weakly extremal word. In particular, the catalog phrase
“maximal growth is achieved only along Sturmian words” is not the statement of
Theorem 1.1. This account does not identify $r(\alpha_*)$ or a particular
maximizing infinite word. The other clauses of Theorem 2.3 are not extracted
here.

## Coverage, proof pointers, and open applications

The statement of Theorem 1.1, its matrix family and equation (1.1), and the
introductory JSR/finiteness definitions were read against file/printed pages
1–2. The word/product/extremality definitions on pages 3–4, the opening of
Theorem 2.1, and precisely the selected Theorem 2.3 clauses above were also
read against the page images. This is scoped **claims checked** coverage by
the author; it does not extend to other source statements or to the proofs.

The organizational paragraph on file/printed page 5 points to Section 7 for
the proof of Theorem 2.3 and Section 8 for the deduction of Theorem 1.1 from
Theorem 2.3. Those proof sections have not been inspected. All definitions
needed for the statements retained here are present in the inspected primary
pages; no external cited proof or unprovided edition is used as statement
evidence.

The [source card's prospective connections](_index.md) concern the corpus's
spectral-family and periodic-versus-aperiodic questions. No identification of
this pair with the corpus's matrices is established here. Applicability, any
required supremum equality, every effective rate, and every tail estimate
remain open. Source statement reading supplies no change to the proofs or
standing of L47, L494, or L495.
