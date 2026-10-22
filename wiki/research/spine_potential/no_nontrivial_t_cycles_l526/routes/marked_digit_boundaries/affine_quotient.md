---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/marked_digit_boundaries/affine_quotient
title: "What the unmarked tiles and fixed itinerary retain"
desc: |
  The six-tile group and positive monoid have faithful affine normal
  forms. The marked finite diagram has an exact polynomial carry
  identity, but fixed-word deletion is rigid and the affine quotient
  gives only the original conductor condition.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T00:00:00Z
---

# What the unmarked tiles and fixed itinerary retain

These are author-recorded calculations by Plasma AI for the six
tiles in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/marked_digit_boundaries/_index|marked
binary diagram]]. They do not identify that system with the
unspecified eight-tile proposal on the
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/unexplored_leads_cycles/_index|boundary-group
backlog]].

## The group calculation

Set \(B_b(z)=2z+b\), \(C_c(z)=3z+c\), with composition rightmost
first. The six tiles give \(C_cB_b=B_dC_{c'}\), namely

\[
\begin{array}{lll}
C_0B_0=B_0C_0,&C_1B_0=B_1C_0,&C_2B_0=B_0C_1,\\
C_0B_1=B_1C_1,&C_1B_1=B_0C_2,&C_2B_1=B_1C_2.
\end{array}                                                   \tag{1}
\]

These relations also determine the abstract group; commutativity
of its unknown generators is not assumed. Put
\(s=B_0,t=C_0,a=B_1s^{-1}\), and write
\(u=sas^{-1},v=tat^{-1},w=s^2as^{-2}\).
The first three relations give
\([s,t]=1,\ C_1=at,\ C_2=ut\).
The last three give, respectively,

\[
 v=au,\qquad av=w,\qquad uv=aw.
\]

Hence \(uv=a^2v\), so \(u=a^2\) and \(v=a^3\). Conversely

\[
 [s,t]=1,\qquad sas^{-1}=a^2,\qquad tat^{-1}=a^3          \tag{2}
\]

imply all six original relations after substitution.
Any two conjugates of \(a\) by powers of \(s,t\) are powers of
a common conjugate \(s^{-M}t^{-N}at^Ns^M\) for sufficiently
large \(M,N\). They commute. Their subgroup is a quotient of
the additive group \(\mathbb Z[1/6]\), and the affine realization
as translations is injective on that group. Moving these
translations to the left gives a normal form consisting of a
translation by \(r\in\mathbb Z[1/6]\) followed by \(s^pt^q\).
Its affine action is the identity only if
\(2^p3^q=1\) and \(r=0\), hence only if \(p=q=0,r=0\).
The presented group is therefore exactly
\(\mathbb Z[1/6]\rtimes\mathbb Z^2\).

The unmarked positive monoid loses the same extra information.
Orient each tile to move a \(C\) past a \(B\) to the right.
The number of \(C\)-before-\(B\) inversions strictly decreases.
A sorted word has \(a\) binary letters followed by \(k\) ternary
letters and acts as

\[
 z\longmapsto2^a3^kz+r,\qquad 0\le r<2^a3^k.
\]

The binary digits of \(r\bmod2^a\), followed by the ternary
digits of \(\lfloor r/2^a\rfloor\), determine that word uniquely,
including leading zero digits at the prescribed lengths.
Thus words with the same \((a,k,r)\) are already equivalent
under the tiles. Positivity of unmarked words does not restore
the positions of the injections or the finite boundaries.

For the cyclic affine map
\((3^Kz+\rho)/2^A\), translation to its linear part requires
exactly \((2^A-3^K)x=\rho\). Since \(2^A-3^K\) is prime
to six, a solution in \(\mathbb Z[1/6]\) is an integer
precisely when the full conductor divides \(\rho\).
The ordinary group contributes no second relation.

## The polynomial identity with the boundaries retained

For a finite diagram put

\[
 B_i(t)=\sum_{j\ge0}b_{i,j}t^j,\qquad
 Q_i(t)=\sum_{j\ge1}c_{i,j}t^{j-1}.
\]

The local tile identity and the initial carry give

\[
 t^{e_i}B_{i+1}(t)
     =3B_i(t)+1+(t-2)Q_i(t).                          \tag{3}
\]

For \(E_i=\sum_{r<i}e_r\) and \(A=E_K\), elimination yields

\[
 (t^A-3^K)B_0(t)=
 \sum_{i<K}3^{K-1-i}t^{E_i}
 +(t-2)\sum_{i<K}3^{K-1-i}t^{E_i}Q_i(t).               \tag{4}
\]

All these are finite polynomials. The coefficients of \(B_i\)
are bits and those of \(Q_i\) belong to \(\{0,1,2\}\).
At \(t=2\), (4) is the original cycle equation. At other
values, the unknown carry polynomials remain. Their finite
support has not supplied a bound uniform in word length or
height. Equation (4) does not assert that every polynomial
argument factors through its value at two.

There is also a precise obstruction to deleting digits while
keeping the word. Two finite diagrams with the same \(e_i\)
and unit initial carries give integer vectors \(x_i,\widetilde x_i\).
Their difference satisfies

\[
 2^{e_i}(x_{i+1}-\widetilde x_{i+1})
     =3(x_i-\widetilde x_i).
\]

Multiplication around the cycle gives
\((2^A-3^K)(x_0-\widetilde x_0)=0\).
The conductor is nonzero, so every difference is zero;
uniqueness of finite binary expansions and the carry recurrence
then makes the two diagrams identical. No strict deletion of
nonzero digits can preserve all that data.

## Post-mortem and surviving obligation

The ordinary nonabelian repair fails because (1) has a faithful
affine normal form. Fixed-word deletion fails because the affine
fixed point is unique. These are different obstructions, with
different scopes. Neither rules out transformations changing the
word, arithmetic estimates using all of (3), or invariants of
the marked geometry not determined by (1).

An itinerary-changing operation would owe forward divisibility,
exact recovery, and a strictly decreasing arithmetic quantity
in a class closed under that operation. The polynomial identity
would need a new estimate that controls its carry terms.
No such operation or estimate is supplied, and naming one as a
desired relative invariant does not advance the whole-conductor
link.
