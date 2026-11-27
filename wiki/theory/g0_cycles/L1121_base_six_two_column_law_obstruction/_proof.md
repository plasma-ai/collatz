---
name: theory/g0_cycles/L1121_base_six_two_column_law_obstruction/_proof
desc: "Positive realization of the shared-carry pairs, exact rank certificates for every positive weight, boundary cancellation, and the unweighted strictness obstruction."
tags: []
sources: []
created: 2026-10-24T22:09:58Z
updated: 2026-10-24T22:09:58Z
---

# theory/g0_cycles/L1121_base_six_two_column_law_obstruction/_proof

***

## Exact table and positive realization

Let \(p=x\bmod2\), \(q=y\bmod2\), and \(m_p=1+2p\). The
literal shortcut equation \(2y=m_px+p\) gives, in base six,

\[
k_0=p,\qquad m_pa_j+k_j=2b_j+6k_{j+1}.            \tag{1}
\]

The carry alphabets \(C_0=\{-1,0\}\) and
\(C_1=\{-1,0,1,2\}\) are closed: the divisible numerator
\(m_pa+k-2b\), for digits \(a,b\), lies between \(-11\) and
5 on the even branch and between \(-11\) and 17 on the odd branch.
There are three input digits of the required parity for each incoming carry,
and two possible output digits for each, hence six outgoing tiles per carry.
The 12 even and 24 odd tiles each have either output parity label \(q\)
at a non-units column, giving 72 labelled tiles.

Write a tile and its compatible successor as

\[
t=(p,q,a,b,k,l),\qquad u=(p,q,c,d,l,n).            \tag{2}
\]

Their shared \(l\) is retained. Each tile has six successors, so there
are 432 pairs, 144 on the even branch and 288 on the odd branch.
Only the units digits, not higher digits, have parities \(p,q\).

Every pair has a finite positive integer realization at columns two and
three. Put

\[
r=\begin{cases}2q,&p=0,\\
1+2q+12\max(k,0),&p=1,\end{cases}
\qquad s=\frac{m_pr+p-36k}{2}.
\]

For each allowed \(k\), these are integers in \([0,36)\), with
parities \(p,q\). Put \(v=2+(n\bmod2)\) and
\(z=(m_pv+n)/2\), which are positive integers. Define

\[
x=r+36a+216c+1296v,\qquad
y=s+36b+216d+1296z.                              \tag{3}
\]

Both are positive with the required parities, and

\[
m_px+p-2y
=36k+36(6l-k)+216(6n-l)-1296n=0.
\]

Their digits at columns two and three and their carries are exactly (2).
Their finite expansions have zero carries above a sufficiently high column.
Thus imposing a universal local identity on genuine positive integer
transitions imposes every equation below. This construction realizes one pair
at a time; it does not realize arbitrary arrays as temporal cycles.

## Declared class and the trivial subspace

Fix \(\lambda>0\). Let \(F_p\) be arbitrary real functions on
ordered digit pairs and \(G_{pq}\) arbitrary functions on the single
tiles of that parity pair. Require

\[
F_q(b,d)-F_p(a,c)-G_{pq}(t)+\lambda G_{pq}(u)=0   \tag{4}
\]

for every pair (2). There are 72 density values, 72 flux values, and 432
homogeneous equations. The flux sees both carries of its tile, and the
density can see any interaction between its two digits.

Constant laws are \(F_p=A_p\), \(G_{pq}=B_{pq}\), with

\[
A_q-A_p=(1-\lambda)B_{pq}.                       \tag{5}
\]

For arbitrary functions \(h_p\) on the six digits, horizontal
coboundaries are

\[
F_p(a,c)=h_p(a)-\lambda h_p(c),\qquad
G_{pq}(t)=h_q(b)-h_p(a).                         \tag{6}
\]

Substitution proves that both classes solve (4). Their sum is the formula in
the statement. This defines the quotient explicitly; an unknown function is
not called trivial merely because it happens to pass the controls.

If \(\lambda\ne1\), the map from the 12 values of \(h\) to (6)
is injective: \(F_p=0\) first makes \(h_p\) constant and then makes
that constant zero. Every constant law is already (6), by taking
\(h_p=A_p/(1-\lambda)\). Thus the trivial space has dimension 12.

At \(\lambda=1\), fix \(h_0(0)=h_1(0)=0\). The ten remaining
values of \(h\), one common density constant \(A\), and four flux
constants \(B_{pq}\) give 15 independent solutions. Independence follows
by inspecting \(F_p(0,0)\), then \(F_p(a,0)\), then the four
constant fluxes. This also spans all sums of (5) and (6), because the two
discarded digit constants can be absorbed into \(B_{pq}\).

## Exact all-weight rank certificate

Let \(M(\lambda)\) be the \(432\) by \(144\) coefficient matrix
of (4). Its ordering is part of the certificate:

- Sort the tiles lexicographically as \((p,q,a,b,k,l)\).
- Sort compatible pairs by their first and then second tile in that list.
- List density columns as \((p,a,c)\) in lexicographic order, followed by
  flux columns in tile order. Indices in the certificate start at zero.

The retained [minor selectors](evidence/assets/rank_minors.json) give two
square submatrices. Exact polynomial and integer arithmetic give

\[
\det M(\lambda)[R_*,C_*]=\lambda^{38}(\lambda-1)^4,
\qquad |R_*|=|C_*|=132,                          \tag{7}
\]

and

\[
\det M(1)[R_1,C_1]=1,
\qquad |R_1|=|C_1|=129.                          \tag{8}
\]

These are finite exact calculations, replayed by
[the evidence entry point](evidence/main.py) from (1), (2), (4) and the
selectors. No floating-point rank or interpolation is used. Equation (7)
is nonzero for every positive real \(\lambda\ne1\), including all
irrational weights. It gives rank at least 132; the 12 independent solutions
give rank at most 132. At weight one, (8) and the 15 independent solutions give
rank exactly 129. The kernel is therefore precisely the trivial space in
both cases. There is no other exceptional positive weight.

The proof combines the finite certificates (7), (8) with the exposed
dimension and realization arguments. Its standing is author-recorded; the
certificates do not constitute an independent review.

## Temporal cancellation and the two boundaries

Take cyclically matched rows, indexed by \(i\) modulo \(N\), with
parities \(p_i\). Write their digits as \(a_{i,j}\) and the tile
from row \(i\) to row \(i+1\) at column \(j\) as \(t_{i,j}\).
Use the pairs at positions \(j=0,\ldots,H-1\), so the rectangle
includes the additional terminal tile at position \(H\). Multiplying (4)
by \(\lambda^j\) and summing cancels vertically and horizontally:

\[
0=\sum_i\left(G_{p_i p_{i+1}}(t_{i,0})
-\lambda^H G_{p_i p_{i+1}}(t_{i,H})\right).       \tag{9}
\]

For every classified law, the flux sum at any one column \(j\) is

\[
\sum_iG_{p_i p_{i+1}}(t_{i,j})
=\sum_i B_{p_i p_{i+1}}
+\sum_i\bigl(h_{p_{i+1}}(a_{i+1,j})
-h_{p_i}(a_{i,j})\bigr)
=\sum_iB_{p_i p_{i+1}}.                         \tag{10}
\]

Thus (9) reduces to \((1-\lambda^H)\sum_iB_{p_i p_{i+1}}=0\).
At weight one its first factor is zero. At other weights, summing (5)
cyclically makes its second factor zero. No digit or carry has been used.

For finite positive integer cycles, the terminal tile can be chosen with
digits and carries zero, and the units carry is exactly \(p_i\). For
negative or nonintegral rational controls the terminal digits and carries
differ. Equations (9), (10) are identities for all those boundaries. The
two-column density therefore supplies no observable of simultaneous carry
extinction after quotienting by (5), (6). Finite support remains a genuine
global constraint; the local classification has not proved that every
compatible array is an integer orbit or excluded a nontrivial integer cycle.

## The unweighted inequality test

Replace (4), at \(\lambda=1\), by a nonnegative residual
\(R(t,u)\ge0\) on every compatible pair. Define strictly positive
integer weights using the first tile's incoming carry:

\[
w_0(-1)=w_0(0)=3,\qquad
(w_1(-1),w_1(0),w_1(1),w_1(2))=(1,2,2,1).
                                                               \tag{11}
\]

Let \(v_{(t,u)}=w_p(k)\). Then

\[
v^{\mathsf T}M(1)=0.                             \tag{12}
\]

Here is a counting proof, also checked exactly by the evidence. Each tile
has six successors. The total incoming weight at any tile with incoming
carry \(k\) is \(6w_p(k)\), equal to its outgoing weight: on the
even branch there are three predecessor tiles per incoming carry to each
outgoing carry; on the odd branch the numbers to carries \(-1,0,1,2\)
are \(1,2,2,1\) from each incoming carry. This cancels every flux column.

For either fixed \(p,q\), every input digit pair and every output digit
pair has total weight six. To see this without listing the table, combine
the two digits into \(A=a+6c\), \(B=b+6d\). The pair equation is

\[
m_pA+k=2B+36n,\qquad 0\le A,B<36.                \tag{13}
\]

Every solution with \(k,n\in C_p\) splits into exactly one compatible
pair, because the intermediate carry is determined by its low digits and
belongs to \(C_p\). For fixed \(A\), the admissible incoming carries
have total weight three and each has two choices of \(B\), giving six.
For fixed \(B\) on the even branch, each of the two incoming carries
gives one \(A\), again giving six. On the odd branch, the incoming
carries satisfying \(k\equiv2B\pmod3\) have total weight two and
each has three choices of \(A\), giving six. The permitted terminal
carries in (13) contain all these choices. Each density column therefore
receives weight 12 positively and 12 negatively as the two parity labels
are summed. This proves (12).

Now \(\sum_{(t,u)}v_{(t,u)}R(t,u)=0\). All weights are positive, so
nonnegative residuals must all be zero. The same holds with all inequalities
reversed. The equality classification already proved then applies. This
rules out the immediate replacement by a strict, universally valid,
unweighted local inequality in the same ansatz. It does not classify
inequalities at other weights or ones conditioned on global boundaries.
