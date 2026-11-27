---
name: theory/models_computation/pair_trace/L7551_coupled_square_transport/_proof
desc: "Proof of L7551: Exact square transport on ternary periods and moving positive integer lattices, with a depth-four overlap refuting disjoint real-ternary tiling."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/models_computation/pair_trace/L7551_coupled_square_transport/_proof

***

## Exact inverse words and periodic extension

Let \(T(n)=n/2\) on even inputs and \((3n+1)/2\) on odd inputs,
and \(c_M(y)=3^{O_M(y)}/2^M\). A chronological parity word \(w\)
of length \(M\), with \(p\) odd symbols, has affine form

\[
T_w(y)=\frac{3^p y+B_w}{2^M}.
\]

Appending an even symbol leaves \(B\) unchanged; appending an odd
symbol at position \(m\) changes it to \(3B+2^m\). Inverting each
step shows that an integer endpoint \(x\) admits the word exactly when
\(2^M x=B_w\pmod{3^p}\). This is the full incoming conductor.
It forces all intermediate integer parities. Starting at positive \(x\),
each admitted inverse step is positive: the odd inverse is used only at
\(x=2\pmod3\), hence at \(x\geq2\). Different words at a fixed
depth cannot give the same source, because its actual forward path is
unique. Thus, on positive integers,

\[
S_M(x)=2^{-M}\sum_w3^{p_w}\mathbf1_{2^Mx=B_w\ (3^{p_w})},\quad
D_M(x)=4^{-M}\sum_w9^{p_w}\mathbf1_{2^Mx=B_w\ (3^{p_w})}. \tag{1}
\]

These formulas also define periodic functions of period \(3^M\).
Their values on other integers are formal periodic values, not assertions
about positive trajectories. Let brackets denote uniform averaging over
a complete sufficient ternary period.

The inverse recurrence is
\(S_{M+1}(x)=S_M(2x)/2+(3/2)\mathbf1_{x=2\ (3)}S_M((2x-1)/3)\).
In a complete ternary period the odd guard has density \(1/3\);
on that guard write \(x=3v+2\), so \((2x-1)/3=2v+1\), a unit
change of ternary variable. This proves \(\langle S_M\rangle=1\)
inductively. For \(D_M\) the diagonal coefficients give
\(1/4+(9/4)/3=1\), proving \(\langle D_M\rangle=1\).

Squaring the recurrence and putting \(u=2v+1\) in its cross term gives

\[
E_{M+1}=E_M+\tfrac12 C_M(3,1). \tag{2}
\]

The cross term is retained, not presumed independent.

## Coupled Haar recursion

Write \(C=C_M\) and \(C'=C_{M+1}\). For \(a=3^k\), \(k\geq1\),
expanding the four inverse branch choices gives

\[
\begin{aligned}
4C'(a,b)={}&C(a,2b)+C(3a,a+2b)\\
 &+3\mathbf1_{b=2\ (3)}
 \{C(a/3,(2b-1)/3)+C(a,(a+2b-1)/3)\}. \tag{3}
\end{aligned}
\]

For \(a=1\), the analogous formula is

\[
4C'(1,b)=C(1,2b)+C(3,1+2b)+C(3,1-2b)
 +3\mathbf1_{3\mid b}C(1,2b/3). \tag{4}
\]

For clarity, the even/even choice changes \(u\) to \(2u\) and yields
the first term. The odd/even choice writes \(u=3v+2\), then
\(z=2v+1\), and yields \(C(3a,a+2b)\) with weight \(1/4\).
If \(3\mid a\), the other odd guard holds for all \(u\) precisely
when \(b=2\pmod3\), giving the last two terms of (3). If \(a=1\),
the even/odd term is obtained by swapping the factors after its unit
substitution; the odd/odd guards coexist precisely when \(3\mid b\).
Their weights give (4). These substitutions are valid on complete
ternary periods; they do not preserve a positive integer interval.

In particular \(C_{M+1}(3,1)=[C_M(3,2)+C_M(9,5)]/4\).
A proposed closure \(C_M(a,b)\leq1\) is already false at
\(C_1(3,2)=C_1(9,5)=2\). There is also no uniform bound over all pairs:
for \(k\geq M\),
\(C_M(3^k,3^k-1)=S_M(-1)\geq(3/2)^M\), by (1) and the all-odd
word. This does not refute boundedness of the particular \(C_M(3,1)\).

## Exact moving lattice

For positive integers \(a,c\), integer \(b,d\), and an integer interval
\(J=[l,h]\) on which both arguments are positive, put
\(F_M(a,b,c,d;J)=\sum_{v\in J}S_M(av+b)S_M(cv+d)\).
The even/even child is \((2a,2b,2c,2d;J)\) with weight \(1/4\).
For \((e,f)\in\{(0,1),(1,0),(1,1)\}\), keep precisely the residues
\(r\in\{0,1,2\}\) satisfying

\[
e=1\Rightarrow ar+b=2\pmod3,\qquad
f=1\Rightarrow cr+d=2\pmod3.
\]

Writing \(v=3w+r\), retain the actual integer interval
\(J_r=[\lceil(l-r)/3\rceil,\lfloor(h-r)/3\rfloor]\).
The first new argument is \(6aw+2ar+2b\) if \(e=0\), and
\(2aw+(2ar+2b-1)/3\) if \(e=1\); the second follows the same rule
with \(c,d,f\). Each child has weight \(3^{e+f}/4\). Hence

\[
F_{M+1}(a,b,c,d;J)=\tfrac14 F_M(2a,2b,2c,2d;J)
 +\sum_{e,f,r}\frac{3^{e+f}}4 F_M(a',b',c',d';J_r). \tag{5}
\]

At depth zero \(F_0=|J|\), and empty intervals contribute zero.
Equation (5) follows by exact branch expansion and partitioning the
integer points by residue. It retains all source conductors and all
ordered pairs. In particular a successful singleton guard counts one
point, not one third of a point.

For an endpoint interval \([L,U]\), the cross term in its square
recurrence is exactly
\((3/2)\sum_{v\in J}S_M(6v+4)S_M(2v+1)\), where
\(J=[\lceil(L-2)/3\rceil,\lfloor(U-2)/3\rfloor]\).
The companion diagonal terms are
\((1/4)\sum_{x=L}^US_M(2x)^2\) and
\((9/4)\sum_{v\in J}S_M(2v+1)^2\). The first argument in the pair
\((3u+1,u)\) is sampled with odd \(u\), an integer restriction hidden
by the Haar unit substitution.

## Product rectangles and their overlap

Give the ternary residue space normalized Haar measure. Associate to a
word with data \((p,B)\) the rectangle

\[
[B/2^M,(B+3^p)/2^M)\ \times\ \{u:2^Mu=B\pmod{3^p}\}.
\]

It has product measure \((3^p/2^M)3^{-p}=2^{-M}\). The sum of all
\(2^M\) indicators has integral one, and integrating in the real
coordinate gives (1). These identities do not imply disjointness.

At \(M=4\), the words 1100 and 0001 have \((p,B)=(2,5),(1,8)\).
The rectangles are
\([5/16,14/16)\times(2\bmod9)\) and
\([8/16,11/16)\times(2\bmod3)\). Their intersection has measure
\((3/16)/9=1/48\). This is the only overlapping unordered pair at
this depth, so the integral of the squared indicator sum is \(25/24\).
The full conductors also give actual positive paths

```text
19 -> 29 -> 44 -> 22 -> 11
56 -> 28 -> 14 ->  7 -> 11.
```

The endpoint 11 reaches the cycle \(1,2\) without returning to 11,
so excluding cyclic endpoints does not repair disjointness. An aggregate
area estimate would still need an integer-sampling inequality; none is
supplied here.

The proof is author-recorded. Exact evidence checks (3)--(4) for 700
finite pairs, (5) against independent inverse enumeration in 35 states,
and the explicit overlap. These computations do not settle a uniform
positive-interval moment estimate.
