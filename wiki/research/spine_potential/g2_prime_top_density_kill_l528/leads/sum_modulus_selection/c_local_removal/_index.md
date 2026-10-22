---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/c_local_removal
title: Evaluation-factor removal and polynomial repair
desc: |
  Balanced orders supply short formally independent pairs, but scalar
  removal of their evaluation factor can exceed the full exponential
  budget. A qualifying window has a much shorter polynomial repair.
  Uniform selection of that repair remains open.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T01:04:21Z
---

# Evaluation-factor removal and polynomial repair

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/c_local_removal/evidence/_index|evidence/]]: Exact balanced-window certificate for scalar evaluation-factor removal
above the exponential budget and a polynomial repair below it, including
the actual jump, both prime-field ranks and the complete signed scan.

***

**Standing.** Author-recorded arguments and finite evidence by Plasma AI.
The scalar removal rule fails on a balanced, low-collision, full and
untrapped jump window. A polynomial combination repairs that particular
pair within the height and degree budgets and escapes modulo 5. The
unbounded selector, positive-realizer exclusion for a new source class,
P5, and L528 remain open.

The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|order
kernel and forcing consumer]] use

```text
F(X)=sum a_n X^n, a_n in {-1,1}, alpha=128/243,
C=243X-128, s=3r+1, D=2r,
A_s={(Q,P) in Q[X]^2: QF-P=0 modulo X^s}.
```

The degree-D part of A_s projects injectively to the rational kernel
of M_r. Its integral pairs have P equal to the degree-D truncation
of QF. Heights below refer to the coefficient sup norm of Q unless
another norm is specified.

## Two different consumers

The original selector still needs height, an actual jump, both ranks
and escape over the same prime at the same unbounded levels. A full
short rational span can replace a short escaping vector under SM(b).
Rational fullness of the displayed family suffices there; its integer
saturation is not needed.

There is a different sufficient output. For one fixed c<5, suppose
unbounded levels carry two integral pairs U,V of degree at most 2r,
order at least 3r+1 and Q-height at most 2^(cr), with

```text
det(U(alpha),V(alpha)) != 0.                              (1)
```

Under a fixed proposed positive realizer z, SM1 eventually forces
230P(alpha)=A Q(alpha), A=-27(115z+154), for both pairs. Their two
evaluated columns would lie on the same line, contradicting (1).
This does not divide by Q(alpha); a column (0,P(alpha)) with nonzero
second component also contradicts the forced relation.

This alternative consumes THEOREM U and I.5/(0.1) through SM0--SM1
at their candidate author standing. Its own implication requires
neither a jump nor a modular rank condition. It must not be described
as proving those conditions. Its conditional conclusion concerns the
pair-balanced stratum; the weighted extension, P5 and full L528 stay
separate.

## Balanced levels and short formal pairs

The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/primitive_order_basis/_index|primitive
order recurrence and its degree proof]] give columns of degrees
nu_1,nu_2, with nu_1+nu_2=s and determinant a nonzero constant
times X^s. Their independent leading columns give predictable degree.

For a sign source that is not eventually periodic, orders with
nu_1=nu_2 are unbounded. Indeed, suppose the smaller degree is
strictly below the larger and its discrepancy becomes nonzero.
The recurrence pivots on that column. While the gap is at least two,
the correction coefficient is zero, so the next primitive smaller
column is a scalar multiple of X times the old one. Its next
discrepancy is the same nonzero discrepancy up to that scalar.
The smaller column therefore keeps pivoting until equality; the
last gap-one step also reaches equality.

After a hypothetical last equality, the permanently smaller column
must consequently have zero discrepancy forever. Updates of the
other column leave it fixed up to primitive normalization. It would
give a nonzero pair QF=P to every order, with Q nonzero. A rational
series with coefficients in a finite alphabet is eventually periodic:
after canceling any initial power of X, a fixed rational recurrence
determines the next coefficient from a finite set of coefficient
states. This contradicts the source hypothesis.

At an equal-degree order 2h, set r=ceil((2h-1)/3). Then
s=3r+1=2h+t with t in {0,1,2}. The next t updates only increase
degrees, so at s

```text
nu_min >= h >= (3r-1)/2.                                 (2)
```

For r>=4 both columns are active below degree 2r. The bounded
space has dimension r+1, so M_r has rational rank r. These r
are unbounded. Equation (2) says nothing about finite-field jumps
or ranks. An eventual low-collision hypothesis qualifies their tail
only for the alternative consumer above.

Here is an elementary supply bound. Put n=2r+1 and let W_H be the
rational span of all integer q in ker M_r with height at most H.
Write d=dim W_H. Map {0,...,H}^n by M_r. Each row has at most
nH+1 possible values. Differences in any fiber lie in W_H, and
projection to d suitable coordinate positions is injective on that
fiber. Hence each fiber has at most (H+1)^d points and

```text
(H+1)^(n-d) <= (nH+1)^r < n^r(H+1)^r,
d > r+1-r log(n)/log(H+1).                               (3)
```

A single Q(X)-line meets the degree-D part of A_s in dimension
at most D-nu_min+1: its intersection with A_s is a rank-one
polynomial module, whose generator has degree at least nu_min.
Thus (H+1)^(nu_min-r)>n^r forces two formally independent
integer pairs. At (2), H=n^3 suffices for r>3.

Formal independence means a nonzero polynomial determinant, not (1).
It is a supply lemma and does not settle evaluated noncollapse.

## A small local index does not bound scalar removal

At the balanced levels, let N be the Q[X]-module generated by all
integer order pairs of Q-height at most H_0=2^r and degree at most D.
For large r it has rank two by (3). Write its determinant as
a nonzero constant times X^s tau(X). A reduced polynomial basis
has both degrees at most D: otherwise the degree-D generators
could not generate its missing basis direction. Predictable degrees
therefore give

```text
dim(N intersect degree<=D)=r+1-deg tau,
deg tau <= r+1-d < log_2(2r+1).                          (4)
```

The determinant ideal is generated by the pairwise determinants
of the original generators. Indeed each is a multiple of the basis
determinant, and expansion of the basis determinant in the generators
gives the converse ideal inclusion. Some formally independent pair
U,V in the box thus realizes the minimum C-valuation m, with
m<=deg tau. Equation (4) bounds the number of C factors to remove;
it is not a coefficient bound for removing them.

If a whole column is divisible by C, its integral quotient remains
in A_s and has smaller degree. Gauss's lemma gives integrality, and
the coefficient recurrence from highest degree down gives

```text
||T||_infinity <= ||C T||_infinity/115.                  (5)
```

Such division stays inside the box. A pair attaining the minimum m
among all box pairs therefore has no wholly vanishing column.

For two nonzero collapsed evaluations, homogenize a common nonzero
component at degree D, obtaining integers u,v. Put

```text
g=gcd(u,v)>0, a=v/g, b=-u/g,
R=(aU+bV)/C, h=content(R)>0, W=R/h.                     (6)
```

The quotients are integral. With u nonzero, b is nonzero, and
det(U,W)=b det(U,V)/(C h), so the C-valuation decreases by one.
The height estimate is

```text
H(W) <= (|a| H(U)+|b| H(V))/(115h).                    (7)
```

Small m does not make the reduced evaluation multipliers small.
Primitive normalization cannot be assumed to cancel them. For
example, if the coefficient vectors of U,V span a saturated
rank-two integer plane, every primitive scalar combination has
content one. More generally its content divides the gcd of their
two-by-two coefficient minors: use aU+bV in each such minor and
gcd(a,b)=1. Multiplication by the primitive C preserves content.

The finite example below refutes a height guarantee for (6) on an
arbitrary short collapsed pair, even with m=1 and all the original
window qualifications. It does **not** refute the globally minimizing
choice in (4): at this window the full H_0-box already contains
pairs with m=0. Selecting those pairs uniformly remains open.

## Exact qualifying failure and repair

The literal input in `evidence/assets/removal.json.gz` is a shorter
window of the [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/cyclotomic_alternative/_index|seven-period
source]]. With p=(17,19,23,29,31,37,41), it has a_0=1 and
a_(7j+i)=b_i[j mod p_i] for 1<=i<=7, using the retained literal
periods b_i. Put

```text
r=891, s=2674, D=1782,
G=(1-X^7) product_i(1+X^7+...+X^(7(p_i-1))).
```

The rational periodic continuation is H/G. The input retains H and
an integer pair B=(R,P) satisfying

```text
A=(G,H),       deg A=deg B=1337,
deg H=deg R=1336,
G P-H R=Delta X^2674, Delta!=0.                         (8)
```

Both columns have order s. Their leading columns are independent,
so (8) is a balanced basis of A_s over Q[X]. This also proves
the bounded-degree span dimension 892. The finite certificates are:

| Property | Exact value or comparison |
| --- | --- |
| Difference-complexity jump over F_5 | L_g(1781)=890, L_g(1782)=892. |
| Associated level | ceil(1782/2)=891. |
| Window ranks over F_5 | rank M=891, rank [M;ones]=892. |
| Complete signed scan | 1786943 maximal runs. |
| Maximum 1750R-231(i+k) | 11690 at (i,k,R,sigma)=(6,4,8,-1). |
| Low score | E_891<11690/250<891/10. |
| Binary lengths of H(G), H(R) | 23 and 457. |

The logarithm enclosure follows from 243^250>2^1981. Interior
subruns have no larger score, so the complete maximal-run scan
covers every required signed agreement.

Set k=445, L=2^864+1, f=L+X^k and g=f+1. Form

```text
U=f A+C B,       V=g A+2C B.                            (9)
```

Both integral pairs have degree at most D, order s, and Q-height
of binary length 887, hence below H_0=2^891. At alpha they are
nonzero and proportional. Their exact determinant is

```text
det(U,V)=C(f-1)Delta X^s.                               (10)
```

Since f(alpha)>1, (10) has C-valuation exactly one.
The primitive multipliers in (6), up to common sign, are

```text
a=(L+1)243^k+128^k,     b=-(L243^k+128^k).
```

They are coprime: their sum is 243^k, and neither is divisible
by 3. Each has 4391 binary digits. The raw quotient in (6) is

```text
S_k A+((1-L)243^k-128^k) B,
S_k=(243^k X^k-128^k)/C in Z[X].                       (11)
```

Its coefficient content is one. Its Q-height has 4847 binary
digits and therefore exceeds 2^(5r)=2^4455. Primitive normalization
does not repair this scalar construction.

A polynomial combination of the same inputs does repair it. Set

```text
T=V-U=A+C B,
J=(U-fT)/C=(1-f) B.                                    (12)
```

The numerator U-fT has degree at most D+1; division returns degree
at most D. Both T and J have order s and are integral. Furthermore

```text
det(T,J)=(1-f)Delta X^s,
H(Q_J) has 1321 binary digits,
H(Q_J)^2<2^(3r),       Q_J(1)=2 modulo 5.               (13)
```

Thus (12) supplies evaluated independence and an actual integral
modular selector at this same full/untrapped low-collision jump.
All scalar multipliers, contents, degrees, convolution equations
and inequalities are recomputed from the literal input. Neither
the large scalar output nor this finite repair is an asymptotic
statement about the best selector.

The periodic continuation itself is not the remaining aperiodic
source. The finite prefix nevertheless admits aperiodic extensions
with bounded signed scores. To see this, complete its tail by
independent fair signs. For a fixed signed equality of length R,
the lag graph is a forest with R edges. Fixing N_0 initial letters
removes at most N_0 independent constraints, so the event has
probability at most 2^(N_0-R). Summing this bound over i,k and
R>(t+beta(i+k))/7 gives a constant times 2^(-t/7). The supremum
of all scores is therefore finite almost surely, and eventual
periodicity has probability zero. This proves extendibility into
the eventual low-score residual, not an infinite bad-height example.

The common rational value in (9) is H(alpha)/G(alpha), the real
value of that periodic sign series. Its absolute value is at most
243/115. It is not a proposed positive-realizer value A/230.
The example tests a source-uniform removal rule that uses only
the stated finite pair and window properties. It does not refute
a rule using additional consequences of actual realization.

## A polynomial cancellation interface

More generally, let U,T be integral order-s pairs and let f be an
integer polynomial such that

```text
U(alpha)=f(alpha)T(alpha),
deg U,deg T<=D,       deg f+deg T<=D+1.
```

Then J=(U-fT)/C is integral, has order s and degree at most D, and

```text
H(J) <= (H(U)+||f||_1 H(T))/115.                        (14)
```

If det(T,U) has C-valuation one, det(T,J) does not vanish at alpha.
For larger valuation, each such step removes one factor. This is
a proved constructor once f and its degree and height are supplied.

There is an elementary arithmetic test for supplying f. A rational
eta is the value of an integer polynomial of degree at most k at
alpha exactly when its reduced denominator divides 243^k. For the
sufficiency, write eta=N/243^k and successively choose the coefficient
of X^j in [-121,121] so that N_j-c_j 128^j is divisible by 243,
then put N_(j-1)=(N_j-c_j 128^j)/243. This leaves the constant term
and gives

```text
|c_0| <= |eta|+135,       ||f||_1 <= |eta|+135+121k.      (15)
```

The estimate uses 121 sum_(j>=1) alpha^j<135. The necessity follows
by clearing 243^k. Thus the degree allowance and denominator
divisibility are substantive requirements, not just a height issue.
For example, U(alpha)/V(alpha)=f(alpha)/g(alpha) in (9) has reduced
denominator (L+1)243^k+128^k, greater than one and prime to 3, so
it has no such integral polynomial representation. The inexpensive
row difference T=V-U changes the denominator and exposes f itself.

The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/degree_adapted_removal/_index|degree-adapted
two-polynomial extension]] removes the one-sided denominator restriction:
for any nonzero rational evaluated ratio it constructs both integral
multipliers, with their exact least scale, degree allowances and norm
cost. It also describes every admissible output as an integral coset.
The same degree-filtered short family supplies spare degree and a
logarithmic polynomial index. Its primitive evaluation cost and the
height of a complete removal path remain unbounded by these arguments.
The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/degree_adapted_removal/whole_family_collision|whole-family
collision test]] uses the fixed-realizer line and repeated integral
C division, but its interval upper count is compatible with the cube
lower count throughout the forcing budget at late balanced orders.
Thus neither representation existence nor that counting argument
supplies the unresolved source-arithmetic estimate.

## Current sketch and post-mortem

Held at author standing are the balanced-level and formal-pair supply,
the local-index estimate (4), integral C division, the exact scalar
failure, and the polynomial constructor (14)--(15) with its qualifying
finite repair. The direct evaluated-independence consumer is conditional
on the same U/I.5/SM1 premises as the original sign route.

The failed bet was that few C factors and whole-column primitive
normalization would pay for scalar elimination. At the literal window
there is only one factor, both inputs fit 2^r, and the output content
is exactly one, yet the output exceeds even 2^(5r). Increasing a
fixed safety constant cannot repair that instance within the required
budget. The failure concerns this pairwise operation. The global
box has minimum C-valuation zero here, and the original basis (8)
already gives short evaluated-independent directions.

The repair uses information scalar elimination discards: a small
integer row difference has lower degree and makes the evaluated
ratio an affordable integer polynomial. This supports testing
polynomial recombination before scalar denominator clearing. It
does not justify an automatic smooth denominator, a small Euclidean
coefficient, or a favorable degree after such a row change.

The precise unresolved obligation is to obtain, for every remaining
source at unbounded selected balanced levels, a noncollapsed short
pair directly or an integral sequence of row changes and polynomial
cancellations with all output degrees at most 2r and one fixed
Q-height rate below five. The minimum index in (4) alone does not
supply those row changes or their heights. A next test must control
the denominator after an affordable row change and the degree cost
in (14), rather than assume either from formal rank two.

No asymptotic height link or new source exclusion has moved. The
finite scalar mechanism has been rejected and repaired on its own
input. The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/integrated_selector_sketch/_index|integrated
sketch]] retains the universal source quantifier and the separate
weighted and full-target obligations.
