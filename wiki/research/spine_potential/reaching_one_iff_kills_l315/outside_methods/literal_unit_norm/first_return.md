---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/first_return
desc: |
  Extending a one-run reciprocal panel through its first return zero
  gives an exact signed formula. Only an isolated zero followed by
  one odd step can attain the balanced-residue threshold, with a
  precise natural family; the local strict norm remains unavailable.
tags: []
sources: []
created: 2026-10-21T09:15:18Z
updated: 2026-10-21T09:15:18Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/first_return

***

This author-recorded calculation by Plasma AI tests the next rank
after the compulsory cost on the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/pd_blocks|consecutive pd-block construction]].
It includes the first literal coefficient that is not a pure
geometric coefficient \(3^k\). All the rows remain states of the
same natural orbit. This is a local calculation, not a consequence
of full H1.

## Add the first nongeometric coefficient exactly

Retain an initial odd run \(y+1=2^D u\), its even exit
\(e=3^D u-1\), an ensuing block of exactly \(g\) zeros, and then
an odd run of exactly \(L\) ones. Assume

\[
g,L\geq1,\qquad r=g+L+1\leq D.
\tag{1}
\]

Use the first \(r\) states of the initial odd run in reverse order.
They need not be pd for the algebra; a use as a pd panel must
certify that separately. Let \(F_e\) be the exit's literal zero
series. Up to degree \(r-1=g+L\), it is

\[
F_e(X)=A_g(X)+3^gX^{g+L}+O(X^{g+L+1}),\qquad
A_g(X)=1+3X+\cdots+(3X)^{g-1}.
\tag{2}
\]

Both constant terms are one. Formal inversion therefore changes
only the last coefficient within this truncation:

\[
F_e(X)^{-1}
=A_g(X)^{-1}-3^gX^{g+L}+O(X^{g+L+1}).
\tag{3}
\]

Define the ordinary odd integer

\[
T_{g,L}=
\left[A_g(X)^{-1}\right]_{<r}\!(2/3)\in2\mathbb Z+1.
\tag{4}
\]

Indeed \(A_g(X)^{-1}=(1-3X)/(1-(3X)^g)\); its degree-\(j\)
coefficient is \(3^j\) times an integer. Substitution into the
exact same-value formula gives

\[
S_r=T_{g,L}-\frac{2^{g+L}}{3^L},\qquad
\delta_{g,L}=3^LT_{g,L}-2^{g+L}\in2\mathbb Z+1,
\]
\[
\boxed{\qquad
2^rJ_r=1+3^{D-L}u\,\delta_{g,L}.
\qquad}
\tag{5}
\]

In particular this rank gives the stronger exact congruence
\(2^rJ_r\equiv1\pmod{3^{D-L}}\). The extra ternary power is
in the congruence, not in common content of \(J_r\).
It does not by itself bound the signed value.

The original comparison remains

\[
R=3^{D-r+1},\qquad
h_r=2^{-r}\bmod R,\qquad
\ell_r=\min(h_r,R-h_r).
\tag{6}
\]

No estimate below replaces \(J_r\) by another integer.

## The geometric part already decides most cases

Put \(j=g+L\). If \(g\geq2\) and \(g\nmid L\), the last
nonzero geometric terms occur as complete pairs, giving

\[
T_{g,L}=-\sum_{m=0}^{\lfloor j/g\rfloor}2^{mg}\leq-1.
\]

Thus \(S_r<-1\). If \(g\geq2\) and \(g\mid L\), the last
positive term is unpaired and

\[
T_{g,L}=2^j-\sum_{m<j/g}2^{mg}
       \geq\frac23\,2^j.
\]

Here \(L\geq g\geq2\). Consequently

\[
S_r\geq2^j(2/3-3^{-L})
      \geq(5/9)2^j>1.
\]

So in every \(g\geq2\) case, \(|S_r|>1\). The same comparison
as before the return zero yields

\[
|J_r|>\frac{3^D-1}{2^r}>\ell_r.
\tag{7}
\]

For \(g=1\), \(A_g=1\), so

\[
T_{1,L}=1,\qquad
\delta_{1,L}=3^L-2^{L+1}.
\tag{8}
\]

When \(L\geq3\),
\(3\delta_{1,L}>2^{L+1}\), since
\((3/2)^{L+1}>4\). As \(3^{D-L}=3R\), (5) then gives
\(J_r>R/2>\ell_r\).

For \(g=1,L=2\), one has \(r=4\) and \(\delta=1\).
Integrality of (5) requires
\(u\equiv-3^{-(D-2)}\pmod{16}\). The four possible least
positive residues are \(15,5,7,13\), so \(u\geq5\). Therefore

\[
J_4=\frac{1+3Ru}{16}
    \geq\frac{1+15R}{16}>\frac R2>\ell_4.
\tag{9}
\]

This is an explicit use of the actual natural phase; the smaller
relaxed cores \(u=1\) or \(3\) do not meet it.

## The remaining case and exact attainment

For \(g=L=1\), \(r=3\), and (5) reads

\[
J_3=\frac{1-3^{D-1}u}{8},\qquad R=3^{D-2}.
\tag{10}
\]

If \(D\) is odd, then \(R\equiv3\pmod8\), the natural phase
gives \(u\equiv1\pmod8\), and

\[
\ell_3=\frac{3R-1}{8},\qquad
|J_3|=\frac{3Ru-1}{8}.
\tag{11}
\]

Equality \(|J_3|=\ell_3\) holds exactly when \(u=1\).
If \(D\) is even, then \(R\equiv1\pmod8\), \(u\equiv3\pmod8\),
and

\[
\ell_3=\frac{R-1}{8},\qquad
|J_3|\geq\frac{9R-1}{8}>\ell_3.
\tag{12}
\]

Equations (7)--(12) classify exact attainment of the original
balanced-residue threshold at the first-return rank:

\[
|J_r|=\ell_r
\quad\Longleftrightarrow\quad
g=L=1,\quad D\text{ odd},\quad u=1.
\tag{13}
\]

These conditions concern an actual positive natural run and (1).
For the equality family \(y=2^D-1\), \(D\geq3\) odd, one
indeed has \(g=L=1\), by reducing \(3^D\) modulo eight.

The case \(D=5\) is the actual seed 31. Its reversed states
\((71,47,31)\) have depths \((3,4,5)\), inverse coefficients
\((1,0,-3)\), \(W_3=-3\), and

\[
J_3=-10,\qquad R=27,\qquad h_3=17,\qquad\ell_3=10.
\]

The exact terminating orbit certifies pd for all three states.
There are also such pd panels at arbitrarily large depth without
assuming termination. For every odd \(D\geq43\), the first three
times of \(2^D-1\) are pd. For an offset \(0\leq h\leq2\),
the scores inside the initial odd run decrease. For later relative
times \(k\geq D-h\), the general future-score bound divided by
the initial depth scale is at most

\[
3^{3h}(27/32)^{D-h}
\leq3^6(27/32)^{D-2}<1,
\]

where the last inequality follows from
\(3^6 27^{41}<32^{41}\). Thus the full pd condition is proved.
This family attains the threshold for unbounded depths; it is not
asserted to satisfy H1.

## Post-mortem

Reading the first return coefficient changes the signed reciprocal,
and can remove the earlier large excess. It still gives no strict
local norm supplier. Most patterns remain strictly above the
original threshold, while a natural, fully pd family attains it
exactly. The precise comparison uses the natural core congruence
in (9), rather than treating the core as a free small real number.

This rejects a uniform strict saving from one return zero, large
depth and local pd status. It does not reject a bound using later
literal units and the whole H1 tail, nor a block assembled from
different odd runs. Those constructions must control the actual
produced signed value; the operator obstruction does not answer
that question. The one-run calculation is retained as an exact
boundary test for such a construction, not as a whole-H1 no-go.
