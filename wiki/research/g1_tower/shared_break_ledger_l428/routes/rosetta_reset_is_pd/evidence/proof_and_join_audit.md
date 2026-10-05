---
name: research/g1_tower/shared_break_ledger_l428/routes/rosetta_reset_is_pd/evidence/proof_and_join_audit
title: Rosetta biconditional and L305/L241 join audit
desc: |
  The two-line positional proof of the reset/pd biconditional and
  the exact L305/L241 index-conversion join with its scope
  qualification and checkpoint slack.
tags: []
sources: []
created: 2026-07-29T20:30:01Z
updated: 2026-07-29T20:30:01Z
---

# Rosetta biconditional and L305/L241 join audit

***

Tier-0 candidate derivation only.  The first part consumes L577(B)/(C);
the join compares, but does not re-prove, the live L305 and L241 meters.

## Reset if and only if the next anchor is pd

Let \(r<r'\) be consecutive anchors, let \(e=r+d\),
\(g=r'-e\), \(d'=v_2(x_{r'}+1)\), and assume \(Q_r>0\).  In L577(C) write
\[
R=3d'-2g,\qquad C=Q_{r'}-2(d'+g),
\qquad Q_r=\max(0,R,C).
\]
The term \(R\) is the score of the next anchor \(r'\), transported to
the exit \(e\).  The term \(C\) is the maximum score of all anchors after
\(r'\), transported to the same origin (with the zero floor harmless for
this comparison).  By L577(B)'s positional criterion,
\[
r'\text{ is pd}\quad\Longleftrightarrow\quad R\ge C.
\]
If \(r'\) is pd but \(R\le0\), then all future transported anchor scores
are nonpositive, forcing \(Q_r=0\), contrary to the hypothesis.  Hence
\(R>0\) and \(Q_r=R\).  Conversely, \(Q_r=R>0\) implies
\(R\ge C\), so \(r'\) is pd.  Therefore
\[
Q_r=3d'-2g\quad\Longleftrightarrow\quad r'\text{ is pd}.
\]
Ties \(R=C\) are legal: “attains” does not mean “uniquely attains.”
The \(Q_r>0\) hypothesis prevents the zero floor from being mistaken for a
reset event.

## Exact join to the consecutive-pd meters

The biconditional applies whether or not the *current* anchor is pd.  To
join it to L305/L241 one must additionally assume that the current block
contains a pd time (equivalently, its anchor \(r\) is pd).  This scope is
load-bearing and was implicit in the route's originating prose.

Assume now that \(r\) and \(r'\) are pd anchors, \(Q_r>0\), and the reset
identity holds.  Put
\[
a_0=\left\lceil Q_r/5\right\rceil.
\]
By L577(E), the last pd time in the block of \(r\) is
\[
s=e-a_0
\]
and has depth \(a_0\).  Every time strictly between \(s\) and \(r'\) is
fd, so \(s,r'\) are consecutive pd **times**.  Let
\[
h=r'-s-1=g+a_0-1
\]
be L305's strict-interior gap, and write
\(\operatorname{prof}[j]=D_3(x_j)\).  Unrolling the fd recurrence gives
\[
\operatorname{prof}[s+1]=3d'-2h
\]
(L305's ledger identity), while transport from \(s+1\) to the even exit
gives
\[
Q_r=\operatorname{prof}[s+1]+2(a_0-1).
\]
Eliminating the profile and \(h\) yields
\[
3d'=2h+\operatorname{prof}[s+1]=2g+Q_r,
\]
exactly the L577 reset identity.  Thus the anchor reset, L305 strict-gap
meter, and L241 checkpoint interval are not three independent inputs: they are the
same account under the explicit index conversion \(s=e-a_0\).

There is a useful exact residue statement for L241(OL1).  Its interval
length is \(N=r'-s=g+a_0\), hence
\[
\begin{aligned}
2N-3(d'-a_0)
&=2(g+a_0)-3d'+3a_0\\
&=5a_0-Q_r\in\{0,1,2,3,4\}.
\end{aligned}
\]
So the checkpoint-depth budget is exactly L577(E)'s ceiling rounding:
it saturates precisely when \(5\mid Q_r\), and otherwise its entire slack
is the residue \(5\lceil Q_r/5\rceil-Q_r\).

This join identifies currencies and prevents double counting.  It creates
no new bound and no divergence conclusion.
