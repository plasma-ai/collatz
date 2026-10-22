---
name: theory/spine_potential/L690_keyhole_ladder_rigidity/derivation
desc: |
  Tier-0 sharpening of the keyhole information ledger.  The residue family
  read by the keyhole surface at every rung of a ladder determines the
  2-adic seed exactly up to an additive integer translation from an
  explicitly computable interval of at most min_j ceil(2^{A_j}/D_j) values
  -- at most 7 on the pinned transport spine -- and the canonical lift
  index at ONE rung restores exact faithfulness.  Exhaustive fiber tables
  and a deep-ladder probe are executable beside the page.
tags: []
sources: []
created: 2026-07-31T02:58:33Z
updated: 2026-10-19T20:42:38Z
---

# theory/spine_potential/L690_keyhole_ladder_rigidity/derivation

[[theory/spine_potential/L690_keyhole_ladder_rigidity/_index|..]]

[[theory/spine_potential/L690_keyhole_ladder_rigidity/derivation/evidence/_index|evidence/]]: Exact stdlib evidence for ladder rigidity: the ladder condition on the whole
pinned transport spine, exhaustive fiber tests over all 2^8 and all 2^19
seeds for three ladders, the two-fold deep-window defect with exact carry
counts, a big-integer deep-ladder probe through (149,94), and the
Question-3 certificates -- the universal 0,1 collision and the exact
ladder optimum with its single unavoidable fiber.

***

**Standing: see the claim card,
[[theory/spine_potential/L690_keyhole_ladder_rigidity/_index|L690]].** A
candidate sharpening. Its components C1–C8 went
through one independent fresh-context adversarial verification cycle (record at
`evidence/verify/`): six refutation-failed, and C4 (Corollary 3's closing
sentence) and C7 (the evidence coverage of (v)) were refuted as stated and
repaired by the author; the L690/L691 card pairings await their own audit.
Since the review, the (LC) margin sentence has been corrected (deeper pairs
compare numbers below \(600\), not three-digit numbers), the asymptotic (LC)
remark has been marked as resting on an uncited irrationality-measure bound,
and the display of the pinned spine in (v) has been completed with
\((27,17)\), \((46,29)\) and
\((149,94)\). It does not contradict the keyhole information ledger; it makes
the ledger's central negative arrow quantitative and thereby replaces its
design ruling with a strictly stronger one. It is a coordinate ledger, not a
kill: no windowed minimum, no TIF\* case, no shell fragment, and no Collatz
implication is proved or used.

## Setting

Fix a family of rungs \((A_j,K_j)\), \(K_j\ge1\), \(j=1,\ldots,J\) (possibly
\(J=\infty\)), with \(A_1<A_2<\cdots\), and put

\[
 D_j=\lvert 2^{A_j}-3^{K_j}\rvert,\qquad 1<D_j<2^{A_j},
\]

so each \(D_j\) is odd. For a 2-adic seed \(\nu\in\mathbb Z_2\) write

\[
 R_j=\nu\bmod 2^{A_j},\qquad
 \widehat X_j=[D_jR_j]_{2^{A_j}}\in[0,2^{A_j}),
\]

the cylinder residue and the canonical bridge numerator at rung \(j\). Write
the division

\[
 2^{A_j}=Q_jD_j+S_j,\qquad 0\le S_j<D_j,
\]

and split the numerator into its **residue** and its **lift index**

\[
 r_j=\widehat X_j\bmod D_j,\qquad
 i_j=\left\lfloor\widehat X_j/D_j\right\rfloor,\qquad
 \ell_j=Q_j+[\,r_j<S_j\,],
\]

so that \(0\le i_j<\ell_j\) and \(\ell_j\) is the exact number of canonical
lifts of \(r_j\) inside \([0,2^{A_j})\).

The keyhole surface's reading at rung \(j\) is the small-representative event
family \(s_t=\bigl([-\widehat X_j2^{-t}]_{D_j}<\theta\bigr)\). Over all
thresholds \(\theta\) at a single offset \(t\) this recovers
\([-\widehat X_j2^{-t}]_{D_j}\) exactly, hence recovers \(r_j\) and nothing
more: every such event depends on \(\widehat X_j\) only through \(r_j\). The
coset label together with its position in the coset (the dlog datum) likewise
determines exactly \(r_j\). **The residue family \((r_j)_j\) is therefore the
exact information content of the keyhole reading**, and the question "what does
the keyhole remember of the tape?" is the question of the fibers of
\(\nu\mapsto(r_j)_j\).

## Lemma 1 (a residue fiber is a run of translates)

*At a single rung, the seeds sharing \(r_j\) with \(\nu\) are exactly*

\[
 \{\,\nu+\delta \bmod 2^{A_j}\ :\ -i_j\le\delta\le\ell_j-1-i_j\,\}.
\]

*Proof.* The canonical lifts of \(r_j\) in \([0,2^{A_j})\) are
\(r_j+iD_j\), \(0\le i<\ell_j\); this is the definition of \(\ell_j\), and it
matches the quotient–remainder count because \(\widehat X_j\) ranges bijectively
over \([0,2^{A_j})\) as \(\nu\) ranges over \(\mathbb Z/2^{A_j}\) (multiplication
by the odd number \(D_j\) is invertible there). Since
\(R_j=[\widehat X_jD_j^{-1}]_{2^{A_j}}\), replacing \(\widehat X_j\) by
\(\widehat X_j+\delta D_j\) replaces \(R_j\) by \(R_j+\delta\). Writing
\(\widehat X_j'=r_j+(i_j+\delta)D_j\), the constraint
\(\widehat X_j'\in[0,2^{A_j})\) is exactly \(0\le i_j+\delta<\ell_j\). \(\square\)

So a single rung's keyhole reading localizes the seed to a run of \(\ell_j\)
consecutive integers — an **archimedean interval of width
\(\approx 2^{A_j}/D_j\)** inside the 2-adic residue class. This is the exact
form of the ledger's "residue determines only \(\widehat X\bmod D\)".

## Theorem 2 (ladder rigidity)

*Assume the ladder condition*

\[
 (\mathrm{LC})\qquad \ell_j+\ell_{j+1}-2<2^{A_j}\quad\text{for every consecutive pair.}
\]

*Then two seeds \(\nu,\nu'\) satisfy \(r_j(\nu')=r_j(\nu)\) for all \(j\le J\)
if and only if*

\[
 \nu'\equiv\nu+\Delta \pmod{2^{A_J}},\qquad
 -\min_{j\le J}i_j\ \le\ \Delta\ \le\ \min_{j\le J}\bigl(\ell_j-1-i_j\bigr),
\]

*with \(\Delta\) an ordinary integer. For \(J=\infty\) (so \(A_J\to\infty\)) the
congruence is an equality \(\nu'=\nu+\Delta\) in \(\mathbb Z_2\). In particular
the fiber is a run of consecutive integer translates containing \(0\), of size
at most*

\[
 \min_{j\le J}\ell_j\ \le\ \min_{j\le J}\left\lceil 2^{A_j}/D_j\right\rceil .
\]

*Proof.* ($\Leftarrow$) is Lemma 1 applied at each rung.

($\Rightarrow$) By Lemma 1, for each \(j\) there is an integer \(m_j\) with
\(\nu'\equiv\nu+m_j\pmod{2^{A_j}}\) and \(-i_j\le m_j\le\ell_j-1-i_j\); in
particular \(\lvert m_j\rvert\le\ell_j-1\). For consecutive \(j\), reducing the
rung-\((j{+}1)\) congruence modulo \(2^{A_j}\) gives
\(m_{j+1}\equiv m_j\pmod{2^{A_j}}\), while
\(\lvert m_{j+1}-m_j\rvert\le\ell_j+\ell_{j+1}-2<2^{A_j}\) by (LC). Hence
\(m_{j+1}=m_j\). All the \(m_j\) coincide with a single integer \(\Delta\), and
the per-rung constraints \(-i_j\le\Delta\le\ell_j-1-i_j\) intersect to the
stated interval. For \(J=\infty\), \(\nu'-\nu-\Delta\) is divisible by
\(2^{A_j}\) for arbitrarily large \(A_j\), hence is \(0\).

The size bound follows from
\(\min_j i_j+\min_j(\ell_j-1-i_j)\le i_{j_0}+(\ell_{j_0}-1-i_{j_0})=\ell_{j_0}-1\)
for any single \(j_0\), and \(\ell_j\le Q_j+1=\lceil 2^{A_j}/D_j\rceil\). \(\square\)

(LC) is a property of the ladder alone and is verified on the pinned transport
spine in the evidence: it holds at every consecutive pair from \((5,3)\) upward
and fails only at the degenerate rung \((3,2)\), where \(D=1\) and the reading
is empty. The margins are enormous — at \((8,5)\to(19,12)\) the condition reads
\(92<256\), and every deeper pair compares a number below \(600\) (the
largest is \(585\), at \((84,53)\to(149,94)\)) against a number with at least
six digits. Asymptotically, for convergents of \(\log_23\) the classical
convergent inequality gives \(2^{A_j}/D_j=O(K_{j+1})\); making (LC) automatic
also needs \(K_{j+1}\) bounded against the exponential \(2^{A_j}\), which takes
an irrationality-measure (linear-forms) bound for \(\log_23\) that this page
does not cite. The remark is explanatory only: neither Theorem 2 nor the pinned
finite application uses it.

## Corollary 3 (the bounded-deficit design ruling)

*The keyhole reading over a ladder satisfying (LC) with \(A_J\to\infty\)
determines the 2-adic seed exactly up to \(\nu\mapsto\nu+\Delta\) for an integer
\(\Delta\) in an explicitly computable interval of at most
\(\min_j\lceil 2^{A_j}/D_j\rceil\) values. On the pinned transport spine this is
at most \(7\); on the certified convergents from \((8,5)\) upward it is at most
\(20\).*

*Moreover the residue family together with the canonical lift index at **one**
rung determines \(\nu\) uniquely: knowing \(i_{j_0}\) forces \(\Delta=0\).*

The second sentence is immediate — \(\Delta=i_{j_0}'-i_{j_0}\) at every rung, so
pinning \(i_{j_0}\) at any single \(j_0\) pins \(\Delta\).

This replaces the ledger's design ruling. Read together:

1. bare labels are massively lossy (the ledger's exact counting law);
2. positioned labels — equivalently the all-threshold event streams — are
   **not** faithful at a single rung, as the ledger proves;
3. but across the ladder their deficit is exactly one bounded integer
   translation, at most \(\lceil\log_27\rceil=3\) bits on the pinned spine;
4. and the minimal repair is the canonical lift index at a single rung, not
   lift data at unbounded rungs.

The translation ambiguity is real, structural, and harmless for statement
formation. Structural: by (i) below no admissible ladder removes the
\(\{0,1\}\) collision, so no retreat — tight or lossy — yields an injective
coordinate. Harmless: the readings, with the fixed rung data, enumerate the
exact fiber by a cross-rung lift filter, the fiber is a run of consecutive
ordinary-integer translates, and infinite binary support is constant on it
with an empty exceptional census; hence the tape iff-components admit
bare-spine forms quantifying over every enumerated member (the sibling
`bare_spine_composition` package), and no lift index is needed for statement
formation — only for faithfulness. The member quantifier is load-bearing,
not decorative: in the exact fiber \(\{-6,\ldots,-1\}\), H1 holds at \(-6\)
and fails at \(-5\), so a representative-only rendering is a different, and
false, statement. No claim is made that reach-one truth differs inside any
fiber — the pinned zero fiber's positive members \(1,\ldots,6\) all reach
one — and noninjectivity alone entails no such difference. Question 3 below
exhibits ladders on which the ambiguity is the one unavoidable pair; the
lossy-regime composition prices it with the finite member quantifier
instead.

## Question 3, closed: the exact minimum of the translation group

Write \(Q_j=\lfloor 2^{A_j}/D_j\rfloor\) and call a rung **tight** when
\(Q_j=1\) — equivalently \(2^{A_j-1}<D_j<2^{A_j}\), equivalently
\(\lceil 2^{A_j}/D_j\rceil=2\).

**(i) Proposition (universal adjacent collision).** For every admissible finite
or infinite ladder, the distinct 2-adic seeds \(0\) and \(1\) have the same
residue family: \(r_j(0)=r_j(1)=0\) at every rung. Hence no admissible ladder
makes \(\nu\mapsto(r_j)_j\) injective on \(\mathbb Z_2\), and
\(\min_j\lceil2^{A_j}/D_j\rceil\ge2\) always.

*Proof.* \(\widehat X_j(0)=0\). Since \(0<D_j<2^{A_j}\), \(D_j\) is its own
canonical representative, so \(\widehat X_j(1)=[D_j]_{2^{A_j}}=D_j\). Both are
\(0\) modulo \(D_j\), at every rung independently, so no intersection over rungs
removes the pair. For the bound, \(D_j<2^{A_j}\) gives \(2^{A_j}/D_j>1\). In the
interval form the same fact reads \(i_j(0)=0\) and \(\ell_j(0)=Q_j+1\ge2\), so
\(\Delta=1\) lies in every rung interval. \(\square\)

**(ii) The floor \(2\) is attained, at every scale.** For each \(A\ge3\) let
\(K\) be largest with \(3^K<2^{A-1}\) (such \(K\ge1\) exists). Then
\(D=2^A-3^K\) satisfies \(2^{A-1}<D<2^A\): the rung \((A,K)\) is admissible and
tight. Tightness is therefore not a scarce accident — it is available at every
rung height.

**(iii) Lemma (single-rung translate criterion).** For an admissible rung and
any \(\nu\), \(r(\nu+1)=r(\nu)\) if and only if \(\widehat X(\nu)<2^{A}-D\).

*Proof.* \(R(\nu+1)=R(\nu)+1\) in \(\mathbb Z/2^{A}\), so
\(\widehat X(\nu+1)\equiv\widehat X(\nu)+D\). If \(\widehat X(\nu)+D<2^{A}\) the
congruence is an equality and the residue is unchanged. Otherwise
\(\widehat X(\nu+1)=\widehat X(\nu)+D-2^{A}\), so
\(r(\nu+1)-r(\nu)\equiv-2^{A}\equiv-S\pmod{D}\), and \(0<S<D\) because an odd
\(D>1\) does not divide a power of two. \(\square\)

On a tight rung with \(D=2^{A}-3^{K}\) one has \(2^{A}-D=S=3^{K}\) and
\(\widehat X(\nu)=[-3^{K}\nu]_{2^{A}}\), so the criterion reads
\([-3^{K}\nu]_{2^{A}}<3^{K}\).

**(iv) Theorem (the exact optimum).** Let

\[
  L^{*}\;=\;(3,1),\ (4,3),\ (5,1),\ (6,1),\ (7,1),\ \ldots
\]

(that is, \((A,1)\) for every \(A\ge5\), with \((4,3)\) in place of \((4,1)\)).
Every rung of \(L^{*}\) is admissible and tight, \(A_j\to\infty\), and the
ladder condition (LC) holds automatically. Then

\[
  (r_j(\nu))_j=(r_j(\nu'))_j\ \text{with}\ \nu\ne\nu'
  \quad\Longleftrightarrow\quad
  \{\nu,\nu'\}=\{0,1\}.
\]

So on \(L^{*}\) the residue family is a **faithful coordinate on
\(\mathbb Z_2\setminus\{0\}\)** — in particular on the whole Collatz domain
\(\mathbb Z_{\ge1}\) — and its only defect is the collision (i) proves no ladder
can escape.

*Proof.* Admissibility and tightness: \(D=5\in(4,8)\) at \((3,1)\);
\(D=|16-27|=11\in(8,16)\) at \((4,3)\); \(D=2^{A}-3\in(2^{A-1},2^{A})\) at
\((A,1)\) for \(A\ge5\).

Tightness gives \(\ell_j\le Q_j+1=2\), so (LC) reads \(\ell_j+\ell_{j+1}-2\le
2<2^{A_j}\) and holds at every pair. By Lemma 1, \(r_j(\nu')=r_j(\nu)\) forces
\(\nu'\equiv\nu+m_j \pmod{2^{A_j}}\) with \(-i_j\le m_j\le\ell_j-1-i_j\); since
\(\ell_j\le2\) we get \(m_j\in\{-1,0,1\}\). Reducing the rung-\((j{+}1)\)
congruence modulo \(2^{A_j}\) gives \(m_{j+1}\equiv m_j\), while
\(|m_{j+1}-m_j|\le2<2^{A_j}\); hence all \(m_j\) equal one integer
\(\Delta\in\{-1,0,1\}\), and \(A_j\to\infty\) makes \(\nu'=\nu+\Delta\) in
\(\mathbb Z_2\). With \(\nu\ne\nu'\), after swapping we may take
\(\Delta=1\).

By (iii) at every rung, \(\nu'=\nu+1\) requires
\(\widehat X_j(\nu)<2^{A_j}-D_j\). At the rungs \((A,1)\), \(A\ge5\), this is
\([-3\nu]_{2^{A}}<3\), i.e. \(-3\nu\equiv t_A\pmod{2^{A}}\) with
\(t_A\in\{0,1,2\}\). For \(A<A'\) the two congruences force \(t_{A'}\equiv
t_A\pmod{2^{A}}\), and \(2^{A}\ge32>2\), so all \(t_A\) coincide with a single
\(t\in\{0,1,2\}\) and \(-3\nu=t\) exactly in \(\mathbb Z_2\). As \(3\) is a unit
of \(\mathbb Z_2\), \(\nu\in\{0,-\tfrac13,-\tfrac23\}\).

At the rung \((4,3)\), \(D=11\) and \(2^{4}-D=5\). Since
\(-\tfrac13\equiv5\) and \(-\tfrac23\equiv10 \pmod{16}\),

\[
 \widehat X(0)=0<5,\qquad
 \widehat X(-\tfrac13)=[55]_{16}=7\ge5,\qquad
 \widehat X(-\tfrac23)=[110]_{16}=14\ge5 .
\]

The last two fail the criterion, leaving \(\nu=0\) and \(\nu'=1\). The converse
is (i). \(\square\)

**Why \((4,3)\) is in the ladder.** Without it — on the pure ladder \((A,1)\),
\(A\ge3\) — the same argument leaves exactly three collided pairs,

\[
 \{0,1\},\qquad \{-\tfrac13,\ \tfrac23\},\qquad \{-\tfrac23,\ \tfrac13\},
\]

because \(3^{K}\cdot(\pm\tfrac13),\ 3^{K}\cdot(\pm\tfrac23)\) are integers of
absolute value below \(3^{K}\) and so pass the tight-rung criterion at *every*
rung of the first kind. The single rung \((4,3)\) is the cheapest admissible
tight rung whose conductor is not of the form \(2^{A}-3\); it breaks both
extra pairs and cannot break \(\{0,1\}\).

**(v) The optimum costs the transport spine nothing.** Nothing above forces a
choice between the two things a ladder is wanted for. Let

\[
  L^{**}\;=\;(3,1),\ (4,3),\ \underbrace{(5,3),\ (8,5),\ (19,12),\ (27,17),\ (46,29),\ (65,41),\ (84,53),\ (149,94)}_{\text{the pinned transport spine}},\ \ \text{interleaved with }(A,1)\text{ rungs},
\]

with the tight rungs \((A,1)\) inserted at heights \(A\) exceeding every spine
rung already used, so that \(A_1<A_2<\cdots\) and infinitely many tight rungs
occur. Then \(L^{**}\) is admissible, satisfies (LC), **contains the whole
pinned transport spine**, and has the same conclusion as \(L^{*}\): its only
non-singleton residue fiber is \(\{0,1\}\). An explicit such object is the
finite pinned spine followed by all \((A,1)\), \(A\ge150\). Evidence scope,
stated exactly: the executable certificate exhausts a finite both-roles
ladder containing the transport-spine prefix through \((19,12)\) at modulus
\(2^{21}\), and prints its containment and omission lists from the imported
spine — the five deeper pinned rungs are not in that finite object; the
whole-spine \(L^{**}\) is the displayed infinite ladder, its proof above,
never the finite computation.

*Proof.* The proof of (iv) uses only (a) that infinitely many rungs are of the
form \((A,1)\), which forces \(-3\nu\in\{0,1,2\}\) exactly, and (b) the single
rung \((4,3)\), which excludes \(-\tfrac13\) and \(-\tfrac23\). Both are present.
The extra spine rungs can only shrink fibers further, and (LC) is checked pair
by pair: at each junction the spine rung's \(\ell\) is bounded by
\(\lceil2^{A}/D\rceil\) — \(7,20,74,\ldots\) — against \(2^{A_j}\) of the lower
rung, which the package's own (LC) verification already covers, and the
tight-rung junctions contribute \(\ell\le2\). \(\square\)

**(vi) The design ruling, in its final form.** The keyhole reading's deficit is
not a property of the keyhole — it is a property of the ladder, and it is not
forced:

- on the pinned transport spine alone the translation group has up to \(7\)
  elements (Corollary 3);
- on \(L^{*}\), and on \(L^{**}\) which contains the spine, it has \(2\)
  elements, carried by the single pair \(\{0,1\}\);
- by (i), \(1\) is unreachable, so both are optimal.

Consequently a `Collatz ⟺ keyhole` statement whose keyhole side is the
residue/event family alone is **well-posed on \(L^{**}\)**: the one collision it
cannot avoid is \(\{0,1\}\), and \(0\) is not a Collatz seed. No lift index and
no repair term is needed, and no transport rung is surrendered to get that —
only the ladder must be named in the statement.

**(vii) Corollary (Proposition 4 on a tight rung).** Proposition 4 needs
\(2^{s}\ge\ell_j\); tightness gives \(\ell_j\le2\), so \(s=1\) is admissible and
the window \([1,A_j)\) is *every tape digit but the bottom one*. Hence a single
tight rung determines all of \(R_j\) except its lowest bit, up to one carry —
against the spine's thresholds \(s=5,7,7,9\) at \((8,5),(19,12),(65,41),(84,53)\)
and its "all but \(O(\log K_j)\) digits". The exceptional residue counts at
\(s=1\) are exact and small on the \(2^{A}-3\) rungs: \(1\) of \(5\) at
\((3,1)\), \(1\) of \(253\) at \((8,1)\), \(1\) of \(524285\) at \((19,1)\)
(and \(2\) of \(11\) at \((4,3)\), \(121\) of \(781\) at \((10,5)\), \(815\) of
\(2465\) at \((12,8)\) — the count grows with \(S_j\), which is \(3^{K_j}\)
when \(D_j=2^{A_j}-3^{K_j}\), so the \(K_j=1\) rungs are the extremal ones).

**(viii) The structural reading.** Tightness means \(D_j=|2^{A_j}-3^{K_j}|\) is
nearly as large as \(2^{A_j}\) — that is, \(3^{K_j}\) is a **bad** approximation
to \(2^{A_j}\). The transport spine is built from the **convergents** of
\(\log_23\) and intermediate fractions between them, where \(D_j\) is as small as possible, because that is where
multiplicative transport is tight. Faithfulness wants the opposite extreme of
the same family: *the rungs that transport best are the rungs that remember
worst.* The two demands are per-rung and therefore reconcilable in one ladder,
which is what (v) shows — but they are not served by the same rungs, so a
keyhole statement that silently reuses the transport spine and nothing else
inherits a \(7\)-element ambiguity it never needed to carry.

**Scope and sign-site.** (i) closes faithfulness on the package's stated
domain \(\mathbb Z_2\), all gcd strata included as on the companion information
ledger; (iv)–(vi) settle the restricted questions per ladder: on \(L^{*}\) and
\(L^{**}\) the coordinate is faithful on \(\mathbb Z_2\setminus\{0\}\), hence
on \(\mathbb Z_{\ge1}\), while on the bare transport spine it is not. All of
it is coordinate mathematics, not a kill: nothing here spends Collatz sign
information, and no conclusion about L526–L529 is licensed by any of it.

## Proposition 4 (the single-rung defect is one carry bit)

*Fix a rung and let \(s\) satisfy \(2^s\ge\ell_j\). On any residue fiber the
tape window \([s,A_j)\) — the digits of \(\lfloor R_j/2^s\rfloor\) — takes at
most **two** values, and exactly one precisely when*

\[
 \bigl[r_jD_j^{-1}\bigr]_{2^s}+\ell_j-1<2^s .
\]

*Proof.* By Lemma 1 the \(R\)-values on the fiber are \(\ell_j\) consecutive
integers starting at \(R_0=[r_jD_j^{-1}]_{2^{A_j}}\). A run of at most \(2^s\)
consecutive integers meets at most two blocks of length \(2^s\), and meets one
exactly when it crosses no multiple of \(2^s\), which is the displayed
condition. \(\square\)

The exceptional set is therefore exactly enumerable. At \((19,12)\) with
\(s=8\) it has \(2020\) of \(7153\) residues; at \(s=7\), \(4040\); at \(s=9\),
\(1010\). At \((8,5)\) with \(s=5,6,7\) it has \(7,3,1\) of \(13\). The count
\(2020\) is precisely the ledger's exhaustively measured all-threshold
ambiguity at that rung and window, now with a closed-form reason and a
two-valued bound the ledger does not state.

Since \(s\) may be taken as \(\lceil\log_2(2^{A_j}/D_j)\rceil\), which is
\(5,7,7,9\) at \((8,5),(19,12),(65,41),(84,53)\), the single-rung reading
determines **all but \(O(\log K_j)\) of the first \(A_j\) tape digits**, up to
one carry.

## Relation to the north star

This is well-posedness only. Its contribution to the
`Collatz ⟺ keyhole` program is a design constraint made exact: the keyhole
coordinate as currently posed is faithful to the tape modulo a translation group
of at most 7 elements, and one lift index closes it. An iff posed on
"residue family + one lift index" is a re-encoding of the tape at finite,
explicitly bounded cost — which is the honest shape available at this rung, not
a reduction and not a kill.

## Classical-contact and dependencies

The parity-vector bijection and the 2-adic conjugacy are classical; no novelty
is claimed for them, nor for the interval-pigeonhole method, which is
elementary. The corpus-local content is the exact statement on this surface
(canonical bridge numerators at S-unit conductors \(\lvert2^A-3^K\rvert\)) and
its consequence for statement design. The rung list and its alternating signs
are read from L261 (tier 0); L315 (tier 2)
supplies the north-star context.
The keyhole information ledger is the companion entry this sharpens; every fact
load-bearing here — the prefix bijection, the lift-count law, the
numerator/residue inversion — is re-proved above.

## How to verify

```sh
python3 evidence/main.py
python3 evidence/question3_sharp.py
python3 evidence/question3_impossibility.py
python3 evidence/mutation_audit.py
```

Exact integers throughout; no third-party dependency; exhaustive where
exhaustion is possible. The sharp driver prints the finite both-roles
ladder's spine containment and omission lists from the imported spine
assignment, never a retyped one.

## What would upgrade it

1. Fresh-context audit of the L690/L691 card-to-package pairings (those
   rows' own open roadmap boxes); Lemma 1, Theorem 2 and (LC) survived
   the independent hostile verification (C2/C3
   refutation-failed, record at `evidence/verify/`).
2. Kernelization: Lemma 1 and Theorem 2 are finite, elementary, and
   quantifier-clean — the natural first kernel target on this surface, and an
   iff-shaped one.
3. Question 3 is closed: the translation group can never be a singleton
   (universal \(0,1\) collision) and can always be driven to exactly two
   elements, on an explicitly constructed admissible ladder that also
   contains the whole pinned transport spine, where the sole collision is
   \(\{0,1\}\) and the coordinate is faithful on \(\mathbb Z_{\ge1}\). What
   remains open on this surface is whether the tight rungs' own conductors
   \(2^{A}-3^{K}\) with \(3^{K}<2^{A-1}\) carry any usable transport or
   equidistribution content of their own, and kernelization of Lemma 1,
   Theorem 2 and the optimum.
