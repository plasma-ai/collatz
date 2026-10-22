---
name: theory/spine_potential/L693_bare_spine_fiber_enumeration/derivation
desc: |
  Tier-0 derivation package: on any cofinal admissible (LC) spine the
  residue readings alone enumerate the exact seed fiber by a cross-rung
  lift filter; infinite binary support is constant on every fiber; and
  the four tape shells admit coordinate-only iff-components with no
  lift index and no tight rung.  A provably-(LC) cofinal spine inside the
  lossy band discharges the spine hypothesis.  The S-dominance
  shortcut is refuted, so the maximal-size keeper stays the exact
  conditional.
tags: []
sources: []
created: 2026-07-31T00:00:00Z
updated: 2026-10-19T20:42:38Z
---

# theory/spine_potential/L693_bare_spine_fiber_enumeration/derivation

[[theory/spine_potential/L693_bare_spine_fiber_enumeration/_index|..]]

[[theory/spine_potential/L693_bare_spine_fiber_enumeration/derivation/evidence/_index|evidence/]]: Exact stdlib evidence for the bare-spine composition: the
reading-only lift filter against brute force and the translate
interval (exhaustive through 2^19 and beyond); the empty signed
census and -6/-5 H1 split witness; the banded lossy spine L(6) from
two independent drivers; keep/drop continuations behind the
no-finite-stopping theorem and its k=Q+1 boundary lemma; three
fail-closed mutation audits; and the S-dominance refutation pair
with its 3e6 firstness screen.

***

**Standing: see the claim card,
[[theory/spine_potential/L693_bare_spine_fiber_enumeration/_index|L693]].**
Author-recorded material. One independent
fresh-context adversarial pass is on the record under `evidence/verify/`: the
reconstruction theorems, the empty census and the composition with its spine
construction survived on the mathematics, and Theorem 6's unqualified
consequence was refuted and repaired; the repaired sentence awaits its own
audit. **Nothing here kills a shell, spends the sign, or advances
TIF\*/L527 by itself.** It is coordinate mathematics on the rigidity surface:
an exact re-encoding of the tape shells through the windowed reading family,
never a simplification of them. The twin transport and the constant-stride
ghost are admitted exactly as a non-killing equivalence must admit them.

This package discharges the cross-rung-chaining horn of
`keyhole_shell_rendering`'s geometry upgrade item (prove faithfulness on a
lossy subsequence) and answers `keyhole_coordinate_intrinsics` §3's closing
alternative: the route from a tight-subsequence rendering to the lossy
windowed-minimum geometry is exactly the Lemma-1/(LC) chaining of
`keyhole_ladder_rigidity`'s Theorem 2, made algorithmic below.

## Setting

Vocabulary is `keyhole_ladder_rigidity`'s. A **spine** is a family of rungs
\(L=((A_j,K_j))_{j\ge1}\) with \(A_j\) strictly increasing, \(K_j\ge1\),
\(M_j=2^{A_j}\), \(D_j=\lvert 2^{A_j}-3^{K_j}\rvert\), and every rung
**admissible**: \(1<D_j<M_j\) (so \(D_j\) is odd). \(L\) is **cofinal** when
\(A_j\to\infty\). Write the division \(M_j=Q_jD_j+S_j\); \(0<S_j<D_j\)
because an odd \(D_j>1\) cannot divide a power of two. For
\(z\in\mathbb Z_2\),

\[
 R_j(z)=z\bmod M_j,\qquad
 \widehat X_j(z)=[D_jR_j(z)]_{M_j}\in[0,M_j),\qquad
 r_j(z)=\widehat X_j(z)\bmod D_j,
\]

and for a reading \(0\le r<D_j\) the exact lift count is
\(\ell_j(r)=Q_j+\mathbf 1_{r<S_j}\). The **ladder condition** is stated in
its maximal form, which the evidence verifies and which implies every
per-reading instance:

\[
 (\mathrm{LC})\qquad Q_j+Q_{j+1}\;=\;(Q_j+1)+(Q_{j+1}+1)-2\;<\;M_j
 \quad\text{at every consecutive pair.}
\]

"From the readings" always means: from the values \((r_j)_j\) together with
the fixed public rung schema \((A_j,K_j)\) (hence \(M_j,D_j,Q_j,S_j\)). A
naked residue with neither its modulus nor its rung determines nothing.

## Reading-only reconstruction

Given a reading prefix \(\rho_{\le J}=(r_1,\ldots,r_J)\), define

\[
 X_j(t)=r_j+tD_j,\qquad
 U_j(t)=[D_j^{-1}X_j(t)]_{M_j},\qquad 0\le t<\ell_j(r_j),
\]

and the **lift-filter sets**

\[
 E_1(\rho)=\{U_1(t):0\le t<\ell_1(r_1)\},\qquad
 E_{j+1}(\rho)=\{U_{j+1}(t):U_{j+1}(t)\bmod M_j\in E_j(\rho)\}.
\tag{RF}
\]

**Theorem 1 (finite correctness).** For every \(J\ge1\),
\(E_J(\rho)=\{R\in\mathbb Z/M_J:r_j(R\bmod M_j)=r_j\ \text{for all}\ j\le J\}\).

*Proof.* At one rung, a realizing canonical numerator lies in \([0,M_1)\), is
congruent to \(r_1\) modulo \(D_1\), hence is one of the \(X_1(t)\);
multiplication by the odd \(D_1\) is invertible modulo \(M_1\), so the seed
residue is the corresponding \(U_1(t)\). Inductively, a top-rung candidate
\(U_{j+1}(t)\) realizes the first \(j\) readings precisely when its reduction
modulo \(M_j\) (defined, since \(M_j\mid M_{j+1}\)) lies in the already exact
\(E_j\). \(\square\)

The algorithm never guesses a hidden lift index: it enumerates every
candidate and lets cross-rung compatibility remove the impossible ones.

**Theorem 2 (intrinsic validity and stabilization).** Call an infinite
reading \(\rho=(r_j)_j\) **valid** when \(E_J(\rho)\ne\varnothing\) for every
\(J\) (condition (V)). Then, for a cofinal admissible spine satisfying (LC):

1. (V) holds iff \(\rho=(r_j(z))_j\) for at least one \(z\in\mathbb Z_2\);
2. reduction \(E_{J+1}\to E_J\) is injective;
3. \((|E_J|)_J\) is nonincreasing, positive, and eventually constant; from
   the stage after its final drop every reduction is a bijection and every
   surviving prefix extends uniquely to an infinite thread;
4. the threads are exactly the fiber
   \(F_L(\rho)=\{z\in\mathbb Z_2:(r_j(z))_j=\rho\}\); it is a run of
   consecutive ordinary-integer translates (`keyhole_ladder_rigidity`,
   Lemma 1 and Theorem 2) of size at most
   \(\min_j\ell_j(r_j)\le\min_j\lceil M_j/D_j\rceil\).

*Proof.* (1⇐) is Theorem 1 applied to \(R=z\bmod M_J\). (1⇒) The sets
\(E_J\) with the reduction edges form a finitely branching tree with every
level nonempty; König's lemma gives an infinite branch, whose compatible
residues define a unique element of \(\varprojlim\mathbb Z/M_J=\mathbb Z_2\)
by cofinality, realizing every reading by Theorem 1. (2) If
\(x,y\in E_{J+1}\) share the reduction modulo \(M_J\): both realize
\(r_{J+1}\), so \(\widehat X(y)-\widehat X(x)=(t_y-t_x)D_{J+1}\) and
\(y\equiv x+\delta\pmod{M_{J+1}}\) with \(\delta=t_y-t_x\),
\(\lvert\delta\rvert\le\ell_{J+1}(r_{J+1})-1\le Q_{J+1}\); equal reduction
gives \(\delta\equiv0\pmod{M_J}\), and (LC) gives
\(\lvert\delta\rvert<M_J\), so \(\delta=0\). (3) Nonincreasing positive
integers drop finitely often; injections between equal-size finite sets are
bijections. (4) The thread set is the fiber by (1)'s two directions; the
translate-run structure and the size bound are the rigidity package's Theorem 2,
whose (LC) hypothesis is implied by the maximal form above. \(\square\)

This is a streaming inverse-limit enumeration. It does **not** claim a
finite observer can recognize the final plateau — that impossibility is
Theorem 6 below.

## The transport-spine bound \(Q_j\ge6\)

The pinned transport spine is the Stern–Brocot path to \(\alpha=\log_23\)
from the bracketing pair \(l_0=(3,2)\), \(u_0=(5,3)\), inserting mediants and
replacing the same-side endpoint; the recorded convention omits \((11,7)\),
which cannot weaken the bound below. The evidence imports the tracked prefix
through \((149,94)\) by AST from the rigidity evidence, never retyping it,
and prints one row per imported nondegenerate cell.

**Lemma 3.** Every nondegenerate rung of the transport path has
\(Q=\lfloor 2^A/D\rfloor\ge6\), with equality at \((5,3)\) (\(M=32\),
\(D=5\), \(Q=6\), \(S=2\)).

*Proof.* For \(v=(A,K)\) put \(e(v)=A-K\alpha\). Mediant errors add,
\(e(l+u)=e(l)+e(u)\), and the endpoint errors have opposite signs, so each
new same-side error is strictly smaller in modulus than the endpoint it
replaces: every positive-side rung has \(0<e\le e(5,3)=5-3\alpha\) and every
negative-side rung has \(0<-e\le -e(3,2)=2\alpha-3\). Exactly
(\(2^{3\alpha}=27\), \(2^{2\alpha}=9\)):

- if \(2^A>3^K\): \(D/2^A=1-2^{-e}\le1-\tfrac{27}{32}=\tfrac5{32}\), so
  \(M/D\ge\tfrac{32}5\);
- if \(3^K>2^A\): \(D/2^A=2^{-e}-1\le\tfrac98-1=\tfrac18\), so \(M/D\ge8\).

Both give \(Q\ge6\). \(\square\)

The lemma uses only the mediant definition and exact endpoint powers — no
transport-minimum theorem, and it supplies no repulsion, window anchor, or
L568 inventory. The evidence corroborates it on 20 generated continuation
rows (minimum \(Q\) exactly 6) after checking the generated path reproduces
the tracked prefix.

## Support constancy and the empty exceptional census

Let \(\operatorname{Fin}(z)\) mean the binary expansion of
\(z\in\mathbb Z_2\) has finite support — equivalently
\(z\in\mathbb Z_{\ge0}\).

**Theorem 4.** For every valid \(\rho\) on a cofinal admissible (LC) spine,
\(\operatorname{Fin}\) is constant on \(F_L(\rho)\). In particular the
exceptional census is exactly empty:

\[
 \mathcal E_L:=\{\rho:\exists x,y\in F_L(\rho),\
 \operatorname{Fin}(x)\ne\operatorname{Fin}(y)\}=\varnothing.
\]

*Proof.* Fiber members differ by ordinary integers (Theorem 2(4)), so
membership in \(\mathbb Z\) is fiber-constant, and in the integer case a
support split requires a negative and a nonnegative member, hence — the
fiber being a consecutive run — both \(-1\) and \(0\). But at every
admissible rung \(r(0)=0\) while
\(\widehat X(-1)=[-D]_M=M-D\), so \(r(-1)=M\bmod D=S\ne0\): the pair does
not share even one rung reading. \(\square\)

*Remark (consecutiveness is convenient, not necessary).* If
\(x<0\le y\) shared a fiber then at every sufficiently deep rung
\(y-x=\delta_j\) exactly with \(\lvert\delta_j\rvert\le\ell_j-1\le Q_j\),
whence \(0\le y\le Q_j\) gives \(r_j(y)=0\) and \(1\le -x\le Q_j\) gives
\(r_j(x)=S_j\ne0\) — the same contradiction with no appeal to the
translate-run structure.

## The exact fibers and the H1 split witness

On any spine with \(Q_j\ge6\) at every rung and first rung \((5,3)\):
\(nD_j<M_j\) for \(0\le n\le6\) gives \(r_j(n)=0\), and
\(\widehat X_j(-m)=M_j-mD_j\) for \(1\le m\le6\) gives \(r_j(-m)=S_j\). The
first rung caps the sizes (\(\ell_1(0)=7\), \(\ell_1(S_1)=\ell_1(2)=6\)), so

\[
 F_L(0,0,\ldots)=\{0,1,2,3,4,5,6\},\qquad
 F_L((S_j)_j)=\{-6,-5,-4,-3,-2,-1\}\quad\textbf{exactly}.
\]

The second fiber carries the component-level differing-truth pair:

- \(-6\mapsto-3\mapsto-4\mapsto-2\mapsto-1\mapsto-1\): word
  \(0100\,1^\infty\), eventual period \(1^\infty\) — H1 **true**
  (non-vacuously: every late position is pd at depth \(\top\));
- \(-5\mapsto-7\mapsto-10\mapsto-5\): word \((110)^\infty\) — H1 **false**
  at \(V=2\) (pd positions are the suffix maxima of \(3d_k-2k\), recurring
  at depth 2);
- DIV\* holds for both (eventual period multipliers \(3/2\) and \(9/8\)).

H1 and DIV\* are decided here by the eventually-periodic sharpenings on
`keyhole_shell_rendering` (H1 iff the tail is eventually \(1^\infty\);
DIV\* iff \(3^a>2^p\) over the period), consumed at their tier-0 standing.
The full six-member vector is \((\mathrm{H1},\mathrm{DIV^*})\) =
\((T,T),(F,T),(T,T),(T,T),(T,T),(T,T)\) at \(-6,\ldots,-1\): exactly one
H1-false member. So **hypothesis predicates are genuinely not
fiber-constant**, and any exact shell form must quantify over every
enumerated member — evaluating one representative is a different, and
false, statement. Neither witness rides the pd-free-word vacuity
convention of L601's H1 (both fail/satisfy at recurring pd positions), so
that convention, disclosed on L601's card, cannot move this witness either
way.

That the member quantifier can never be removed by a better spine is
`keyhole_ladder_rigidity` Question 3(i) (the universal adjacent collision
\(r(0)=r(1)=0\)): no admissible spine coordinate is injective on
\(\mathbb Z_2\), and the minimum fiber size 2 is attained by tight spines
(ibid. (ii), (iv)). This package adds nothing to that proposition and cites it.

## The bare-spine composition

Assume the author-recorded statement fidelity of L601 and L684–L689 (all
`proved | 0`, kernel pins `Collatz.L601.*`, read from the live ledger), and
fix a cofinal admissible spine \(L\) satisfying (LC) with \(Q_j\ge6\) and
first rung \((5,3)\) — the pinned transport spine qualifies at every
finitely verified depth, and the spine \(L(6)\) below qualifies at all
scales, provably. These assumptions are part of the statement.

For \(z\in\mathbb Z_2\) let \(W(z)\) be its parity word — the inverse of
L601's seed map \(\nu\) under the classical parity-vector bijection — and

\[
\mathrm{Per}(z):\Leftrightarrow W(z)\ \text{periodic},\quad
\mathrm{D}(z):\Leftrightarrow\mathrm{DIV^*}(W(z)),\quad
\mathrm{H}(z):\Leftrightarrow\mathrm{H1}(W(z)),\quad
\mathrm{Pos}(z):\Leftrightarrow z\in\mathbb Z_{\ge1}.
\]

By Theorem 4, define the reading predicate
\(\mathrm{Inf}_L(\rho)\Leftrightarrow\) one (equivalently every)
\(z\in F_L(\rho)\) has infinitely many nonzero binary digits; the bare-spine
integrality predicate is \(\mathrm{NatKR}_L(\rho):\Leftrightarrow
\neg\mathrm{Inf}_L(\rho)\), and the census clause
\(\mathcal E_L=\varnothing\) is explicit in the statement. Define the four
**bare-spine iff-components**, with no lift index and no tight rung:

\[
\begin{aligned}
\mathrm{G0}_{L}&:\Leftrightarrow\forall\rho\,\bigl(\mathrm{Valid}_L(\rho)\Rightarrow
   \forall z\in F_L(\rho),\ \mathrm{Per}(z)\land\mathrm{Pos}(z)\Rightarrow(z=1\lor z=2)\bigr),\\
\mathrm{DIV}_{L}&:\Leftrightarrow\forall\rho\,\bigl(\mathrm{Valid}_L(\rho)\Rightarrow
   \forall z\in F_L(\rho),\ \mathrm{D}(z)\Rightarrow\mathrm{Inf}_L(\rho)\bigr),\\
\mathrm{G1}_{L}&:\Leftrightarrow\forall\rho\,\bigl(\mathrm{Valid}_L(\rho)\Rightarrow
   \forall z\in F_L(\rho),\ \mathrm{H}(z)\Rightarrow\mathrm{Inf}_L(\rho)\bigr),\\
\mathrm{G2P}_{L}&:\Leftrightarrow\forall\rho\,\bigl(\mathrm{Valid}_L(\rho)\Rightarrow
   \forall z\in F_L(\rho),\ \mathrm{D}(z)\land\neg\mathrm{Inf}_L(\rho)\Rightarrow\mathrm{H}(z)\bigr).
\end{aligned}
\tag{BS}
\]

**Theorem 5 (conditional bare-spine composition).** At the stated tier-0
foundations,

\[
\mathrm{L526}\Leftrightarrow\mathrm{G0}_L,\quad
\mathrm{L529}\Leftrightarrow\mathrm{DIV}_L,\quad
\mathrm{L527}\Leftrightarrow\mathrm{G1}_L,\quad
\mathrm{L528}\Leftrightarrow\mathrm{G2P}_L,\quad
\mathrm{DIV}_L\Leftrightarrow\mathrm{G1}_L\land\mathrm{G2P}_L,
\tag{7}
\]

\[
\boxed{\ \mathrm{CollatzConjectureC}
\Longleftrightarrow \mathrm{G0}_L\land\mathrm{DIV}_L
\Longleftrightarrow \mathrm{G0}_L\land\mathrm{G1}_L\land\mathrm{G2P}_L.\ }
\tag{8}
\]

*Proof.* The reading map is total on \(\mathbb Z_2\) and its nonempty fibers
partition it, so for any seed predicate \(P\)

\[
 \forall z\in\mathbb Z_2\,P(z)\ \Longleftrightarrow\
 \forall\rho\,\bigl(\mathrm{Valid}_L(\rho)\Rightarrow\forall z\in
 F_L(\rho),P(z)\bigr),
\tag{9}
\]

with both right-hand quantifiers intrinsic and enumerable by Theorem 2; and
Theorem 4 licenses the replacement
\(\operatorname{InfiniteSupport}(z)\Leftrightarrow\mathrm{Inf}_L(\rho)\) for
\(z\in F_L(\rho)\) (10). Apply (9)–(10) through the parity-vector bijection
to each tape statement: L684's inner statement becomes \(\mathrm{G0}_L\)'s
(the positive-natural binder is exactly \(\mathrm{Pos}\); seed 0 sits in
\(\{0,\ldots,6\}\) and is excluded by it), L685's becomes \(\mathrm{DIV}_L\),
L687's becomes \(\mathrm{G1}_L\) (no DIV\* hypothesis, as on the row), and
L686's becomes \(\mathrm{G2P}_L\) (finite support is exactly
\(\mathrm{NatKR}_L\)). These are literal changes of index, not implications.
Substituting into the iff declarations L684–L687 gives the first four lines
of (7), into L688 the fifth, and into L689 gives (8). \(\square\)

Every factor is an iff-component. Nothing is promoted: (7)–(8) prove no
factor, and L315's tier-2 standing is not inherited by this reindexing. The
\(-6/-5\) witness shows the member quantifier in (BS) is load-bearing: a
representative-only rendering would be false.

## Spine realizability

The theorems above are stated for *a* cofinal admissible (LC) spine. This
section shows the hypothesis is satisfiable — proved, not assumed — inside
the lossy band, so the conditionals are not vacuous.

**Naming note.** The lossy spine below is written \(L(6)\), the \(Q_0=6\)
member of the family \(L(Q_0)\); the name \(L^*\) is already owned by
`keyhole_ladder_rigidity`'s Question 3(iv) **tight** optimum ladder, the
opposite regime.

**Lemma (band selection).** For \(K\ge1\) let
\(A(K)=\lfloor K\alpha\rfloor\), so \(2^{A(K)}\le3^K<2^{A(K)+1}\). For an
integer \(Q_0\ge1\) call \(K\) **\(Q_0\)-banded** when the two exact integer
inequalities hold:

\[
 (Q_0+2)\,2^{A(K)}<(Q_0+1)\,3^{K}
 \qquad\text{and}\qquad
 Q_0\,3^{K}\le(Q_0+1)\,2^{A(K)}.
\tag{B}
\]

Then the rung \((A(K),K)\) has \(D=3^K-2^{A(K)}\), \(1\le D<M=2^{A(K)}\),
and \(Q=Q_0\) exactly.

*Proof.* \(0\le D<M\) by the definition of \(A(K)\), and \(D\ne0\) by unique
factorization. \(Q=Q_0\) means \(Q_0D\le M<(Q_0+1)D\); substituting
\(D=3^K-M\) turns these into exactly the two clauses of (B). \(\square\)

Writing \(\beta_K=\{K\alpha\}\), (B) reads
\(\beta_K\in I_{Q_0}=\bigl(\log_2\frac{Q_0+2}{Q_0+1},\log_2\frac{Q_0+1}{Q_0}\bigr]\)
— the machine uses (B), the next proof uses the arc.

**Lemma (infinitude).** For every \(Q_0\ge1\) there are infinitely many
\(Q_0\)-banded \(K\).

*Proof.* \(\alpha\) is irrational (\(2^p=3^q\) is impossible). The arc
\(I_{Q_0}\) has length \(w=\log_2\frac{(Q_0+1)^2}{Q_0(Q_0+2)}>0\) since
\((Q_0+1)^2=Q_0(Q_0+2)+1\). By Dirichlet's pigeonhole pick \(q>2/w\) with
\(\varepsilon=q\alpha-p\), \(0<\lvert\varepsilon\rvert<1/q<w/2\). For any
\(N\), the points \(\beta_{N+mq}=\{\beta_N+m\varepsilon\}\) march around the
circle in steps of \(\lvert\varepsilon\rvert\); after
\(\lceil1/\lvert\varepsilon\rvert\rceil\) steps the walk has traveled a full
revolution, and steps shorter than the arc cannot jump over it, so some
\(K=N+mq\ge N\) is \(Q_0\)-banded. \(\square\)

Only unique factorization and Dirichlet's pigeonhole are used. **No
effective irrationality measure and no linear form in logarithms is imported
or needed**: the construction asks for rungs where \(2^A\) is *far* from
\(3^K\), which requires no lower bound on \(\lvert2^A-3^K\rvert\).

**Theorem (the spine \(L(6)\)).** Let \(K_1<K_2<\cdots\) be \(6\)-banded
with \(A(K_1)\ge4\) and \(A(K_{i+1})\ge A(K_i)+3\) (possible by
infinitude), and put \(L(6)=((A(K_i),K_i))_i\). Then \(L(6)\) is cofinal;
every rung is nondegenerate (\(D_i\) odd, \(1<D_i<M_i\)); \(Q_i=6\) and
\(\ell_i\le7\) — every rung lossy, no tight rung anywhere; **(LC) holds at
every consecutive pair** (\(6+6=12<16\le2^{A_i}\)); and the **spread
condition** \(2^{A_i}\le D_{i+1}\) holds at every pair
(\(M_{i+1}<7D_{i+1}\) and \(M_{i+1}\ge8\cdot2^{A_i}\) give
\(D_{i+1}>\tfrac87\,2^{A_i}\)). \(\square\)

The evidence prints the first rungs of the greedy such spine —
\((41,26),(125,79),(190,120),(209,132),(274,173),(293,185),(358,226),
(377,238),(442,279),(526,332),(610,385),(675,426),\ldots\) — regenerated
independently by two drivers from the integer band test, each rung
re-verified by direct division.

**Corollary (the composition loses its spine hypothesis).** Every
conclusion of Theorems 1–5 holds with \(L=L(6)\), the cofinal/(LC)/\(Q\ge6\)
hypotheses **discharged rather than assumed** (the first-rung caps hold with
\(\ell_1(0)=7\), \(\ell_1(S_1)=6\) since \(Q_1=6\)): the census is empty,
the two exact fibers are \(\{0..6\}\) and \(\{-6..-1\}\) with the \(-6/-5\)
witness inside the second, and

\[
 \mathrm{CollatzConjectureC}
 \iff \mathrm{G0}_{L(6)}\land\mathrm{DIV}_{L(6)}
 \iff \mathrm{G0}_{L(6)}\land\mathrm{G1}_{L(6)}\land\mathrm{G2P}_{L(6)}
\]

is conditional **only** on the tier-0 rows (L601, L684–L689 statement
fidelity) and the rigidity package's Lemma 1 / Theorem 2 — no unverified spine
hypothesis remains in the statement.

**Scope, stated loud.** \(L(6)\) is **not** the pinned Stern–Brocot
transport spine. Whether that spine satisfies all-scale (LC) is open, and
its natural route — a Baker-type lower bound on \(\lvert2^A-3^K\rvert\) — is
outside this tree's admitted ground. On the transport spine \(Q\ge6\) is a
theorem about the path (Lemma 3); on \(L(6)\) it is a design constraint of
the construction. The two facts must not be blurred. \(L(6)\)'s rungs are
selected for *poor* approximation quality, so any argument wanting
transport-minimum content back must re-pay for it.

**Corollary (Q-spectrum).** For every \(Q_0\ge1\) there is a cofinal
admissible (LC) spine with \(Q_i\equiv Q_0\); fibers have at most \(Q_0+1\)
members, attained: \(F(0,0,\ldots)=\{0..Q_0\}\),
\(F((S_i)_i)=\{-Q_0..-1\}\). (Band selection at \(Q_0\), thinned as above;
(LC) reads \(2Q_0<2^{A_i}\), discarding finitely many rungs.) So the
tight/lossy dichotomy of `keyhole_coordinate_intrinsics` (\(q=1\) versus
\(q\in\{6,\ldots,478\}\) on the pinned spine) is realized at every level:
the loss level is a free parameter of the chosen coordinate, not a fact
about the transport path. Machine witnesses run from \(Q_0=1\) through
\(Q_0=100\) (rung \((11445,7221)\)).

## No finite stopping oracle

**Theorem 6.** Let \(L\) be a cofinal admissible (LC) spine, \(J\ge1\) a
depth with the spread condition \(2^{A_J}\le D_{J+1}\), and \(\rho\) a valid
reading with \(3\le k:=\lvert E_J(\rho)\rvert\le Q_{J+1}\). Then there are
seeds \(z',z''\) agreeing with \(\rho\) through depth \(J\) with

\[
 \lvert E_{J+1}(\rho(z'))\rvert=k,\qquad
 \lvert E_{J+1}(\rho(z''))\rvert<k.
\]

Consequently, for every size \(3\le k\le Q_{J+1}\) under the spread
condition, the fiber size — indeed \(\lvert E_{J+1}\rvert\) — is not a
function of the first \(J\) readings.  A singleton is always a stopping
certificate (\(\lvert E_J\rvert=1\) stays a singleton), but the unqualified
converse — that singletons are the ONLY finite stopping certificates — is
FALSE: on the admissible cofinal tight ladder
\((3,1),(4,3),(5,1),(6,1),\dots\) the reading \(r_1=1\) has
\(E_1=\{5,6\}\), the boundary lemma gives \(c=7\ge S'=5\), and exhaustive
residue grouping makes every subsequent fiber a singleton — a nonsingleton
prefix that determines final size 1.  What Theorem 6 warrants is exactly
its stated scope; outside it, instances can decide.

*Proof.* Let \(z\) be the left endpoint of the depth-\(J\) translate run, so
its interval parameters are \(a=0\), \(b=k-1\), and adjoining rung \(J+1\)
with lift index \(i\) and lift count \(\ell'\) replaces the size by
\(\min(k-1,\ell'-1-i)+1\): it stays \(k\) iff \(i\le\ell'-k\) and drops
otherwise. As \(z'=z+t2^{A_J}\) ranges over the lifts of \(z\bmod2^{A_J}\),
\(\widehat X_{J+1}(z')\) ranges over the whole congruence class of
\(\widehat X_{J+1}(z)\) modulo \(2^{A_J}\) — values spaced exactly
\(2^{A_J}\) apart — because the odd \(D_{J+1}\) permutes
\(t\bmod2^{A_{J+1}-A_J}\). Every block \([iD_{J+1},(i+1)D_{J+1})\) with
\(0\le i\le Q_{J+1}-1\) has width \(D_{J+1}\ge2^{A_J}\) and so contains a
realized value: every lift index \(0\le i\le Q_{J+1}-1\) is realized by an
actual seed. Index \(i=0\) keeps the size (\(\ell'\ge Q_{J+1}\ge k\) for
every reading); index \(i=Q_{J+1}-1\) drops it
(\(\ell'-1-i\le(Q_{J+1}+1)-1-(Q_{J+1}-1)=1<k-1\) since \(k\ge3\)). \(\square\)

**Lemma (the \(k=Q_{J+1}+1\) boundary).** At the maximal size
\(k=Q_{J+1}+1\), a size-keeping continuation exists **iff**
\(c:=D_{J+1}\,z_0\bmod2^{A_J}<S_{J+1}\), where \(z_0\) is the left endpoint:
keeping forces \(i=0\) and \(\ell'=Q_{J+1}+1\), i.e.
\(\widehat X_{J+1}(z')\in[0,S_{J+1})\), and the smallest realized value in
the class is exactly \(c\). In particular a keeper exists whenever
\(S_{J+1}\ge2^{A_J}\). *(On the exhibited \(L(6)\) prefix,
\(S_{i+1}\ge2^{A_i}\) holds at all 56 scanned pairs, and in fact at all
1786 consecutive pairs with \(K\le60000\) — but it is **false in
general**, so the shortcut cannot be promoted.)*

**All-scale S-dominance on greedy \(L(6)\) is false.**  Write
\(\alpha=\log_23\), \(A=A(K)=\lfloor K\alpha\rfloor\), \(\rho=3^K/2^A\), so
that \(K\) is \(6\)-banded exactly when \(\rho\in(8/7,7/6]\) and
\(S=7\cdot2^A-6\cdot3^K\).  The two exact band hits

\[
 (A_i,K_i)=(450229,284063),\qquad (A_{i+1},K_{i+1})=(450248,284075)
\]

are consecutive on the greedy spine — every intervening \(K\) fails (B) by
exact test, and the thinning discards nothing because *no two consecutive
integers are banded* (if \(\rho\in(8/7,7/6]\) then \(A(K+1)-A(K)=1\), since a step of
\(2\) needs \(3\rho/4\ge1\) while \(3\rho/4\le7/8\), and \(\rho_{K+1}=3\rho/2>12/7>7/6\)), whence every
band-hit \(A\)-gap is at least \(3\) (as \(3^{K+2}=9\cdot3^K>2^{A+3}\)) — and

\[
 0<7\cdot2^{450248}-6\cdot3^{284075}<2^{450229},
\]

i.e. \(0<S_{i+1}<2^{A_i}\), by exact integer arithmetic.

**The failure is cofinal, not isolated.**  Suppose

\[
 (\mathrm H)\qquad 0<7\cdot2^{A}-6\cdot3^{K}<2^{A-19},
 \quad\text{equivalently}\quad
 \rho\in\Bigl(\tfrac{7-2^{-19}}{6},\tfrac76\Bigr).
\]

Then, by exact rational interval arithmetic on that window alone: \(K\) is
\(6\)-banded (the window lies inside \((8/7,7/6]\)); \(A(K)-A(K-12)=19\)
(because \(\rho\,2^{19}/3^{12}\in(1.1509634,1.1509638)\subset[1,2)\), so no
rescaling occurs); \(K-12\) is \(6\)-banded (that same normalized interval lies
inside \((8/7,7/6]\)); none of the eleven interior \(K-j\), \(1\le j\le11\), can
be banded (each normalized \(\rho_{K-j}\)-interval is disjoint from
\((8/7,7/6]\)); and \((\mathrm H)\)'s upper bound *is*
\(0<S_K<2^{A-19}=2^{A(K-12)}\).  So every \(K\) satisfying \((\mathrm H)\) makes
\((K-12,K)\) a consecutive greedy pair violating S-dominance.  The window has
positive length, and \(\{K\alpha\}\) is dense because \(\alpha\) is irrational
(Dirichlet's pigeonhole — the same tool as the infinitude lemma above; **no
effective irrationality measure and no linear form in logarithms is used or
needed**).  Hence infinitely many consecutive pairs of greedy \(L(6)\) violate
S-dominance.  \(\square\)

The first four violations (none other exists with \(K\le3\cdot10^6\):
fixed-point screen over \(\{K\alpha\}\) with exact integer confirmation of
every candidate), exactly confirmed, are

\[
 (450229,284063)\!\to\!(450248,284075),\quad
 (752223,474600)\!\to\!(752242,474612),
\]
\[
 (1054217,665137)\!\to\!(1054236,665149),\quad
 (1356211,855674)\!\to\!(1356230,855686),
\]

all at \(A\)-gap \(19\); they lie in the arithmetic progression
\(\Delta K=190537\), \(\Delta A=301994\), and
\(301994/190537\) approximates \(\alpha\) to \(4.9\cdot10^{-13}\) — each step
lowers \(\{K\alpha\}\) by \(9.3\cdot10^{-8}\) inside a window of width
\(3.9\cdot10^{-7}\), which is why exactly four consecutive members of the
progression qualify.

**Consequence.**  The maximal-size keeper criterion remains the exact
conditional \(c<S_{i+1}\) on greedy \(L(6)\): the sufficient shortcut fails
cofinally, so no tail argument recovers it.  An unconditional keeper needs the
exact test, S-dominance as a genuine extra selection hypothesis, or a different
spine-selection rule.  Nothing above touches the (LC), spread, or \(Q=6\)
clauses, which hold at every rung as proved.

Machine witnesses on \(L(6)\), all constructed and verified exactly: at the
junction \((41,26)\to(125,79)\) with \(k=7=Q+1\), the shared-reading seeds
\(321295702321\) and \(321295702319\) continue to sizes \(5\) and \(2\)
(two distinct sizes — non-functionality exhibited), and the criterion
\(c=80338388389<S'\) produces the keeper seed
\(34265571280700536290052764619540748591\) whose size stays \(7\). At the
junction \((125,79)\to(190,120)\), for every realized depth-2 size
\(k\in\{3,4,5,6\}\) an explicit keep and an explicit drop continuation are
constructed from the grid formula and verified against both the lift filter
and the translate interval.

## Relation to L568 route B, and the exact remaining gap

The reconstruction emits, at every rung, all candidates
\(\widehat X_j=r_j+t_jD_j\) and carries their seed residues through every
consecutive rung: this is the first lift-carrying construction step of
L568's conditional inventory clause, exactly what the `rung_transfer_break`
lead records the naive period-reduced transfer as losing. It is **not** the
inventory theorem: it does not identify which candidate is the signed
orbit-state lift at a consumer's window anchor, prove bidirectional
exhaustivity of the residual-geometry class, or supply the 2/3-prime
identification. Nothing here lower-bounds any windowed minimum.

## Sign-site and scope

The Collatz \(+1\) enters through L601's cylinder carry
\(C_{N+1}=3^{\omega_N}C_N+\omega_N2^N\); on the spine it surfaces at the
canonical-numerator wrap branch, where adding an ordinary integer crosses
\(M_j-D_j\). The results above name and do not spend that sign-site.
**Nothing here kills a shell, spends the sign, or advances TIF\*/L527 by
itself.**

## Relation to the north star

This is the lossy-regime analog of the well-posedness the rigidity package's
Question 3 settles for tight ladders: a `Collatz ⟺ keyhole` statement on a
lossy spine is exactly (8) — the keyhole side quantifies over valid readings
and their reading-computable fibers, at the price of a finite universal
quantifier of width \(\le\min_j\ell_j\) instead of a faithfulness repair.
Phase-2 shape: every factor of (7)–(8) is an iff-component. The honest
distance to kernel grade is the conditional clause: the tier-0 fidelity of
L601/L684–L689 and, on the pinned spine, all-scale (LC).

## Classical-contact and dependencies

The parity-vector bijection and the 2-adic conjugacy are classical
(attributed on L601's card and the rigidity package); Dirichlet's approximation
theorem and König's lemma are classical; no novelty is claimed for any of
them, nor for interval pigeonhole. Corpus-local content: the reading-only
lift filter and its exactness (Theorems 1–2), the empty census (Theorem 4),
the split witness, the composition (Theorem 5), band selection and \(L(6)\)
(realizability), and the stopping-oracle boundary (Theorem 6 with its edge
lemma). Consumed at tier 0: `keyhole_ladder_rigidity` Lemma 1/Theorem 2 and
Question 3(i); `keyhole_shell_rendering`'s eventually-periodic sharpenings;
L601 and L684–L689 statement fidelity (live ledger rows). L315 (tier 2) is
context; L260/L261 are not consumed.

## How to verify

```sh
PY=python3
ROOT="$(git rev-parse --show-toplevel)"
"$PY" evidence/main.py --root "$ROOT" --output-dir /tmp/bsc/main \
  --brute-height 19 --continuation-terms 20 --deep-samples 160
"$PY" evidence/independent_check.py --root "$ROOT" \
  --output-dir /tmp/bsc/independent --height 19
"$PY" evidence/mutation_audit.py --python "$PY" --root "$ROOT" \
  --output-dir /tmp/bsc/mutations
"$PY" evidence/spine_existence.py --output-dir /tmp/bsc/lstar \
  --k-scan 1200 --spectrum-scan 12000 --samples 200
"$PY" evidence/mutation_audit_spine.py --python "$PY" \
  --output-dir /tmp/bsc/lstar_mutations --k-scan 1200 \
  --spectrum-scan 12000 --samples 20
"$PY" evidence/fresh_checks.py --root "$ROOT" --output-dir /tmp/bsc/fresh \
  --brute-height 19 --deep-samples 320 --census-halfwidth 64 \
  --fresh-ladders 20 --k-scan 2000 --l6-samples 500 --hunt-cap 20000
"$PY" evidence/fresh_mutations.py --python "$PY" --root "$ROOT" \
  --output-dir /tmp/bsc/fresh_mutations \
  --fresh-driver evidence/fresh_checks.py --attack-driver evidence/main.py
"$PY" evidence/s_dominance_violations.py
"$PY" evidence/s_dominance_screen_3e6.py
```

Expected: `BARE-SPINE CERTIFICATE: PASS (26 checks)`, independent
`"status": "PASS"` with 108157 groups and zero mismatches, `L-STAR
CERTIFICATE: PASS (32 checks)`, `RESOLVE FRESH CERTIFICATE: PASS (38
checks)`, all three mutation harnesses `"all_killed": true` (5, 8, and
6 planted mutations), `DONE deep_violations` after the four exact
violating pairs with `interior band hits=[]` and the window clauses
certified, and `DONE s_dominance_screen_3e6` with the exact violation
list `[284075, 474612, 665149, 855686]`. Exhaustive scope: every residue and fiber at each
imported transport prefix through \(2^{19}\) (three independent sides), all
\(2^{A}\) residues on 20 further admissible (LC) ladders; deep transport
rows and \(L(6)\) rows are exact sampled checks; the spine list is imported
by AST from the rigidity evidence, never retyped.

## What would upgrade it

1. Independent fresh-context verification of the unaudited residue: the
   repaired Theorem-6 boundary sentence (which has not itself survived
   an independent pass — the recorded reason the L693–L694 mint was
   carried) and the L693/L694 card-to-statement pairings per those
   rows' own roadmaps. Theorems 1–6 and the composition are adjudicated
   in the verification report of record (`evidence/verify/report.md` and
   `grading_record.md`: C1–C3 refutation-failed covering the
   reconstruction theorems and the composition; C4 adjudicated on
   Theorem 6's boundary — Theorem 6 proper, R1 and the S-dominance
   addendum survived; the unqualified consequence refuted and repaired
   by the owner).
2. Kernelization: Theorems 1, 2, 4 and the composition are finite-per-depth,
   elementary, and iff-shaped — natural kernel targets against L693 and
   L694; the composition's kernel form would sit beside L684–L689 as the
   coordinate-side mirror of the tape forms.
3. All-scale (LC) for the pinned transport spine (open; Baker-type routes
   are fenced ground) — or any transport-relevant spine with proved
   all-scale (LC) and transport-minimum content, which \(L(6)\)
   deliberately does not carry.
4. The L568 route-B remainder: anchor selection, bidirectional
   exhaustivity, and the 2/3-prime identification on top of the lift
   filter's candidate transport.
