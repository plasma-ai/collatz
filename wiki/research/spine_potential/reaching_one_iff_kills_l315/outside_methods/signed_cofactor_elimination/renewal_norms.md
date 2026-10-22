---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/signed_cofactor_elimination/renewal_norms
desc: |
  The signed panel inverse has an integer renewal kernel with positive
  entries divisible by three. Bounded reweighting cannot make it a
  contraction. A real contraction on the H1 ramp has the wrong weight;
  a natural terminating completion also rejects a fixed-sign inverse.
tags: []
sources: []
created: 2026-10-21T04:48:36Z
updated: 2026-10-21T04:48:36Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/signed_cofactor_elimination/renewal_norms

***

This calculation tests two suppliers of the signed bound in the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/signed_cofactor_elimination/_index|cofactor attack]]:
a sign rule for its inverse coefficients, and a contraction estimate.
The results and controls are author-recorded by Plasma AI. Neither
supplier proves the whole positive-natural H1 exclusion.

## The integer normalization and its directed paths

Use \(R,C,d_i,c_i(k)\) from the linked argument. For \(i<j\), let

\[
D_{ij}=R_{ij}-3^{d_j-d_{j-1}}R_{i,j-1}
 =\sum_{k=d_{j-1}+1}^{d_j}c_i(k)2^{k-d_i}3^{d_j-k}.
\tag{1}
\]

Every term is after row \(i\)'s first zero, so \(3\mid c_i(k)\).
Also \(k-d_i\geq j-i\), since the depths are strictly increasing
integers. Thus

\[
M_{ij}:=2^{i-j}D_{ij}\in3\mathbb Z_{\geq0},\qquad
B_j:=C_j/2^j\in\mathbb Z,
\]
\[
B_0=1,\qquad B_j=-\sum_{i<j}B_iM_{ij}.
\tag{2}
\]

The recurrence follows by subtracting consecutive equations for \(CR\).
It also proves the integrality of \(B_j\) inductively. Expanding (2)
gives the finite signed path sum

\[
B_j=\sum_{0=i_0<\cdots<i_\ell=j}
       (-1)^\ell\prod_{a<\ell}M_{i_a i_{a+1}}.
\tag{3}
\]

This formula includes cancellation between paths of different lengths.
Nonnegativity of \(M\) therefore does not imply one sign for \(B\).

For an infinite collection of positive natural rows at increasing depths,
each fixed row of \(M\) has infinitely many nonzero entries. A positive
natural trajectory has infinitely many zeros: an all-odd tail starting at
\(x\) would require \(2^a\mid x+1\) for every \(a\), which is impossible.
The intervals in (1) partition all positions after \(d_i\), and
\(d_j\to\infty\), so infinitely many of them contain a later zero.
Every resulting entry of \(M\) is at least three.

Consequently an absolute row sum is infinite. Multiplying its entries
by \(w_j/w_i\), with \(0<a\leq w_i\leq b<\infty\), does not change
this fact. Nor can such a reweighting make all entries smaller than a
constant \(\kappa<3\). There is an infinite directed path from any
index, and along a path of length \(l\),

\[
\prod_{v<l}\left(M_{i_v i_{v+1}}\frac{w_{i_{v+1}}}{w_{i_v}}\right)
 \geq3^l a/b.
\tag{4}
\]

If every entry were at most \(\kappa\), (4) would force
\(b/a\geq(3/\kappa)^l\) for all \(l\), a contradiction. In particular,
neither of the usual absolute matrix norms can be a contraction in a
bounded diagonal reweighting of this integer normalization. On finite
panels, imposing such a bound along a path of length \(l\) requires the
displayed growing weight ratio. Nilpotence of each finite panel is not a
uniform inverse bound as its size grows.

This applies even if the rows are selected on one hypothetical natural
H1 orbit. It rules out this absolute-contraction supplier. It does not
bound the signed solution of (2) from below term by term, or exclude a
proof using the actual core correlations before taking absolute values.

## A genuine contraction in a different weight

Instead put

\[
A_j=C_j3^{d_0-d_j},\qquad K_{ij}=D_{ij}3^{d_i-d_j}.
\]

Then \(A_0=1\), \(A_j=-\sum_{i<j}A_iK_{ij}\), and

\[
K_{ij}=\sum_{k=d_{j-1}+1}^{d_j}c_i(k)(2/3)^{k-d_i}.
\tag{5}
\]

Thus the row mass is the real zero-series tail relative to its first
zero. This makes a real-tail estimate available without inventing an
estimate on signed minors.

For a decisive exact control take the literal word

\[
w=1^5 0\,1^6 0\,1^7 0\cdots,
\quad d_i=5+i,\quad t_i=6i+i(i-1)/2.
\tag{6}
\]

Its run starts are pd. Within a run of depth \(d\), offset \(s\) is
pd exactly when \(5s\leq2d-1\): the next run start is the largest
later competing score, and all subsequent run-start scores decrease.
Zero positions are not pd. Hence every pd depth in this run is at least
\((3d+1)/5\), proving the entire positional H1 property. No natural
decoder of (6) is asserted.

The \(h\)-th zero of row \(i\), after its first, is at
\(d_i+h(d_i+2)+h(h-1)/2\), with coefficient \(3^h\). With \(q=2/3\),

\[
\sum_{j>i}K_{ij}
 =\sum_{h\geq1}3^h q^{h(d_i+2)+h(h-1)/2}
 \leq\frac{3q^7}{1-3q^7}=\frac{128}{601}<1.
\tag{7}
\]

On absolutely summable row vectors, the Neumann series for
\((I+K)^{-1}\) therefore converges, and its row starting at zero agrees
coefficientwise with the triangular recursion. In particular,

\[
\sum_{j\geq0}|A_j|\leq\frac{601}{473}.
\tag{8}
\]

The required integer coefficients, however, are

\[
B_j=(3/2)^j A_j.
\tag{9}
\]

They are unbounded on this same word. The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/depth_panels|panel argument]]
proves this: finite support would impose a finite constant-coefficient
recurrence on shifts of the global zero sequence, incompatible with its
arbitrarily long zero blocks and infinitely many nonzero terms. The
growing ternary divisibility of \(B_j\) then forces unboundedness.
Equation (8) is thus a successful analytic estimate that cannot supply
bounded \(C_j/2^j\). It also gives no bound for
\(W_r=\sum A_j3^{d_j-d_0}u_j\), whose core weights must still be paid.

## A natural common-orbit control for the sign repair

For consecutive depths in (6), (2) simplifies to

\[
B_j=-\sum_{i<j}B_i c_i(5+j).
\tag{10}
\]

The nonzero coefficients through index 21 are exactly

| \(j\) | 0 | 7 | 15 | 21 |
| --- | ---: | ---: | ---: | ---: |
| \(B_j\) | 1 | -3 | -9 | 9 |

For example, a zero contributes to the entry from \(i\) to \(j\) precisely
when \(j=(h+1)i+h(h+13)/2\), with weight \(3^h\). The direct edges from
zero give indices 7 and 15; the path \(0\to7\to21\) gives the positive
value at 21. The positive inverse coefficient is therefore not a
floating-point cancellation artifact.

These finite coefficients can all occur on one actual positive natural
orbit at pd times. Let

\[
v=\prod_{i=0}^{21}1^{5+i}0,\qquad L=363,\qquad O=341,
\]

and let \(\mathcal C\) be its ordinary positive cylinder carry. The
[[theory/g1_tower/L825_pd_return_local_charge_obstruction/_proof|terminal-completion operation]]
chooses \(h\geq1\) such that

\[
2^{L+h}\equiv\mathcal C\pmod{3^O},\quad 2^{L+h}>\mathcal C,
\qquad n=\frac{2^{L+h}-\mathcal C}{3^O}>0.
\tag{11}
\]

It certifies every branch and the entire word \(v0^h(10)^\infty\).
The exact \(\mathcal C,h\) are retained in
`evidence/assets/controls.json`; the large seed is specified by (11),
not by an expanded binary string. Adding any multiple of
\(2\cdot3^{340}\) to \(h\) gives further such seeds.

All the selected run starts \(t_i\) are pd against their whole future.
Their absolute scores are \(15-8i-i^2\), strictly decreasing. Scores
inside each one-run decrease by five, the terminal zeros have depth zero,
and the following cycle has depth at most one. These comparisons certify
pd without a bounded lookahead assumption. Every matrix entry through
column 21 is fixed by \(v\), so it gives the table above on a single
natural orbit. All these orbits terminate and fail H1.

**Post-mortems.** The fixed-sign repair fails even after restoring a common
natural orbit and proving pd for each selected row. The real contraction
works, but its diagonal change of norm grows exponentially and does not
control the desired integer coefficients. In their required normalization
the universal absolute-contraction attempt is excluded by (4), not by a
finite sample. Retrying the same absolute norms cannot supply the missing
H1 estimate. A signed estimate using the actual cores and the entire H1
future remains outside these failures and unproved.
