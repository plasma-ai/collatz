---
name: research/g2_divergence/positive_density_constant/entropy_route/s09_common_total_routing
desc: |
  Theorem 9.1: for every q <= 3570000, every positive odd x prime to 3 and
  every unit class y mod 3^q, an inverse word from x to y with exactly 480000
  odd steps and total valuation K = 240000 (2 3^327501 + 1) < 3^327513, from
  two-step blocks of common slope and an explicit bound of Vandehey for
  exponential sums over powers of 2.
tags: []
sources: []
created: 2026-12-02T22:38:09Z
updated: 2026-12-03T03:40:52Z
---

# research/g2_divergence/positive_density_constant/entropy_route/s09_common_total_routing

[[research/g2_divergence/positive_density_constant/entropy_route/_index|..]]

***

**Section 9: Common-total modular routing.** This is one section of
[[research/g2_divergence/positive_density_constant/entropy_route/_index|the entropy route to an explicit density constant]]. The
index page states the standing of the whole argument, author-recorded and not
independently reviewed, and says which page holds each numbered equation and
theorem.

**Input.** The number-theoretic input is Vandehey's explicit estimate for
exponential sums along powers of two. The construction below turns that input
into an explicit modular inverse route. It uses neither a finite-cover
extrapolation nor a Collatz convergence assumption. The certificate
`certify_korobov_routing.py` checks in rational arithmetic the scalar
inequalities to which Sections 9.2 to 9.4 reduce; the elementary bounds on
$C(t)$ and on $\mathrm e$ that the text states are not coded.

**Theorem 9.1 (Explicit modular bridge).** Set

$$
b=327500,\quad N=240000,\quad
 L=2\cdot3^{b+1},\quad A=L+1,\quad
 d=2N=480000,\quad K=NA.
$$

Assume Vandehey's Theorem 5.1 for base two and moduli $3^h$, as imported in
Section 9.2 (claims checked; proof not verified). For every integer
$1\le q\le3570000$, every positive odd integer $x$ prime to
three, and every unit residue $y\pmod{3^q}$, there is an inverse Collatz word
starting at $x$, ending at $y\pmod{3^q}$, having exactly $d$ odd inverse steps
and total valuation exactly $K$. Every valuation lies between $1$ and $L$, and
every intermediate state is a positive odd integer prime to three. Moreover,

$$
K<3^{327513},\qquad
 \frac{317}{200}\,327513+4<2^{19}.
$$

**Corollary 9.2 (Even roots and ordinary time).** The same construction applies
to every positive integer $x$ prime to three, including even $x$. All newly
constructed inverse states are positive odd units. Their inverse exponents sum
to $K$, and the ordinary forward Collatz path reaches $x$ in exactly $K+d$
steps. The accelerated odd map reaches the odd part of $x$ in exactly $d$ steps,
with total valuation $K+v_2(x)$.

## 9.1 The common-slope two-step kernel

Write $I_e(x)=(2^e x-1)/3$. For $1\le a\le L$, consider the inverse block
$I_a\circ I_{A-a}$. Its inverse affine map is

$$
F_a(y)=\frac{9y+2^a+3}{2^A},\qquad
 (I_a\circ I_{A-a})(x)=\frac{2^A x-2^a-3}{9}.
$$

Choose the $N$ block labels independently and uniformly in $\{1,\ldots,L\}$.
Work first modulo $3^H$, where $H=q+2N$, starting the forward process from any
fixed unit lift of $y$. All $F_a$ send units to units. Set

$$
\phi_h(u)=\frac1L\sum_{a=1}^L
       \exp\!\left(\frac{2\pi i u(2^a+3)}{3^h}\right),
       \qquad 3\nmid u.
$$

Because the slope $9/2^A$ is independent of the label, the Fourier transform of
the $N$-block law is a phase of modulus one times a product of $N$ such factors.
A character of conductor $h$ encounters conductors

$$
h,\ h-2,\ \ldots,\ h-2(N-1),
$$

with factors of conductor at most zero interpreted as one. Multiplication of a
primitive frequency by a power of two preserves its conductor.

Since $2$ generates the units modulo every power of three, and $L=2\cdot3^{b+1}$
is a multiple of their group orders through modulus $3^{b+2}$,

$$
\phi_1(u)=-\frac12,\qquad
 \phi_h(u)=0\quad(2\le h\le b+2).
$$

The phase arising from the added three does not affect the zero. Every character
with $2\le h\le2N+b$ therefore has a zero factor: if $h\le b+2$ its own factor
vanishes, and otherwise its factor conductors fall by twos to at most $b+2$, so
one of them is $b+1$ or $b+2$; both lie in $[2,b+2]$ because $b\ge1$. At
conductor one the full
transform is $-1/2$, exactly the transform of normalized Haar measure on the
units. For a character with $h>2N+b$, all $N$ factor conductors lie in
$[b+3,H]$.

## 9.2 The explicit exponential-sum input

For $m=3^h$,
[[../library/vandehey_2016_differencing_methods_korobov_type_exponential_sums/theorem_5_1|Vandehey's
Theorem 5.1, the one imported estimate]] (claims checked; proof not verified),
specialized to base two and the prime set $\{3\}$, gives, for every $T\ge1$
and $3\nmid u$,

$$
\left|\sum_{a=1}^T \exp(2\pi i u2^a/m)\right|
 \le \bigl(\mathcal A_km^{\alpha_k}T^{\gamma_k}
      +\mathcal B_km^{-\alpha_k}T^{\nu_k}\bigr)
        (1+\log m)^{2^{-k}}.
\tag{42}
$$

There is no restriction placing $T$ below the multiplicative period. The
exponents are

$$
\alpha_k=(2^{k+2}-2)^{-1},\quad \gamma_0=0,\quad\nu_0=1,
$$

$$
\gamma_k=\frac{1+\gamma_{k-1}+\alpha_{k-1}\nu_{k-1}}
                  {2(1+\alpha_{k-1})},\qquad
 \nu_k=\frac{1+\nu_{k-1}}2+
       \frac{(1+\gamma_{k-1}-\nu_{k-1})\alpha_{k-1}}
             {2(1+\alpha_{k-1})}.
$$

Here $\mathcal A_0=1$, $\mathcal B_0=3$, and, with $C(t)=(1-3^{-t})^{-1}$ and
$\alpha=\alpha_{k-1}$,

$$
\begin{aligned}
\mathcal A_k^2&=24(\mathcal A_{k-1}+\mathcal B_{k-1})C(\alpha)
                  +6+6\mathcal A_{k-1}C(1+\alpha),\\
 \mathcal B_k^2&=2^{1+\alpha}\mathcal B_{k-1}\,3^{1+\alpha}
                    C(1-\alpha).
\end{aligned}
$$

The source parameters are $Q=3$, $M=3$, and $s=1$; in particular, $M=3$ follows
from $v_3(2^{2\operatorname{ord}_3(2)}-1)=v_3(15)=1$.

**Lemma 9.3 (Convenient coefficient bounds).** For every $k\ge1$,

$$
\mathcal A_k\le2^{k+5},\qquad\mathcal B_k\le16.
$$

*Proof.* The inequalities $C(t)<1+1/t$ for $t>0$, $C(1/2)<3$, and
$C(1+\alpha)<3$ suffice for the $\mathcal A_k$ estimate. For $k\ge2$, one has
$\alpha\le1/6$ and

$$
2^{1+\alpha}<9/4,\quad3^\alpha<5/4,\quad C(1-\alpha)<7/4.
$$

These follow respectively by raising to the sixth power; the rational checks are
$(9/8)^6>2$, $(5/4)^6>3$, and $3^5>(7/3)^6$. Consequently
$\mathcal B_k^2<(945/64)\mathcal B_{k-1} <16\mathcal B_{k-1}$. At $k=1$,
$\mathcal B_1^2=6^{3/2}C(1/2)\mathcal B_0$ with $6^{3/2}<18$ and $C(1/2)<3$, so
the cruder bound $\mathcal B_1^2<54\mathcal B_0=162<16^2$ starts the induction.

Similarly $\mathcal A_1<64$, and

$$
\mathcal A_2^2<24(64+16)7+6+18\cdot64=14598<128^2.
$$

For $k\ge3$, use $C(\alpha_{k-1})<2^{k+1}$ to obtain

$$
\mathcal A_k^2<24(2^{k+4}+16)2^{k+1}+6+18\cdot2^{k+4}
             <2^{2k+10}.
$$

After division by $2^{2k+10}$, the last left-hand side decreases in $k$ and is
already $57606/65536<1$ at $k=3$. $\square$

## 9.3 A rational conductor certificate

Let

$$
\ell_2=0.693147,\ u_2=0.693148,\qquad
 \ell_3=1.098612,\ u_3=1.098613.
$$

These rational numbers strictly bracket $\log2$ and $\log3$. The checker proves
the brackets by the positive series $\log r=2\sum_{j\ge0}z^{2j+1}/(2j+1)$,
$z=(r-1)/(r+1)$, including a rational bound on its remaining tail. Put

$$
\ell=\ell_2+(b+1)\ell_3,\quad
 u=u_2+(b+1)u_3,\quad H_* =4050000.
$$

Since $(8/3)^{16}>1+H_*u_3$ and $\mathrm e>8/3$, $\log(1+h\log3)<16$ for every
$h\le H_*$.

For $k=0,\ldots,12$, define rational upper bounds

$$
a_0=0,\ c_0=u_3,\qquad
 a_k=(k+5)u_2,\ c_k=4u_2\quad(k\ge1),
$$

and $t_k=20+16\cdot2^{-k}$. On the integer interval

$$
J_k=\left[
 \left\lceil\frac{c_k+(\nu_k-1)u+t_k}{\alpha_k\ell_3}\right\rceil,
 \left\lfloor\frac{(1-\gamma_k)\ell-a_k-t_k}{\alpha_ku_3}\right\rfloor
 \right],
\tag{43}
$$

both logarithms of the two normalized terms in (42), with $T=L$, are at most
$-t_k$. Thus

$$
|\phi_h(u)|\le2\mathrm e^{-20-16\cdot2^{-k}}
                      \mathrm e^{16\cdot2^{-k}}<\mathrm e^{-19}\quad(h\in J_k).
\tag{44}
$$

All quantities in (43) are rational. Their exact computation gives overlapping
intervals covering $[327503,4055466]$. In particular they cover every required
conductor $b+3\le h\le H\le4050000$. The certificate prints the interval
endpoints.

## 9.4 Fourier inversion and integer legality

Let $\mu$ be the $N$-block law modulo $3^H$ and let $u_H$ be uniform measure on
its unit residues. The preceding cancellations give equality of their Fourier
transforms at conductors at most $2N+b$. At every other character, (44) bounds
the transform of $\mu$ by $\mathrm e^{-19N}$, while that of $u_H$ vanishes.
Fourier inversion gives

$$
|\mu(r)-u_H(r)|\le\mathrm e^{-19N}.
$$

The exact scalar margin is

$$
19N-H_*u_3=110617.35>1.
$$

Hence $3^H\mathrm e^{-19N}<\mathrm e^{-1}<1/2$. At every unit $r$,

$$
\mu(r)>\frac{3/2-1/2}{3^H}=3^{-H}>0.
\tag{45}
$$

Apply (45) at the given root $x\pmod{3^H}$. Some block word $w$ satisfies

$$
F_w(y)\equiv x\pmod{3^{q+d}}.
$$

Its common slope is $3^d2^{-K}$, so its inverse endpoint is an integer congruent
to $y\pmod{3^q}$. Full composite integrality implies every intermediate inverse
value is integral: reduce its numerator modulo three to check the first step,
substitute the resulting integer, and continue. A positive odd integral input
has a positive odd integral inverse output. A nonterminal multiple of three
could not admit the following inverse step, because its next numerator would
equal $-1$ modulo three. The last state is a unit by its prescribed residue.
Thus all the claimed ordinary-integer legality conditions hold. The proof never
used oddness of the initial root in its congruence or positivity arguments:
whenever $e\ge1$ and $x>0$ is an integer, an integral $(2^ex-1)/3$ is positive
and odd. Each inverse step is traversed forward by one $3n+1$ operation and $e$
halvings. This proves the ordinary-time assertion of Corollary 9.2. When the
initial root is even, the last accelerated odd step performs the additional
$v_2(x)$ halvings and ends at its odd part, which proves the remaining
assertion.

Finally,

$$
K=1440000\cdot3^{327500}+240000<3^{327513},
$$

and $\log_2 3<317/200$ proves the stated tower gate. This completes the proof of
Theorem 9.1.
