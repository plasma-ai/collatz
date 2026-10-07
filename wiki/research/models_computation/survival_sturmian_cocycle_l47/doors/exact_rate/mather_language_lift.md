---
name: research/models_computation/survival_sturmian_cocycle_l47/doors/exact_rate/mather_language_lift
desc: |
  Finite-memory language lift for the Morris variational interface: a
  first-letter-labeled higher-block graph with one matrix block per edge
  reproduces the constrained finite-length norm suprema of the memory-m
  outer language exactly. Morris Theorem 2.1 applies, and the outer rates
  decrease to the constrained rate. Records the zero-growth case, the
  absence of a uniform memory bound over all languages, and the periodic
  comparison and consumer identifications still missing for L47.
tags: []
sources: []
created: 2026-09-15T01:11:13Z
updated: 2026-10-07T21:28:28Z
---

# research/models_computation/survival_sturmian_cocycle_l47/doors/exact_rate/mather_language_lift

***

Editable proof sketch for one question of the
[[research/models_computation/survival_sturmian_cocycle_l47/doors/exact_rate/_index|exact-rate door]]:
can a finite-memory restriction of a finite matrix alphabet be represented
by an ordinary compact matrix family on which the retained Morris Theorem 2.1
acts, with exactly the constrained growth quantity and no rescaling, and
what still separates that from an upper comparison for an aperiodic language?
The construction and deductions below are **author-recorded**, without
independent verification. The only source used is the
[[../library/morris_2011_mather_sets_jsr/maximal_growth_mather_interface|retained
Morris interface, whose Theorem 2.1 is applied to the constructed family
exactly at its stated hypotheses]]. That account has **claims-checked,
selected-scope author-reading standing**; the source proofs remain unverified.
Proposition 2.2 and Theorem 2.3 are not used. No concrete L47 matrix,
language, measure, or prescribed sequence enters this page.

## Conventions and the constrained growth quantity

Let \(S\) be a finite nonempty alphabet and \(A=(A_s)_{s\in S}\) a family of
matrices in \(M_d(\mathbb C)\), with \(d\ge1\). Sequences are one-sided,
\(x=(x_i)_{i\ge1}\in S^{\mathbb N}\), with the product topology and the
left shift
\(\sigma(x)_i=x_{i+1}\). A **language** is a nonempty closed set
\(X\subseteq S^{\mathbb N}\) with \(\sigma X\subseteq X\); the shift is not
assumed onto \(X\). For a finite word \(w=w_1\cdots w_n\) write

\[
A_w:=A_{w_n}A_{w_{n-1}}\cdots A_{w_1},
\qquad\hbox{so that}\qquad A_{uv}=A_vA_u
\]

for the concatenation \(uv\) (\(u\) first): the newest factor is on the
left, matching the source's cocycle \(\mathcal L_{\mathcal A}(x,n)\).
\(\|\cdot\|\) is the Euclidean operator norm.

- \(L_n(X):=\{x_1\cdots x_n:x\in X\}\) is the set of length-\(n\)
  prefixes, and \(L(X)=\bigcup_n L_n(X)\).
- \(c_n(X):=\max_{w\in L_n(X)}\|A_w\|\) is the constrained finite-length
  supremum.
- \(\varrho(A,X):=\lim_{n}c_n(X)^{1/n}\) is the constrained growth rate.

**Lemma 1 (blocks, prefixes, submultiplicativity).** *(a)* Every block
\(x_{k+1}\cdots x_{k+n}\) of a point \(x\in X\) lies in \(L_n(X)\), since it
is the prefix of \(\sigma^kx\in X\). Hence \(L(X)\) is closed under taking
sub-blocks, and every word of \(L(X)\) extends by one letter on the right
inside \(L(X)\). *(b)* If every prefix of \(x\in S^{\mathbb N}\) lies in
\(L(X)\), then \(x\in X\): each cylinder \([x_1\cdots x_n]\) meets \(X\),
and \(X\) is closed. *(c)* \(c_{n+k}(X)\le c_n(X)\,c_k(X)\): a word
\(w\in L_{n+k}(X)\) splits as \(w=uv\) with \(u\in L_n(X)\) a prefix and
\(v\in L_k(X)\) a block, and \(\|A_w\|=\|A_vA_u\|\le\|A_v\|\|A_u\|\).
*(d)* Consequently \(\log c_n(X)\) is subadditive with values in
\([-\infty,\infty)\). If some \(c_{n_0}(X)=0\), then \(c_n(X)=0\) for all
\(n\ge n_0\) and \(\varrho(A,X)=0=\inf_n c_n(X)^{1/n}\). Otherwise, fix
\(k\ge1\), write \(n=ak+b\) with \(0\le b<k\), and put
\(M=\max\{1,c_1(X)\}\). Iterating (c), with the empty product assigned
norm \(1\), gives \(c_n(X)\le c_k(X)^a M^b\). Taking \(n\)-th roots
gives \(\limsup_n c_n(X)^{1/n}\le c_k(X)^{1/k}\). Taking the infimum
over \(k\), and using the reverse bound from the definition of an infimum,
proves \(\varrho(A,X)=\lim_n c_n(X)^{1/n}=\inf_n c_n(X)^{1/n}\),
also when this infimum is zero. This supplies the needed submultiplicative
limit argument directly.

The unconstrained case \(X=S^{\mathbb N}\) recovers the source's joint
spectral radius \(\varrho(\{A_s\})\). For a proper language the only change
is the set over which the maximum in \(c_n\) is taken; the root stays
\(1/n\).

## The memory-\(m\) outer language

For \(m\ge1\) define

\[
X_m:=\{x\in S^{\mathbb N}:\ x_{k+1}\cdots x_{k+m+1}\in L_{m+1}(X)
\hbox{ for every }k\ge0\}.
\]

**Lemma 2 (outer languages).** *(a)* \(X\subseteq X_{m+1}\subseteq X_m\);
each \(X_m\) is a language in the sense above. *(b)*
\(\bigcap_{m\ge1}X_m=X\). *(c)* For \(k\ge m+1\), \(L_k(X_m)\) is exactly
the set \(W_{m,k}\) of words of length \(k\) all of whose \((m+1)\)-blocks
lie in \(L_{m+1}(X)\); for \(k\le m+1\), \(L_k(X_m)=L_k(X)\). *(d)*
Hence \(c_n(X_m)=c_n(X)\) for every \(n\le m+1\), and \(c_n(X_m)\ge c_n(X)\)
for every \(n\).

*Proof.* (a) Membership in \(X_m\) is a conjunction of conditions each
depending on finitely many coordinates, so \(X_m\) is closed; it is
shift-invariant because the conditions are shift-indexed; it contains
\(X\) by Lemma 1(a); and every \((m+1)\)-block of a point of \(X_{m+1}\)
is a prefix of one of its \((m+2)\)-blocks, hence lies in \(L(X)\) by
Lemma 1(a). (b) If \(x\in\bigcap_mX_m\), then for every \(n\ge2\) the
prefix \(x_1\cdots x_n\) is an \(n\)-block of \(x\in X_{n-1}\), so it lies in
\(L_n(X)\); the prefix \(x_1\) is a prefix of \(x_1x_2\in L_2(X)\). Lemma
1(b) gives \(x\in X\). (c) A prefix \(w\) of \(x\in X_m\) has all its
\((m+1)\)-blocks among the blocks of \(x\), so \(w\in W_{m,k}\); when
\(k\le m+1\), \(w\) is a prefix of \(x_1\cdots x_{m+1}\in L_{m+1}(X)\), so
\(w\in L_k(X)\). Conversely \(L_k(X)\subseteq L_k(X_m)\) because
\(X\subseteq X_m\). For the **extension step** let \(k\ge m+1\) and
\(w\in W_{m,k}\); its last \(m\) letters form a word \(v\), a sub-block of
the last \((m+1)\)-block of \(w\), so \(v\in L_m(X)\) and \(v\) is the
prefix of some \(y\in X\). Define \(z\) by \(z_i=w_i\) for \(i\le k\) and
\(z_{k+j}=y_{m+j}\) for \(j\ge1\); then \(\sigma^{k-m}z=y\). Every
\((m+1)\)-block of \(z\) either lies inside \(w\), or starts at a position
\(\ge k-m+1\) and is therefore a block of \(y\in X\); in both cases it lies
in \(L_{m+1}(X)\). So \(z\in X_m\) has prefix \(w\). (d) is immediate from
(c). \(\square\)

The extension step is what makes the finite words of \(X_m\) coincide with
the locally checkable set \(W_{m,k}\); without it the lift below could
admit finite paths that no infinite admissible sequence continues.

## The lift: graph, edge matrices, product identity

**Construction.** Let \(V_m:=L_m(X)\) (vertices) and \(E_m:=L_{m+1}(X)\)
(edges); both are finite and nonempty. An edge \(e=e_1\cdots e_{m+1}\) has
source \(s(e):=e_1\cdots e_m\), target \(t(e):=e_2\cdots e_{m+1}\) (both in
\(V_m\) by Lemma 1(a)) and **label** \(\lambda(e):=e_1\), its **first**
letter. Put \(D_m:=d\cdot|V_m|\) and write
\(\mathbb C^{D_m}=\bigoplus_{v\in V_m}\mathbb C^d\) in block coordinates.
The edge matrix \(B_e\in M_{D_m}(\mathbb C)\) is the block matrix whose
\((t(e),s(e))\) block is \(A_{\lambda(e)}\) and whose other blocks are
zero; in Kronecker notation \(B_e=E_{t(e),s(e)}\otimes A_{\lambda(e)}\) with
\(E_{v,u}\) the \(|V_m|\times|V_m|\) matrix unit. The lifted family is

\[
\mathcal B_m:=\{B_e:e\in E_m\}\subseteq M_{D_m}(\mathbb C).
\]

It is nonempty because \(E_m\) is, and finite, hence compact. The pair
\((s(e),t(e))\) determines \(e\), so \(e\mapsto B_e\) is injective except
that all edges whose label letter has \(A_{\lambda(e)}=0\) share the zero
matrix; the source's index-set notion allows this.

**Lemma 3 (product identity).** For edges \(e^{(1)},\dots,e^{(n)}\),

\[
B_{e^{(n)}}\cdots B_{e^{(1)}}=
\begin{cases}
E_{t(e^{(n)}),\,s(e^{(1)})}\otimes
A_{\lambda(e^{(1)})\cdots\lambda(e^{(n)})}
 & \hbox{if } t(e^{(i)})=s(e^{(i+1)}) \hbox{ for all } 1\le i<n,\\
0 & \hbox{otherwise.}
\end{cases}
\]

*Proof.* Induction on \(n\) using \(E_{v',u'}E_{v,u}=\delta_{u',v}E_{v',u}\)
and \((E\otimes M)(E'\otimes M')=EE'\otimes MM'\); the matrix factor
accumulates the labels with the newest on the left, which is the word
\(\lambda(e^{(1)})\cdots\lambda(e^{(n)})\) under the convention above.
\(\square\)

A compatible product can still vanish because its matrix factor
vanishes; compatibility is not equivalent to nonvanishing, and nothing
below identifies the two.

**Lemma 4 (norm).** A block matrix whose sole potentially nonzero block is
\(M\) has Euclidean operator norm \(\|M\|\): it maps \(x\) to \(Mx_u\)
placed in block \(v\), so the norm is at most \(\|M\|\), with equality on
vectors supported in block \(u\). Hence for a compatible edge sequence
\(\|B_{e^{(n)}}\cdots B_{e^{(1)}}\|=\|A_{\lambda(e^{(1)})\cdots\lambda(e^{(n)})}\|\),
and the norm is \(0\) for an incompatible one.

An exploratory Lean construction, recorded at
[[research/models_computation/survival_sturmian_cocycle_l47/doors/exact_rate/evidence/matrix_lift_lemmas34_correspondence|matrix_lift_lemmas34_correspondence]],
formalizes the block-product and Euclidean norm identities of Lemmas 3–4,
including the actual finite-prefix domains and the empty, singleton,
incompatible and vanishing-product cases. The
[Lean source](evidence/assets/matrix_lift_lemmas34.lean) remains outside the
accepted Lean import closure. Its standalone signature and axiom checks do not
constitute an independent whole-statement fidelity audit or change a
verification tier. The language and growth-rate arguments below retain their
present author-recorded standing.

**Lemma 5 (paths and words).** A compatible sequence (a **path**)
\(e^{(1)},\dots,e^{(n)}\) satisfies \(e^{(i)}_j=\lambda(e^{(i+j-1)})\) for
\(i+j-1\le n\), so it is determined by the word
\(w:=\lambda(e^{(1)})\cdots\lambda(e^{(n)})\,e^{(n)}_2\cdots e^{(n)}_{m+1}\)
of length \(n+m\) through \(e^{(i)}=w_i\cdots w_{i+m}\). This is a
bijection between length-\(n\) paths and \(W_{m,n+m}=L_{n+m}(X_m)\) (Lemma
2(c)). The label word of the path is the length-\(n\) prefix of \(w\), and
the set of label words of length-\(n\) paths is exactly \(L_n(X_m)\): a
prefix of a word of \(L_{n+m}(X_m)\) lies in \(L_n(X_m)\), and every
\(u\in L_n(X_m)\) is the prefix of some \(x\in X_m\), hence of
\(x_1\cdots x_{n+m}\in L_{n+m}(X_m)\). The same computation identifies
the infinite legal paths \(\Sigma(G_m):=\{\varepsilon\in E_m^{\mathbb N}:
t(\varepsilon_i)=s(\varepsilon_{i+1})\ \forall i\}\) with \(X_m\) through
\(\Lambda(\varepsilon):=(\lambda(\varepsilon_i))_{i\ge1}\), with inverse
\(x\mapsto(x_i\cdots x_{i+m})_{i\ge1}\); both maps are continuous and
commute with the shifts.

Every vertex has an outgoing edge, since each word of \(L_m(X)\) extends
to a word of \(L_{m+1}(X)\). Following edges in this finite graph eventually
revisits a vertex, giving a directed cycle. Repeating the cycle gives a
periodic point in \(\Sigma(G_m)\), hence in \(X_m\). The uniform measure
on its finite shift orbit is invariant and ergodic: the shift permutes
that orbit in a single cycle. Thus \(\mathcal M_\sigma(X_m)\) contains
an ergodic measure independently of any positivity assumption.

**Proposition 1 (exact finite-length identity).** For every \(n\ge1\),

\[
\hat c_n(\mathcal B_m):=\sup_{e^{(1)},\dots,e^{(n)}\in E_m}
\|B_{e^{(n)}}\cdots B_{e^{(1)}}\|=c_n(X_m).
\]

Consequently the source's joint spectral radius of the lifted family is
\(\varrho(\mathcal B_m)=\lim_n\hat c_n(\mathcal B_m)^{1/n}=\varrho(A,X_m)\),
with root \(1/n\) and no memory or block-length rescaling: each edge
carries exactly one original factor.

*Proof.* Incompatible tuples contribute \(0\le c_n(X_m)\). By Lemmas 4 and
5 the compatible tuples contribute exactly the values \(\|A_u\|\) for
\(u\) ranging over \(L_n(X_m)\), which is nonempty. \(\square\)

## Theorem A: the fixed-family language limit needs no uniformity hypothesis

**Theorem A.** For every \(m\ge1\),

\[
\varrho(A,X)\ \le\ \varrho(A,X_{m+1})\ \le\ \varrho(A,X_m)\ \le\min_{1\le n\le m+1}c_n(X)^{1/n},
\]

and \(\varrho(A,X_m)\) decreases to \(\varrho(A,X)\) as \(m\to\infty\).
Read with Proposition 1: the memory-\(m\) lift **never underestimates** the
constrained rate, it is an **upper** bound for it at every \(m\), and its
excess over \(\varrho(A,X)\) is at most
\(\min_{n\le m+1}c_n(X)^{1/n}-\varrho(A,X)\). This is an inequality
between exact quantities; it does not assert an algorithm for computing
the allowed words, their matrix norms, or the unknown limiting rate.

*Proof.* The first two inequalities follow from \(X\subseteq X_{m+1}\subseteq
X_m\) and \(c_n(Y)\le c_n(Y')\) for \(Y\subseteq Y'\), applied to the limits
of Lemma 1(d). For the third, Lemma 1(d) applied to the language \(X_m\)
gives \(\varrho(A,X_m)=\inf_nc_n(X_m)^{1/n}\le c_n(X_m)^{1/n}=c_n(X)^{1/n}\)
for each \(n\le m+1\) by Lemma 2(d). As \(m\to\infty\) the right side
decreases to \(\inf_nc_n(X)^{1/n}=\varrho(A,X)\). \(\square\)

This settles the abstract passage from the finite-memory outer languages
to \(X\): for each fixed finite matrix alphabet and each fixed language,
the outer rates converge from above. An upper estimate on
\(\min_{n\le m+1}c_n(X)^{1/n}-\varrho(A,X)\) is sufficient to bound the
error, but the outer rates may converge faster than this estimate.
No effective convergence rate is asserted.

The finite-length upper bound is also available directly from the
original \(c_n(X)\), without constructing a lift. The lift additionally
lets any certified bound \(\varrho(\mathcal B_m)\le U_m\) for an ordinary
finite matrix family give \(\varrho(A,X)\le U_m\), and makes the retained
Morris variational statements applicable through Theorem B below.

For any particular \(x\in X\), the prefix bound
\(\|A_{x_1\cdots x_n}\|\le c_n(X)\) also gives

\[
\limsup_{n\to\infty}\|A_{x_1\cdots x_n}\|^{1/n}
\ \le\ \varrho(A,X)\ \le\ \varrho(A,X_m).
\]

Thus the lift supplies an upper bound for every sequence in the specified
language. Equality of a prescribed sequence's rate with
\(\varrho(A,X)\) is an additional assertion.

**No uniform memory bound over all languages.** Even with a fixed scalar
matrix alphabet, convergence can be delayed to arbitrarily large memory.
Take \(A_0=1\), \(A_1=4\), and, for \(K\ge2\), let \(Y^{(K)}\) be the
finite shift orbit of \((0^K1^K)^\infty\). This is a nonempty closed
shift-invariant language. Each period has length \(2K\) and product
\(4^K\); splitting prefixes into complete periods and a remainder shows
\(\varrho(A,Y^{(K)})=2\). If \(1\le m<K\), both \(0^{m+1}\) and
\(1^{m+1}\) occur, so \(0^\infty\) and \(1^\infty\) lie in the
memory-\(m\) outer language of \(Y^{(K)}\). Its rate is therefore \(4\):
the constant-one point gives the lower bound, and every scalar product
is at most \(4^n\). For any proposed memory level \(m\), choosing \(K>m\)
leaves an error of \(2\). Thus there is no convergence modulus uniform
over this class of languages, even with these same two matrices. This
does not contradict the convergence for each fixed language in Theorem A.

## Theorem B: Morris Theorem 2.1 on the lift, and illegal-word leakage

**Hypotheses check.** \(\mathcal B_m\subseteq M_{D_m}(\mathbb C)\) is
nonempty and compact; the finite set \(E_m\) with the discrete metric is a
compact metric space and \(e\mapsto B_e\) is a continuous surjection onto
\(\mathcal B_m\), so \(E_m\) is an index set in the source's sense and
\(\Sigma_{E_m}=E_m^{\mathbb N}\) is its full shift; the Euclidean operator
norm on \(M_{D_m}(\mathbb C)\) is induced, hence submultiplicative. The
source's cocycle is
\(\mathcal L(\varepsilon,n)=B_{\varepsilon_n}\cdots B_{\varepsilon_1}\).
Theorem 2.1 therefore yields, with \(r=\varrho(\mathcal B_m)=\varrho(A,X_m)\)
by Proposition 1 and \(\log0=-\infty\),

\[
\log\varrho(A,X_m)
 =\sup_{\mu\in\mathcal M_\sigma(E_m^{\mathbb N})}\inf_{n\ge1}
   \frac1n\int\log\|\mathcal L(\varepsilon,n)\|\,d\mu
 =\inf_{n\ge1}\sup_{\mu}\frac1n\int\log\|\mathcal L(\varepsilon,n)\|\,d\mu
 =\sup_{\varepsilon\in E_m^{\mathbb N}}\inf_{n\ge1}
   \frac1n\log\|\mathcal L(\varepsilon,n)\|,
\]

with the first supremum attained by an ergodic measure and the last by
some \(\varepsilon\). In the first two expressions the infimum over
length may be replaced by a limit, as stated in the retained theorem.
These suprema range over the **full** edge shift,
which contains incompatible sequences; the constrained statement needs
the following lemma, which is proved here rather than read into the
theorem.

**Lemma 6 (illegal-word leakage).** *(a)* If
\(\mu\in\mathcal M_\sigma(E_m^{\mathbb N})\) satisfies
\(\inf_n\frac1n\int\log\|\mathcal L(\varepsilon,n)\|\,d\mu>-\infty\), then
\(\mu(\Sigma(G_m))=1\). *(b)* If \(\varepsilon\in E_m^{\mathbb N}\)
satisfies \(\inf_n\frac1n\log\|\mathcal L(\varepsilon,n)\|>-\infty\), then
\(\varepsilon\in\Sigma(G_m)\).

*Proof.* Let \(U:=\{\varepsilon:t(\varepsilon_1)\ne s(\varepsilon_2)\}\), a
finite union of cylinders on which \(\mathcal L(\varepsilon,2)=0\) by Lemma
3. If \(\mu(U)>0\), the \(n=2\) integrand, which is bounded above, equals
\(-\infty\) on a set of positive measure. Thus the \(n=2\) integral and
the infimum are \(-\infty\).
Hence \(\mu(U)=0\), and by invariance \(\mu(\sigma^{-k}U)=0\) for all
\(k\); the complement of \(\Sigma(G_m)\) is \(\bigcup_k\sigma^{-k}U\). For
(b), an incompatible adjacent pair at positions \(k,k+1\) makes
\(\mathcal L(\varepsilon,k+1)=0\) by Lemma 3, so the infimum is
\(-\infty\). \(\square\)

At **positive** growth the lemma applies to every maximizer of the first
and third expressions, since their value \(\log\varrho(A,X_m)\) is finite.
At **zero** growth it has no content: every measure and every point has
value \(-\infty\), a maximizer may charge illegal words, and equality to
\(-\infty\) alone rules nothing out. This is the exact scope of the
constrained statement below.

For example, take the full binary language, \(m=1\), and
\(A_0=A_1=0\). The constant edge-index sequence \((01,01,\ldots)\)
is illegal because the target of \(01\) differs from its source.
Nevertheless its shift-invariant Dirac measure is maximizing: all lifted
products are zero and every logarithmic variational value is \(-\infty\).
The legal constant-edge sequence \((00,00,\ldots)\) also maximizes.

**Corollary (constrained variational principle on \(X_m\)).** Let
\(\mathcal M_\sigma(X_m)\) denote the shift-invariant Borel probability
measures on \(X_m\). Then

\[
\log\varrho(A,X_m)
 =\sup_{\nu\in\mathcal M_\sigma(X_m)}\inf_{n\ge1}
   \frac1n\int_{X_m}\log\|A_{x_1\cdots x_n}\|\,d\nu(x)
 =\inf_{n\ge1}\sup_{\nu}\frac1n\int_{X_m}\log\|A_{x_1\cdots x_n}\|\,d\nu(x)
 =\sup_{x\in X_m}\inf_{n\ge1}\frac1n\log\|A_{x_1\cdots x_n}\|.
\]

The first supremum is attained by an ergodic \(\nu^*\) and the third by
some \(x^*\in X_m\). At positive growth this gives the nontrivial bound
\(\|A_{x^*_1\cdots x^*_n}\|\ge\varrho(A,X_m)^n\) for **every** \(n\ge1\).
In the first two expressions, the infimum over length may be replaced
by a limit.

*Proof.* On \(\Sigma(G_m)\), Lemmas 4 and 5 give
\(\|\mathcal L(\varepsilon,n)\|=\|A_{\Lambda(\varepsilon)_1\cdots\Lambda(\varepsilon)_n}\|\),
and \(\Lambda\) is a shift-commuting homeomorphism onto \(X_m\). Every
\(\nu\in\mathcal M_\sigma(X_m)\) is \(\Lambda_*\mu\) for the invariant
measure \(\mu:=(\Lambda^{-1})_*\nu\) on \(E_m^{\mathbb N}\) supported on
\(\Sigma(G_m)\), with equal integrals term by term; so each constrained
expression is at most the corresponding full-shift expression, which is
\(\log\varrho(A,X_m)\). If \(\varrho(A,X_m)>0\), the ergodic full-shift
maximizer \(\mu^*\) and the pointwise maximizer \(\varepsilon^*\) are legal
by Lemma 6, and \(\nu^*:=\Lambda_*\mu^*\), \(x^*:=\Lambda(\varepsilon^*)\)
attain the first and third constrained expressions. For ergodicity, the
inverse image under \(\Lambda\) of a Borel set invariant modulo \(\nu^*\)
is invariant modulo \(\mu^*\) in the full edge shift: on \(\Sigma(G_m)\)
this follows from the conjugacy, and its complement is \(\mu^*\)-null.
Ergodicity of \(\mu^*\) therefore gives the set full or zero measure
under \(\nu^*\). For the second expression, every \(n\)-term of
\(\nu^*\) is at least \(\log\varrho(A,X_m)\), so
\(\inf_n\sup_\nu\ge\log\varrho(A,X_m)\). If \(\varrho(A,X_m)=0\), all
full-shift expressions equal \(-\infty\), so the constrained ones, being no
larger, equal \(-\infty\) too. The legal periodic point and ergodic
orbit measure supplied after Lemma 5 then attain the third and first
expressions; indeed every legal point and invariant measure attains
them. These zero-growth attainments give no positive product bound.

For the limit replacements, put
\(f_n(x)=\log\|A_{x_1\cdots x_n}\|\),
\(a_n(\nu)=\int f_n\,d\nu\), and
\(b_n=\sup_{\nu\in\mathcal M_\sigma(X_m)}a_n(\nu)\). With
\(M=\max\{1,\max_{s\in S}\|A_s\|\}\), every \(f_n\) is bounded above
by \(n\log M\). Thus all these integrals and suprema are well defined
in \([-\infty,\infty)\). The cocycle inequality and invariance give
\(a_{n+k}(\nu)\le a_n(\nu)+a_k(\nu)\); taking suprema gives
\(b_{n+k}\le b_n+b_k\). Each sequence has normalized limit equal to
the infimum of its normalized terms by the division-into-blocks argument
of Lemma 1(d), in additive form. If a term equals \(-\infty\), all later
terms equal \(-\infty\), and the same conclusion holds. Applying this
first to each \(a_n(\nu)\) and then to \(b_n\) proves the two stated
replacements.
\(\square\)

The Euclidean norm supplies the *pointwise* identification. For an
arbitrary submultiplicative norm \(N\) on \(M_{D_m}(\mathbb C)\), Theorem 2.1
still computes \(\log\varrho(A,X_m)\), but \(N(E_{v,u}\otimes M)\) need not
be a function of \(M\) alone. One cannot in general identify these integrands
with a fixed norm of the original products. The rate \(\varrho(A,X_m)\)
itself is norm-independent by equivalence of norms and the \(n\)-th root.

## Direction of every comparison, and the precise failed identification

**Lemma 7 (periodic roots admitted by the outer language).** Let
\(q\ge1\), \(p\in S^q\), and suppose the periodic point \(p^\infty\)
lies in \(X_m\);
equivalently, every \((m+1)\)-block of the length-\((q+m)\) prefix of
\(p^\infty\) lies in \(L_{m+1}(X)\), for which it suffices that this prefix
lies in \(L_{q+m}(X)\). Then \(\rho(A_p)^{1/q}\le\varrho(A,X_m)\), where
\(\rho\) is the spectral radius.

*Proof.* \(A_p^k=A_{p^k}\) with \(p^k\in L_{kq}(X_m)\), so
\(\|A_p^k\|\le c_{kq}(X_m)\) and
\(\rho(A_p)=\lim_k\|A_p^k\|^{1/k}\le\lim_k c_{kq}(X_m)^{1/k}=\varrho(A,X_m)^q\).
\(\square\)

Combining Lemma 7 with Theorem A gives, for every admitted periodic word
and every \(m\),

\[
\rho(A_p)^{1/q}\ \le\ \varrho(A,X_m)\ \ge\ \varrho(A,X).
\]

Both rates are bounded above by \(\varrho(A,X_m)\); these bounds alone
do not order them. The scalar example above makes this failure concrete.
For \(X=Y^{(2)}\), \(L_2(X)=\{00,01,10,11\}\), so \(X_1\) is the
full binary shift. Its admitted periodic points \(0^\infty\) and
\(1^\infty\) have roots \(1\) and \(4\), while \(\varrho(A,X)=2\).
Thus an admitted periodic root can lie strictly below or strictly above
the constrained rate. This witness concerns the general interface class,
not the consumer's particular aperiodic language.

When \(p^\infty\in X\) itself, Lemma 7 with \(X\) in place of \(X_m\) gives
\(\rho(A_p)^{1/q}\le\varrho(A,X)\) directly. For a language containing no
periodic point, this direct periodic lower bound is unavailable.
This is the precise failed identification: the construction
delivers the upper comparison \(\varrho(A,X)\le\varrho(A,X_m)\), but the
periodic roots it controls bound \(\varrho(A,X_m)\) from **below**.

Theorem 2.1 adds attainment by an ergodic measure and by a point
\(x^*\in X_m\) with all finite products of norm at least
\(\varrho(A,X_m)^n\); it does not say \(x^*\) is periodic, does not identify
\(x^*\) with any prescribed sequence, and does not assert that some cycle
of \(G_m\) attains \(\varrho(A,X_m)\). None of these is claimed here.

## Remaining gaps and what would close the upper comparison

The following are gaps or provisional premises, not results of this page.

- **An upper estimate from specified periodic words.** Suppose a nonempty
  collection \(\mathcal P_m\) of prescribed nonempty periodic words is
  admitted by \(X_m\).
  To use their roots as an upper bound through this lift, a sufficient
  missing estimate is
  \(\varrho(A,X_m)\le\sup_{p\in\mathcal P_m}\rho(A_p)^{1/|p|}\).
  Lemma 7 supplies the reverse inequality only. Even an additional formula
  involving all directed closed paths would still require a comparison
  with the prescribed collection; it would not imply attainment by one
  specified word. No periodic supremum formula or periodic attainment is
  imported here. A direct upper comparison for \(X\) could instead be
  proved by a different argument.
- **Identification with the actual consumer data.** The exact-rate door
  poses a comparison between the Perron data of periodic slope approximants
  or finite ladder truncations and the boundary-seeded aperiodic rate.
  Matching that to this page requires the consumer's actual matrices,
  dimension, product order, normalization, and language, and a proof that
  the approximants are periodic points of \(X_m\) for the stated \(m\);
  none of this is in the read set, and Lemma 7's admission condition is the
  exact hypothesis to check. Convergence of a sequence of periodic values to
  the rate is not a one-sided bracket.
- **Quantitative certification.** Theorem A proves convergence of exact
  outer rates. A certified error tolerance requires additional estimates,
  for example a finite-length norm upper bound and a lower bound for
  \(\varrho(A,X)\) close enough to it. The scalar family above rules out
  a memory choice uniform over all languages from the matrices alone.

## Attempts and scoped failures

- **Last-letter labels.** Labeling an edge by its last letter
  \(e_{m+1}\) makes a length-\(n\) path carry the letters
  \(w_{m+1}\cdots w_{n+m}\) of its underlying word, so the label words are
  the \(n\)-blocks that have an \(m\)-letter left context in \(L(X_m)\).
  When \(\sigma\) is not onto \(X\) this can be a proper subset of
  \(L_n(X_m)\): for \(X=\{10^\infty,0^\infty\}\) and \(m=1\) the edges are
  \(10\) and \(00\), only the words \(0^n\) are produced, and the words
  \(10^{n-1}\in L_n(X)\) never are. With scalar matrices \(A_0=1\),
  \(A_1=2\), the last-letter lift has length-\(n\) supremum \(1\), while
  \(c_n(X_1)=c_n(X)=2\) for every \(n\ge1\). This disproves the proposed
  finite-length identity for that variant, even though both growth rates
  are \(1\). First-letter labels avoid this because a path's
  label word is a prefix of its underlying word and prefixes are exactly
  the language under \(\sigma X\subseteq X\).
- **Adjacency-sum matrix.** Replacing the family by the single matrix
  \(T_m:=\sum_eB_e\) sums over all length-\(n\) paths and measures
  weighted path counts, not the supremum. With \(d=1\), \(A_0=A_1=1\),
  \(X=\{0,1\}^{\mathbb N}\) and \(m=1\), \(T_1\) is the all-ones
  \(2\times2\) matrix with spectral radius \(2\), while \(\varrho(A,X)=1\).
  The one-matrix-per-edge family is what makes Proposition 1 exact.
- **Reading the measure supremum as constrained.** Theorem 2.1's suprema
  are over the full edge shift. Restricting them to legal paths is a
  proved step (Lemma 6) at positive growth. At zero growth, the constrained
  equalities follow separately and legal maximizers exist, but full-shift
  maximizers need not be legal. Neither assertion is part of the source
  theorem's stated domain.
- **Irreducibility or ontoness.** No assumption that \(G_m\) is strongly
  connected or that \(\sigma\) is onto \(X\) is needed anywhere above;
  transient vertices are harmless because every identity is exact at each
  finite length.
