---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/reciprocal_correction
title: The price of fixing a numerator prefix
desc: |
  A fixed low numerator jet can miss the entire affordable span.
  The conductor family gives the exact contiguous-jet threshold.
  Two sparse exceptions also repair it cheaply; uniform free
  short-span selection remains unproved.
tags: []
sources: []
created: 2026-10-21T10:19:15Z
updated: 2026-10-21T10:19:15Z
---

# The price of fixing a numerator prefix

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/reciprocal_correction/evidence/_index|evidence/]]: Complete words and rows for a fixed-jet comparison and a free
short-span certificate, with the formula-defined actual-scale
repair and the checker runtime closure.

***

This author-recorded argument by Plasma AI tests a construction for
[reciprocal numerator selection](../reciprocal_selection/_index.md).
That construction seeks a numerator in C_7 inside the span S_H of
all affordable integer contact pairs. Fixing many low coefficients
to those of the positive seed P=1 is a stronger sufficient route.
It can fail throughout S_H, even though S_H contains inexpensive
positive-prefix numerators.

The failure below is a consequence of the same conductor as
[[theory/g1_tower/L756_renewal_degree_price/_index|L756's
degree-price bound]], not an independent obstruction to relative
escape. The full arbitrary-word supplier remains open.

## The proposed correction

Let M>=64, L=floor(5M/8), r=M-L-1 and J=L-r.
For a binary word c_0=1, c_(i+1)/c_i in {1,2}, put
H_M=sum_(i<M)c_i z^i and G=1/H_M mod z^M.
A contact pair has degrees at most L and QH_M-P=0 mod z^M.
The prefix cone C_7 consists of polynomials P for which
U_(-1)=0, U_j=7U_(j-1)+P_j>=0 for 0<=j<=L.

One tempting construction fixes

```text
P=P_0 mod z^(J+1), P_0>0,                       (1)
```

and corrects only the last r numerator coefficients. Contact then
becomes r linear equations for those r unknowns, through
Q=(PG)_(<=L). The desired output must have affordable joint
integer height and belong to C_7. Real feasibility of this square
correction system would not pay that price.

## The affordable span excludes the fixed jet

Use the phase-zero period 1^h 0^(h+t), where

```text
h is the largest odd integer at most r/2,
t>=4 is a power of two, t<=h,
p=2h+t<=L-1, m=L-p,
h+1<=m<=2h.                                    (2)
```

Its rational generating function is A/B, with

```text
A=sum_(i=0)^(p-1) 2^min(i,h) z^i,
B=1-2^h z^p.                                   (3)
```

The binary word is the first M-1 transitions of the repeated
period. The polynomials A,B are coprime. L756 proves that every
integer contact pair different from A/B has joint height C
satisfying

```text
log_2 C>(h^2-h)/t-h-2-log_2(p+2),                (4)
```

The bound also applies to the final primitive pair after every
common cancellation, with its degree and contact losses.

At the prescribed scales k=2^n, d=n+6, D=3^d and
M=ceil(16k/d), take the largest power of two t<=M/(64d).
All hypotheses (2) hold eventually. For every fixed c, (4)
exceeds log_2(D^(M/4)exp(cM)) eventually. Consequently every
integer contact pair at that price shares A/B; the same is true
of its real span S_H. In particular every pair in S_H has

```text
P=A T, Q=B T, deg T<=m.                          (5)
```

Here T may be real. This conclusion uses the arithmetic theorem
before taking the real span, so it does not assume a short basis
of the full contact kernel.

The reciprocal coefficients of A give an exact additional
annihilator of this affordable span. Through degree 2h+1,
the initial coefficients of A agree with the series that doubles
for h steps and then stays constant. Therefore

```text
1/A=(1-2z) sum_(a>=0) [2^h z^(h+1)/(1-z)]^a
       mod z^(2h+2),
[z^j](1/A)=-2^h for h+2<=j<=2h+1.               (6)
```

The identity follows by summing that single-change series as
(1-z-2^h z^(h+1))/[(1-z)(1-2z)]; p>2h+1 ensures that
the next period has not entered any coefficient being used.
Define the linear functional

```text
a(P)=[z^(m+1)](P/A).                            (7)
```

Equation (5) makes a vanish on the numerator projection of S_H.
If P is constant through degree m+1, (2) and (6) instead give
a(P)=-2^h P_0. Hence no nonzero-constant pair in S_H can
have that jet. Since

```text
eta=r-2h in {0,1,2,3},
J-m=p-r=t-eta>=1,                              (8)
```

the proposed fixed jet (1) is excluded. This is a restriction on
the whole canonical affordable span, including real directions
that one might hope to round. It is not just the cost of a
particular basis or of one way to solve the square system.

Keeping (1) except for its last R fixed coefficients still fails
whenever R<p-r. At the actual scales,

```text
p-r>M/(128d)-3.                                (9)
```

Thus shortening the constant jet by only a bounded number of
degrees, or by o(M/d) degrees, cannot make this construction
uniform. This statement concerns a contiguous constant jet with
nonzero constant coefficient. It does not bound the number of
exceptions at arbitrary positions inside that jet. The full
relative selector permits other coefficient profiles and valuations.

## The threshold has an inexpensive positive repair

The maximum constant-jet depth in this affordable span is exactly
m. Indeed, take the integral truncated inverse

```text
T=1-2z+2^h z^(h+1)-2^h sum_(j=h+2)^m z^j,
P=A T, Q=B T.                                  (10)
```

Equations (2) and (6) show that T=(1/A)_(<=m). Thus

```text
P=1 mod z^(m+1), P_(m+1)=2^h,
deg P<=L-1, deg Q=L,
height(P,Q)<=(m+1)2^(2h).                       (11)
```

Contact holds for the entire periodic series, hence through M.
The coefficient bound follows directly from convolution in (10).
It is exp(O(M)), with a uniform constant. Both constant
coefficients are one, so the joint integer content is one.

This numerator belongs to C_7. The prefix coordinates of 1-2z
are positive. For every a>=0, the coefficient of z^a in
(1-z-...-z^b)/(1-7z), for any b>=0, is at least

```text
7^a-sum_(j=1)^a 7^(a-j)=(5*7^a+1)/6>0.
```

This proves prefix positivity for T in (10). Multiplication by
the nonnegative-coefficient polynomial A preserves it for P.

There is also a direct relative estimate on the entire original
interval. For 0<q<=1/4,

```text
T(q)>=1-2q>=1/2, N(T)<=3,
B(q)>1/2, N(B)<2,
Q(q)/N(Q)>1/24>(2q)^M/(1-2q).                  (12)
```

The first inequality uses
1-sum_(j>=1)q^j>=2/3 in the last block of T.
The norm is N(F)=sum_j |F_j|2^(-j), and its submultiplicativity
gives N(Q)<=N(B)N(T). The last inequality holds for M>=64.

The exact common polynomial factor is T, because A and B are
coprime. Its constant term is one, so removal loses no contact.
The resulting pair A,B has height 2^h and relative ratio greater
than 1/4. Neither T nor B vanishes at q in the interval. Entry
into the normalized integer kernel costs at most 2^(L+1), as
in the owning sketch; this keeps the coefficient price exp(O(M)).
Thus every required cancellation and normalization is paid.

The repair proves sharpness of (8) for shortening the contiguous
fixed jet on this family. The period row A,B was already a
successful relative row. This calculation adds no new arbitrary-word
coverage.

## Two sparse exceptions suffice on the same family

The position of the released coefficients matters. Suppose also
h+1<=J<p and p+2<=L, as hold eventually at the prescribed
scales. Use the much shorter multiplier

```text
T_s=(1-z)(1-2z),
P_s=A T_s=1-z-2^h z^(h+1)-2^h z^p+2^(h+1)z^(p+1),
Q_s=B T_s.                                    (13)
```

The identity for P_s is L756's elementary two-run identity.
Within the original fixed jet 1<=j<=J, only positions 1 and
h+1 are nonzero. Thus two suitably placed exceptions suffice on
this family, even though (9) forbids a bounded shortening of
the contiguous jet. A bound on arbitrary exception count cannot
be inferred from (9).

These rows have degrees at most p+2<=L and joint height
at most 3*2^h. The prefix coordinates
of T_s are 1,4,30,210,..., all positive. Multiplication by A
preserves them, so P_s belongs to C_7. For 0<q<=1/4,

```text
T_s(q)>=3/8, N(T_s)=3,
Q_s(q)/N(Q_s)>1/32>(2q)^M/(1-2q).             (14)
```

The norm of T_s follows either from its three coefficients or
from the two alternating-sign factors. The bounds for B in (12)
give (14). The exact common factor is T_s, with constant term
one and no zero in this evaluation interval. Cancelling it yields
the same primitive period pair, with no contact loss. Normalized
integer-kernel entry again costs at most 2^(L+1).

This is a different repair of the fixed-jet failure: preserve
nearly all low coefficients and let a few selected positions move.
It prevents treating the contiguous-jet obstruction as an obstruction
to sparse correction. It still does not give a rule selecting
affordable sparse corrections for arbitrary binary words.

## Free selection and what it still owes

The replacement keeps the numerator coefficients free and works
inside an explicitly supplied short integer span. Given integer
contact pairs R_i=(P_i,Q_i), solve the exact real inequalities

```text
U_j=sum_i alpha_i sum_(a=0)^j 7^(j-a)(P_i)_a>=0,
sum_(j=0)^L U_j=1.                             (15)
```

A solution is a nonzero numerator-C_7 direction in the very span
whose integer generators have been priced. The reciprocal
certificate and [short-span rounding](../short_span_rounding/_index.md)
then give an integer relative row at height at most
6sH 2^(2M+L). Equation (15) does not use a full-basis assumption.
Its infeasibility for a chosen span would say nothing about a
larger canonical affordable span unless their equality were proved.
In particular, (7) is an obstruction to the fixed jet, not a
strict separator of C_7: the same affordable span contains A,
whose coefficients and prefix coordinates are positive.

The [retained exact certificate](evidence/_index.md) supplies 18
integer contact rows for one complete 63-transition word at
M=64,L=40. Their joint height is less than 2^26. A solution
of (15), its complete rational weights, and a rounded relative
row of height less than 2^181 are retained. The successful
direction already uses a single generator; no gain requiring
combination of several individually unsuccessful rows is inferred.
This is a formal finite window, not a prescribed logarithmic scale.

The actual n=13 parameters M=6899,L=4311 are checked separately
for the formula family (10) and the exact conductor comparison
against D^(M/4)2^(5M). The check at M=128 also retains a
coprime C_7 row satisfying the longer fixed jet (1), of height
less than 2^388. It shows that solving the full contact equations
with that jet and obtaining prefix positivity can occur; those
facts do not supply the uniform integer price. The proof of the
asymptotic exclusion does not assert that this square system is
feasible at every order.

The fixed-jet attempt breaks at membership in S_H, and (7)
identifies the missing constraint. Both shortening the contiguous
jet and allowing two sparse exceptions repair that family at
the stated prices. Completely freeing the numerator gives the
finite construction above. The resulting exact linear program still
lacks a binary theorem guaranteeing a feasible direction among
affordable rows for every word. Neither lattice reduction nor
finite feasibility proves that statement. No simpler unproved
premise replacing it is asserted here; the uniform link in the
[proof map](../proof_map.md) remains open.
