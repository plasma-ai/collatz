---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/hankel_certificate
title: A weighted finite-state certificate for the common scalar
desc: |
  Two Hankel blocks give a conditional scalar certificate without a
  conditioning price. A complete binary contact-line family refutes
  its unweighted version at the coupled scales. Dyadic weighting
  passes on that family; the arbitrary-word implication remains open.
tags: []
sources: []
created: 2026-10-21T20:32:53Z
updated: 2026-10-21T20:32:53Z
---

# A weighted finite-state certificate for the common scalar

***

This is author-recorded mathematics by Plasma AI. It serves the
proportional-denominator-degree branch of the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/_index|binary supplier]].
The certificate below is sufficient; its hypotheses are not proved for
arbitrary binary words. The counterfamily refutes the unweighted
certificate, not the scalar supplier. In that family the entire contact
lattice has a bounded comparison, at every height.

## 1. The finite-state certificate

Let P,Q be coprime integer polynomials, Q(0)!=0, s=deg Q>=1,
p=max(deg P,s), and let C be their joint coefficient height.
Suppose the Taylor coefficients f_i of F=P/Q agree through i=m-1
with c_0=1, c_(i+1)/c_i in {1,2}. Set

```text
t=max(0,deg P-s+1), N=m-t-2s+1,
K_(i,j)=c_(t+i+j), K_N_(i,j)=c_(t+N+i+j),
0<=i,j<s, U=K^(-1)K_N.
```

Assume N>=1. Both matrices use only the given contact: the last
index in K_N is m-1. The matrix K is invertible. For any
invertible real matrix W, a certificate

```text
||W U W^(-1)||_F <= beta^N,  0<beta<4                 (1)
```

implies, for every 0<q<1/4,

```text
|P(q)/Q(q)| <= (4C/3)(1-beta/4)^(-s).                (2)
```

Here ||.||_F is the Frobenius norm. In particular Q(q)!=0.
No bound on the condition number of W is required in this assertion.

To prove invertibility, discard the first t coefficients of F. The
resulting rational series has numerator degree below s, is coprime
to Q, and has the same denominator. A null vector of its first
s-by-s Hankel block would give a nonzero polynomial A of degree
below s with

```text
sum_(j<s) A_j f_(t+i+j)=0,  0<=i<s.
```

These s zero terms propagate by the order-s recurrence of Q. They
would make the tail series have a denominator of degree below s,
contradicting coprimality. This also proves that the characteristic
polynomial of the shift on the s-dimensional state space is

```text
chi(X)=X^s Q(1/X)/Q(0).
```

In the Krylov basis given by K, the N-step shift is U. Equivalently,
column j of U consists of the coefficients of
X^(N+j) modulo chi, in increasing order. Every root lambda of chi
therefore satisfies

```text
|lambda|^N <= ||W U W^(-1)||_2 <= ||W U W^(-1)||_F.
```

It follows that |lambda|<=beta. The factorization
Q(q)=Q(0) product_(i=1)^s(1-lambda_i q), with multiplicities,
gives |Q(q)|>=(1-beta/4)^s, since |Q(0)|>=1.
Also |P(q)|<=C/(1-q)<4C/3. This proves (2).

The useful fixed choice is W=diag(1,2,...,2^(s-1)). This is
the Krylov basis with its j-th vector divided by 2^j.
It is an analytic change of coordinates. It neither changes a
contact row nor creates an integer row requiring a price.

## 2. Return to the original paid literal

In the [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/cheap_core|complete-core reduction]],
P,Q can be chosen with C=2^o(Md), primitive contact m,
v=M-m, p+v<=3M/8+o(M), and p<=3m/8+o(m).
The individual integer row z^v(P,Q) has degree at most L,
full contact M and height C<=H eventually. It belongs to S_H
and hence to every certified complete prefix containing S_H.
These are the stated author-standing inputs of that reduction.

The matrix construction applies eventually when s>=1, since
t+2s<=p+s+1<=2p+1<m+1. If (1), for one fixed beta<4,
holds on a cofinal set of these common-model windows, (2) gives

```text
log_2 |F(q)| <= log_2(4C/3)+s log_2(1/(1-beta/4))=o(k),
|rho|=|H_M(q)-F(q)| <= 2+2^o(k).
```

Here k=2^n, d=n+6, M=ceil(16k/d), s=O(M), and
q=2^(floor(log_2(3^d))-2)/3^d. Thus the exact growth
|y_k|>=c_nu 2^E_k, E_k>=k, makes

```text
y_k q^v Q(q)+(1-u)q^v P(q)
  =q^v Q(q)[y_k+(1-u)F(q)] != 0,
u=2^d/3^d,
```

eventually on that same cofinal set. There is no loss of contact
in this use: the row is z^v(P,Q). Its integer weights remain
W_j=c_(L+1-j)(z^v Q)_j; the reverse lift costs at most
2^(L+1), as in the complete-core proof. A nonzero literal on
this row selects an original paid generator in its spanning
list. The original generator retains its own degree, height,
contact and aM literal valuation. A state-coordinate norm is
not transferred to that generator.

More generally beta may vary if beta q<1 and
log_2 C+s log_2(1/(1-beta q)) is bounded by theta k+O(1)
on the chosen cofinal set, for some theta<1. This is another
form of the same sufficient scalar estimate, not an automatic
bound. The case s=0 already has the elementary height bound.

## 3. A complete-span counterfamily and its repair

The [[theory/g1_tower/L942_binary_hankel_weighting/_index|complete binary family in L942]]
refutes automatic use of (1) with W=I, even on the entire
contact lattice and at every sufficiently late coupled window of
one infinite binary word. Its primitive model has degree s=15h,
contact M=42h+u, 0<=u<=41, and height at most
9 times 2^[15(h-1)]. Every degree-L contact row is a polynomial
multiple of the model whenever s+L<M. The strict asymptotic
slack M/56+O(1) keeps this true under every nonnegative
o(M) enlargement of L=floor(5M/8). The original H pays the
whole saturated basis, so no larger height or different prefix
can repair the unweighted test in this family.

Here N=M-2s+1. The proof exhibits an entry of U of magnitude
2^[25(h-1)]>4^N for h>27+2u. Yet for
W=diag(1,2,...,2^(s-1)) it proves

```text
||W U W^(-1)||_F^2 <=225h 4^N<=9^N.
```

Thus (1) passes with beta=3. Separately, the exact common
comparison lies in (1,2) at every q in (1/8,1/4).
The rational model eventually ceases to have binary transitions;
its coefficient bound still proves that comparison estimate.
The theorem therefore does not assume an infinite binary
continuation of each finite model.

## 4. Failure analysis and remaining implication

The failed step tried to infer a spectral bound from the ordinary
norm of a finite shift in its raw Krylov basis. That norm measures
large coordinate changes between binary coefficients of different
sizes. L942 gives that failure despite all characteristic roots having
modulus 2^[(h-1)/h]<2. Increasing the affordable height or
selecting another contact row cannot repair the test: its proof already
describes the full lattice. The tested successor is the weighted
certificate in Section 3, followed by the original paid-row scalar bound.

The same weighted test passes on the three retained complete
collinear controls and rejects both retained lower-cap pole
models. Those finite checks do not prove it in the remaining
arbitrary binary branch. The missing implication is a weighted
bound such as (1), or the weaker value condition in Section 2,
for a sufficient cofinal set of primitive cheap models of degree
at most 3m/8+o(m). Neither finite binary contact, entrywise
decay of 2^(-i)c_i, nor a bounded sample supplies that implication.
The formally rank-two/evaluated-line branch is separate and
still needs a scalar estimate or a fully priced innovation.

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/evidence/_index|evidence contract]]
retains the family parameters, exact matrix identities, complete-span
certificates, negative boundaries and same-row literal checks.
The unbounded counterfamily is proved in L942, not inferred
from a finite census. No resolution of the universal
supplier or L527 is asserted.
