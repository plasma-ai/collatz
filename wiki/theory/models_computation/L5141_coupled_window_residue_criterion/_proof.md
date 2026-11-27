---
name: theory/models_computation/L5141_coupled_window_residue_criterion/_proof
title: "Complete words, exact horizons, and the small-residue shell"
desc: "Proof of the finite arithmetic equivalence, its least-residue necessity, and its realized and rejected fixtures."
created: 2026-10-26T11:57:37Z
updated: 2026-10-26T11:57:37Z
---

# Complete words, exact horizons, and the small-residue shell

This is an author-recorded proof using the [claim's definitions](_index.md).

## A complete valuation cylinder

Choose positive integers \(a_0,\ldots,a_{N-1}\), with \(a_0=1\).
Define

\[
A_0=C_0=0,\quad A_{i+1}=A_i+a_i,\quad
C_{i+1}=3C_i+2^{A_i},\quad E=A_N,
\]
\[
R=\bigl[(2^E-C_N)3^{-N}\bigr]_{2^{E+1}},
\qquad 0<R<2^{E+1}.
\]

The brackets select the least nonnegative residue; \(3^{-N}\) is the
inverse modulo \(2^{E+1}\). Since \(C_N\) is odd and \(E\ge1\), \(R\)
is odd and nonzero. Put

\[
n_i=\frac{3^iR+C_i}{2^{A_i}},\qquad w_i=19i-10A_i.
\]

The congruence gives \(v_2(3^N R+C_N)=A_N\). In the identity

\[
3^{i+1}R+C_{i+1}=3(3^iR+C_i)+2^{A_i},
\]

backward induction gives \(v_2(3^iR+C_i)=A_i\), because
\(A_{i+1}>A_i\). Hence each \(n_i\) is a positive odd integer and
\(3n_i+1=2^{a_i}n_{i+1}\). This is the actual orbit of \(R\).
Conversely every integer with this word is congruent to \(R\) modulo
\(2^{E+1}\); the positive representatives \(R+k2^{E+1}\), \(k\ge0\),
all have the word. Only the least representative is used below.

## Finite system

Choose integers \(0\le j<T\le V=N-1\). Require

\[
n_i\ge33\qquad(0\le i\le T),
\]
\[
2^{A_j}\le R^8<2^{A_{j+1}},
\tag{old}
\]
\[
2^{A_T-1}\le n_1^8<2^{A_{T+1}-1},
\tag{shifted}
\]
\[
2^{A_V-A_T}\le n_T^8<2^{A_N-A_T},
\tag{endpoint}
\]
\[
\max_{1\le i\le T}w_i>\max_{0\le i\le j}w_i,
\tag{defect}
\]
\[
\max_{T\le i\le V}w_i-\max_{0\le i\le j}w_i>3T.
\tag{gain}
\]

The three power intervals are exactly the old, shifted, and endpoint
window exit conditions, since \(a_0=1\) and all valuations are positive.
In particular the endpoint window ends at \(V\), and the valuation at
\(V\) certifies its exit. The two maximum inequalities are exactly
positive defect and failed G3 for this integer.
Every endpoint maximizing offset \(0\le u\le V-T\) is permitted;
neither \(u\le T\) nor \(u>T\) is discarded.

## Necessity for every integer counterexample

Let \(m\) be a counterexample. First \(a(m)=1\). Indeed \(m\ge33\) and
\(100^5<33^5 2^8\) imply \(\log_2(3+1/m)<8/5\). Therefore, with
\(a=a(m)\), the elementary floor bound gives

\[
a+H(Sm)-H(m)\le13-7a.
\]

For \(a\ge2\) this is at most \(-1\), so the shifted window lies
inside the original window. Its anchored maximum is no larger than the
old maximum, forcing \(x(m)=0\), a contradiction.

Take \(j=J(m)\), \(T=1+J(Sm)\), \(V=T+J(n_T)\), \(N=V+1\), and the
actual first \(N\) valuations. Positive defect implies \(j<T\):
otherwise the shifted window's indices \(1,\ldots,T\) are contained in
the old window \(0,\ldots,j\). Hence

\[
m^8<2^{A_{j+1}}\le2^{A_T}\le2^E.
\]

In particular \(0<m<2^{E+1}\). Since \(m\) lies in the residue class
above, it equals \(R\), not a higher positive lift. All conditions of
the finite system follow from its actual horizons and failed G3.

Conversely, the cylinder reconstruction and the exact exit conditions
show that every solution of the finite system is one positive odd
integer counterexample. No arbitrary future word or termination
assumption enters this direction.

## Necessary shell

As \(a_0=1\) and \(m\ge33\),

\[
\frac{n_1}{m}\le\frac{50}{33},\qquad 50^8<33^8 2^5.
\]

Thus \(H(n_1)-H(m)\le5\). With \(j<T\), it follows that

\[
H(m)<A_T\le1+H(n_1)\le H(m)+6.
\]

Consequently every solution satisfies

\[
2^{A_T-6}\le R^8<2^{A_T},\qquad A_T\ge41.
\]

The last inequality follows from \(m\ge33\), hence \(H(m)\ge40\).
This is a small-residue requirement inside a much larger modulus,
not an exclusion of those residues.

## Exact fixtures

The
[[research/models_computation/coupled_window_refutation/controls|rational control's full word with its exit]]
has \(N=196\), \(E=292\), \(j=60\), \(T=66\), \(V=195\), and \(A_T=90\).
Its least positive residue has bit length \(291\), so \(R^8<2^{90}\)
fails. No positive integer in that cylinder retains the frozen rational
horizon configuration. Recomputed larger horizons may give a different
configuration; the test does not exclude that possibility.

For \(m=52832768957887423\), the complete word has
\((N,E,j,T,V,A_T)=(438,718,265,270,437,450)\).
The least residue is the actual integer, and the three intervals,
positive defect, and shell hold; the gain condition fails because
\(539\le810=3T\).

The
[[theory/models_computation/L5142_finite_core_window_counterexample/_index|first actual G3 counterexample]]
realizes the system with
\((N,E,j,T,V,A_T)=(321,514,166,172,320,277)\),
\(R=16408062403\), and gain \(526\).
The second has
\((N,E,j,T,V,A_T)=(319,514,164,169,318,271)\),
\(R=10383226991\), and gain \(519\).
All three horizon intervals and the shell hold in each.
