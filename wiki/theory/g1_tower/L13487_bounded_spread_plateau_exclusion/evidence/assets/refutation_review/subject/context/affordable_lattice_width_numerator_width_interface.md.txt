---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/numerator_width_interface
title: Numerator cones in the complete priced span
desc: |
  A numerator-prefix direction gives an explicit projection-width bound
  in the complete priced span. Literal separation selects an original
  paid generator; fixed-jet correction fails while uniform binary
  cone membership remains open.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T00:00:00Z
---

# Numerator cones in the complete priced span

***

This author-recorded composition by Plasma AI connects the
[complete priced lattice construction](_index.md) to the
[reciprocal numerator certificate](../relative_width/reciprocal_selection/_index.md).
It retains the original contact order, degree cap and evaluation point.
The [literal span consumer](../literal_span_separation/_index.md)
uses a real separating direction to select an original paid integer
generator. Signed rounding remains an alternative when a wide integer
row itself is wanted.
This implication is conditional on cone membership; it supplies
no arbitrary-word membership theorem or solution of L527.

## An explicit width supplied by numerator positivity

Let M>=64, L=floor(5M/8), u=L+1, and let H_M have c_0=1
and c_(i+1)/c_i in {1,2}. For a polynomial T, write
N(T)=sum_j |T_j|2^(-j).
Fix the same evaluation band

```text
1/8<q<=251/2000.
```

For a real degree-at-most-L polynomial P, define
U_(-1)=0 and U_j=7U_(j-1)+P_j. The cone C_7 consists
of the polynomials with U_j>=0 for every j. Suppose a nonzero
real contact pair (P,Q), of degrees at most L, satisfies
QH_M-P=0 modulo z^M and P belongs to C_7.

The reciprocal certificate proves, for this same pair,

```text
N(Q)<=u N(P),
P(q)>=(27/251)(2q)^L N(P),
Q(q)>(7/12)P(q).
```

The last estimate uses the actual real remainder bound
|Q(q)F(q)-P(q)|<=N(Q)(2q)^M/(1-2q) for an arbitrary
binary extension F, with F(q)<3/2. It does not identify F(q)
with a literal seed. Consequently

```text
Q(q)/N(Q) > beta,
beta = [63/(1004u)](2q)^L.                       (1)
```

This quantitative estimate is stronger information than a bare
factor-two margin against the remainder. No common factor is
removed, no rational coefficients are cleared, and no leading
valuation is fixed in deriving (1).

## The complete prefix and its projection

Let S_H be the real span of every integral contact pair of joint
height at most H>=1. Let V_H be any certified prefix from the
complete lattice construction. Its generators have joint height
at most F_L H, with

```text
S_H subset V_H subset S_(F_L H),
F_L=2u 2^ceil(t/2),       t<=u.
```

For a real contact span V, define
sigma_q(V)=max{|Q(q)| : (P,Q) in V, N(Q)<=1}.
If the numerator projection of S_H meets C_7 nontrivially,
then the numerator projection of V_H does too. The latter
condition itself is sufficient and can be weaker because its
height allowance is inflated. Under either condition, (1) gives
sigma_q(V_H)>beta. Let p be the orthogonal projection of
e=((2q)^j)_(j=0)^L onto the space of vectors
(2^(-j)Q_j)_(j=0)^L belonging to V_H. The exact
projection quantities then satisfy

```text
kappa^2=||p||_2^2,
sigma_q(V_H)<=kappa,
gamma=kappa^2/||p||_1 >= kappa/sqrt(u),
gamma >= Gamma,
Gamma = [63/(1004u^2)](2q)^L.                    (2)
```

Indeed kappa>beta, and sqrt(u)<=u. In particular p is nonzero.
The last lower bound is rational and depends only on the stated
parameters; the actual projection certificate remains exact.
Conversely kappa<beta excludes a numerator-C_7 direction in V_H
and hence in S_H. This conclusion is confined to that sufficient
cone and the original height H; it neither bounds all inflated
height spans nor refutes the broader width supplier.

## Price and literal composition

On the prescribed logarithmic windows, retain

```text
k=2^n, d=n+6, D=3^d,
a=floor(d log_2 3)-2, x=2^a, q=x/D,
M=ceil(16k/d), L=floor(5M/8),
log_2 H<=(M/4)log_2 D+o(Md).
```

The band occurs cofinally in these parameters, as in the owning
relative-width route. Cone membership must be supplied on a
cofinal subset of these same windows for the actual word.
Because 2q>1/4, (2) gives

```text
log_2(1/Gamma)<2L+2log_2 u+log_2(1004/63)=O(M)=o(k).
```

Let E_k be the exact logarithmic expansion of the signed literal
consumer, so k<=E_k<3k. The width bound already gives

```text
2^E_k gamma (2q)^(-M)
  >= [63/(1004u^2)]2^k(2q)^(L-M)
  >= [63/(1004u^2)]2^k -> infinity.                (3)
```

Thus it meets that consumer's weaker width threshold. Its
contradiction clears only the original integer generators
R_i=(P_i,Q_i), each of joint height at most F_L H. Under a fixed
hypothetical signed rational shifted seed y_k=A/B_k, B_k odd, put

```text
ell_k(P,Q)=y_k Q(q)+(1-2^d/D)P(q),
I_i=B_k D^(L+1)ell_k(P_i,Q_i).
```

Exact literal contact and rational height give

```text
2^(aM) divides I_i,
|I_i|<=4H(y_k)F_L H D^(L+1),
aM-log_2[4H(y_k)F_L H D^(L+1)]
  >=(2log_2 3-3)k-o(k) -> infinity.                (4)
```

Hence every I_i must vanish eventually. By linearity ell_k then
vanishes on V_H. The finite real remainder bound and (3) contradict
this simultaneous vanishing, using |y_k|>=c_nu 2^E_k. Equivalently,
a real separating direction selects one original generator with
I_i!=0 at its original price. The selected generator need not
inherit the direction's numerator cone or its width; no coefficient
of the real linear combination is cleared or rounded.

The explicit integral weights W_j=c_(L+1-j)(Q_i)_j and the reverse
scale c_(L+1)<=2^(L+1) retain the same contact, literal nonvanishing
and margin. These conclusions inherit L824's normalization and the
signed literal consumer at their author standing. They establish
conditional signed rational exclusion for the logarithmic-depth
family, with the cone supplier still open. No cancellation or
root classification is used in this implication.

For comparison, the [signed rounding consumer](../signed_span_rounding/_index.md)
produces an actual wide integral pair when that stronger output is
needed. With s<=u displayed generators, its bounds remain

```text
C<=10sF_LH2^L/Gamma,
|Q(q)|>(Gamma/2)N(Q)>0,
|xi|<4/Gamma,       xi=-(1-2^d/D)P(q)/Q(q).
```

Its extra logarithmic price is O(M). The rounded numerator need
not remain in C_7. This valid alternative is unnecessary for the
span contradiction (3)-(4).

## Fixed numerator jets do not decide cone membership

The [numerator-correction construction](../relative_width/reciprocal_correction/_index.md)
tests whether fixing a long positive low jet can force the missing
cone direction at an affordable price. Set

```text
r_c=M-L-1, J=L-r_c,
P=P_0 mod z^(J+1), P_0>0.
```

On its explicit period 1^h 0^(h+t), let p=2h+t and m=L-p,
with all parameter restrictions from that construction. At the
price H=D^(M/4)exp(cM), for any fixed c and sufficiently large
actual windows, the tier-0 L756 conductor forces every affordable
contact row to have the form (AT,BT), deg(T)<=m. This also holds
on their real span. The functional

```text
a(P)=[z^(m+1)](P/A)
```

vanishes on that span but is -2^h P_0 on a numerator constant
through degree m+1. Therefore fixing through J cannot be repaired
by releasing only its last R fixed coefficients unless

```text
R>=J-m=p-r_c>M/(128d)-3
```

eventually in the specified family. The truncated reciprocal
T=(1/A)_(<=m) attains the contiguous-jet threshold with joint
height exp(O(M)), numerator in C_7 and a fixed positive relative
margin. Its common multiplier has constant coefficient one, so
cancellation to (A,B) loses no contact order.

This lower bound concerns shortening a contiguous jet. It is not
a lower bound on the number of arbitrarily placed exceptions.
On its eventual subfamily with h+1<=J<p and p+2<=L, the
multiplier T=(1-z)(1-2z) changes only the low-jet coefficients
at positions 1 and h+1. The resulting (AT,BT) again has height
exp(O(M)) and numerator in C_7.
Both repairs recover the same already available periodic model.
In particular, the fixed-jet obstruction does not refute C_7
membership even on its own family.

The retained M=64, L=40 example supplies a positive direction in
an explicit span of 18 short integer contact rows. A single one of
those generators suffices. This is a finite certificate, not a
uniform binary selection theorem. A positive cone direction in
any paid subspace is sufficient; infeasibility in a chosen proper
subspace says nothing about the complete affordable span.

The failed construction therefore rules out compulsory long
constant jets as a general supplier. The remaining obligation is
free cone membership in a priced span, or the weaker evaluated-rank
and collinear-error alternatives of the literal consumer. The
correction result supplies no missing arbitrary-word implication.

The whole-plateau relation problem has its own weight allowance
and degree window. This local coefficient calculation does not
pay its repeated-root or relation charges. No extension to every
DIV*/TENDING profile follows from this composition.
