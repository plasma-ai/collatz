---
name: theory/g2_divergence/native_remainder/L9148_native_terminal_consumer/_proof
title: Proof of L9148
desc: A fixed half-original, legal terminal shadows, and bounded exact count and carry give divergence and full-future pd transport without binary extraction.
tags: []
sources: []
created: 2026-10-28T13:20:00Z
updated: 2026-10-28T13:20:00Z
---

# Proof of L9148

***

Write $f_1(z)=3z/2$ and $f_0(z)=(z+1)/2$. On reduced rationals of odd
denominator, a one is legal exactly when the numerator is even.
All clocks and counts below belong to the two fixed ordinary orbits in
the statement. Put $p=-1/5$.

## Legal certificates and the exact state

If the actual source prefix has affine form $(3^{O_t}z+E_t)/2^t$, define

$$
a_t=(2^tp-E_t)/3^{O_t},\qquad A_t=a_t/2.
$$

Each inverse branch $f_1^{-1}(u)=2u/3$ or $f_0^{-1}(u)=2u-1$ has the
required numerator parity. Thus $a_t$ lies in the same length-$t$ parity
cylinder as $r$: $a_t\equiv r\pmod{2^t}$. The first source letter is
one, so $A_t$ has odd denominator and
$A_t\equiv r/2\pmod{2^{t-1}}$. Therefore $S^{t-1}(A_t)$ follows exactly
the output's actual prefix. Affine subtraction gives

$$
w_t=S^{t-1}(A_t)
=Y_{t-1}-3^{-K_t}(z_t-p)=3^{-K_t}(B_t+p). \tag{1}
$$

All these rational states retain prime-to-three denominator exactly 5;
they are nonzero. They are certificates for the ordinary output, never
substitutes for it. Initially $K_1=1$, $B_1=0$, $w_1=-1/15$.
If $b$ is the source letter at $t$ and $e$ the output letter at $t-1$,

$$
K_{t+1}=K_t+b-e,\qquad
B_{t+1}=\frac{3^bB_t+3^{K_{t+1}}(1-e)-(1-b)}2. \tag{2}
$$

## Adjacent certificates bound both count directions

One additional source inverse gives

$$
f_e^{-1}(w_{t+1})-w_t=d_b3^{-K_t},\qquad
d_1=1/15,\quad d_0=-6/5. \tag{3}
$$

For example $d_b=f_b^{-1}(p)-p$; transporting the difference of initial
certificates multiplies it by $3^{V_{t-1}-O_t}$.
The left side is nonzero and is a difference of rationals with
denominators at most $3C$ and $C$. Its absolute value lies between
$1/(3C^2)$ and $3C+1$. Since $1/15\le|d_b|\le6/5$, this proves

$$
3^{K_t}\le(18/5)C^2,\qquad 3^{-K_t}\le15(3C+1). \tag{4}
$$

Thus $|K_t|\le H$ and (1) gives $|B_t|\le M$.
Ordinary integrality is crucial next: $B_t$ has denominator dividing
$3^H$, so $B_t\ne0$ implies $|B_t|\ge3^{-H}$.

## Divergence and every future one-run

Since $Y_{t-1}=3^{-K_t}(z_t+B_t)$, its lower bound
$(z_t-M)/3^H$ tends to infinity with $z_t$.

Consider any output one-run suffix of length $d$ starting at time $s$.
Align its letters with source times $s+1,\ldots,s+d$. Within this run,
$K$ decreases precisely at source zeros and never increases, so there
are at most $2H$ such zeros. At a source-zero/output-one mismatch,
$B\ne0$: otherwise $z=3^K Y$, and the odd 2-adic unit $3^K$ would
force their parities to agree.

Before each mismatch the preceding consecutive common-one interval
has nonzero carry throughout. Equation (2) multiplies it by $3/2$ at
each step. The upper bound $M$ and nonzero lower bound $3^{-H}$ limit
that interval to $J$ steps. Consequently the last source zero occurs
within the first $P=2H(J+1)$ output letters. Discarding $\delta\le P$
letters, or none if there is no mismatch, leaves a source one-run:

$$
d\le v_2(z_{s+1+\delta})+\delta. \tag{5}
$$

This holds for every suffix, including runs beginning between chosen
returns. Apply it at $s=t-1+h$ and subtract $2h$:

$$
3v_2(Y_{t-1+h})-2h
\le D_z(t)+5\delta\le D_z(t)+5P.
$$

Taking the supremum proves the complete-future envelope inequality.

## Cofinal shallow pd times

At cofinal source pd times of depth at most $V$, the output envelope
is at most $M_0=3V+5P$. All envelopes are finite: a later finite envelope
bounds the intervening finite prefix as well.

For any positive ordinary orbit,
$D(u)=\max(3d(u),D(u+1)-2)$, and $d(u)\le d(u+1)+1$.
At a non-pd time $D(u+1)=D(u)+2$. Therefore a sufficiently late time
$s$ with $D(s)\le M_0$ has a preceding pd time $u$ within
$M_0/2+1$ steps; otherwise repeated increments from a nonnegative
envelope contradict the bound. If $u<s$, then
$3d(u)\le3d(u+1)+3\le D(u+1)+3\le M_0+3$.
If $u=s$ the sharper $3d(u)\le M_0$ holds. These preceding pd times
are cofinal and have uniformly bounded depth.

Thus the same positive original $r/2-1$ inherits divergence and H2.
At a least H2 original this is a contradiction. No binary extraction,
fixed shadow interval, or zero-free periodic-cycle census is required.

## Scope and controls

The formal recurrence does not bound its state. The fifth-power
[[theory/g2_divergence/native_remainder/L9151_fifth_power_terminal_price/_index|price GP5]]
and the weaker eventual-height premise restricted to a least H2
original are open. The latter sufficient premise is equivalent to
L528 by sufficiency and vacuity, not a proved weaker keystone.

The [[research/g2_native_remainder/terminal_shadows/controls|controls]]
give literal cyclic pairs for $3x-1$ and $5x+1$ with different count
frequencies and unbounded terminal height. Even positive rational
$3x+1$ sources can fail compactness. The discrete carry uses ordinary
integrality, but it is only a consumer of a price. A plus-three
arithmetic supplier distinguishing these controls remains missing.
