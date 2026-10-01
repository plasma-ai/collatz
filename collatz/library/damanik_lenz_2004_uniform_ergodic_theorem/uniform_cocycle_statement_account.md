---
name: library/damanik_lenz_2004_uniform_ergodic_theorem/uniform_cocycle_statement_account
desc: |
  Damanik–Lenz Theorem 1 in arXiv:math/0403190v1: locally constant
  SL(2,R) cocycles on minimal subshifts satisfying (B) are uniform.
  Explicit definitions and the separate Theorem 11 Sturmian statement.
tags: []
sources: []
created: 2026-09-14T09:35:20Z
updated: 2026-09-14T10:55:37Z
---

# library/damanik_lenz_2004_uniform_ergodic_theorem/uniform_cocycle_statement_account

***

This is an author-recorded statement account of David Damanik and Daniel
Lenz, *A Condition of Boshernitzan and Uniform Convergence in the
Multiplicative Ergodic Theorem*, arXiv:math/0403190v1 [math.DS],
11 March 2004. The [held PDF](damanik_lenz_2004_uniform_ergodic_theorem.pdf)
prints that title and version on file page 1. The
[source card](_index.md) records the holding and its limited reading coverage.
All result labels below belong to this v1; the journal edition has not been
inspected or compared. At the cited locations, printed page numbers and
one-based PDF file page numbers agree.

## Theorem 1 — printed statement

**Theorem 1, printed/file page 3**, reads, with mathematical typography
transcribed:

> Let $(\Omega,T)$ be a minimal subshift which satisfies (B). Let
> $A:\Omega\longrightarrow\mathrm{SL}(2,\mathbb R)$ be locally constant.
> Then, $A$ is uniform.

The printed subshift hypotheses are minimality and condition (B).
Aperiodicity is not a separately printed hypothesis of Theorem 1. The
aperiodic-subshift wording in the abstract does not supply an additional
clause of this statement. The generator $A$ is arbitrary subject to the
printed domain, codomain and local-constancy requirement.

## Subshift and local constancy

On printed/file page 1, the introductory dynamical-system convention is a
compact metric space $\Omega$ with a homeomorphism
$T:\Omega\longrightarrow\Omega$. The system is *minimal* when every orbit
$\{T^n\omega:n\in\mathbb Z\}$ is dense in $\Omega$. It is *uniquely ergodic*
when there is a unique $T$-invariant probability measure $\mu$ on $\Omega$.

The subshift definition on printed/file page 2 takes a finite alphabet
$\mathcal A$ with the discrete topology and a closed $T$-invariant subset
$\Omega\subseteq\mathcal A^{\mathbb Z}$. The ambient space carries the product
topology, and the shift is

$$
T:\mathcal A^{\mathbb Z}\longrightarrow\mathcal A^{\mathbb Z},
\qquad (Ts)(n)=s(n+1).
$$

A function $F$ on $\Omega$ is *locally constant* when there exists one
$N\in\mathbb N$ such that, for all $\omega,\rho\in\Omega$,

$$
(\omega(-N),\ldots,\omega(N))=(\rho(-N),\ldots,\rho(N))
\quad\Longrightarrow\quad F(\omega)=F(\rho).
$$

This is equation (2), printed/file page 2. Theorem 1 applies this definition
to $F=A$; the window size may depend on $A$ and is common to all pairs of
points in $\Omega$.

## Condition (B): Definition 1.2

Printed/file pages 2–3 call elements of the alphabet letters and finite
words elements of its free monoid $\mathcal A^*$. The length $|w|$ is the
number of letters. Equation (3), on printed/file page 3, defines the language

$$
\mathcal W(\Omega)=
\{\omega(k)\cdots\omega(k+n-1):k\in\mathbb Z,\ n\in\mathbb N,
\omega\in\Omega\}.
$$

For $w\in\mathcal W(\Omega)$, the following displayed definition uses the
cylinder

$$
V_w=\{\omega\in\Omega:\omega(1)\cdots\omega(|w|)=w\}.
$$

For a $T$-invariant probability measure $\nu$ and $n\in\mathbb N$, equation
(4) defines

$$
\eta_\nu(n)=\min\{\nu(V_w):w\in\mathcal W(\Omega),\ |w|=n\}.
$$

If the system is uniquely ergodic with invariant probability measure $\mu$,
the source writes $\eta(n)=\eta_\mu(n)$.

**Definition 1.2, printed/file page 3**, says that a subshift $(\Omega,T)$
over $\mathcal A$ satisfies condition (B) if there exists an ergodic
probability measure $\nu$ on $\Omega$ with

$$
\limsup_{n\to\infty} n\,\eta_\nu(n)>0.
$$

The measure notation immediately preceding the definition is the
$T$-invariant one given above. The sentence following the definition gives
an explicit equivalent formulation. Writing its length sequence as
$(\ell_j)$, there exist an ergodic probability measure $\nu$, a constant
$C>0$ and a sequence $(\ell_j)$ in $\mathbb N$, with $\ell_j\to\infty$, such
that

$$
|w|\,\nu(V_w)\ge C
\quad\text{whenever }w\in\mathcal W(\Omega)
\text{ and }|w|=\ell_j\text{ for some }j\in\mathbb N.
$$

The source uses the index $n$ for this sequence; only that index is renamed
here. The lower bound is required at the lengths in the stated sequence.

## Matrix cocycle and limiting quantity

The definition on printed/file page 1 takes $\mathrm{SL}(2,\mathbb R)$ to
be the group of real $2\times2$ matrices with determinant one, with topology
induced by the standard metric on $2\times2$ matrices. To a continuous
function $A:\Omega\longrightarrow\mathrm{SL}(2,\mathbb R)$ it associates

$$
A(\cdot,\cdot):\mathbb Z\times\Omega\longrightarrow\mathrm{SL}(2,\mathbb R),
$$

with the following ordered products:

$$
A(n,\omega)=
\begin{cases}
A(T^{n-1}\omega)\cdots A(\omega),&n>0,\\
\mathrm{Id},&n=0,\\
A^{-1}(T^n\omega)\cdots A^{-1}(T^{-1}\omega),&n<0.
\end{cases}
$$

The same letter $A$ thus denotes the generator and its associated cocycle,
as in the source. Equation (1), printed/file page 2, states that there is a
real constant $\Lambda(A)$ with

$$
\Lambda(A)=\lim_{n\to\infty}\frac1n\log\|A(n,\omega)\|
$$

for $\mu$-almost every $\omega\in\Omega$, by the multiplicative ergodic
theorem. This is the normalized logarithmic matrix-growth quantity meant
by the Lyapunov exponent in this account. The limit is taken as positive
$n$ tends to infinity. The source's $\log$ and double-bar norm notation are
retained; the selected defining passages do not specify a logarithm base
or a named matrix norm.

**Definition 1.1, printed/file page 2**, assumes that $(\Omega,T)$ is
uniquely ergodic. A continuous function
$A:\Omega\longrightarrow\mathrm{SL}(2,\mathbb R)$ is *uniform* if the limit
$\Lambda(A)=\lim_{n\to\infty}n^{-1}\log\|A(n,\omega)\|$ exists for every
$\omega\in\Omega$ and the convergence is uniform on $\Omega$.

As an explicit unpacking of “uniform on $\Omega$,” for each fixed generator
$A$ covered by Theorem 1 the same real number $\Lambda(A)$ satisfies

$$
\forall\varepsilon>0\quad
\exists N_0\in\mathbb N_{\ge1}\quad
\forall n\in\mathbb N_{\ge N_0}\quad
\forall\omega\in\Omega:
\quad
\left|\frac1n\log\|A(n,\omega)\|-\Lambda(A)\right|<\varepsilon.
$$

Here $N_0$ and $n$ are positive integers. The threshold $N_0$ may depend
on $A$ and $\varepsilon$ and is independent of $\omega$. This displayed
quantifier expansion is explanatory notation for Definition 1.1, not an
additional printed result or a convergence rate.

The unique-ergodicity convention in Definition 1.1 is relevant to the
meaning of Theorem 1's conclusion. The paragraph between Definition 1.2
and Theorem 1, on printed/file page 3, explicitly states that Boshernitzan
[14] showed condition (B) implies unique ergodicity for arbitrary minimal
subshifts. This account records that source assertion; it does not supply
or verify the cited argument. It does not insert unique ergodicity as a
separate hypothesis into the quoted Theorem 1.

## The separately printed Sturmian statement

**Theorem 11, printed/file page 20**, reads:

> Every Sturmian subshift obeys the Boshernitzan condition (B).

The definition used here is in §5.2. Its opening on printed/file page 18
starts with a minimal subshift $(\Omega,T)$ over $\mathcal A$ and defines
the factor complexity $p:\mathbb N\to\mathbb N$ in equation (21) by

$$
p(n)=\#\mathcal W_n(\Omega),
\qquad \mathcal W_n(\Omega)=\mathcal W(\Omega)\cap\mathcal A^n,
$$

where $\#$ denotes cardinality. Printed/file page 19 calls the aperiodic
subshifts with $p(n)=n+1$ for every $n\in\mathbb N$ *Sturmian*. Page 1
defines aperiodicity as $T^n\omega\ne\omega$ for every $\omega\in\Omega$
and every nonzero $n\in\mathbb Z$.

Theorem 11 is the explicit source support for the Sturmian condition-(B)
statement. Its proof is not covered here. No quasi-Sturmian statement,
rotation coding or spectral consequence is imported into this account.

## Coverage and proof pointer

Read status: **claims checked** for the complete statements of Theorems 1
and 11 and the defining passages above. This is author-recorded reading
against the held page images, not independent verification. Coverage is
limited to the stated definitions and statements on printed/file pages
1–3 and 18–20. Adjacent historical material and other result labels visible
while locating these passages are not included in that coverage.

The heading “Proof of Theorem 1” begins on printed/file page 11; only the
heading and page number were inspected for this pointer. No proof of
uniform convergence has been read or verified. External works cited at
Definition 1.1 ([39,90]), in the unique-ergodicity paragraph ([14]), and in
the word-combinatorics introduction ([67,68]) were not inspected. The
explicit definitions and statements needed for this account are present
in the held PDF; no proof claim is inferred from those citations. The
published edition and any changes between editions remain unexamined.

## Prospective counting-cocycle use

The “natural route” paragraph of
[[research/models_computation/m3_survival_upper_bound_l498/doors/limit_existence/_index|L498's
limit-existence door]] describes a fixed pair of nonnegative matrices read
off a two-cell partition and proposes a uniformity argument along a
particular orbit. This is a prospective motivation for the source account.
That paragraph does not identify that pair with a locally constant
$\mathrm{SL}(2,\mathbb R)$-valued generator on a minimal subshift satisfying
(B). That applicability boundary remains unresolved.

No normalization or determinant argument, continuity upgrade, one-orbit
limit, numerical rate or comparison with periodic approximants is supplied
here. The source statements and their author-recorded reading do not
change the consumer's mathematical standing.
