---
name: theory/spine_potential/L526_no_nontrivial_t_cycles/evidence/carry_spectrum_order_gaps/universal_ladder_lemma
title: 'Candidate proof: exact universal ladder below cap pressure'
desc: |
  Candidate elementary proof, reviewed whole under the refutation
  charge with refutation failed and asserting no claim tier, that the
  normalized carry spectrum below the first cap B = min(B_H, B_L) is
  the universal ladder U ∩ [0, B) independent of (A, K), with the
  corner corollary: eight explicit universal rungs sit between every
  live corner target and the cap, so the one-sided window shape at
  every live target is completion-blind.
tags: []
sources: []
created: 2026-07-31T19:46:03Z
updated: 2026-08-01T06:05:00Z
---

# Candidate proof: exact universal ladder below cap pressure

***

Lead evidence: a candidate elementary proof, reviewed whole under the
corpus's refutation charge with refutation failed. Not a ledger claim of
record (no L-id), so it carries no claim tier; consumption from outside the
authoring subtree follows the tier law, which grants a tier to a claim page
only.

**Independent review, verdict of record: REFUTATION-FAILED — survived
whole** (disjoint keeper harness, 105 cells, exact corner margins, all eight
rungs; consumed premises L2 (then tier 2) and L369/L370/L371 (then tier 1), no
load-bearing tier-0 citation at that filing; the corner line `T > t_0` is a
harmless non-load-bearing strengthening of the sufficient `T ≥ t_0`).
Consequence of record: the shape layer is decision-empty at the demand and
decision content migrates to the DISPLACEMENT layer. The reviewer's report
moves no tier, and no grader's record is retained in this repository; this
page carries the verdict and no standing beyond it. The reviewer's noted
repair is executed: the author engine now refuses `python3 -O` (its `assert`
gates are load-bearing under the ordinary invocation). The report of record
and the disjoint keeper harness behind this verdict are adopted at
[[theory/spine_potential/L526_no_nontrivial_t_cycles/evidence/carry_spectrum_order_gaps/verify/_index|evidence/verify/]]:
[[theory/spine_potential/L526_no_nontrivial_t_cycles/evidence/carry_spectrum_order_gaps/verify/universal_ladder/verify_universal_ladder.py|verify_universal_ladder.py]]
with its three planted controls, so the verdict's executable leg re-runs from
this tree.

## Statement

For integers `1 <= K <= A`, put `h=A-K`,

\[
C(A,K)=\left\{\sum_{i=0}^{K-1}3^{K-1-i}2^{q_i}:
0\le q_0<\cdots<q_{K-1}<A\right\},\qquad m_K=3^K-2^K.
\]

Let `U` be the set of rational numbers

\[
 \Phi(e)=4\sum_{j\ge0}(3/2)^j(2^{e_j}-1),
\]

where `e_0 >= e_1 >= ... >= 0` is an integer sequence of finite support.
Define

\[
B_H=4(2^{h+1}-1),\qquad
B_L=8((3/2)^{K+1}-1),\qquad B=\min(B_H,B_L).
\]

**Universal-prefix lemma.**  As ordered sets,

\[
 \left\{\frac{S-m_K}{2^{K-3}}:S\in C(A,K),\quad
          \frac{S-m_K}{2^{K-3}}<B\right\}
   = U\cap[0,B).
\]

Thus every local ordered-spectrum window lying wholly below `B` after this
normalization is independent of both `A` and `K` (apart from the common scale
`2^(K-3)`).

**Corner corollary, conditional only on the already-held numeric window
facts.**  At the corner cell

\[
(K,A)=(205632218873398596256,325919355854421968365)
\]

use the held facts `0 < Delta/3^K < 1/1000`,

```
t0 = floor(3^K/Delta) = 11235001691093021257301,
X* = 17233559145553948757361,
```

and `x <= X*` for every live target.  Exact cross multiplication gives
`X*/t0 < 767/500`; hence `t=x Delta < (767/500)3^K`.  Then every live target
and its next eight carry-spectrum successors lie in the universal prefix.
Consequently the normalized anchor-free upper-window shape at every live
target is a single completion-blind universal ladder.  All cell-address and
completion dependence in that one-sided window is in the insertion
coordinate (the displacement), not its shape.

The corollary is a structural resolution of the route's named *shape-layer*
risk, not a proof that the displacements avoid the ladder and not a proof of
L526.

## Proof of the universal-prefix lemma

Given a word `q`, set

\[
d_i=q_i-i,\qquad e_j=d_{K-1-j}\quad(0\le j<K).
\]

The strict increase of the `q_i` is equivalent to

\[
h\ge e_0\ge e_1\ge\cdots\ge e_{K-1}\ge0.
\]

Conversely every such `e` gives one word, so this is a bijection.  Reindexing
the carry sum gives the exact identity

\[
\frac{S(q)-m_K}{2^{K-3}}
=4\sum_{j=0}^{K-1}(3/2)^j(2^{e_j}-1)=\Phi(e). \tag{1}
\]

Hence the normalized cell is precisely the subset of `U` whose height is at
most `h` and whose support length is at most `K`.

If a universal sequence has height at least `h+1`, its `j=0` term alone gives

\[
\Phi(e)\ge4(2^{h+1}-1)=B_H. \tag{2}
\]

If it has support length at least `K+1`, monotonicity forces
`e_0,...,e_K >= 1`, whence

\[
\Phi(e)\ge4\sum_{j=0}^{K}(3/2)^j
=8((3/2)^{K+1}-1)=B_L. \tag{3}
\]

Therefore every member of `U` below `B` satisfies both cell constraints and
occurs in the cell.  The reverse inclusion follows from (1).  This proves the
ordered-set equality.  No limit, asymptotic estimate, or enumeration is used.

When `B_H<B_L`, the first omitted universal rung is exactly the sequence
`(h+1,0,0,...)`, of value `B_H`.  If a comparison cell has enough height and
support to contain this rung, a window with eight entries on the upper side
must first disagree seven ranks before that rung's rank.  This is not an
asymptotic prediction: the exact relation `R*=rank(B_H)-7` was checked at
all four measured main-chain boundaries, giving `13=20-7`, `51=58-7`,
`2411=2418-7`, and `172312=172319-7`.

For completeness, `Phi` is injective on finite nonincreasing sequences: pad
two putative equal sequences by zeros and embed both in any one sufficiently
large cell; (1) would give two words with the same carry.  Successive least
2-adic valuations recover the word, so the words, hence sequences, coincide.
This is needed only to call `U` a ladder rather than a multiset; the prefix
equality itself holds with multiplicities even without this observation.

## Proof of the corner corollary

Multiplying `B_H` by `2^(K-3)` gives the unnormalized height threshold

\[
D_H=2^A-2^{K-1}. \tag{4}
\]

Multiplying `B_L` by the same scale gives

\[
D_L=3^{K+1}/2-2^K. \tag{5}
\]

The held bound `2^A=(1+Delta/3^K)3^K<(1001/1000)3^K`, together with
`K>=9`, gives

\[
D_H<D_L,
\]

because `(499/1000)3^K>2^K`.  Thus height, not support length, is the first
cap at the corner.

Indeed, with `T=3^K/Delta`, one has `T>t0`, so
`x/T <= X*/T < X*/t0 < 767/500`.  Therefore every live target has deviation
above the minimum bounded by

\[
t-m_K\le (767/500)3^K-(3^K-2^K)
=(267/500)3^K+2^K. \tag{6}

It remains to put eight explicit universal rungs strictly between the
right-hand side of (6) and `D_H`.  For `r=0,...,7`, take

\[
e^{(r)}=(h,h-4,\underbrace{1,\ldots,1}_{r},0,0,\ldots).
\]

Let `D_r=2^(K-3) Phi(e^(r))`.  The first is

\[
D_0=(35/64)2^A-(5/4)2^K. \tag{7}
\]

Since `3^K<2^A` and `h>=8`, subtracting (6) from (7) is bounded below by

\[
\left(35/64-267/500\right)2^A-(9/4)2^K
=(103/8000)2^A-(9/4)2^K>0. \tag{8}
\]

The seven tail additions total

\[
D_7-D_0=\sum_{j=2}^{8}3^j2^{K-1-j}<37\,2^K. \tag{9}
\]

On the other hand

\[
D_H-D_0=(29/64)2^A+(3/4)2^K>37\,2^K \tag{10}
\]

already for `h>=7`.  Equations (8)--(10) give

\[
t-m_K<D_0<D_1<\cdots<D_7<D_H=B\,2^{K-3}. \tag{11}
\]

So there are at least eight universal rungs above every live target before
the cap.  By the prefix lemma the eight *nearest* successors also occur below
the cap and are universal.  Every available predecessor is below the target,
hence below the cap, and is universal as well.  This proves the corollary.

## Adversarial checks and scope

1. Equation (1) uses deviations from `m_K`, not from `3^K`; confusing these
   anchors shifts every normalized value by 8.
2. The support obstruction `B_L` is essential.  Height alone is not a general
   prefix theorem; the corner inequality is used to show `B_H<B_L`.
3. The equality is half-open.  At `B_H` the first height-`h+1` sequence enters.
4. The eight-rung construction proves successor containment without assuming
   a bound on universal gaps.  No density heuristic is used.
5. The result is completion-blind by design.  It cannot reproduce the twin's
   eleven zero gaps without the target displacement; that is exactly the
   route's displacement layer and remains open at the corner.
6. The proof consumes the full carry sum through the nonlinear order of `U`;
   it is not an S-degree-<=2 certificate and makes no modular membership
   decision.  It therefore does not cross the standing walls; it collapses
   only the route's proposed shape coordinate.

`universal_ladder_audit.py` exhaustively checks the bijection, (1), and the
two-obstruction prefix equality on bounded cells, and checks the rational
inequalities (8)--(10) at their stated minimal `h`.
