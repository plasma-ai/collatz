---
name: theory/g1_tower/L10563_proportional_gap_scalar_deformation/_proof
desc: "Scalar deformation preserves exact source precision and gives cheap nonzero evaluated inputs, without a scalar escape conclusion."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L10563_proportional_gap_scalar_deformation/_proof

***

## Definitions and consumed premises

Work in $F=\mathbb Q(t)$ with $t^{20}=2$, using the real positive root
only for ordinary coefficient estimates and the ramified dyadic root for
valuations. Let $a\in\{3,5\}$ and $\eta\in\{-1,1\}$. Write

```text
r=t^26/a, beta=a/2, z0=t^295/a^11, z1=t^275/a^10=beta z0,
Theta_q(z)=sum_(n>=0) q^(n(n-1)/2) z^n,
X(u)=eta/a^10 [Theta_(ur)(z0)-beta^10 Theta_(ur)(z1)+beta^10].
```

This is a well-defined formal series in $u$ with coefficients in $F$.
The specialization at $u=1$ means its dyadically convergent value when
used for the compatible bank; it is not a real-value identification.

Let $\pi(\sum c_et^e)=c_0+c_3+2(c_8+c_{11}+c_{15}+c_{16})$,
$\rho(u)=\pi X(u)$, $m=\lfloor18h/5\rfloor$, $D=\lfloor h/6\rfloor$,
$-D\le\delta\le D+1$, and $m_0=m-\delta$, $m_1=m+\delta$.
[[theory/g1_tower/L3693_proportional_gap_asymmetric_windows/_index|L3693 supplies the safe integral sources and their complete heights]].
Use its polynomial

```text
H_delta(v)=product_(s=0,1; K=m_s+1,...,m+h) (v-q^(-K)/z_s),
T(v^i)=q^(-i(i+1)/2) v^i,
A_delta=(T H_delta)(1).
```

Define $B_s$ by truncating $(T H_\delta)(z)\Theta_q(z_sz)$ through
its degree $m_s$ and then setting $z=1$; put
$C_\delta=\eta a^{-10}(B_0-\beta^{10}B_1+\beta^{10}A_\delta)$.
All these definitions use $q=ur$. Normalize by

```text
S_delta=2hm+h^2+h-delta^2,
F_delta(u)=z0^(h+delta) z1^(h-delta) (ur)^S_delta,
P_delta=F_delta A_delta, R_delta=F_delta C_delta.
```

The elementary-symmetric expansion has no negative $u$ exponents, so
$P_\delta,R_\delta\in F[u]$. In particular the factor $u^{S_\delta}$
is part of the deformation. The degree of $P_\delta$ is
$2hm-h^2-\delta^2$; the maximum is $L=2hm-h^2$.

The support of $X(u)$ in the basis $1,t,\ldots,t^{19}$ is contained in
$E=\{0,3,8,11,15,16\}$: the exponent of $t$ in its $n$th theta term
is $3n(n+4)$ modulo 20. Thus the five identities

```text
pi(t^e A)=pi(t^e)pi(A), e=3,8,11,15,16
```

imply $\pi(AX(u))=\pi(A)\rho(u)$ coefficientwise. Applied to
$A=\sum U_\delta P_\delta$, these identities define $M_h(u)$, a
five-row matrix on $20N$ rational polynomial coordinates, $N=2D+2$.
Its integral degree-$d$ kernel consists of tuples in $\mathbb Z[t][u]$.

[[theory/g1_tower/L10562_proportional_gap_rational_parameter_price/_index|L10562 supplies the exact normalization and original weighted-price identity]]
used below. Its rational-parameter regrouping is not used as a homomorphism:
the present deformation is direct substitution $q=ur$ before expansion.

## Exact remainder and finite precision

Put $k_0=m+h+1$. For either theta source the normalized remainder is

```text
sum_(k>=k0) q^[binom(k,2)-2hk+S_delta]
  z0^(h+delta) z1^(h-delta) z_s^(k-2h)
  product_(j,K in window j) [1-(z_s/z_j)q^(k-K)].             (1)
```

To derive (1), factor $q^{-k}/z_s$ out of each of the $2h$ factors
of $H_\delta(q^{-k}/z_s)$. The terms between $m_s+1$ and $m+h$
vanish at the window nodes. Every remaining $k-K$ is positive. Since
$k_0>2h$, the least $u$ exponent is

```text
kappa_delta=binom(k0,2)-2hk0+S_delta.
```

In $P_\delta X-R_\delta$ its coefficient is exactly

```text
eta/a^10 r^kappa_delta z0^(h+delta) z1^(h-delta)
  [z0^(k0-2h)-beta^10 z1^(k0-2h)].                       (2)
```

The second term in the brackets has smaller dyadic valuation, because
$z_1=\beta z_0$ and $v_2(\beta)=-1$. It cannot cancel. Each nonconstant
factor in (1) has positive valuation: its least possible value is
$(13/10)(k-K)-1>0$. Increasing $k$ also increases the leading valuation.
Consequently, with $v_{20}=20v_2$,

```text
v20(P_delta(1) X(1)-R_delta(1))
  =26 kappa_delta+275k0+20(h+delta)-200.                   (3)
```

Let $D_\delta$ be the safe-source dyadic denominator exponent and
$e_\delta=20\lceil D_\delta/20\rceil-D_\delta$. L10562 gives
$F_\delta(1)/s_\delta=t^{-e_\delta}a^{-E_\delta}$, hence the safe
field precision is (3) plus $e_\delta$. Scalar projection therefore has
the conservative bound

```text
K_h=ceil((min_delta [26 kappa_delta+275k0+20(h+delta)-200+e_delta]-16)/20).
```

It gives $K_6=814$, $K_{12}=2562$ and $K_{18}=5111$. In particular
$(13/10)\kappa_\delta$ alone is not the finite source precision.

## Uniform coefficient bound and a nonzero evaluated input

Factor $f_k=2^{\lfloor13k/10\rfloor}/a^k$ from coefficient $u^k$ of
$M_h$. A summand chooses at most $2h$ nodes. Writing
$z_0=2^{14}t^{15}/a^{11}$ and $z_1=2^{13}t^{15}/a^{10}$ shows that
its remaining denominator divides $a^{22h}$. The remaining dyadic
exponent is at most $30h+O(1)$, and there are at most $2^{2h}$ subsets.
The fixed projection and basis shifts cost only a constant factor.

In a degree-$d$ coefficient equation a multiplier shift $s$ contributes
$f_{k-s}/f_k=a^s2^{\lfloor13(k-s)/10\rfloor-\lfloor13k/10\rfloor}$.
Multiplying the equation by $a^{22h}2^{\lceil13d/10\rceil}/f_k$ makes
its entries integral, bounded in absolute value by

```text
B=2^ceil(32h+13d/10+10) a^(22h+d).                        (4)
```

Set $d=10h$. There are $n=20N(d+1)$ unknowns and at most
$R=5(L+d+1)$ equations. Since $N\ge h/3+1/3$ and $m\le18h/5$,

```text
n-2R >= (14h^2-80h-10)/3 > 0, h>=6.
```

Pigeonhole the integer box $[0,T]^n$, $T=3nB+1$, under the integral
coefficient matrix. The number of images is at most $(2nBT+1)^R$,
less than $(T+1)^n$, so their difference supplies a nonzero integral
kernel tuple of coefficient height at most $T$. For fixed $a$,
$\log_2 T=O(h)$. Its weighted coefficient norm
$\sum_{\delta,e,s}2^s|U_{\delta,e,s}|$ also has logarithm $O(h)$.

Choose a nonzero kernel tuple minimizing this integer norm. If $U(1)=0$,
then $U=(u-1)V$ with $V$ integral, of smaller degree, and $M_hV=0$.
For any nonzero component with first nonzero coefficient $v_j$,
the reverse triangle inequality gives

```text
sum_s 2^s |[(u-1)V]_s|
  >= sum_s 2^s |V_s| + 2^(j+1)|v_j|.
```

Summing over components makes the inequality strict, contradicting
minimality. Thus this cheap tuple has $U(1)\ne0$.

The corresponding multipliers of the original safe sources are

```text
v_delta=2 a^(Emax-E_delta)t^(-e_delta)U_delta(1).           (5)
```

They are integral because $2t^{-e_\delta}=t^{20-e_\delta}$.
The held uniform identity $X_\delta=E_\delta\log_2a+O(h)$ cancels
$E_\delta$ in (5) against the original source weight. Since
$E_{\max}-E_{\min}=(37/120)h^2+O(h)$, the complete weighted price is

```text
log2 ||v||_original <= (37/120)log2(a) h^2+O(h).           (6)
```

The multiplier is nonzero. This proof does **not** show that its two
scalar outputs are nonzero, or produce two independent outputs.

## Scope, controls and verification

The finite counterspace in L10564 demonstrates the missing implication
in the actual module. If two independent scalar outputs met the useful
cofinal bound, L10562's consumer would exclude the same rational bank
and hence the same positive integer bank at every prefix. The present
short-input argument alone supplies no such contradiction.

Changing $\eta$ negates $C$ and $\rho$ and preserves all prices and
ranks. At $a=5$ the useful price allowance is negative. Its correct bank
chart is $2^dM\equiv\eta\pmod3$. The cyclic resets $8=9-1$ and
$32=25+7$ have bounded depths and are outside the increasing-depth tape.

This is an author-recorded argument. The retained evidence checks exact
normalizations, finite floors, controls and the counterexamples; the
uniform box argument is the proof above, not an extrapolation from tests.
