---
name: research/g0_cycles/dyadic_hole_lifting/actual_transport/conventions
desc: "Literal mixed-block sources, actual canonical normalization and endpoint cancellation identities."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T22:35:31Z
---

# research/g0_cycles/dyadic_hole_lifting/actual_transport/conventions

***


All results here concern a specified family of closed rational sources. They
do not assert ordinary positive-integer coverage. Write
\(\alpha=\log_2 3\). Let \(E/K>\alpha\) run through upper continued-fraction
convergents, let \(\ell\in\{1,2,3,4\}\) be congruent to \(K\) modulo four,
and put \(M=(K-\ell)/4\) and \(k_0=E-6M-(\ell-1)\).
Independently at every block choose 1111 with probability 1/2 and each
of 3111, 1311, 1131, 1113 with probability 1/8. If J blocks are 1111,
append \(\ell-1\) ones and the closing exponent \(k=k_0+2J\).
This probability law is BOD. All draws have exactly K letters and sum E.

For the exponent word \(e_0,\ldots,e_{K-1}\), put
\(S_i=\sum_{j<i}e_j\) and \(D=2^E-3^K>0\). The states are

\[
 x_0=\frac{\sum_{j=0}^{K-1}3^{K-1-j}2^{S_j}}{D},\qquad
 x_{i+1}=\frac{3x_i+1}{2^{e_i}}.
\]

The affine composition proves \(x_K=x_0\). Rotating this numerator formula
shows that every \(Dx_i\) is a positive odd integer and D is prime to six.
Thus every edge has its literal dyadic valuation. These are the vertices
of one closed rational orbit, not independently chosen words or states.
Indices between 0 and K-1 are never advanced across the closing edge
unless explicitly stated. We do not use primitive period in the arguments.

For \(y\ne0\), define
\(N(y)=|y|2^{-v_2(y)}3^{-v_3(y)}\). A signed 2,3-unit is
\(\pm2^a3^b\), with a,b integers; multiplication by one leaves N unchanged.
For an integer-coefficient form T in the source states set

\[
 s=v_2(DT),\quad t=v_3(DT),\quad
 u=\operatorname{sign}(T)2^{-s}3^{-t},\qquad N(T)=uT.
\]

Only nonzero forms are normalized. A strict original member has N(T)<1.
A distinct close gap has \(0<|N(T_1)-N(T_2)|<2\).
Every pair and canonical triangle has zero coefficient sum, so its raw
numerator DT is even and its actual binary content s is at least one.
Every normalized numerator over D is odd and prime to three. Therefore
for a close gap Z, DZ is an even nonzero integer and N(Z)<1.

## Backward alignment

Write a_(K-1)=-1/3 and a_i=(2^e_i*a_(i+1)-1)/3 for every i<K-1,
including i=0. Then

    x_i = (2^k*x0/3)/mu_(i,K-1) + a_i,
    mu_(i,j)=3^(j-i)/2^(S_j-S_i).

For T=sum c_i*x_i, its backward constant is beta=sum c_i*a_i.
The form is aligned exactly when beta=0. This is not the vanishing of
its forward slope. Induction gives v3(a_i)=-(K-i), so all a_i are
distinct and every ordinary pair is nonaligned, including pairs through
row zero. A normalizer is never conditioned on when using the source law;
its actual value remains part of the realization event.

## Original canonical presentations

Let \(h_i=\lfloor\log_2 x_i\rfloor\). For three labels choose any
H at least their maximum height and set \(l_i=2^{H-h_i}\). Order the labels
by their placed values \(l_i x_i\), breaking ties by their labels. In that
order the raw vector is \((l_j-l_k,l_k-l_i,l_i-l_j)\). Divide by its actual
positive gcd. If all three weights agree use the ordered fallback (1,-2,1).
Remove zero coefficients only after this operation. A two-active presentation
is a primitive ordinary pair. All orderings, inactive labels and fallback
cases remain in the stated families. Temporal reordering of a genuine
three-height form changes its orientation only; absorb that sign into u.

Ordinary pairs \(x_j-x_i\) are original members. The larger supplier also
allows bounded triangle-plus-pair combinations with the actual combined gcd;
the results here need only the fact that an ordinary pair is original.
They do not add arbitrary localized-ring combinations to that family.

## Uniform geometry used in the proofs

Every nonclosing interval of length n and exponent sum F satisfies

\[
 n\le F\le n+2\lfloor(n+6)/4\rfloor\le3n/2+3,
 \qquad F\equiv n\pmod2. \tag{DENS}
\]

Indeed, at most \(\lfloor(n+6)/4\rfloor\) intersected full blocks can
contribute a letter 3. The terminal ones only improve this bound.
If \(P=3^n/2^F\), the interval map is \(P(x+a)\), where
\(0\le a\le64\): expand its constant as
\(\sum_{j<n}2^{F_j}/3^{j+1}\), apply DENS to each prefix and sum
\((8/3)\sum_{j\ge0}(2^{3/2}/3)^j<64\).
Consequently, as the source minimum tends to infinity,

\[
 |n\alpha-F-(h_{i+n}-h_i)|<101/100. \tag{HW}
\]

This holds uniformly over all nonclosing intervals. No irrationality measure
or unproved approximation theorem is used. With \(\rho=3^K/2^E\), the
rotated numerator's first term gives
\(x_i\ge\rho/[3(1-\rho)]\ge1/[16(1-\rho)]\) eventually.
The convergent inequality \(0<E/K-\alpha<1/K^2\) gives
\(1-\rho<1/K\). Thus the source minimum tends to infinity and the deterministic
lower height \(H_0=\lfloor\log_2(1/[16(1-\rho)])\rfloor\) is at least
\(\log_2 K-O(1)\). Because D is a positive integer and E=O(K), the cyclic
numerator bounds also give every height, and H0, at most O(K).
Finally \(k\ge k_0=(\alpha-3/2)K+O(1)\).

For a fixed C, take the initial and terminal label sets to have radius
\(L=\lceil C\log(K+2)\rceil\). The closing relation
\(x_{K-1}=(2^k x_0-1)/3\) and the O(L) local height changes show that
every terminal height exceeds every initial height by k-O(L).

## Complete lower-barycenter cancellation

A genuine lower/lower (L/L) presentation has initial labels a<b and a
terminal label c, with distinct initial heights. Set

\[
 d=h_b-h_a\ne0,\quad X=h_c-h_b,\quad
 X_0=h_c-\max(h_a,h_b),\quad
 g=2^{\gcd(X_0,|d|)}-1,\quad A=2^{X+d}-2^X.
\]

In temporal orientation its exact raw identity is

\[
 gT=A(x_c-z)+W,\quad W=x_b-x_a,\quad
 z=\frac{2^d x_b-x_a}{2^d-1}.
\]

For two presentations orient c<=c', put \(T_w(x)=Px+C_w\) for the
literal word from c to c', and write U=u/g and U'=u'/g'. Complete
positive-degree closing-coefficient cancellation is the two identities

\[
 z'=T_w(z)\quad\hbox{as affine functions of }x_0,\qquad
 UA=PU'A'. \tag{BT,AMP}
\]

They retain the full intercepts, actual primitive divisors and actual signed
normalizers. Indeed use the formal variable Q=2^k and solve backwards:
\(x_c=v_cQx_0+a_c\). Every initial state is affine in x0; with the realized
height offsets fixed, A is proportional to 2^k. Cancellation of the
quadratic Q^2*x0 term gives AMP, and the remaining coefficient of Q gives
the affine identity BT. Conversely these identities cancel those terms.
The exact remaining gap is \(Z=UW-U'W'\). The affine identity BT is
stronger than equality at one numerical source value.

## Integral boundary and controls

For one positive integer orbit, integer forms have integer N(T)>=1, and
their distinct normalized values are odd integers separated by at least two.
An original strict-or-close supplier on every nontrivial integral full return
would contradict this fact. Proving the rational BOD statements does not
supply that integer theorem. The annular conjugacy and full-return sketch
are retained in [[research/g0_cycles/dyadic_hole_lifting/_index|the dyadic-hole argument]].

The controls are the native 3x-1 cycles through 5 and 17 and 5x+1 cycles
through 13 and 17. For \((qx+c)/2\), the fixed point is
\(-c/(q-2)\); the shifted comparison is x-1 for 3x-1 and x+1/3 for 5x+1.
The generic affine identities keep these shifts. The exclusion and probability
steps use the specific 3x+1 constants and BOD growth and law; none excludes
those native cycles. All four are rebuilt in the evidence.
