---
name: theory/spine_potential/L8973_calendar_window_green_consumer/_proof
desc: "A finite calendar boundary and pointwise core payment turn signed band drift into no divergence. Complete argument and scope."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-31T20:24:32Z
---

# theory/spine_potential/L8973_calendar_window_green_consumer/_proof

***

**Verification.** Author-recorded argument only. Finite executable checks do not replace its universal reasoning.

Use the shortcut map T(x)=x/2 for even x and (3x+1)/2 for odd x,
s=1/4, lambda_t(x)=3^o_t(x)/2^t, and
v(x)=2^v3(x+1)/(x+1)^(5/4). Put B_H=[2^H,2^(H+1)) intersect positive
integers, ell(x)=max(1,floor(log_2 x)), R(x)=T^ell(x)(x),
r(x)=lambda_ell(x)(x)^s, and Ga(y)=sum_(R(x)=y)r(x)a(x).
For each original m, x_j=R^j(m), tau_0=0 and
tau_(j+1)=tau_j+ell(x_j). All weights are v(m)lambda_tau_j(m)^s.
This iterated G differs at source 1 from the birth transport Gamma_0,
which uses floor(log_2 m) including zero; it is not the section transfer
in L8965. No original price or actual future is replaced.

## Pointwise payment, including every positive cycle

Let K0=sum_m v(m)m^(-s)<infinity. Divisor-layer counting gives a
uniform O(N) bound on sum_(m in [N,2N))2^v3(m+1), so v has every
power moment below 1/4 and K0 is finite. Define

```text
U(x)=K0*x^s/[1-(3x/(3x+1))^s].
```

The ordinary endpoint Green mass W(x) is at most U(x). At a
nonperiodic endpoint each original m visits at most once and
lambda_t(m)<=x/m by positive carry. At a periodic endpoint, its
cycle contains an odd z<=x (halve until the first odd state).
Multiplying x_(i+1)=a_i x_i(1+1/(3x_i)) at odd steps, with
the even factors included, gives cycle coefficient
rho=product_(odd z)(1+1/(3z))^(-1)<=3x/(3x+1)<1.
All visits from a fixed m therefore have a complete geometric
payment with ratio rho^s. Summing over m proves W(x)<=U(x).
No classification of positive cycles is used.

Every window start is an actual ordinary time, so A_L(x)<=W(x).
For a cutoff N0, both sum_(x<N0)U(x) and
Ccore=sum_(x<N0)(r(x)-1)_+U(x) are finite.

## Finite calendar identity

For each m, transport its included starts. Interior endpoints cancel
the next start; the initial m and the first endpoint beyond L remain.
This proves GA_L=A_L-v+B_L first on finite original-source sets.
Here ||A_L||_1<=(L+1)c1^L||v||_1. Put kappa0=log_2 c1<1/4.
For t<=L, T^t(m)+1<=(3/2)^t(m+1) and
r(T^t(m))<=(T^t(m)+1)^kappa0. Thus ||GA_L||_1 is bounded by
a constant depending on L times sum_m v(m)(m+1)^kappa0, finite.
Removing the source cutoff proves the l1 identity with B_L>=0.

Assuming the stated drift, take N0=2^H0 to get

```text
(1-rho)sum_(H>=H0)A_L(B_H) <= ||v||_1+Ccore.
```

The core mass has its independent U-bound. Let L increase and use
monotone convergence to obtain Gtot finite. No extra correlation
assumption about the core entry law is needed. A bound on the
infinite arrival law alone does not establish these uniform finite
calendar inequalities: mass ratios and signed characters are not
monotone under addition of measure.

## The sampled mass consumer

Suppose Gtot=C<infinity. Each original coefficient at a sample obeys
lambda_tau_j(m)<=B(m)=(C/v(m))^4>=1. The distinct-odd-integer carry
bound of L13350 gives x_t<=m lambda_t(m)[6(t+1)]^(1/6) on every
finite distinct ordinary prefix. Let X be its largest sampled state,
including m. There are at most X distinct sample starts and each
previous window has length <=log_2(X+1). Therefore at the maximizing
sample tau_j+1<=X log_2(X+1), and

```text
X^5 <=6[mB(m)]^6 log_2(X+1) <=12[mB(m)]^6 sqrt(X),
X <=12^(2/9)[mB(m)]^(4/3).
```

Every intermediate state, including the last incomplete window,
has T^u(x)+1<=(x+1)^(log_2 3) for 0<=u<=ell(x): each step grows
x+1 by at most 3/2 and ell(x)<=log_2(x+1). Hence all distinct
prefixes lie in one finite interval. Every positive integer orbit
repeats, proving L529. Since v(m)>=(m+1)^(-5/4), the same calculation
gives EXC(8 log_2 3), with a constant depending on C. This does not
use L6000 or change L6001's qualifications.

## The stronger absolute supplier

If sum_(xi subset [0,H))|kappa|^|xi||A_L,H_hat(xi)|
<=S0 A_L(B_H) uniformly in L and sufficiently large H, L8972 gives
the drift after increasing H0, and for each such band pays every
partial window by S0 sum_(t<H)phi^t<=S0/(1-phi).
Here phi<1 by strict concavity of u^(1/4) at 1/2 and 3/2;
the partial-window character sum is a sub-sum of the nonnegative
absolute H-character sum.
The finite core's rewards are bounded and its mass is already paid.
The windows partition all ordinary times, so this stronger supplier
gives M<infinity. Gtot finite alone is not claimed to imply M finite.
Native minus has the expanding 5,7,10 cycle and loses the core proof;
native five loses the homogeneous quarter-moment contraction.
