---
name: theory/g0_cycles/L2337_single_two_joint_clocks/_proof
desc: "A forced ones tail yields two exact valuations; neighboring head renewals lose the high-terminal hypothesis."
tags: []
sources: []
created: 2026-10-26T23:00:00Z
updated: 2026-10-26T23:03:59Z
---

# theory/g0_cycles/L2337_single_two_joint_clocks/_proof

Write $B=2^H$ and $c=B-1$. Until the first exponent two, the
iteration has the explicit form

$$z_j=c+(3/2)^j(v-c).$$

The first $J-1$ valuations are one and the next is two exactly when
$c-v=2^J a$ with $a$ odd and $Q=3^J a+c$ divisible by four.
Since $0<v<c$, this forces $J<H$. Write $L=H-J$ and
$a=2^L-b$, so $v=2^Jb-1$. The seed inequality is exactly
$b$ odd and $0<3b\le2^L-1$. The upper equality is allowed.

After the exponent two,

$$z_J=c-Q/2.$$

If $\eta=\nu_2(Q)\ge2$, the subsequent forced string of normal ones
has length $k=\eta-2$. At its end the next numerator is

$$3z_{J+k}-c=-2V,\qquad
V=3^{\eta-1}(Q/2^\eta)-c.$$

The state is already negative after crossing, and remains negative at
every subsequent normal step. Thus $V>0$ for the reconstructed crossing
word. Its terminal valuation is $\ell=1+\nu_2(V)$ and its output
magnitude is $s=V/2^{\nu_2(V)}$. This proves the asserted bijection,
including all earlier exact valuations.

## A useful output estimate

Set $m=J+k+1$ and $p=3^J+2^J$. Telescoping the word gives

$$R=3^{k+1}p-2^{m+1},\qquad
cR=3^m v+2^{m+\ell}s.$$

Equivalently, with $X=Q/2^{k+2}$,

$$3^Jv=cp-2^{m+1}X,\qquad
2^{\ell-1}s=3^{k+1}X-c.$$

For a high event the integer $Z=(3^{k+1}X+1)/B$ satisfies
$Z-1=2^{\ell-1-H}s$. From $v>0$,

$$Z<\frac1B+\frac cB\frac{3^{k+1}p}{2^{m+1}}
 <\frac{3^{k+1}p}{2^{m+1}}<(3/2)^m.$$

The middle inequality uses $3^{k+1}p/2^{m+1}>1$.
In particular $s<Z<(3/2)^m$.

## All positions in the strips $L\le3$

For $L=1$ there is no admissible $b$. For $L=2$, necessarily $b=1$,
$a=3$ and $v=2^J-1$. Even $J$ gives $\eta=1$, so no word.
For odd $J\ge3$, the elementary lifting-the-exponent identity gives

$$\eta=\nu_2(3^{J+1}-1)=2+\nu_2(J+1)<H.$$

The term $2^H$ does not change that valuation. For odd $J\ge7$,
$k=\nu_2(J+1)\le\log_2(J+1)\le(J-1)/2$, and hence

$$s<(3/2)^m\le(3/2)^{(3J+1)/2}<2^J-1=v.$$

The squared last inequality holds at $J=7$ because
$3^{22}<2^{22}127^2$. Its left side grows by $27/8$ per increment
of $J$, while $(2^J-1)^2$ grows by more than four. The bases
$J=1,3,5$ have respectively $(\eta,\ell)=(4,3),(4,2),(3,3)$;
none is high at height $J+2$.

For $L=3$, $b=1,a=7$. Even $J$ again gives $\eta=1$; odd $J$
gives $\eta=2$, $k=0$ and $m=J+1$. For $J\ge3$,
$s<(3/2)^{J+1}<2^J-1$; its base is $(3/2)^4<7$ and its
growth ratio is smaller than two. At $J=1$, $\ell=3<H=4$.

## Neighboring events lose highness

Keep $(L,b)$ fixed and increase $J$ by two. Then

$$Q_+=9Q+8-5B,\qquad B_+=4B.$$

The predecessor satisfies $9Q_-=Q-8+5B/4$.
If $H\ge6$ and $\eta\ge4$, both $Q_-$ and $Q_+$ have
valuation three. Their terminal expressions are

$$V_-=2^{\eta-3}X-3\,2^{H-5},\qquad
V_+=81\,2^{\eta-3}X+10-77\,2^{H-3}.$$

Assume the current event is high. Thus
$3^{\eta-1}X\equiv-1\pmod{2^H}$. The predecessor clock is

$$\nu_2(V_-)=
\begin{cases}
\eta-3,&\eta<H-2,\\
H-5,&\eta>H-2,\\
H-4+(\eta\bmod2),&\eta=H-2.
\end{cases}$$

In the equality case, $\nu_2(X-3)$ is one for even $\eta$ and
two for odd $\eta$, since
$3^{\eta-1}(X-3)\equiv-1-3^\eta\pmod{2^H}$.
Every displayed value is strictly below $H-2$.
For the successor, direct reduction of $V_+$ modulo eight gives
$\nu_2(V_+)=2$ when $\eta=4$, and one when $\eta\ge5$.
This proves the claimed isolation. The other head cases likewise give a
low successor: $\eta=2$ gives $(\eta_+,\theta_+)=(2,1)$;
$\eta=3$ gives $\eta_+=H$, with $\theta_+=1$ for even $H$
and two for odd $H$.

An exact crossing witness has $L=58$, $b=90708549361072325$:

| $J$ | $H$ | $\eta$ | $\theta$ | $s$ |
| --- | --- | --- | --- | --- |
| 3 | 61 | 3 | 5 | 196498620778668253 |
| 5 | 63 | 8 | 65 | 13 |
| 7 | 65 | 3 | 1 | 245294725304223424213 |

The middle event is high and the neighbors are not. This does not
contradict the seed-return comparison: the middle output is small.
It refutes transferring that comparison's high-event premise to a
neighbor in an induction along $J$.

For completeness, high head clocks have an exact spacing law:
if $e\ge4$ and $H\ge e$, then $\eta\ge e$ iff
$a3^J\equiv1\pmod{2^e}$. The order of three modulo $2^e$
is $2^{e-2}$; its powers are exactly the odd residues congruent to
one or three modulo eight. A root exists iff $a$ has one of these
two residues, and then $J$ occupies one class modulo $2^{e-2}$.
This spacing does not exclude an isolated event arbitrarily far away.

**Verification record.** Complete author argument, with finite executable
checks linked from the claim. No independent review or uniform bound for
unrestricted height gaps is asserted.
