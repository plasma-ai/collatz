---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/additive_rotation_support/marker_transport
title: Collision transport and the cost of retaining every carry
desc: |
  A weighted cyclic shift transports subset collisions through an
  explicit hierarchy of cardinality markers. Its rank is determined
  by a polynomial gcd and is full in coprime cells. Exact positive
  rational controls have full rank but very small marked support,
  refuting the rank-to-growth step without refuting integral cycles.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-11-25T14:43:37Z
---

# Collision transport and the cost of retaining every carry

**Standing.** Author-recorded proofs and exact controls by Plasma AI.
This tests the inverse step of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/additive_rotation_support/_index|subset-support
argument]]. It supplies no original-integral-cycle exclusion.

## The exact transport

Use the word, original numerator vector \(r\), and signed conductor
\(\Delta=2^A-3^K\) from that argument. For a column vector
\(z\in\mathbb Q^K\), define
\[
 (Hz)_{i+1}=2^{e_i}z_i,\qquad
 \alpha_t(z)={\bf1}^{\mathsf T}H^t z.
\]
Thus \(H^K=2^A I\) and, by the exact branch equation,
\[
 r^{\mathsf T}H=3r^{\mathsf T}+\Delta{\bf1}^{\mathsf T}.
\]
Iteration gives
\[
 r^{\mathsf T}H^n z
   =3^n r^{\mathsf T}z
      +\Delta\sum_{t=0}^{n-1}3^{n-1-t}\alpha_t(z).         \tag{1}
\]
For \(a=r/g\) the same formula has forcing \(q=\Delta/g\).
In particular it retains the exact unit forcing on the target.

A difference of equal-cardinality subset indicators has
\(z_i\in\{-1,0,1\}\), \(r^{\mathsf T}z=0\), and
\(\alpha_0(z)=0\). Equation (1) makes \(Hz\) a numerator
collision, but it need not have zero cardinality. To preserve both
properties through \(H^n z\) one needs
\[
               \alpha_0(z)=\cdots=\alpha_n(z)=0.           \tag{2}
\]
Conversely, preservation of both properties through those steps
implies these equalities. The weighted cardinalities cannot be
replaced by the original unweighted one.

The small word \(w=(1,1,1,3,1,3)\), with \(\Delta=295\),
gives the exact initial collision
\(z=(1,1,-1,1,-1,-1)\). The first transports are
\[
 Hz=(-8,2,2,-2,8,-2),\qquad
 H^2z=(-16,-16,4,4,-16,16).
\]
Here
\[
 \alpha_0=\alpha_1=0,\quad \alpha_2=-24,\quad
 r^{\mathsf T}Hz=r^{\mathsf T}H^2z=0,
 \quad r^{\mathsf T}H^3z=-24\Delta=-7080.
\]
Dividing \(Hz\) by its common power of two gives
\((-4,1,1,-1,4,-1)\), whose coefficient mass is 12, twice
the initial 6. Neither Boolean support nor strict coefficient-mass
decrease survives this natural normalization. The equality is an
actual relation of the original numerators, not a synthetic array.

## Exactly how many markers the transport retains

Let
\[
 \mathcal O_w=\begin{pmatrix}
       {\bf1}^{\mathsf T}\\
       {\bf1}^{\mathsf T}H\\
       \vdots\\
       {\bf1}^{\mathsf T}H^{K-1}
     \end{pmatrix},\quad
 f(T)=T^K-2^A,\quad
 B_w(T)=\sum_{j=0}^{K-1}2^{E_j}T^{K-1-j}.
\]
Its \((t,i)\) entry is \(2^{e_i+\cdots+e_{i+t-1}}\),
with entry one at \(t=0\). The persistent collision space is
\(W=\ker\mathcal O_w\), and
\[
 \boxed{\dim_{\mathbb Q}W=\deg\gcd_{\mathbb Q[T]}(f,B_w),\qquad
 \operatorname{rank}\mathcal O_w=K-\deg\gcd(f,B_w).}       \tag{3}
\]

To prove this, work over a splitting field of \(f\). Its roots
are distinct and nonzero. For a root \(\lambda\), the column
\[
 v(\lambda)_j=2^{E_j}\lambda^{-j}
\]
is an eigenvector of \(H\) with eigenvalue \(\lambda\),
including the cyclic endpoint because \(\lambda^K=2^A\).
These \(K\) eigenvectors form a basis. Their first marker is
\[
 {\bf1}^{\mathsf T}v(\lambda)=\lambda^{-(K-1)}B_w(\lambda).
\]
The remaining markers multiply this value by successive powers
of \(\lambda\). The Vandermonde matrix on the distinct roots
is nonsingular. Thus precisely the common roots of \(f,B_w\)
contribute to the kernel. Rank is unchanged by field extension,
which proves (3).

If \(\gcd(K,A)=1\), then \(f\) is irreducible over
\(\mathbb Q\). Indeed choose integers \(u,v\) with
\(Au+Kv=1\). For any root \(\lambda\) of \(f\), the
element \(\theta=\lambda^u2^v\) satisfies \(\theta^K=2\).
The polynomial \(T^K-2\) is irreducible by the Eisenstein
argument at 2: in a nontrivial monic integer factorization,
reduction modulo 2 makes both constant terms even, contradicting
their product \(-2\). Gauss's lemma gives the rational conclusion.
Consequently \([\mathbb Q(\lambda):\mathbb Q]\ge K\),
so it equals \(K\). Since \(B_w\) has degree \(K-1\),
\[
                 \gcd(K,A)=1\quad\Longrightarrow\quad W=0. \tag{4}
\]
Thus a nonzero collision in a coprime cell cannot persist through
all markers. This is a qualitative conclusion, not a bound on the
number of ordinary or cardinality-marked subset sums.

The exact linear costs are visible: \(H\) has dimension \(K\),
\(\mathcal O_w\) has \(K^2\) entries, and its largest marker
exponent is \(A-\min_i e_i<A\). No fixed-rank or fixed-height
export has been constructed. In fact the original numerator is
already recovered by the markers:
\[
                  r^{\mathsf T}
                   =\sum_{t=0}^{K-1}3^{K-1-t}
                        {\bf1}^{\mathsf T}H^t.            \tag{5}
\]
This follows either from its defining sum or from (1) at \(n=K\).

## Full rank does not control the projection fibers

When (4) holds, the lifted subset map
\(\epsilon\mapsto\mathcal O_w\epsilon\) is injective, so
it has \(2^K\) values. By (5), its projection to
\((\sum_i\epsilon_i,\sum_i\epsilon_i r_i)\) is the marked
support counted by \(C_*\). A lower bound on the lifted count
gives a lower bound on \(C_*\) only after bounding these fibers.

Two retained controls demonstrate the gap. Each is a primitive
positive rational orbit \(x_i=a_i/q\), with distinct positive odd
integers \(a_i\) satisfying
\[
                      2^{e_i}a_{i+1}=3a_i+q.              \tag{6}
\]
The full exponent words, initial integers and exact expected
quantities are retained in
`evidence/assets/transport_controls.json`. The evidence reconstructs
every state, checks every valuation and the first return, and computes
the original \(\rho,\Delta,g\); it does not treat a reported orbit
as evidence.

For the first control,
\[
 K=26,\quad A=43,\quad q=23,\quad
 \min a_i=41,\quad \max a_i=1651,\quad \sum_i a_i=10508.
\]
Direct integer bitset computation gives
\[
             C=10137,\qquad C_*=53980<(8/5)^{26}.
\]
Since \(\gcd(26,43)=1\), all 26 transport markers are independent.
Even the minimum rational state exceeds one. This refutes a
rank-to-growth implication at this length, but by itself would not
decide a larger-length threshold.

The second control lies beyond both conditional consumer thresholds:
\[
 \begin{split}
 K&=6687,\qquad A=13210,\qquad q=373019,\\
 \min a_i&=265,\qquad \max a_i=1020269263,\\
 \sum_i a_i&=29430087755.
 \end{split}
\]
Here \(\gcd(K,A)=1\), so its transport rank is 6687 and
\(W=0\). Integer spacing alone gives the rigorous capacity
\[
 C_*\le(K+1)(1+\sum_i a_i)
      =196828426912128<2^{48}<(8/5)^{6687}.                 \tag{7}
\]
No enumeration of its subsets or construction of its dense marker
matrix is needed. Its minimum rational state is \(265/373019<1\);
it is not a counterexample to any hypothesis requiring integer states.
At least one projection fiber has more than \(2^{6687-48}\)
subsets, despite the absence of persistent linear collisions.

With the word rotated to that minimum, \(q\rho=265\Delta\),
and \(\gcd(265,q)=1\). Thus
\[
       g=\gcd(\Delta,\rho)=\Delta/373019>2^{A-20}.        \tag{8}
\]
The inequality follows from \(\Delta>2^{A-1}\) and
\(373019<2^{19}\), both checked exactly. This is almost the
entire original conductor, in a **coprime** cell with no vanishing
polynomial component. In particular it exceeds \(2^{7A/8+1}\).
The combined sketch's proved fixed-margin consumer therefore rules
out a relation with \(0<|Av+Ku|\le3AK/4\) modulo this original
\(g\), for either sign. Full-rank transport is not such an extractor.
The absence of that relation does not separate this control from the
integral domain: by the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/integral_lattice/relation_margin|relation-margin
page]], no word of \(\Omega\) has it modulo its own conductor either,
exactly below \(A=2048\) and on qualified L328 beyond.

Both controls have \(q>1\) and hence lie outside \(\Omega\).
They do not refute a theorem with exact \(q=1\), nor an eventual
growth theorem restricted by additional hypotheses. The second does
refute the proposed word-level rank-to-growth implication in the
specified \(K\ge4096\) consumer range. There is no claim of an
unbounded family of full-rank controls from these two examples.

## Post-mortem and what a repair would have to do

The attack tried to turn many subset collisions into a persistent
lower-rank structure by transporting them with the carry retained.
The exact calculation gives a different conclusion: a collision can
leave the marked kernel while many other collisions remain, and
adjoining every marker can make the lifted cube injective without
making its two-coordinate projection large. The small example also
refutes the natural strict coefficient-mass descent.

Repeating the same transport, using irreducibility of the cell, or
declaring the lifted cube dissociated cannot repair the missing count.
A different attempt would need a quantitative bound on the fibers in
(5), or on accumulated overlaps, exploiting exact unit integrality
before projection. It must distinguish (6) with \(q=1\) from the
retained rational controls and charge every coefficient and marker.
No such inequality is proved here. The support-growth route therefore
retains its conditional consumer but has no completed inverse branch;
neither the rational controls nor the failed rank implication is added
to the combined sketch's integral exclusions.
