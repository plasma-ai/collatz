---
name: theory/g0_cycles/L1120_base_six_boundary_law_obstruction/_proof
desc: "Exact tile realization, elimination of every nonconstant digit and carry potential, and cancellation of the remaining boundary terms."
tags: []
sources: []
created: 2026-10-24T20:57:23Z
updated: 2026-10-24T20:57:23Z
---

# theory/g0_cycles/L1120_base_six_boundary_law_obstruction/_proof

***

## The table and its realization

Write \(p=x\bmod2\), \(q=T(x)\bmod2\), and \(m_p=1+2p\).
For a transition \(2y=m_px+p\), let \(a_j,b_j\) be its base-six
digits, least significant first. With incoming carry \(k_0=p\), the
digit equation is

\[
m_pa_j+k_j=2b_j+6k_{j+1}.                         \tag{1}
\]

This convention allows negative carries. The alphabets

\[
C_0=\{-1,0\},\qquad C_1=\{-1,0,1,2\}             \tag{2}
\]

are closed under (1). Indeed, for \(p=0\) the divisible numerator
\(a+k-2b\) lies between \(-11\) and 5, so its quotient by six is
\(-1\) or zero. For \(p=1\) it lies between \(-11\) and 17, giving
exactly the permitted range. The units carry belongs to the corresponding
alphabet. At every position \(a+k\) is even. For each incoming carry
there are three permitted input digits and two output digits, differing by
three. Thus there are 12 even-branch tiles and 24 odd-branch tiles before
labelling the output row parity \(q\), and 72 afterwards. The units column
additionally requires \(a_0\bmod2=p\), \(b_0\bmod2=q\); higher columns
have no such restriction.

No tile used in the elimination is an individually impossible local state.
Here is a uniform realization of any tile \((p,q,a,b,k,l)\) at column two.
Choose the input prefix \(r\in[0,36)\) by

\[
\begin{array}{c|c}
\text{case}&r\\ \hline
p=0&2q\\
p=1,\ k\in\{-1,0\}&1+2q\\
p=1,\ k=1&13+2q\\
p=1,\ k=2&25+2q.
\end{array}
\]

Put \(s=(m_pr+p-36k)/2\). Direct substitution gives an integer
\(s\in[0,36)\), \(r\bmod2=p\), and \(s\bmod2=q\).
Take \(u=2+(l\bmod2)\) and \(v=(m_pu+l)/2\), positive integers.
Then

\[
x=r+36a+216u,\qquad y=s+36b+216v
\]

are positive, have parities \(p,q\), and satisfy

\[
m_px+p-2y
=36k+36(m_pa-2b)+216(m_pu-2v)=0.
\]

Their column-two digits and carries are precisely \(a,b,k,l\).
Consequently the same classification applies if the local identity is required
only on all genuine positive integer transitions, at their non-units columns.
This is individual tile realization; it does not realize arbitrary collections
of tiles as temporal cycles.

## The declared law class

Fix \(\lambda>0\). Let \(F_0,F_1\) be arbitrary real functions on
\(\{0,\ldots,5\}\), and \(G_{pq}\) arbitrary real functions on \(C_p\).
Require, for every tile,

\[
F_q(b)-F_p(a)=G_{pq}(k)-\lambda G_{pq}(l).         \tag{3}
\]

There are 24 unknown function values and 72 homogeneous equations. A column
of index \(j\) receives weight \(\lambda^j\). These weights make the
horizontal terms telescope, while the common row densities make the vertical
terms telescope around time. No additional source or inequality is implicit in
(3).

## Elimination

First take \(p=q=0\), abbreviating \(F_0(a)=f_a\) and
\(G_{00}(k)=g_k\). In the following tuples the order is \((a,b,k,l)\).
The tile \((0,0,0,0)\) gives

\[
(1-\lambda)g_0=0.                                \tag{4}
\]

The tiles \((2,1,0,0)\) and \((4,2,0,0)\) give
\(f_1=f_2=f_4\). Comparing \((2,1,0,0)\) with
\((2,4,0,-1)\) now yields

\[
0=f_4-f_1=\lambda(g_0-g_{-1}).                    \tag{5}
\]

Hence \(g_{-1}=g_0\), since \(\lambda\ne0\). Equation (4) then
makes the right side of every even (00) tile zero. The further tiles
\((1,0,-1,0)\), \((0,3,0,-1)\), and \((4,5,0,-1)\) show
\(f_0=f_1\), \(f_3=f_0\), and \(f_5=f_4\). Thus \(F_0\) is
constant, say \(A_0\), and \(G_{00}\) is constant.

For \(p=0,q=1\), compare \((0,0,0,0)\) and \((1,0,-1,0)\).
Since \(F_0(0)=F_0(1)\), this gives
\(G_{01}(0)=G_{01}(-1)\). With incoming carry zero and input
digits zero, two, and four, the permitted output digits cover all six
values. Their right sides in (3) coincide, so \(F_1\) is constant,
say \(A_1\), and \(G_{01}\) is constant.

Finally fix \(p=1\) and either \(q\). The left side of (3) is now
\(A_q-A_1\). With incoming carry zero, input digits zero, two, and four
and their two output choices yield all four outgoing carries
\(-1,0,1,2\). Comparing these equations and using \(\lambda\ne0\)
forces \(G_{1q}\) to be constant. Write all four constant fluxes as
\(B_{pq}\). Equation (3) becomes exactly

\[
A_q-A_p=(1-\lambda)B_{pq}.                        \tag{6}
\]

Conversely these constants satisfy every tile equation. If \(\lambda=1\),
there is one common digit constant and four independent flux constants,
giving dimension five. Otherwise \(A_0,A_1\) are free and determine all
four \(B_{pq}\), giving dimension two. This argument covers every positive
real weight; finite rank computations are supplementary checks.

## What survives a temporal cycle

Take \(N\) cyclically matched rows, with parities \(p_i\), and a common
width \(H\). Summing (3) with column weights \(\lambda^j\) cancels
every vertical term and every internal horizontal edge, leaving

\[
0=\sum_{i=0}^{N-1}
\bigl(G_{p_i p_{i+1}}(k_{i,0})
-\lambda^H G_{p_i p_{i+1}}(k_{i,H})\bigr).         \tag{7}
\]

For finite nonnegative integer rows, \(k_{i,0}=p_i\) and
\(k_{i,H}=0\) once the width contains every digit. All other compatible
boundary carries in the stated alphabets are also covered by (7).
The classification reduces its right side to
\((1-\lambda^H)\sum_i B_{p_i p_{i+1}}\). At weight one this
vanishes term by term. At other weights, (6) gives

\[
\sum_i B_{p_i p_{i+1}}
=\frac{\sum_i(A_{p_{i+1}}-A_{p_i})}{1-\lambda}=0.
\]

Thus the boundary equation is an identity independent of the digit contents,
forcing carry, and terminal carry values wherever those values lie in the
table. In particular it cannot distinguish an integer cycle's zero terminal
carries from the nonzero terminal carries of rational or negative controls.
This rules out a separator supplied solely by this law class. It does not rule
out using finite support through a different, unproved mechanism.
