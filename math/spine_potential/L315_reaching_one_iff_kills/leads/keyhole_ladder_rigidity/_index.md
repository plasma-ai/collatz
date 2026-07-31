---
name: spine_potential/L315_reaching_one_iff_kills/leads/keyhole_ladder_rigidity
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
status: open
created: 2026-07-31T02:58:33Z
updated: 2026-07-31T02:58:33Z
---

# spine_potential/L315_reaching_one_iff_kills/leads/keyhole_ladder_rigidity

[[spine_potential/L315_reaching_one_iff_kills/leads/_index|..]]

[[spine_potential/L315_reaching_one_iff_kills/leads/keyhole_ladder_rigidity/evidence/_index|evidence/]]: Exact stdlib evidence for ladder rigidity: the ladder condition on the whole
pinned transport spine, exhaustive fiber tests over all 2^8 and all 2^19
seeds for three ladders, the two-fold deep-window defect with exact carry
counts, and a big-integer deep-ladder probe through (149,94).

***

**Status: open; tier 0.** A candidate sharpening awaiting adversarial audit. It
does not contradict the keyhole information ledger; it makes the ledger's
central negative arrow quantitative and thereby replaces its design ruling with
a strictly stronger one. It is a coordinate ledger, not a kill: no windowed
minimum, no TIF\* case, no shell fragment, and no Collatz implication is proved
or used.

## Setting

Fix a family of rungs \((A_j,K_j)\), \(j=1,\ldots,J\) (possibly \(J=\infty\)),
with \(A_1<A_2<\cdots\), and put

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
\(92<256\), and every deeper pair compares a three-digit number against a
number with at least six digits. Asymptotically (LC) is automatic for
convergents of \(\log_23\): the classical convergent inequality gives
\(2^{A_j}/D_j=O(K_{j+1})\), polynomial in the rung, against the exponential
\(2^{A_j}\).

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

The translation ambiguity is nevertheless real and fatal to a *bare* iff:
Collatz-truth is not invariant under \(\nu\mapsto\nu+\Delta\). So a
`Collatz ⟺ keyhole` statement whose keyhole side is the residue/event family
alone is ill-posed — by exactly three bits, with the repair named.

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
are read from L261 (tier 2); L315 (tier 2) supplies the north-star context.
The keyhole information ledger is the companion entry this sharpens; every fact
load-bearing here — the prefix bijection, the lift-count law, the
numerator/residue inversion — is re-proved above.

## How to verify

```sh
python3 evidence/main.py
```

Exact integers throughout; no third-party dependency; exhaustive where
exhaustion is possible.

## What would upgrade it

1. Independent adversarial audit of Lemma 1, Theorem 2 and (LC).
2. Kernelization: Lemma 1 and Theorem 2 are finite, elementary, and
   quantifier-clean — the natural first kernel target on this surface, and an
   iff-shaped one.
3. A rung ladder minimizing \(\min_j\lceil2^{A_j}/D_j\rceil\) would shrink the
   translation group further; whether it can be driven to \(1\) by any admissible
   ladder is open here.
