---
name: theory/g1_tower/L10577_proportional_gap_flat_denominator/_proof
desc: "An exact odd denominator obstructs a globally constant scalar output at subquadratic integral input price."
tags: []
sources: []
created: '2026-10-29T00:00:00Z'
updated: '2026-10-29T00:00:00Z'
---

# theory/g1_tower/L10577_proportional_gap_flat_denominator/_proof

***

## Source and normalization

Use the direct sources $P_\delta,C_\delta^{\rm pol}$ and projection
$\pi$ of [[theory/g1_tower/L10563_proportional_gap_scalar_deformation/_index|L10563]],
with $t^{20}=2$, $a\in\{3,5\}$, $\eta\in\{-1,1\}$,
$m=\lfloor18h/5\rfloor$, $D=\lfloor h/6\rfloor$,
and $-D\le\delta\le D+1$. Integral inputs $U_\delta\in
\mathbb Z[t][u]$ satisfy all five formal descent equations. Write

```text
F0=pi sum U_delta P_delta, G0=pi sum U_delta C_delta^pol,
N=2a^Emax, F=N F0, G=N G0,
kappa=binom(m+h+1,2)-h(h+1)-(D+1)^2.
```

[[theory/g1_tower/L10572_proportional_gap_paid_taylor_deflation/_index|L10572 supplies coefficientwise integrality of F and G]],
including the complete multiplier $N$.
[[theory/g1_tower/L10574_proportional_gap_real_first_pair/_index|L10574 supplies the source contact expression]];
its formal source remainder, before evaluation, also gives
$F\rho-G\equiv0\pmod{u^\kappa}$, where

```text
rho(u)=pi eta/a^10 [Theta_(ur)(z0)-beta^10 Theta_(ur)(beta z0)+beta^10],
r=t^26/a, z0=t^295/a^11, beta=a/2,
Theta_q(z)=sum_(n>=0) q^binom(n,2) z^n.
```

The projection weights $w_e$ are $1,1,2,2,2,2$ at
$e=0,3,8,11,15,16$ and zero elsewhere. The exponent
$3n(n+4)$ modulo $20$ always belongs to that support, as follows
by reducing $n$ modulo $20$.

## Exact necessary divisor

Suppose $F_0=C+u^gT$ with $C\in\mathbb Z\setminus\{0\}$.
For $n\ge2$ put $k=\binom n2<\min(g,\kappa)$. There is a unique
theta index at this positive triangular exponent, so

```text
[u^k]G=N C rho_k,
rho_k=eta w_e 2^floor((26k+295n)/20)
      (1-(a/2)^(n+10))/a^(k+11n+10),
e=3n(n+4) mod20.
```

At every prime dividing $a$, the factor $2^{n+10}-a^{n+10}$
is a unit. The remaining numerator factors and the power-of-two
denominator are units there as well. Therefore integrality of
$[u^k]G$ implies exactly the necessary divisibility

```text
a^max(0,k+11n+10-Emax) divides C.                    (DEN)
```

The argument retains the multiplier and sign until the final numerical
comparison. It imposes no input-degree restriction.

For globally constant $F_0$, choose the largest triangular exponent
$k<\kappa$. Its index is $O(h)$ and $k=\kappa+O(h)$. The source
parameters give

```text
kappa=(8597/900)h^2+O(h), Emax=(4673/600)h^2+O(h),
log2|C| >= (127/72)log2(a)h^2+O(h).
```

Since $P_\delta(0)=1$ and the projection weights are at most two,
$|C|\le2H$ for the total input coefficient one-norm $H$. Hence
$\log_2H=o(h^2)$ is impossible for a globally constant output,
at any input degree. At $a=3$, writing
$\gamma_*=111761/9000-(4673/600)\log_2 3$ and
$\tau_3=(8597/900)(\log_2 3-13/10)$, this bound is
$\log_2|C|\ge(\gamma_*+\tau_3)h^2+O(h)$. The complete
raw constant $NC$ exceeds the original dyadic precision by
$\tau_3h^2+O(h)$.

For an initial gap $g=\alpha h^2+o(h^2)$ only, the same proof yields

```text
liminf log2|C|/h^2 >=
max(0,min(alpha,8597/900)-4673/600) log2(a).
```

The intended gap $g=h^2$ is therefore not refuted. Nor is a distinct
construction that separately prices and divides a large final evaluated
content excluded by this raw-constant calculation.

## Finite checks and controls

The exact source coefficient test gives:

| $h$ | $\kappa$ | $k$ | $k+11n+10$ | $E_{\max}$ | Required exponent in $C$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 6 | 332 | 325 | 621 | 508 | 113 |
| 12 | 1375 | 1326 | 1908 | 1595 | 313 |
| 18 | 3045 | 3003 | 3871 | 3183 | 688 |

The checker additionally recomputes these coefficients at $h=30,60,120$
for $a=3,5$, and all source coefficient denominators at $h=6$.
These finite checks test the formulas; the preceding proof gives DEN
for every order.

Changing $\eta$ changes only a sign. The $5x+1$ ordinary denominator
is larger and its dyadic surplus is negative. The correct bank chart is
$x=(2^dM-\eta)/(a-2)$, requiring $2^dM\equiv\eta\pmod3$ at
$a=5$. The cyclic resets $8=9-1$ and $32=25+7$ are preserved.
Their bounded depths are outside the increasing-depth tape.
This theorem concerns source coefficients and does not assert that a
real theta value is the original fixed integer bank.
