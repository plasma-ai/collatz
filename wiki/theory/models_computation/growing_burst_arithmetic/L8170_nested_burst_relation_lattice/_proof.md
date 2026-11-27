---
name: theory/models_computation/growing_burst_arithmetic/L8170_nested_burst_relation_lattice/_proof
desc: "The integral relation lattice of nested bursts; complete author proof and scope."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T16:31:59Z
---

# theory/models_computation/growing_burst_arithmetic/L8170_nested_burst_relation_lattice/_proof


## Coordinates and exact conductors

Use the shortcut map T(n)=(3n+1)/2 at odd n and T(n)=n/2 at even n.
At successive odd burst endpoints write

\[
n_i+1=2^{k_i}v_i,\qquad
 e_i=v_2(3^{k_i}v_i-1),\qquad
 n_{i+1}=(3^{k_i}v_i-1)/2^{e_i}.
\]

Here k_i,e_i>=1 and v_i is positive odd. Rearrangement gives

\[
2^{e_i+k_{i+1}}v_{i+1}=3^{k_i}v_i+h_i,
\qquad h_i=2^{e_i}-1. \tag{1}
\]

For r>=2 set

\[
\begin{aligned}
N&=\sum_{i=0}^{r-2}k_i,&
D&=\sum_{i=1}^{r-1}k_i+\sum_{i=0}^{r-2}e_i,\\
a_h&=\sum_{i=1}^{h}k_i+\sum_{i=0}^{h-1}e_i,&
b_j&=\sum_{i=j+1}^{r-2}k_i,\\
X&=3^Nv_0,& U_j&=h_j2^{a_j}3^{b_j}.
\end{aligned} \tag{2}
\]

Empty sums are zero. Iterating (1) gives, with b_{-1}=N,

\[
\Sigma_h=X+\sum_{j<h}U_j=2^{a_h}3^{b_{h-1}}v_h
\quad(0\le h\le r-1),\qquad
\Sigma_{r-1}=2^Dv_{r-1}. \tag{3}
\]

In particular every intermediate 2-adic valuation is exact, not just a
congruence of the final sum. All coordinates are positive integers.
For z_r=(X,U_0,...,U_{r-2}), forgetting its newest coordinate gives

\[
\pi(z_{r+1})=3^{k_{r-1}}z_r. \tag{4}
\]

## A complete rational relation flag

The anchor and adjacent relations are

\[
-h_0X+3^{k_0}v_0U_0=0, \tag{5}
\]

\[
-h_{j+1}2^{e_j+k_{j+1}}U_j+
 h_j3^{k_{j+1}}U_{j+1}=0\quad(0\le j\le r-3). \tag{6}
\]

Their r-1 successive rightmost pivots are nonzero and in distinct columns.
They therefore have rank r-1 and common kernel exactly Q z_r. Each old row
persists by zero extension. If k_i<=K and e_i<=E, the coefficients in (6)
are at most (2^E-1) max(2^{E+K},3^K). The coefficients in (5) are fixed by
n_0. This is an automatic compatible flag, not a claim that a particular
Subspace Theorem cover must select these rows.

## Cofactors and the integral index

Let R be the matrix of (5)--(6), rho_i the positive gcd of row i,
and B the matrix after dividing each row by rho_i. Put

\[
g=\gcd(X,U_0,\ldots,U_{r-2}),\qquad
\tau=\prod_{j=0}^{r-3}h_j.
\]

The signed maximal cofactors satisfy

\[
(-1)^\ell\det B_{\widehat\ell}
 =\frac{\tau}{\prod_i\rho_i}(z_r)_\ell. \tag{7}
\]

For ell=0, the minor is triangular with positive diagonal
3^{k_0}v_0,h_0 3^{k_1},...,h_{r-3}3^{k_{r-2}}, divided by the row gcds.
This gives (7) at zero. The cofactor vector lies in the one-dimensional
kernel of B, so all its other entries have the stated ratios as well.

For completeness, write w=z_r/g primitive. Integer Bezout operations
produce a unimodular V with Vw=e_0. Right multiplication of B by V^{-1}
identifies the ambient relation lattice with vectors whose first coordinate
is zero. The remaining square block has determinant whose absolute value is
the index of the transformed row lattice. Transforming its cofactors back
shows that their gcd is this same index. Formula (7) therefore gives

\[
[\,z_r^\perp\cap\mathbb Z^r:\operatorname{row}_{\mathbb Z}(B)\,]
 =\frac{\tau g}{\prod_i\rho_i}. \tag{8}
\]

This includes common factors at every prime.

## Exact saturation for tails one and two

Suppose e_0,...,e_{r-2} belong to {1,2}; the final e_{r-1} is irrelevant.
Set t_j=e_j-1, so h_j=3^{t_j}. Direct gcd computation gives

\[
\rho_0=3^{t_0},\qquad \rho_{j+1}=3^{t_{j+1}},
\qquad g=3^{t_{r-2}}. \tag{9}
\]

Indeed k_i>=1 makes every necessary exponent nonnegative. X is odd;
U_{r-2} is a power of two times 3^{t_{r-2}}. If t_{r-2}=1 all preceding
coordinates contain a factor of three; if it is zero the last offset is a
three-unit. These facts determine the whole gcd. Substitution in (8) gives
I=1. The primitive rows are

\[
(-1,3^{k_0-t_0}v_0,0,\ldots),\qquad
(\ldots,-2^{e_j+k_{j+1}},3^{k_{j+1}+t_j-t_{j+1}},\ldots). \tag{10}
\]

The first and last maximal minors are respectively
3^{N-t_{r-2}}v_0 and, up to sign, 2^{a_{r-2}}. They are coprime, which
also proves saturation directly. Thus every integral relation is an
integral combination of these local rows, and the primitive line height is
at least 3^{N-t_{r-2}}v_0. Saturation needs no bound on k_i; bounded
coefficients in (10) additionally need bounded k_i.

## Integrality limit and controls

Equations (2), (4)--(6) make sense for arbitrary positive labels and an odd
anchor. They do not impose (3)'s exact valuations. For example fix v_0=1,
k_i=2+(s_2(i) mod 2), where s_2 counts binary digits equal to one, and e_i=1.
This nonperiodic formal family is saturated and all its row coefficients
are at most 27, including the anchor 9. It has n_0=3. Already its first
prefix has v_2(9+1)=1, whereas e_0+k_1=4 is required. Its actual first
even tail is 3. This refutes realization from the flag alone, not a theorem
that also retains every conductor.

The digit-parity sequence is not eventually periodic: if p were an
eventual period, the digits of 2^j-p have parity j-s_2(p-1) for large j,
whereas the digits of 2^j have parity one. Equality for all large j is
impossible. Every finite prefix nevertheless has a positive parity-cylinder
realizer; these realizers need not be one fixed integer.

For native (qn+c)/2 at odd n use m=(q-2)n+c. Odd steps send m to qm/2
and even steps to (m+c)/2. Then (1) has q in place of 3 and c h_i in
place of h_i. The same relation construction exists on positive 3x-1
cycles through 5 and 17 and 5x+1 cycles through 13 and 17. Hence a bounded
flag or an index alone is not a divergence discriminator. No claim about
an infinite 5x+1 trajectory is used.
