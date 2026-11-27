---
name: theory/g1_tower/L10766_balanced_adjacent_transfer_obstruction/_proof
desc: |
  Author proof of L10766, with integrality and control scope explicit.
tags: []
sources: []
created: 2026-10-28T21:43:06Z
updated: 2026-10-28T21:43:06Z
---

# theory/g1_tower/L10766_balanced_adjacent_transfer_obstruction/_proof

***

An adjacent transfer changes $(K_i,K_{i+1})$ to
$(K_i+1,K_{i+1}-1)$ or the reverse, with indices read cyclically.
The letters remain positive; a one-letter word has no such transfer.

First suppose the original word is $W^v$, $v\ge2$. Put
$x=2^{\sum W}$, $y=Q^{|W|}$. Its numerator and denominator are divisible
by $P=(x^v-y^v)/(x-y)>1$. Rotate so that the transferred pair does not
cross the starting position. The transfer changes the numerator by one
signed monomial $2^aQ^b$, which is coprime to $P$. Hence the modified
numerator is coprime to $P$, and its periodic point is nonintegral.

It remains to consider $\gcd(N,t)=1$. For $t\ge4$, let $z$ be the
modified balanced word and put $Z=\max(Q,2^{N/t})$. We claim

$$\gcd(S_z,\Delta)\le24Z^{t-\lceil t/3\rceil}. \tag{1}$$

Choose $1\le\ell<t$ with $\ell N\equiv-1\pmod t$. The lower
balanced word and its $\ell$-rotation are the lower and upper mechanical
words, differing by a swap at the cyclic boundary. If $b$ is the prefix
slot changed by the transfer, the three possible numerator-difference
slots between $z$ and its $\ell$-rotation are $0,b,b-\ell$ modulo $t$.
Take the largest circular gap between these at most three slots. Its
length is at least $\lceil t/3\rceil$. Cut one letter before the first
slot following that gap. The three slots are now internal prefix slots
in an interval of length $L\le t-\lceil t/3\rceil$.

The numerator difference is a sum of three signed monomials
$2^aQ^{t-1-j}$. A prefix of a rotated balanced word differs from $(N/t)j$
by less than one. Including the transfer and the smaller prefix at the
balanced swap gives $(N/t)j-2\le a\le(N/t)j+1$. Factor out the least
power of two and the least power of $Q$ from the three terms. Each
remaining term is at most $8Z^L$, so the residual integer $H$ has
$|H|\le24Z^L$. It is nonzero: equality of the two rotated numerators
would make $z$ invariant under $\ell$-rotation by L10764. Since
$\gcd(\ell,t)=1$, $z$ would be constant, contradicting $t\nmid N$.
Every common divisor of $S_z$ and $\Delta$ divides $H$, by rotation
invariance and coprimality to $2Q$. This proves (1).

Suppose now that $z$ closes in positive integers with $Q=3^d$.
Set $\varepsilon=N-dt\log_2 3$. Multiplying its edges and using
$m_i\ge1$ gives

$$0<\varepsilon\le\frac{t}{Qm_{\min}\ln2},\qquad
Q<2^{N/t}\le Q+1.$$

L328 at denominator $dt$ gives

$$\varepsilon>\frac1{360(dt)^{133/10}},\qquad
\Delta>\frac{(\ln2)Q^t}{360(dt)^{133/10}}. \tag{2}$$

Integral closure requires $\Delta=\gcd(S_z,\Delta)$. Combine (1)--(2),
take logarithms, and use $\ln(1+1/Q)<1/Q$ to obtain

$$\frac{d\ln3}{3}<\frac{\ln(8640/\ln2)}t
 +\frac{133}{10}\frac{\ln d+\ln t}{t}+\frac1Q.$$

For $t\ge4$, the elementary bounds $\ln3>1$, $1/2<\ln2<1$,
$\ln(8640/\ln2)<15$, and $\ln t/t\le\ln4/4<1/2$ imply

$$\frac d3<\frac{57}{5}+\frac{133}{40}\ln d.$$

At $d=128$ the right side is less than $34.675$, whereas $128/3>42$.
The difference between the left and right sides increases thereafter,
since $1/3-133/(40d)>0$.

For $t\le3$, (2) and the product estimate give

$$3^d<\frac{360}{\ln2}d^{133/10}t^{143/10}<2^{34}d^{14}.$$

At $d=128$, this contradicts $3^{128}>2^{192}>2^{132}$, and
$3^d/d^{14}$ increases for all larger integer $d$. This covers every
period, including all repeated balanced words through the first argument.

The sparse algebra applies to both controls; the numerical $d\ge128$
exclusion is asserted only for the native positive-three sign. It does
not exclude many coordinated prefix changes. In the five control,
$(2,2,3)$ transfers to the integer cycle $(1,3,3)$ at source $17$.


## Verification record

Author-recorded complete argument for the statement above. The shared exact evidence checks the specified identities, fixtures, and finite domains. It is not an independent review or a proof by finite enumeration. The dependency roles on the claim card identify all imported mathematical premises.
