---
name: theory/models_computation/sparse_transport/L5150_positive_core_reduction/_proof
title: "Proof of the positive core reduction"
desc: "Decreasing integer source ranks, exact unequal-time mergers, full incoming tails, and a convergent coboundary series."
tags: []
sources: []
created: 2026-10-26T12:31:46Z
updated: 2026-10-26T12:31:46Z
---

# Proof of the positive core reduction

***

This is an author-recorded proof of
[[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|L5150]].
No external theorem about Collatz orbits is assumed.

## Exact integer quotient and incoming states

For a positive odd integer n write n+1=2^k 3^s v, with k>=1,
s>=0 and gcd(v,6)=1. Its k consecutive odd shortcut steps end at
3^(k+s)v-1. Dividing out all powers of two gives its complete burst
successor. Thus every member of the finite fiber

\[
\pi^{-1}(j,v)=\{2^i3^{j-i}v-1:1\le i\le j\}
\]

has the same successor oddpart(3^j v-1). These are positive integers.
The fiber of o=(1,1) is the singleton {1}. Consequently Q termination
is exactly termination of the original positive integer orbit.

At a target x=(h,u), put m_i=2^i3^(h-i)u-1. The complete incoming
parametrization is

\[
3^jv=2^\ell m_i+1,\qquad 1\le i\le h,\quad \ell\ge1,
\quad j=v_3(2^\ell m_i+1)\ge1.
\tag{1}
\]

The primitive v is the remaining factor. Conversely each such choice
gives an incoming state. The m_i are distinct odd integers; uniqueness
of the odd part and of the valuations prevents duplicate counting.

The positive source a(j,v)=2^-j v^-2 is summable. The killed pushforward
L is a positive contraction on ell1. All series below are taken in ell1
unless another convergence mode is stated. Write delta_o=0 on the killed
state space, and let delta_x be the unit atom at x in X.

## Reassignments and their exact coboundaries

Use the partition A,B,D in the statement and put E=A union B.
Define the positive integer source rank

\[
\beta(j,v)=2^jv^2=1/a(j,v).
\]

For x=(1,v) in A, let p=Qx, with o interpreted as killing the atom.
For m=oddpart(3v-1), positivity and its factorization imply

\[
\beta(\pi(m))\le\frac{(m+1)^2}{2}
\le\frac{(3v+1)^2}{8}<2v^2=\beta(x).
\tag{2}
\]

The first inequality follows by writing m+1=2^k3^s u: its squared
value divided by beta(pi(m)) is 2^k(9/2)^s>=2. The last inequality
uses v>1, since o is excluded. The signed correction is h_x=delta_x,
so delta_x-delta_p=(I-L)h_x.

For x=(j,v) in B, let p=(j-1,v), and put z=3^(j-1)v. Then
z=3 mod 4, beta(p)=beta(x)/2, and p lies in A or D, never B.
The case x=(2,1), p=o has Qx=o; use h_x=delta_x there.
In every other case m=(z-1)/2 is an actual odd integer.

If z=7 mod 8, the first odd shortcut of m is (3z-1)/4, still odd.
It has the same pi address as m: one factor of two in m+1 is replaced
by a factor of three. Hence Qx=Qp and

\[
h_x=\delta_x-\delta_p,
\qquad \delta_x-\delta_p=(I-L)h_x.
\tag{3}
\]

If z=3 mod 8, m has exactly one odd shortcut letter. Its complete
burst endpoint is oddpart((3z-1)/4). Thus Qx=Q^2p and

\[
h_x=\delta_x-\delta_p-L\delta_p,
\qquad \delta_x-\delta_p=(I-L)h_x.
\tag{4}
\]

In this case Qp is not o unless p=o, already handled separately.
Indeed m=1 would require z=3. In all cases ||h_x||_1<=3.
The actual Q time lags from x to its reassigned source p are respectively
1, 0, -1, and 1 in the absorbing exception. Reassignment is not asserted
to be a forward Q trajectory.

Let M send an atom in E to its indicated p, killing it at o. A chain
of reassignments always stops in D or at the absorber, because beta is
a strictly decreasing positive integer. This fact does not assume
termination of any unexamined Q trajectory.

## Uniform bounds including every incoming tail

Consider La_A at x=(h,u). In (1), j=1 means 3v=2^ell m_i+1.
For i<h, m_i=2 mod 3, so ell must be even. For i=h, m_h is either
0 mod 3, which admits no incoming source, or 1 mod 3, which requires
ell odd. Dropping additional ternary valuation restrictions only enlarges
the positive sum. Since

\[
\frac1{2v^2}\le\frac9{2\,4^\ell m_i^2},\qquad
\sum_{\ell\ge2,\ \ell\text{ even}}4^{-\ell}=\frac1{15},
\quad
\sum_{\ell\ge1,\ \ell\text{ odd}}4^{-\ell}=\frac4{15},
\]

we obtain the full-tail bound

\[
(La_A)(h,u)\le
\frac3{10}\sum_{i<h}m_i^{-2}
+\frac65m_h^{-2}\mathbf1_{m_h\equiv1\ (3)}.
\tag{5}
\]

For h=1, any nonabsorbing target with incoming mass has u=1 mod 3
and u>=7. Dividing (5) by a(1,u) gives a ratio at most

\[
\frac{3/5}{(1-1/(2u))^2}\le\frac{588}{845}<\frac7{10}.
\]

For h>=3, set R=2^h u. Since
m_(h-k)>=R(3/2)^k(1-1/R) and
sum_(k>=1)(4/9)^k=4/5, the ratio to a(h,u) is at most

\[
\frac{36}{25}\frac{2^{-h}}{(1-1/(2^h u))^2}
\le\frac{288}{1225}<\frac25.
\]

For h=2 with the last term present, u>=5 gives the same expression
bounded by 144/361<2/5. With that term absent, only m_1=6u-1
contributes and the ratio is at most 6/125. Therefore

\[
La_A\le\frac7{10}a_A+\frac25(a_B+a_D).
\tag{6}
\]

An incoming B reassignment at (h,u) can only come from (h+1,u).
There is no such reassignment into B. Its mass on A is at most a_A/2;
on D it is exactly a_D/2. Put

\[
f=a_A+\tfrac12 a_B,\qquad K=\mathbf1_E M,\qquad C=\mathbf1_D M.
\]

Combining the two bounds yields

\[
Kf\le\frac{19}{20}f,\qquad Cf\le\frac{13}{20}a_D.
\tag{7}
\]

These are bounds for the auxiliary reassignment, not for Q evolution.

## Summing the source correction

Set f_k=K^k a_E. Since a_E<=2f, positivity gives
f_k<=2(19/20)^k f. Define

\[
b_D=a_D+\sum_{k\ge0}Cf_k,\qquad
H=\sum_{k\ge0}\sum_{x\in E} f_k(x)h_x.
\tag{8}
\]

Both series converge in ell1. Equations (7) and (8) give

\[
a_D\le b_D\le
\left(1+2\frac{13}{20}\sum_{k\ge0}(19/20)^k\right)a_D
=27a_D,
\qquad \|H\|_1\le120\|f\|_1.
\tag{9}
\]

Sum (3), (4), and the A identities with coefficients f_k(x).
Since Mf_k=f_(k+1)+Cf_k, the sum telescopes in ell1 to

\[
a-b_D=(I-L)H.
\tag{10}
\]

Consequently, at every N>=1,

\[
w_N(a)-w_N(b_D)=H-L^NH,
\qquad
\|w_N(a)-w_N(b_D)\|_2\le2\|H\|_1\le240\|f\|_1.
\tag{11}
\]

Here ||g||_2<=||g||_1 and L is an ell1 contraction. Finally
a_D<=a and b_D<=27a_D, so positivity and (11) prove the asserted
two-sided norm comparison. This identity includes unequal-time mergers
and every positive collision term; it does not replace occupation energy
by a sum of independent atom energies.

## Integrality, controls, and scope

Every original source has a finite exact-merger chain to D or to o.
A nonterminating source cannot be sent to o by such a chain, and its
positive mass is retained in b_D. The signed H pays the finite prefix
differences; the remaining source is positive. Neither a density nor a
formal rational orbit replaces an integer source.

The merger uses literal 3x+1 arithmetic. For the complete-burst map P,
P(63)=P^2(31)=91. The corresponding two values for 3x-1 are 47 and 17;
for 5x+1 they are 79 and 49. Those controls do not satisfy this merger.
Their cycles keep positive occupation mass. No conclusion about the
core energy of either control, or of the 3x+1 map itself, follows from
the source reduction alone.
