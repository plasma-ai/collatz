---
name: theory/g2_divergence/L884_source_sensitive_inverse_window_floor/_proof
desc: |
  Exact quotient invariant, a Bugeaud--Laurent specialization including
  dependent and zero cases, polynomial height control from L328, and
  mechanical source transport for the uniform inverse-window floor.
tags: []
sources: []
created: 2026-10-21T02:00:28Z
updated: 2026-10-21T02:00:28Z
---

# theory/g2_divergence/L884_source_sensitive_inverse_window_floor/_proof

This is Plasma AI's author-recorded proof of L884.
[[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|Bugeaud--Laurent's Theorem 3]]
is consumed as published, with the exact read boundary below.
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
supplies its effective irrationality measure at tier 1. The
mechanical concatenation and Wronskian identities are proved here.

## The quotient that supplies an estimate

Let A>=K>=1, delta=2^A-3^K, D=|delta|>1. Let p be a signed
integer with P=|p|>1 and gcd(P,6D)=1. Fix s in {+1,-1} and
an integer 0<=beta<K. Define, for every integer j,

\[
 b=[s3^\beta p^{-1}]_D,\qquad z_j=[b2^{-j}]_D\in(0,D).
 \tag{1}
\]

Brackets mean canonical integer representatives. Indices are not reduced
modulo an order. Fix integers a<=b_0, and set

\[
 h=\max(0,b_0-A),\quad \ell=K-\beta,\quad
 M=2^h p3^\ell,\quad
 N=2^h P3^\ell+2^{A+h-a}.
 \tag{2}
\]

The quotient

\[
 q_j={M z_j-s2^{A+h-j}\over\delta},\qquad a\le j\le b_0,
 \tag{3}
\]

is an integer. To see this, multiply p z_j 2^j=s3^beta modulo
D by 2^(A+h-j), substitute 2^A=3^K modulo D, and divide by
the unit 3^beta. All powers of two in (3) have nonnegative
exponents. This is exact division of integers, not division by a
nonunit in a finite ring.

Three properties hold throughout this same physical window:

\[
 |q_j|\le {N\over D}z_j,\qquad
 v_3(q_j2^{j-h}+s)\ge\ell,\qquad q_j2^{j-h}+s\ne0.
 \tag{4}
\]

The first uses z_j>=1. For the second reduce (3) modulo 3^ell
and cancel powers of two, which are 3-adic units even at negative
exponents. Exact equality in the third would give
2^j p z_j=s3^beta over the rationals. Clearing the power-of-two
denominator would make P divide a product of powers of 2 and 3,
contrary to P>1 and gcd(P,6)=1. In particular q_j is nonzero and
prime to 3.

This is also a local propagation invariant of the constructed arithmetic
state. Write epsilon=sign(delta) and theta_j=z_j mod 2. The inverse
digit transition and the quotient transition are

\[
 z_{j+1}={z_j+D\theta_j\over2},\qquad
 q_{j+1}={q_j+\epsilon M\theta_j\over2}.
 \tag{5}
\]

They follow by subtraction in (3). The second preserves the congruence
in (4), because 3^ell divides M. Binary addition, selection of M
or zero, and exact shifting implement (5) on a growing signed binary
register with fixed cell alphabets. Its total width depends on the
exponent coordinates and window. This is an invariant of the held
arithmetic construction, not a new bounded-total-state decoder.

The recurrence alone would be another description of the residue.
The next estimate is additional mathematical content: it prevents a
small quotient from satisfying its source-imposed 3-adic precision.

## An integer form of the two-logarithm estimate

For a positive integer n let bit(n)=floor(log_2 n)+1. Put

\[
 B=\max(|a-h|,|b_0-h|),\quad
 T=\max(12,1+\operatorname{bit}(B+1)),\quad
 R=\left\lfloor{\ell-1\over72T^2}\right\rfloor.
 \tag{6}
\]

The following coarse version makes the resulting certificate entirely
integer arithmetic. If q is a nonzero integer prime to 3, |e|<=B,
s in {+1,-1}, and q2^e+s!=0, then

\[
 v_3(q2^e+s)<72T^2\max(2,\operatorname{bit}(|q|)).
 \tag{7}
\]

For e>0 and |q| not a power of 2, apply Bugeaud--Laurent
Theorem 3 with p=3, alpha_1=2, alpha_2=-s/q, b_1=e and
b_2=1. For e<0 use alpha_2=-s q and b_1=-e; clearing a
power of two preserves the valuation. These algebraic numbers are
multiplicatively independent precisely in the case being treated.
Their field degree and residue degree are one, and g=2. Choose
log A_1=log 3 and log A_2=max(log|q|,log 3). The theorem gives

\[
 v_3(q2^e+s)\le {72\over(\log3)^3}
 \max\{\log(B+1)+2/5,10\log3\}^{2}
 \max\{\log|q|,\log3\}.
 \tag{8}
\]

Indeed its b' is at most (B+1)/log 3. Since 1<log 3<6/5
and log 2<1, the three factors in (8) are bounded respectively
by 72, T^2 and max(2,bit(|q|)), with strict slack. This proves
(7) in the independent case. The elementary inequalities on the
logarithms can, for example, be obtained from the exponential series.

The excluded dependent case is essential. If |q|=2^m, removing
powers of two reduces the nonzero expression to a signed
2^d+/-1, with d<=m+B. Its positive 3-adic valuation is
1+v_3(d), by factoring 4^t-1 or 2^d+1 and induction; for
d=0 a nonzero expression has valuation zero. Thus it is at most
1+log_3(max(1,m+B)). With U=max(2,bit(|q|)), this is less than
1+log(U+B)<1+U+T<72T^2 U. For e=0 the elementary bound
3^v<=|q|+1 suffices. These cases establish (7) without an
unmentioned independence assumption or an exact-zero exception.

Combining (4) and (7), if R>=2 then bit(|q_j|)>R. Consequently
every address in the window has the explicit floor

\[
 z_j\ge F:=\left\lceil{2^R D\over N}\right\rceil.
 \tag{9}
\]

Use the trivial floor 1 when R<2, and max(1,F) otherwise.
The certificate consists of the source coordinates, interval and
integer calculation (2), (6), (9). It uses neither factoring nor a
target-period table. Its mathematical warrant includes Theorem 3;
a finite replay checks the specialization and certificate arithmetic,
not that published theorem.

## Growing floors at the actual mediant coordinates

Let u=(A_u,K_u), v=(A_v,K_v) be positive Farey neighbors with

\[
 A_uK_v-A_vK_u=-1,\qquad
 1\le A_u/K_u<\alpha:=\log_2 3<A_v/K_v\le2.
 \tag{10}
\]

Write (A,K)=u+v and delta_i=2^(A_i)-3^(K_i). Let
P=|delta_u|>1. Both parent conductors are coprime to D: a prime
dividing both parent conductors would give 2^(A_u K_v-A_v K_u)=1
modulo that prime, hence 2=1; and the conductor concatenation identity
then proves parent--mediant coprimality.

For every integer kappa with 0<=kappa<=floor(K_v/2), use

\[
 p=\delta_u,\qquad \beta=K_u-1+\kappa,\qquad
 J=\{0,\ldots,A+2\},\qquad I=-J.
 \tag{11}
\]

The minima in these windows tend to infinity as K tends to infinity,
uniformly in kappa and both signs.

Here are the growth estimates. By L328 and the Farey interval length,

\[
 K_u<360K_v^{133/10},\quad K_v<360K_u^{133/10},\quad
 K_v>(K/361)^{10/133}.
 \tag{12}
\]

The mediant lies in the same interval, so
|A-alpha K|<1/K_u+1/K_v<=2. L328 also gives
|A-alpha K|>1/(360K^(133/10)). On [-2,2], the derivative of
2^x is greater than 1/8. Therefore

\[
 D>{3^K\over2880K^{133/10}},\qquad
 2^A<4\cdot3^K,\qquad P<3^{K_u}.
 \tag{13}
\]

For (11), h=2, ell=K_v+1-kappa>=K_v/2, and

\[
 {N\over D}<80640K^{133/10}.
 \tag{14}
\]

Meanwhile T=O(log K). Thus R is bounded below by a positive
constant times K^(10/133)/(log K)^2, eventually, uniformly in
kappa. It exceeds log_2(N/D) by a quantity tending to infinity.
Equation (9) proves the asserted growth. The finite evidence does not
replace this asymptotic argument.

The quotient for canonical kappa=0 is particularly simple:

\[
 q_j={12z_j\delta_u3^{K_v}-s2^{A+2-j}\over\delta},
 \qquad v_3(q_j2^{j-2}+s)\ge K_v+1.
 \tag{15}
\]

The first relevant target (19,12) has u=(11,7), v=(8,5),
delta_u=-139, delta_v=13 and delta=-7153. The signed bases and
exact minima on J={0,...,21} are:

| s | Left-parent base | Right-parent base | Minimum on J | Left address |
|---|---:|---:|---:|---:|
| -1 | 4225 | 4823 | 1089 | 12 |
| +1 | 2928 | 2330 | 183 | 4 |

These are the actual nonzero-three-shift transport anchors, not the
beta=0 bases 2201 and 4952 in the original collision test. Both signs
and the boundary addresses were tested before the larger certificate
calculation. The coarse bound (9) is trivial at this first rung.

A nontrivial retained certificate has parents
(16785921,10590737), (17087915,10781274) and target
(33873836,21372011). Exact integer comparisons prove (10).
For kappa=0, (6) gives T=27 and R=205, and ceil(N/D)=99766717.
Equation (9) gives, for both signs on the entire J of (11),

\[
 F=515422571636472811057038228272472461110733505834964093.
 \tag{16}
\]

Only this arithmetic certificate is checked at that large rung; no
scan of its millions of addresses or number-wall entries is asserted.
It gives no payoff at a different conductor or an unidentified orbit
window.

## The same sign, three-shift and physical address

The source-word identity used here has an elementary proof. In a
mechanical word w(A,K), the positions of the ones are floor(iA/K),
0<=i<K. For neighboring u,v and their mediant, the difference
between iA/K and iA_u/K_u, for 0<=i<K_u, is
i/(K K_u)<1/K_u. The fractional parts of the latter lie on the
1/K_u grid, so the floors agree. For i=K_u+j, 0<=j<K_v,
the difference between iA/K and A_u+jA_v/K_v is
(K_v-j)/(K K_v)<1/K_v. Again the floors agree. Therefore
w(u+v)=w(u)w(v), and its carry satisfies
c=3^(K_v)c_u+2^(A_u)c_v.

Set W(u,v)=c_u delta_v-c_v delta_u. Descent preserves positive
coordinates with A_i>=K_i: if K_u>K_v replace u by u-v;
if K_u<K_v replace v by v-u. The determinant relation implies
that the differences in both K and A are positive and that A-K
remains nonnegative. In the first case the concatenation identities
multiply W(u-v,v) by 3^(K_v); in the second they multiply
W(u,v-u) by 2^(A_u). When K_u=K_v, unimodularity forces
K_u=K_v=1 and A_v=A_u+1. Both carries are one, so
W=2^(A_v-1). This descending induction proves the closed UW identity

\[
 W(u,v)=2^{A_v-1}3^{K_u-1}.
 \tag{17}
\]

Together with delta=3^(K_v)delta_u+2^(A_u)delta_v, it gives
the exact identities
c_u delta-c delta_u=2^(A-1)3^(K_u-1) and
c delta_v-c_v delta=2^(A_v-1)3^(K-1). In particular UT reads

\[
 c\delta_u\equiv-2^{A-1}3^{K_u-1},\qquad
 c\delta_v\equiv+2^{A_v-1}3^{K-1}\pmod D.
 \tag{18}
\]

At an actual positive start x with prefix w(A,K)^r, retain the signed
integer y=(delta x-c)/2^(rA), y!=0, and put s=sign(y). If
0<|y|<D, its exact canonical representative in (1) is |y| at

\[
 j_L=(r-1)A+1,
 \quad b_L=[s3^{K_u-1}\delta_u^{-1}]_D.
 \tag{19}
\]

For the right parent the original anchor and address are

\[
 b_R=[-s3^{K-1}\delta_v^{-1}]_D,
 \quad j_R=rA-A_v+1=j_L+A_u,
 \quad b_R=[2^{A_u}b_L]_D.
 \tag{20}
\]

Thus (9) transports to J_R=A_u+J without changing any represented
value. The right-parent sign and three-shift remain those in (20);
they are not replaced by a chosen sign or by beta=0. Its physical
doubling window is exactly I_R=-J_R. Neither address is reduced
modulo an order.

The r=1 and r=2 addresses in (19) are strictly inside the real
interval [0,A+2], and (20) preserves strict interior. Larger r are
outside. If a lower mechanical word is rotated after a prefix of
length a_c and weight k_c, its carry changes by
3^(k_c)2^(-a_c) modulo D. The two parent anchors are multiplied
by 3^(k_c) and their inverse addresses increase by a_c. Accordingly
the r=1 address lies inside (11) for any proper prefix with
k_c<=floor(K_v/2). This is an explicit additional phase range;
arbitrary rotations and three-shifts are not covered by that corollary.

## Nonzero covers

By the [[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/window_interface|physical zero-run dictionary]],
choose L>=1 with D/2^L<=F and as small as possible. Then each
[j-L,j-1], j in J, contains a one. These row-zero witnesses cover
J with the dyadic floor ceil(D/2^L); when F grows, that floor grows
as well (it is at least F/2). The bits have their bilateral canonical
meaning from (1). The
[[theory/g2_divergence/L884_source_sensitive_inverse_window_floor/source_code|source-cover construction]]
builds z_(a-L)=[b2^(-(a-L))]_D from the two source words and then
uses the inverse recurrence. It supplies arbitrary three-shifts and
negative-index boundary digits by fixed cell rules on a growing graph.
This is an explicit extension beyond L789's zero-initialized forward
range. The retained first-rung control checks that constructed cover.


To justify the cover implication directly, put theta_i=z_i mod 2.
If theta_(j-L),...,theta_(j-1) are all zero, L successive canonical
halvings give z_j=z_(j-L)/2^L<D/2^L. Conversely z_j<D/2^L
makes all L backward doublings canonical, hence those bits vanish.
Thus the proved bound z_j>=F>=D/2^L excludes that zero block.
A one at h in it is a row-zero determinant and covers j by
h+1<=j<=h+L. Minimality of L gives D/2^L>F/2 when L>1;
when L=1, F<=D gives the same weak floor bound. The growing-cell
constructor is proved in [source_code.md](source_code.md).

## Source boundary and evidence

The held Bugeaud--Laurent author copy was read at its Section 2
hypotheses and Theorem 3, printed pages 2--4, with those page images
checked; Sections 5.1--5.3 were read through the proof of Theorem 3.
The underlying interpolation and zero-estimate proofs in Sections 3--4,
and the external inputs used there, have not been independently checked
here. Theorem 3 is used as a published result, not reconstructed or
verified by the finite calculations. No Chim sharpening is consumed.
The existing
[[research/g2_divergence/coset_minimum_reduction_l568/leads/prime_power_conductor_frontier/_index|prime-power frontier]]
and [[research/spine_potential/g2_prime_top_density_kill_l528/routes/f1_endclass_two_log_floor/_index|F1 two-log route]]
already identify this repulsion species. The contribution here is the
integer quotient, its source height bound and its explicit mechanical
physical-window interface at the full S-unit conductor.

The [[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/evidence/source_windows/_index|executable evidence]]
checks signs, interval endpoints, quotient transitions, the exact
transport, the retained certificate, parent continuations and the
finite renewal counterexample. These author checks confer no tier.
