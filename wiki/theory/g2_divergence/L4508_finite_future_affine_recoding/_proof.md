---
name: theory/g2_divergence/L4508_finite_future_affine_recoding/_proof
title: "Finite future affine recodings — argument"
desc: "A four-context residue obstruction removes arbitrary future memory; exact three-context edge equations leave A and B."
tags: []
sources: []
created: 2026-10-26T16:10:19Z
updated: 2026-12-09T08:21:53Z
---

# Finite future affine recodings — argument

***

Use the conventions of the [statement](_index.md). The legal carries are

\[
 C_2=\{5,7,10\},\qquad C_3=\{19,23,29,38\}.
\]

The incoming carries are 5 and 19, respectively. A word of length K and
weight a has source residue $-3^{-a}c(w)$ modulo $2^K$. Consequently
distinct words of the same length and weight have distinct carries modulo
$2^K$: otherwise they give the same parity itinerary of a residue. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.)

## Finite description at context r

Put $Q=8^r$, $P=9^r$ and $s_*=2^r$. Whole-cylinder integrality at
$s_*$, applied to two positive integers differing by Q, forces
$\rho=t/Q$ for an integer $0<t<Q$. The self-loop at $s_*$ gives

\[
 \beta_{s_*}=5\rho-c_0,\qquad c_0\in C_2.
\]

Every state s is reached from $s_*$ by appending its r symbols. All r
departing input returns have depth two. Let $\mathcal C_r$ be the carries
of the $3^r$ words formed by concatenating r blocks chosen from
110,101,011. Iterating the edge equations along that path gives

\[
 Q\beta_s=5t+C_s-Pc_0,\qquad C_s\in\mathcal C_r.                 \tag{1}
\]

Their equal weight gives uniqueness of $C_s$ modulo Q. Integrality at
$R_s$ therefore forces, and uniquely determines, a carry satisfying

\[
 C_s\equiv Pc_0-t(R_s+5)\pmod Q.                               \tag{2}
\]

The finite algorithm enumerates $t=1,\ldots,Q-1$ and $c_0\in C_2$,
rejects a pair if (2) has no solution for one state, then checks all edge
equations using (1). This covers every real slope and offset in the
statement, with no coefficient-height bound or solver assumption.
The source residues and carries are recomputed directly from the words.

At r=3, 49 pairs survive (2); the complete edge check leaves exactly
A and B with the offsets in the statement. At r=4 the pairs surviving
(2) are exactly the following, with **t/8** listed:

| c0 | t/8 |
| --- | --- |
| 5 | 16,18,32,128,144,146,160,256,272,274,288,384,400,402,416 |
| 7 | 62,96,112,128,190,224,240,256,318,352,368,384,446,480,496 |
| 10 | 16,50,112,126,128,144,178,240,254,256,272,306,368,382,384,400,434,496,510 |

In particular, every survivor has $8\mid t$. These two finite facts are
the theorem-critical computations in the shared evidence's
`util/future_context.py`; the driver checks both the table and the complete
remaining maps. The table is a necessary integrality test, not a list of
49 valid recodings.

## Projection to four contexts

Suppose r>=4 and (2) holds. A concatenated output carry decomposes as

\[
 C_s=9^{r-4}C_{\mathrm{head}}+8^4 C_{\mathrm{tail}},
 \qquad C_{\mathrm{head}}\in\mathcal C_4.
\]

Reduce (2) modulo $8^4$ and multiply by the inverse of $9^{r-4}$:

\[
 C_{\mathrm{head}}\equiv9^4c_0-u(R_s+5)\pmod{8^4},
 \quad u\equiv t9^{4-r}\pmod{8^4}.
\]

The residues of all r-return states project onto the residues of all
four-return states. Indeed the first four returns have at least twelve
bits, so their source residue modulo $8^4$ is already fixed, and every
four-return word has extensions. If u is nonzero the displayed finite
table forces $8\mid u$; if u is zero this is immediate. The odd factor
9 then gives $8\mid t$ at every r>=4.

## Remove the last future return

Write $t=8t'$. Equation (2) modulo 8 forces the first output carry in
$C_s$ to be $c_0$, since the three members of $C_2$ are distinct modulo
8. Hence

\[
 C_s=9^{r-1}c_0+8C'_s,\qquad C'_s\in\mathcal C_{r-1},
\]

and (1)–(2) become

\[
 \beta_s=\frac{5t'+C'_s-9^{r-1}c_0}{8^{r-1}},\qquad
 C'_s\equiv9^{r-1}c_0-t'(R_s+5)\pmod{8^{r-1}}.                 \tag{3}
\]

The residue $R_s$ modulo $8^{r-1}$ depends only on the first r-1
input returns. Uniqueness of a carry in $\mathcal C_{r-1}$ modulo
$8^{r-1}$ shows that $\beta_s$ has the same property. Its integrality
now holds on the entire shorter cylinder: the slope denominator divides
$8^{r-1}$ and (3) checks one residue in that cylinder. Every edge of the
shorter state graph lifts to an edge of the original graph, so the edge
conditions persist. The original map is therefore an (r-1)-context map.

Repeated removal reaches r=3, where the finite edge check leaves A and B.
A rule with r<3 may be padded to context three without changing its
values or losing integrality. Direct substitution of the two recorded
offset pairs in the four edge equations, and checking their two-return
residues, gives the converse for r>=2.

## Integrality and controls

The denominator restriction uses ordinary integer differences on whole
cylinders. Integrality on a sparse subset of integers, or only 2-adic
integrality, does not give that restriction. No positive integer with an
infinite depth-two/three future is asserted or excluded by this theorem.

The ternary carries and the four-context table are essential inputs. They
are not the quinary tables. The explicit A and B recipes have respective
quinary leading factors $-69/16$ and $-563/32$. Under the signed map the
recipes fix the positive cycle 5,7,10; the classification is not a
strict-descent argument on that cycle.
