---
name: theory/g0_cycles/L10317_single_orbit_clock_resets/_proof
desc: Affine conjugation proves the repetition budget, and compatible congruences produce arbitrary clock resets along an explicit ordinary word.
tags: []
sources: []
created: 2026-10-28T09:45:22Z
updated: 2026-10-28T09:45:22Z
---

# theory/g0_cycles/L10317_single_orbit_clock_resets/_proof

***

For the return $(Pn+C)/Q$ put $d=P-Q$ and $Z(n)=dn+C$.
Direct substitution gives $Z(\mathrm{next})=(P/Q)Z(n)$.
For an ordinary word, $P,d,C$ are odd and $Q$ is a power of two.
After $k$ literal repetitions, its odd endpoint has even $Z$, so
$Q^kZ(\mathrm{end})=P^kZ(n)$ implies $2Q^k\mid Z(n)$.
Since $Z(n)>0$ and $P/Q>1$,

$$
(P/Q)^k\le(Z(n)/2)^\eta,\qquad
\eta=\frac{\log(P/Q)}{\log Q}
=\frac{\ell\log_2 3}{E}-1\le\log_2(3/2),
$$

using $E\ge\ell$. This is a budget for a fixed word, with its own
$d,C$; it does not claim uniformity over changes of word.

## Explicit resetting return

Use the coefficients

$$
P=531441,\ C=607537,\ Q=131072,\quad
R=59049,\ S=70025,\ T=65536,\quad d=P-Q=400369.
$$

Write $A(z)=(Pz+C)/Q$ and $B(z)=(Rz+S)/T$. The block words are

$$
\begin{aligned}
e_A&=(2,1,2,1,2,3,1,3,1,1,2,1),\\
f_A&=(1,1,1,1,1,2,2,1,1,1,1,1),\\
f_B&=(1,1,1,1,2,2,1,2,1,1).
\end{aligned}
$$

For any word $w$ of length $l$ and total exponent $E_w$, its ordinary
affine numerator is
$N(w)=\sum_{j=0}^{l-1}3^{l-1-j}2^{S_j}$, so its return is
$(3^l y+N(w))/2^{E_w}$. Substitution gives

$$
N(f_Be_A)=PS+CT,\quad E_{f_Be_A}=33,\qquad
N(f_Ae_A)=C(P+Q),\quad E_{f_Ae_A}=34.
$$

Thus the displayed 22-row word has return $A(B(y))$, and the 24-row
word $f_Ae_A$ has return $A^2(y)$. These are single-coordinate affine
identities; either identity alone would not guarantee integral prefixes.

Given $t\ge18$, choose a sufficiently large positive integer $z$ solving

$$
dz+C\equiv2^t\pmod{2^{t+1}},\qquad
z\equiv ST^{-1}\pmod R.
$$

The two moduli are coprime, and $d,T$ are invertible in their respective
congruences. The first congruence makes $z$ odd. Put $y=(Tz-S)/R$;
choosing $z$ large makes $y>0$, and $y$ is odd integral. Since
$Pz+C=Qz+(dz+C)$, the value $A(z)$ is odd integral for $t\ge18$.

The entire word is literal. To see the general endpoint implication,
write its last numerator as $3N(w^-)+2^{S_{l-1}}$. If
$3^ly+N(w)\equiv2^{E_w}\pmod{2^{E_w+1}}$, reducing modulo
$2^{S_{l-1}+1}$ gives
$3^{l-1}y+N(w^-)\equiv2^{S_{l-1}}\pmod{2^{S_{l-1}+1}}$.
Repeat backwards. Every intermediate value is odd integral, and the
positive forward recurrence makes it positive. Hence every displayed
exponent is the exact valuation of its ordinary row.

Finally, with $Z(y)=dy+C$,

$$
T Z(B(y))=RZ(y)+31976931744,\qquad
v_2(31976931744)=5.
$$

The left side has valuation $t+16>5$, so $v_2 Z(y)=5$.
Also $Z(A(z))=(P/Q)Z(z)$ gives valuation $t-17$ at the endpoint.
For $t>22$ this is an upward reset; allowing arbitrarily large $t$
proves the stated unboundedness. The word gain is $3^{22}/2^{33}>1$.

## The exact limitation

The construction refutes monotone depletion of this clock, even for
expanding ordinary returns. It does not control source size. The tested
sources have gains below $6y^2$, consistent with the open global bound.
No closure equation makes these paths periodic. Offset, negative and
multiplier-five controls are therefore not excluded by this statement.

A more elementary pointwise budget fails too. For
$B(n)=(n+1)(3/2)^{2(v_2(n+1)-1)}$, an exponent-one step has
$(3/2)B(\mathrm{next})=B(n)$. But the literal descent $41\to31$
has exponent two and

$$
B(41)=42,\qquad (3/4)B(31)=19683/32,
\qquad\frac{(3/4)B(31)}{B(41)}=6561/448>1.
$$

The source-sensitive global estimate requires additional information
beyond either of these clock budgets.
