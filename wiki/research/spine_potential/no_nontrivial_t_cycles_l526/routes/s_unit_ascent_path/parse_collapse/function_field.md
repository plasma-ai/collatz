---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/parse_collapse/function_field
desc: |
  Formal-base transcription of the parse identity to F_2[t], including
  the extra Wronskian factor 1+t, and exact domain checks against the
  witnesses at (7,14) and (15,30). The Archimedean cap does not exclude them.
tags: []
sources: []
created: 2026-10-20T01:20:58Z
updated: 2026-10-20T01:20:58Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/parse_collapse/function_field

The [identity](identity_and_cap.md) has a polynomial version. Define
\(\rho_{X,Y}(w)=\sum_iY^{K-1-i}X^{E_i}\) and
\(D_{X,Y}(w)=X^A-Y^K\). The block telescoping proof is valid over
\(\mathbb Z[X,Y]\). Evaluating at \((X,Y)=(2,3)\) gives the integer
identity; evaluating at \((t,1+t)\) in \(\mathbb F_2[t]\) gives its
function-field counterpart. This is formal-base evaluation, not a ring
homomorphism sending the integer 2 to \(t\).

## The Wronskian factor

The formal initial Wronskian is
\(W_1=(X-Y)-(X^2-Y)=X(1-X)\). The same recurrence as in the integer
proof gives, for the consecutive standard blocks,

\[
W_j(X,Y)=(-1)^jX^{p_j+p_{j-1}-2}(X-1).
\]

At integer bases the last factor is 1. In characteristic 2 it remains
\(1+t\). Thus the correctly transcribed parse identity has

\[
W_t=t^{p_{r-1}+p_{r-2}-2}(1+t),\qquad
\Delta_t=t^A+(1+t)^K.
\]

Both \(t\) and \(1+t\) are units modulo \(\Delta_t\), because
\(\Delta_t(0)=\Delta_t(1)=1\). The identity and its necessary
divisibility implication survive. When at least one \(u\)-block occurs,
\(S_{u,t}\ne0\): the summand at the first such block has uniquely
smallest \(t\)-adic valuation. Replacing \(W_t\) by its integer-simplified
monomial is a false formal transcription; the checker detects the omitted
factor at every tested depth.

## The cap's hypothesis changes

The integer cap uses \(2^{P_h}<2\,3^{Q_h}\) at the selected block
boundaries. For the degree norm \(|f|_\infty=2^{\deg f}\), the literal
norm analogue is

\[
|t^{P_h}|_\infty<|t|_\infty|(1+t)^{Q_h}|_\infty
\quad\Longleftrightarrow\quad P_h<Q_h+1.
\]

Since the exponents are integers, this requires \(P_h\le Q_h\), and
positive letters already imply \(P_h\ge Q_h\). It allows only prefixes
consisting of 1's at those boundaries. The integer corridor, whose slope is
\(\log_2 3\), provides no such inequality: both formal bases have degree
one. Consequently the size part of the proof does not transport verbatim.

If this new norm hypothesis does hold, the triangle inequality gives
\(|S_{u,t}|_\infty<2M'2^{K-|u|}\). Together with nonvanishing and
\(2^{|u|}>2M'T_t\), where
\(T_t=|(1+t)^K|_\infty/|\Delta_t|_\infty\), this proves
\(\Delta_t\nmid S_{u,t}\). This is a valid conditional analogue with a
different admissible domain; its hypotheses must be checked.

## The two witness cells

The retained primitive witnesses are

\[
\begin{aligned}
w_7&=(6,2,1,1,1,1,2),&&(K,A)=(7,14),\\
w_{15}&=(1,1,1,1,1,1,1,2,2,6,5,2,2,3,1),
&&(K,A)=(15,30).
\end{aligned}
\]

The checker recomputes \(\deg\gcd(\rho_t,\Delta_t)=8\) and 18,
respectively. These are the same exact inputs as the ascent route's
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/evidence/_index|function-field fence]].
Both contain letters above 2 and admit no standard-block parse at any
depth or rotation. Thus they do not satisfy the parse cap's domain.

There is an additional complete check on the parsable part of these two
cells. A word on \(\{1,2\}\) with \(A=2K\) is necessarily \(2^K\).
At \(r=2\) its parse is all \(u=(2)\); at \(r=3\) it is all
\(v=(2)\), with \(M'=0\). At every \(r\ge4\) both blocks contain a
1, so no parse reaches \(A=2K\). For \(r=2\), already the second
block boundary has \(P=2,Q=1\), which fails \(P<Q+1\). Its formal
size threshold alone holds, since \(T_t=2^{-K}\) and
\(2>2K2^{-K}\) at \(K=7,15\), but the required corridor fails.
Indeed the all-2 word has gcd degree \(2K-2\); it is a trivial-necklace
power and supplies a useful domain control.

The ring-generic global gcd bound is still contradicted by the primitive
witnesses. The restricted parse cap neither excludes those witnesses nor
proves such a bound. The exact reason is the failure of its domain and of
the Archimedean corridor transport, not an inferred exception to the
function-field fence.
