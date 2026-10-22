---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/residual_certificates
title: Nonconstant residual certificates
desc: |
  An intrinsic conductor refutes a uniform fixed-degree short-pair bound.
  Short exponent relations repair all two-run periodic models with priced
  degree, height and actual evaluation. General degree slack supplies
  formal independence; a nonbinary conductor control shows why
  evaluated nonvanishing must use additional binary structure.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T18:24:31Z
---

# Nonconstant residual certificates

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/residual_certificates/conductor_obstruction|conductor_obstruction]]: Two-run periods force a quadratic logarithmic coefficient lower bound
on every independently evaluated pair at the prescribed degree.
A short nonconstant residual repairs the same windows with at most
four additional degrees and fully priced literal error.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/residual_certificates/degree_slack|degree_slack]]: Pigeonhole outside a rational subspace bounds enough independent
integer kernel vectors after degree slack. Two formal rows follow,
with a small possible multiplicity at the actual evaluation point.
Affordable correction must use the binary coefficient structure:
the analogous assertion for general integer sequences is false.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/residual_certificates/evidence/_index|evidence/]]: Reconstructed conductor witnesses, two-run residual repairs and a
nonperiodic retained row pair, with exact contact, evaluation,
literal errors and denominator cancellation. A nonbinary control
tests the cost of removing a determinant root.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/residual_certificates/rational_point_conductor|rational_point_conductor]]: A short formal pair with one determinant root can require large
coefficients in every independently evaluated replacement of nearly
the same degree. Positive integer coefficients with ratios in [1,2]
still permit this obstruction; the examples fail the discrete ratio
condition of the actual word class.

***

This is an author-recorded construction by Plasma AI. It attacks the
simultaneous height and nonvanishing link in
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/_index|primitive
interval approximation]], within the arbitrary-choice logarithmic-depth
family supplied by
[[theory/g1_tower/L824_normalized_cluster_seed_irrationality/_proof|L824's
literal normalization and membership argument]]. The target remains
[[theory/spine_potential/L527_g1_tower_kill/_index|full L527]].

The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/residual_certificates/conductor_obstruction|conductor
calculation]] refutes the proposed uniform coefficient bound for a full
span, or even an independently evaluated pair, at degree
L=floor(5M/8). The obstruction concerns every integer row in that
degree range, including primitive rows. A failed reduction algorithm
is not its premise.

A nonconstant residual repairs the same examples. The construction
below extends that repair to every two-run periodic choice pattern.
It has proved degree and coefficient costs and a determinant nonzero
at the actual rational point. Periodic non-equality already excludes
these windows when they occur cofinally; this is a repair of the
certificate construction, not a newly excluded word class or
arbitrary-choice coverage.

For general words,
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/residual_certificates/degree_slack|the
degree-slack argument]] supplies two short formally independent rows
in the former two-dimensional branch, with sublinear degree overhead
and coefficient logarithm o(Md). It leaves their evaluated independence
open. The remaining rational exceptions are separate. No conclusion
here completes the logarithmic family or all DIV*/TENDING words.

## 1. The literal certificate to be constructed

At a shifted plateau start k=2^n use

```text
d=n+6,  G=floor((log_2 3-1)d)-2,  a=d+G,
D=3^d,  x=2^a,  q=x/D in (1/8,1/4),
M=ceil(8k/d),  L=floor(5M/8).
```

For the local choice bits b_i, let c_0=1,
c_(i+1)=2^b_i c_i and H_M=sum_(i<M)c_i z^i. The actual
shifted seed satisfies

```text
y=-(1-2^d/D)H_M(q)+q^M c_M y_after,                 (1)
```

with y_after odd in Z_2. Under a fixed rational original seed,
y=A_0/B_0 has odd denominator dividing a fixed integer and
H(y)<=C_nu 2^(3k+2). These are L824's author-standing inputs.
The window fits for n>=4.

For an integer row (P,Q) of degree m and coefficient height C
with QH_M-P divisible by z^M, homogenize at (x,D) to degree m.
The parent construction proves

```text
I=B_0(D-2^d)P^h+A_0 DQ^h,
v_2(I)>=aM,   |I|<=2H(y)(m+1)C D^(m+1).            (2)
```

Two independently evaluated pairs cannot both give I=0. It therefore
suffices to have, uniformly on cofinal windows,

```text
m_i<=5M/8+o(M),       log_2 C_i=o(Md),               (3)
```

and an actual nonzero evaluated determinant. Then the smaller
margin, after paying 3k+2, is

```text
aM-(5M/8+o(M))d log_2 3-o(Md)-3k
  =(3 log_2 3-3)k-o(k) -> infinity.                 (4)
```

This eventually absorbs the fixed unknown log_2 C_nu. A positive
margin at one finite k does not absorb that constant for every seed.
If a common divisor of the two cleared coefficients is cancelled,
its 2-valuation is removed from the precision at the same time.

## 2. A general residual interface

Suppose A,B in Z[z] are coprime over Q and the rational model
A/B agrees with H_M to order M, with B(0) nonzero, deg B=p
and deg A<=p. A proposed construction provides integer
polynomials T,U,E and an integer 0<=v<=M with

```text
T A-U B=z^v E,       E(q) nonzero.                  (5)
```

Set F=z^(M-v)T, reduce F modulo B over Q[z], and let S clear
the denominators of both resulting rows. Precisely, if
F=V B+R, take

```text
Q=S R,  P=S[z^(M-v)U-V A],
Q A-P B=S z^M E.                                   (6)
```

Then QH_M-P has order M, deg Q<p, and

```text
deg P<=max(p-1,M-p+deg E).
```

The determinant in (6) is nonzero at q. This is an exact implication.
It gives no bound on the denominator-clearing integer S, the
coefficients after reduction, or the degree of E. These costs
are part of the construction, never supplied by the notation
“remainder modulo B.”

The model row must also satisfy (2)'s height inequality.
If its degree is too small, M-p+deg E can be too large for a
second row. That branch requires a separate literal non-equality
argument. A sign certificate by itself excludes positive realizers,
not arbitrary signed rational seeds.

## 3. Short exponent relations for every two-run period

Let h,ell>=1, p=h+ell, gamma=2^h, and repeat the choice
word 1^h 0^ell. Put

```text
A=sum_(i=0)^(p-1)c_i z^i,  B=1-gamma z^p,
C=1-gamma z^h,            T=(1-z)(1-2z).
```

The generating function is A/B, and direct geometric summation gives

```text
T A=z C+(1-2z)B.                                    (7)
```

A and B are coprime: at any root beta of B over an algebraic
closure of Q_2, v_2(beta)=-h/p. For 0<i<p the valuation
of c_i beta^i is strictly positive; the constant term has
valuation zero. Thus A(beta) cannot vanish.

Choose an integer J>=1. There are integers 1<=t<=J and
0<=v<=t such that

```text
r=ht-pv,       delta=|r|<=p/(J+1).                  (8)
```

To see this, place the J+1 residues jh modulo p on a circle
of circumference p. A repeated residue gives r=0. Otherwise
one of their circular gaps is at most p/(J+1). Subtracting the
indices of its endpoints, with orientation reversed if necessary,
gives (8). Since 0<h<p, a closest multiple can be chosen with
0<=v<=t.

Put w=max(0,-r), and define

```text
K_t=sum_(j=0)^(t-1) gamma^j z^(hj),

E=1-gamma^(t-v) z^r,       if r>=0,
E=z^(-r)-gamma^(t-v),      if r<0.                  (9)
```

In Q[z]/(B), z is invertible and z^p=gamma^(-1). Since
C K_t=1-gamma^t z^(ht), equations (8)-(9) give

```text
z^w C K_t=E mod B.
```

Equation (7) therefore gives the required residual without
inverting A modulo B. For M>=2p set

```text
N=M+w+1+h(t-1),        S=gamma^floor(N/p),
Q=S rem_B[z^(M+w-1) T K_t],
P=(QA-S z^M E)/B.                                   (10)
```

Both polynomials are integral. Each monomial reduction replaces
z^p by gamma^(-1); its denominator divides S. The numerator
defining P is integral and exactly divisible by B over Q[z].
Because B(0)=1, its formal power-series quotient has integral
coefficients; hence its polynomial quotient is integral too.

Their degree and contact are

```text
deg Q<p,       deg P=M-p+delta<M,
QA-PB=S z^M E,  QH_M-P=0 mod z^M.                   (11)
```

For the last degree assertion, the determinant term has degree
M+delta, larger than deg QA<=2p-2. Its nonzero leading
coefficient survives division by the degree-p polynomial B.
The case r=0 has nonzero constant E=1-gamma^(t-v), since
ht=pv implies t-v>0.

Reduction modulo B decreases the absolute size of each monomial
coefficient. Thus

```text
||Q||_1<=6S t gamma^(t-1),
max|coeff(P,Q)|<=6S t gamma^(t-1) 2^(M-p+delta).     (12)
```

Indeed each coefficient of P below M is a convolution with the
periodic series, whose i-th coefficient is at most 2^i.
Consequently

```text
log_2 max|coeff(P,Q)|=O(M+pJ),                      (13)
```

with an absolute constant. No outside-prime denominator is hidden
in (10). After dividing the row by its joint integer content c,
the safe identity is c(QA-PB)=S z^M E; one need not assume c
divides S when E is a nonprimitive constant.

At the actual q=2^a/3^d, E(q) is nonzero in every case.
For r<0 it is strictly negative; for r=0 it is a nonzero
constant. For r>0, equality would assert
3^(dr)=2^(ar+h(t-v)), impossible by prime factorization.
Thus the period row (A,B) and (P,Q) have independently
evaluated pairs. No sign of the actual rational seed is assumed.

Take p=M-L and J=ceil(sqrt(d)). Uniformly in h+ell=p,
equations (8), (12)-(13) give

```text
deg P<=L+O(M/sqrt(d)),
log_2 max|coeff(P,Q)|=O(M sqrt(d))=o(Md).            (14)
```

The period row itself has degree p and height 2^h.
Both rows satisfy (3), and (4) proves irrationality for residual
words with these prescribed two-run periodic windows cofinally.
Choices outside the windows are arbitrary. The literal
DIV*/TENDING interface is still L824's.

The asymptotic bounds do not guarantee a useful certificate at
each finite depth. For h=273, ell=410, M=1821 and d=18,
the cap J=4 gives degree 1274 and formal margin -1203 after
paying 3k+2 at k=4096. The prescribed J=ceil(sqrt(d))=5
gives degree 1139 and margin 2449 on the same word.
Both cases are retained. The improvement is a shorter residual;
no smaller tail or unpaid denominator is substituted.

For near-balanced coprime h,ell with ell-h in {1,2,4},
t=2, v=1 gives E=z^(ell-h)-2^h. The overhead is at most
four, recovering the sharper
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/residual_certificates/conductor_obstruction|repair
on the conductor counterfamily]].

## 4. A nonperiodic finite composition

The retained changing-bias M=512 word has two already constructed
short rows. Let (A,B) be the 191-bit row in the parent evidence,
and (P_1,Q_1) the 189-bit row in the integer-selection evidence.
Both have degree 320 and order 512; A/B is reduced.

With b=lc(B), q_1=lc(Q_1), form

```text
Q=b Q_1-q_1 B,       P=b P_1-q_1 A.
```

After joint integer normalization, deg Q<320, deg P=320,
the coefficient height has 249 bits, and

```text
QA-PB=z^512 E,       deg E<=128,       E(q) nonzero.
```

This is direct subtraction, without an inverse of A modulo B.
The exact formal margin floors before the universal 3k+2
allowance are 3616 for the model and 3550 for the residual row,
at k=1024, d=16. Their actual-error floors are 3788 and 3719.
Both beat 3k+2=3074. The unknown fixed seed constant remains
an eventual obligation.

This verifies the residual interface on the retained nonperiodic
control. It uses two existing short rows; it is not an algorithm
that produces the second from an arbitrary first row. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/residual_certificates/evidence/_index|exact
checker]] reconstructs these rows from their retained inputs and
checks contact and evaluation directly.

## 5. What the combined sketch still owes

The fixed-degree full-span proposal is refuted. Small nonconstant
residuals give a working replacement on its two-run witnesses.
Degree slack gives short formal pairs for the old two-dimensional
branch, but a rational root at q can still collapse their evaluations.
Its multiplicity is o(M) under the proved bounds. A useful next
construction would remove that root with sublinear degree growth
and o(Md) additional coefficient logarithm, or select a short
pair whose residual already avoids it. Local elimination already
removes the root without increasing degree; its denominator and
coefficient price is the unresolved part. The linked degree-slack
account gives that exact multiplier price and a weaker sufficient
allowance at M=ceil(16k/d). Those estimates are open for the
binary-ratio class. They are false for general integer
sequences, even with constant coefficient one, tiny input heights
and a single determinant root, by the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/residual_certificates/rational_point_conductor|rational-point
conductor control]]. Its stronger version retains positive integer
coefficients and adjacent ratios in [1,2]. The next construction
needs arithmetic information beyond that continuous envelope,
or a separate one-row nonvanishing exit. The actual class supplies
the discrete ratios 1 and 2; no uniform use of that restriction
for the correction price has yet been proved.

The one-dimensional branch still needs non-equality of its reduced
rational model outside the existing arithmetic and literal
continuation tests. The proved quadratic continuation criterion
cannot be replaced by linear continuation, and positivity alone
has only positive-realizer scope. The all-DIV*/TENDING extension
is a further obligation.

The attempt does not fail for lack of one more unqualified small
vector. Its unresolved step is selecting or correcting the
evaluated image within the priced budget. Neither the general
residual identity (6), a finite successful pair, nor the number
of coefficients in a short span proves that step.

All results here retain author standing. No independent review,
source-standing change, formalization or solution of L527 is asserted.
