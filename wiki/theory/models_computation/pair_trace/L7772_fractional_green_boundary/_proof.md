---
name: theory/models_computation/pair_trace/L7772_fractional_green_boundary/_proof
desc: "Fractional transfer, exact profile failures, positive Green closure, and the remaining late-source norm."
tags: []
sources: []
created: 2026-10-27T18:40:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/pair_trace/L7772_fractional_green_boundary/_proof

***

Write c(m)=1/2 for even m and c(m)=3/2 for odd m. Here
lambda_t(m)=product_(j<t) c(T^j(m)) is **not killed** at sigma. Fix

```text
s = 1/4, alpha = 5/4, b = alpha+s = 3/2,
a(m) = 2^{v_3(m+1)},
v(m) = a(m)/(m+1)^alpha,  m a positive ordinary integer.
```

For nonnegative functions on the positive integers define

```text
(P_s w)(x) = 2^{-s} w(2x)
             + (3/2)^s 1_{x=2 mod3} w((2x-1)/3),
E_s w(x) = 2^{-s} w(2x),     O_s = P_s-E_s.
```

These are the actual positive predecessors. The odd predecessor, when
present, is positive and odd. By finite induction and then rearrangement
of nonnegative sums,

```text
(P_s^t v)(x) = sum_{m:T^t(m)=x} v(m) lambda_t(m)^s,
sum_x (P_s^t v)(x) = sum_m v(m) lambda_t(m)^s.             (P1)
```

Both sides of (P1) are allowed to be infinite; no exchange of conditionally
convergent sums is involved.

A strictly positive summable function w satisfying P_s w<=w would
exclude an infinite coefficient survivor. Along its actual orbit,
w(x_t)>=lambda_t(m)^s w(m)>=w(m). Its states are distinct: a positive
cycle has coefficient rho<1 by the affine formula, so eventual entry to
one forces lambda_t below one. Infinitely many distinct states carrying
this fixed positive lower bound contradict sum_x w(x)<infinity. Under
L6001's qualified bridge this would prove L529.

The constructive candidate is the minimal positive Green closure

```text
w_*(x) = sum_{t>=0} P_s^t v(x),
M = sum_x w_*(x) = sum_m v(m) F_s(m),
F_s(m) = sum_{t>=0} lambda_t(m)^s.                         (P2)
```

The exact missing estimate is **M<infinity**. Its implications are
stronger than mere pointwise stopping. For t<sigma(m), lambda_t>=1, so

```text
sigma(m) <= F_s(m) <= M/v(m) <= M(m+1)^(5/4).             (P3)
```

The inequalities also show directly that sigma cannot be infinite.
For a fixed original I_N=(N,2N], put
J_N=ceil(M(2N+1)^(5/4)). Then C_N(H)=0 for H>=J_N. At any earlier
H with C_N(H)>0, a surviving original suffix is a reference word at its
actual selected cut. Hence mu0>=2^{-H}; the deliberately generous
K_N=N*2^{J_N} gives

```text
C_N(H)-mu0 <= K_N sqrt(mu0)
```

at every H>h_N. This uses L7501's original mu0 and its original cuts,
not the unrestricted zero mode N*p_H. The finite-cut observation was
checked against L7501's proof. No value of M is supplied or inferred
from the finite source experiment.

Standing: (P1) and the conditional implications (P2)--(P3) are proved
here, author-recorded. M<infinity is open. The chosen weighted total is
not shown necessary for L529; no equivalence, strict-weakness ruling, or
keystone standing is claimed for it. Using un-killed F_s is an explicit
strengthening of the stopping requirement.

## The initial profile and its mean

The initial v is summable. The decomposition m+1=3^k t, with 3 not
dividing t, bounds its sum by

```text
sum_m v(m) <= zeta(alpha)/(1-2/3^alpha) < infinity.
```

On the odd predecessor y=(2x-1)/3,
y+1=2(x+1)/3, so v_3(y+1)=v_3(x+1)-1. Consequently

```text
O_s v(x)/v(x) = (3/2)^b/2 < 1  (x=2 mod3),
((3/2)^(3/2)/2)^2 = 27/32.
```

The motivation for b=3/2 is a genuine, but auxiliary, mean contraction.
For the homogeneous ternary operator

```text
(L_b g)(x) = 2^{-b} g(2x)
             +(3/2)^b 1_{x=2 mod3} g((2x-1)/3),
```

multiplication by 2 permutes ternary residues; the odd cylinder has
measure 1/3 and its inverse coordinate is uniform. Uniform finite
residue averages, followed by a limit for nonnegative integrable g, give

```text
mean(L_b g) = rho_b mean(g),
rho_b = (1+3^{b-1})/2^b,
rho_(3/2) = (1+sqrt(3))/(2sqrt(2)) < 1.
```

The last inequality follows by squaring: sqrt(3)<2. This is a derivation
of a complete-residue mean, not an assertion about a fixed integer's
trajectory. For the actual conjugation w(x)=(x+1)^(-alpha)g(x),

```text
(x+1)^alpha P_s w(x)
 = 2^{-b} ((2x+2)/(2x+1))^alpha g(2x)
   +(3/2)^b 1_{x=2 mod3} g((2x-1)/3).                    (P4)
```

The positive extra even factor in (P4) must be kept. Even removing it
would not justify sampling a mean along the ordinary integer diagonal.

In fact v is not a supersolution. At x_J=(3^J-1)/2, J>=1,
v_3(x_J+1)=0 and v_3(2x_J+1)=J, giving

```text
(E_s v(x_J)/v(x_J))^4
 = 2^(4J-6) (1+3^(-J))^5.
```

Already J=1, x=1 gives 256/243>1; J=3, x=13 gives
1101463552/14348907>1. The ratio is unbounded with J. This is an
exact failure of the declared profile, not of an arbitrary positive
source-dependent majorant.

## Complete even resolvent

Let

```text
w_E = sum_{j>=0} E_s^j v.
```

This converges in l1 because ||E_s^j v||_1<=2^{-sj}||v||_1, and
w_E-E_s w_E=v exactly. Thus the remaining supersolution condition is
O_s w_E<=v. All even edges have been paid; this is not a finite
truncation of that repair.

It still fails. For odd J>=3 put

```text
x_J = (3^(J+1)-1)/4,
y_J = (3^J-1)/2 = (2x_J-1)/3.
```

Here x_J=2 mod3 and v_3(x_J+1)=1. The single nonnegative term
O_s E_s v in O_s w_E satisfies

```text
((O_s E_s v)(x_J)/v(x_J))^4
 = 2^(4(J-1)) (3/4)^6 (1+3^(-J))^5.
```

For J=3 the actual endpoint is x=20 and the ratio's fourth power is
1075648/19683>1. J=5 gives x=182 and
13837865795584/1162261467>1. Thus the complete even resolvent fails
on an actual odd reset, not just at its finite cutoff. The ternary spike
has moved to another affine center; the initial valuation profile does
not pay that center. This is consistent with the local-profile failures
in L7553, without extending their scope to every nonlocal function.

## Pointwise Green finiteness

The next repair is w_* in (P2), closing under both predecessor types.
It is finite at **every positive endpoint**, unconditionally. Here is
the full argument, including periodic endpoints.

An actual path m->x of length t has x=lambda_t(m)*m+B_t, B_t>=0.
Consequently lambda_t(m)^s<=(x/m)^s. At a noncyclic endpoint each
source hits at most once, so

```text
w_*(x) <= x^s K,
K = sum_{m>=1} v(m)m^(-s)
  <= 2^s zeta(b)/(1-2/3^b) < infinity.                   (P5)
```

For a periodic endpoint x with least period p, the cycle includes an
odd step. Its affine return is x=rho*x+B with B>0, hence 0<rho<1.
Every source which hits x subsequently returns every p steps, with
successive coefficient factors rho. Summing that geometric series
gives

```text
w_*(x) <= x^s K/(1-rho^s) < infinity.                  (P6)
```

No classification of positive cycles is used. Since an endpoint has at
most two predecessors, the pointwise finite nonnegative series now gives

```text
w_* = v + P_s w_*.
```

Every local inequality is therefore repaired exactly. This extends the
elementary positive-carry estimate of L7550 to the fractional weight;
its proof is included to avoid treating a formal fractional extension as
a premise. (P5) grows like x^s and supplies no summability over x.
Pointwise Green finiteness and l1 finiteness must not be conflated.

## Large-source bound and the late part

The complete operator cannot contract uniformly on l1. For every H,

```text
||P_s^H||_(l1->l1) = (3/2)^(sH).
```

The upper bound is the largest possible edge product; equality is
attained by the unit atom at m=2^H-1, whose first H steps are all odd.
This is a moving-source obstruction. It does not refute Green
summability from the one fixed v in (P2). Indeed that atom's contribution
from v, raised to the fourth power, is exactly (3/64)^H. The prescribed
source weights pay its initial all-odd prefix. No assertion about the
family's entire subsequent F_s is inferred.

A direct bound resolves one infinite part of M. The divisor identity
2^k=1+sum_(1<=j<=k)2^(j-1) gives for every integer X>=1

```text
A(X) = sum_(1<=m<=X) a(m)
     = X + sum_(j>=1) 2^(j-1) floor((X+1)/3^j)
     <= 2X+1.
```

Splitting m>=R into dyadic intervals, for every integer R>=1,

```text
sum_(m>=R) v(m) <= [4/(1-2^(-s))] R^(-s).              (P7)
```

For example, on [2^j R,2^(j+1)R) its unweighted a-mass is at most
4*2^j R and (m+1)^alpha>=(2^j R)^alpha. Summing these bounds proves
(P7), since alpha=1+s. Using lambda_H<=(3/2)^H therefore gives

```text
sum_(H>=0) sum_(m>=2^H) v(m) lambda_H(m)^s
 <= 4 / [(1-2^(-s)) (1-(3/4)^s)] < infinity.            (P8)
```

This is a proved infinite tail bound, not an extrapolation of the census.
The unresolved part is precisely

```text
M_late = sum_(H>=0) sum_(1<=m<2^H) v(m) lambda_H(m)^s.  (P9)
```

For each fixed m, (P9) retains every sufficiently late horizon. It cannot
be replaced by a new CRT representative at that horizon. Complete
dyadic periods do have the exact fair moment

```text
2^(-H) sum_(m=1)^(2^H) lambda_H(m)^s = phi_s^H,
phi_s = [2^(-s)+(3/2)^s]/2 < 1.
```

The parity-word bijection proves the equality; strict concavity of
z^s for 0<s<1 proves the inequality, since the average of 1/2 and
3/2 is one. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) That complete-period identity does not bound the
inhomogeneously weighted, fixed-source part (P9). In particular neither
this mean nor the ternary mean in the initial profile calculation licenses discarding its
small original sources. No bound for M_late was obtained.

An explicit next sufficient arithmetic target is a uniform dyadic-source
tail estimate

```text
sup_J sum_(2^k<=m<2^(k+1)) v(m)
          sum_(0<=H<=J) lambda_H(m)^s <= C*2^(-delta*k)
```

for some C<infinity, delta>0 and all k>=0. Summing in k would give M.
It is an open proposed bound, not a theorem about the finite shell values in the research account. Alternatively a summable majorant for (P9) alone would
suffice by (P8). The next work must bound this integer-sampling tail,
not repeat the already repaired local inequalities or enlarge a census.


The [[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_index|qualified stopping bridge]]
is used only for the final no-divergence implication. The original-source
constant uses [[theory/models_computation/pair_trace/L7501_split_supplier_equivalence/_index|L7501's selected reference mass]].
The pointwise argument extends the source-boundary construction in
[[theory/models_computation/pair_trace/L7550_stopped_renewal_boundary/_index|L7550]],
whose harmonic estimate is context rather than an additional premise here.
This proof is author-recorded; global summability remains an explicit gap.
