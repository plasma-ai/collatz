---
name: theory/g0_cycles/L8635_ternary_free_paired_fuel/_proof
desc: "Exact phase-corrected fuel laws, an ordinary low-debt counterexample and unbounded native reset prices."
created: 2026-10-29T13:40:00Z
updated: 2026-10-29T13:40:00Z
---

# theory/g0_cycles/L8635_ternary_free_paired_fuel/_proof

***

## Exact native quantities

Use $Y=2^dX+L$, $d>0$, and the four phases in the statement. The
literal native row with exponents $a,b$ is

$$d'=d+a-b,\qquad
L'=\frac{3L+1-2^d}{2^b}.$$

For $L=-M<0$ the shifted carry $U=17M+h_p2^d-h_q$ is a positive
even integer. Positivity follows already from
$17+2\min h-\max h=20>0$. Every output $U'$ is divisible by three.
The six phase edges give the exact table

$$17+2^ah_{p'}-3h_p=\kappa(p,a),\qquad
2a+C_{p'}-C_p-3=E(p,a),$$

where $C=(0,1,2,1)$ and the only nonzero entries are
$\kappa(B,2)=210,\kappa(O_1,2)=126$ and
$E(B,2)=2,E(O_1,2)=1$. Substitution into the carry recurrence gives

$$2^bU'=3U+\kappa(p,a)2^d-\kappa(q,b).\tag{1}$$

This uses multiplier three and positive unit forcing. The same constants
do not give a sign-independent descent theorem.

Put $\lambda=\log_2(81/64)/6$, $c=(1-\lambda)/2$ and
$R=(3U+\kappa(p,a)2^d-\kappa(q,b))/(3U)>0$. Since
$\log_2U'-\log_2U=\log_2 3-b+\log_2R$ and
$3(1-c)=\log_2 3$, the dyadic fuel

$$\Phi_1=2d-\log_2U-\lambda f+C_p-cC_q,\qquad f=v_2(U),$$

satisfies

$$\Delta\Phi_1
=E_L-cE_R-\log_2R-\lambda(f'-f+b).\tag{2}$$

Now set $u=v_3(U)$ and $S=U/3^u$. The integer
$U/(2^f3^u)$ is positive and coprime to six. Its logarithm $g$
satisfies $f+g=\log_2S$. Thus the precisely defined second fuel is

$$\begin{aligned}
\Psi&=2d-\log_2M-\lambda\log_2S,\\
\Phi&=2d-\log_2U-\lambda\log_2S+C_p-cC_q.
\end{aligned}$$

Substituting
$\log_2S'-\log_2S=\log_2U'-\log_2U-(u'-u)\log_2 3$
in (2) proves

$$\boxed{\Delta\Phi
=E_L-cE_R-(1+\lambda)\log_2R
+\lambda\log_2 3\,(u'-u-1).}\tag{3}$$

If both kicks vanish, $R=1$ and $u'=u+1$, so (3) vanishes.
The comparison needed by a cumulative argument is

$$\Psi-\Phi=\log_2(U/M)-C_p+cC_q.\tag{4}$$

Equation (3) is accounting, not a lower bound on its accumulated losses.

## Initial reserve and a low-debt failure

At a crossing from positive $L$ to negative carry, the new state has
$M/2^d<2^{-a}\le1/2$. Consequently
$U<(143+17/2)2^d<2^{d+8}$. Since $S\le U$,

$$\Psi>(1-\lambda)d+1-8\lambda.\tag{5}$$

This gives the entrance reserve only. The positive ordinary pair
$(417,3337)$ starts at $(d,L,p,q)=(3,1,B,T)$ and has native words

$$\alpha=2212211,\qquad\beta=2112222.$$

It ends at $(449,1783)$ with state $(2,-13,O_2,B)$.
All intervening debts are positive; the first row crosses to negative
carry. At the endpoint $U=720,u=2,S=80$ and

$$\Psi=\log_2(16/13)-\lambda\log_2 80<0.$$

Indeed $\lambda>1/18$ follows from $81^3>2\cdot64^3$,
$\log_2 80>6$, and $(16/13)^3<2$. Its complete allowed tail is

$$(2,-13,O_2,B)\longrightarrow(3,-21,T,O_1)
\longrightarrow(4,-35,B,O_2),$$

then a forbidden right exponent. Every state remains in $M<4^d$.
This refutes unrestricted positive $\Psi$, not the seeded cone bound.

## The dyadic refill is paid

For $d=12+8r$, $r\ge0$, let
$L=(2^d-101)/17$ with initial phases $(B,B)$. This is an ordinary
positive crossing seed. The native rows $(1,1),(1,2)$ give, at the
second row,

$$U=6(18\cdot2^d+7),\quad f=1,\quad u=1;
\qquad U'=81\cdot2^d,\quad f'=d,\quad u'=4.$$

The row has only the right $O_1$ kick. Its $\Phi_1$ loss contains
$-\lambda(d+1)$ and is unbounded. For $\Phi$, instead,

$$\Delta\Phi=-c-(1+\lambda)\log_2R+2\lambda\log_2 3,\qquad
R=\frac1{1+7/(18\cdot2^d)},$$

which is uniformly bounded. All continuations of this dyadic family
are already confined by
[[theory/g0_cycles/L8627_frozen_prefix_cone_families/_index|the frozen-prefix argument]].
That earlier theorem is contextual, not a premise for the identities here.

## Ternary precision can still be erased without bound

For $m\ge1$, put $e=24m+3$, $N=16m+2$ and
$L=(3\cdot2^e-143)/17$, with seed phases $(B,B)$.
The common prefix $22(1122)^{4m}$ reaches phases $(B,B)$, debt $e$,
and $U=70\cdot3^N$, so $u=N,S=70$. The native unequal row $(1,2)$
gives

$$U'=\frac{105(3^N-1)}2,\quad u'=1,\quad
(d',p',q')=(e-1,O_1,T).$$

It costs

$$\Delta\Phi=-(1-\lambda)
-(1+\lambda)\log_2(1-3^{-N})-\lambda N\log_2 3\longrightarrow-\infty.$$

An ordinary lift is obtained from the exact left cylinder of
$22(1122)^{4m}1$ and $Y=2^eX+L$. Every output carry has the required
parity, forcing the native right word $22(1122)^{4m}2$.
No separate prime choices or rational forcing are used.

Along the pure stretch,
$U\le(9/4)(81/64)^{4m}105\cdot2^e<2^{e+2m+8}$ and
$M<2^{e+2m+4}$. The last row decreases $U$. Using
$\lambda<1/16$, even the conservative debt $e-1$ gives
$\Psi>(326m-59)/16>0$. The family therefore does not refute the
high-debt candidate. Moreover its output has $v_2(U')=2$ at phase
$T$, so the next right row is forbidden. The
[[theory/g0_cycles/L8637_continuing_paired_fuel_packets/_index|continuing erasure family]]
shows that restricting to live rows does not restore bounded per-row cost.

## Evidence and scope

The exact replay checks the ordinary counterexample, 21 dyadic parameters
$d=12,20,\ldots,172$, and twelve terminal-loss parameters $m=1,\ldots,12$.
The symbolic identities and families above supply their infinite ranges.
Logarithmic diagnostics are not used to certify a sign: all claimed finite
positive signs use $M^{16}S<2^{32d}$, which suffices because
$0<\lambda<1/16$ and $S\ge1$. Ordinary integrality is essential to
$S\ge1$ and to every valuation. These are finite open pairs, not closed
source cycles.
