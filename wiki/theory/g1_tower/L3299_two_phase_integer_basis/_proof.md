---
name: theory/g1_tower/L3299_two_phase_integer_basis/_proof
desc: |
  An explicit full integer basis, exact evaluation image and local cost for a two-phase unit-gap reset source.
tags: []
sources: []
created: 2026-10-27T12:00:00Z
updated: 2026-10-27T12:00:00Z
---

# theory/g1_tower/L3299_two_phase_integer_basis/_proof

***

For integers $h,m\ge2$, put $d=m-1$, $d_j=d+\lceil j/h\rceil$
for $j\ge1$, $p_0=0$, $p_j=\sum_{i=1}^j d_i$, and
$\Phi(z)=\sum_{j\ge0}2^jz^{p_j}$. This is the literal unit-gap source
starting at depth $d$. Let $D=hm$, $L=2hm$, $t=(h-1)m$, and

$$
\begin{aligned}
C&=1+(1-z)\sum_{j=1}^h2^jz^{jm},&E&=1-2z^{m+1},\\
U&=(z^t,z^t(1-2z^m)),&
V&=\left(\frac{C-z^t}{z-1},\frac{E-z^t(1-2z^m)}{z-1}\right).
\end{aligned}
$$

The components are ordered $(A,B)$. Let $\Gamma(D,L)$ consist of
all integral pairs of degrees at most $D$ satisfying $B\Phi-A=O(z^L)$.
Write $N_D(P)=\sum_j|P_j|2^j3^{D-j}$.

## Contact and determinant

Both numerators defining $V$ vanish at 1, so $V$ is integral.
The first $h$ depths after the starting depth are $m$, and the next
$h$ are $m+1$. Therefore $(1-2z^m)\Phi-1$ first has coefficients
$-2^{h+1},2^{h+1}$ at exponents $(h+1)m,(h+1)m+1$.
Multiplying by $z^t$ puts the first error of $U$ at $L$.
The pair $(C,E)$ cancels the first two constant-depth blocks; its
error starts at $(2h+1)m+h+1>L$, with coefficient $-2^{2h+1}$.
Subtracting $U$ and dividing by $z-1$ preserves contact $L$ and gives
the same leading error coefficient $-2^{h+1}$ for $V$.

The finite geometric sum gives

$$
\det(U,V)=\frac{z^t(E-C(1-2z^m))}{z-1}
          =-2^{h+1}z^L.
$$

All terms after the leading error of $U$ have strictly larger dyadic
order at $z=2/3$. This follows directly from the increasing support
and coefficient orders; the only negative term at the first exceptional
support has coefficient $-2^{h+1}$. The error of $(C,E)$ has larger
order. Since $2/3-1$ is a dyadic unit, each row has exact error order
$V_0=L+h+1$. Multiplication by $3^D$ leaves it unchanged.

## The full integer source

Over $\mathbb Q[z]$, Cramer's rule expresses any approximant pair in
$U,V$ with polynomial coordinates: both cross determinants vanish
modulo $z^L$, and the displayed determinant is a nonzero constant
times $z^L$. The two rows have degree $D$ with independent leading
coefficient vectors: $U$ has its leading term in $B$, whereas $V$
has $A_D=-2^h$ and $\deg V_B=D-1$. Thus a nonconstant polynomial
combination has degree greater than $D$; two leading terms cannot
cancel. Every bounded pair has constant rational coordinates.

The $B$-coordinate columns at exponents $0,t$ have determinant 1:
$U_{B,0}=0$, $U_{B,t}=1$, and $V_{B,0}=-1$. Integer coefficients in
these two positions force both rational coordinates to be integers.
Consequently

$$
\Gamma(hm,2hm)=\mathbb ZU+\mathbb ZV.
$$

This proves full source membership, not merely two polynomial generators
up to an unknown odd index.

## Exact evaluation image

For each pair put $(b,a)=(3^DB(2/3),3^DA(2/3))$. Their determinant has
absolute value $2^{V_0}$, since $L=2D$. The value $b$ for $V$ is odd.
Each image satisfies $a\equiv\Phi_2(2/3)b\pmod {2^{V_0}}$; that
congruence lattice has index $2^{V_0}$ in $\mathbb Z^2$. Equality of
indices proves equality of the actual image with the full congruence
lattice. No saturation has been substituted for an actual image.

## Local coefficient cost

Set $x=2/3$. For a polynomial numerator divisible by $1-z$, the weighted
absolute coefficient sum of its quotient is at most $1/(1-x)=3$ times
that of the numerator. The ratio $2x^m$ is at most $8/9$.
Thus $N_D(V_A)\le46\,3^D$ and $N_D(V_B)\le18\,3^D$:
for the first numerator use $1+(1+x)\sum_{j=1}^h(2x^m)^j+x^t\le46/3$;
for the second use $1+2x^{m+1}+x^t+2x^D\le6$.
The corresponding bound for $U$ follows termwise. Both rows satisfy

$$
N_D(A)+3^{m-1}N_D(B)\le64\,3^{(h+1)m-1}.
$$

For a compatible ordinary bank $M$ the evaluated form is
$a+3^d bM$. Divide its two coefficients by their full gcd $g$ and
charge the cost above divided by $g$. The dyadic part of $g$ cancels
from precision minus log cost, and its odd part helps. The paid local
margin is at least

$$
[2h-(h+1)\log_2 3]m+h-5+\log_2 3.
$$

The coefficient $A_D=-2^h$ for $V$ is a ternary unit, so this row
cannot vanish at any integer $M$. For $h\ge4$ the displayed margin
grows with $m$. The initial depth $m-1$ also grows. This is not an
unbounded saving for one fixed-depth tail or a moving bank with an
unpaid prefix.

## Controls and logical scope

The determinant identity also holds after evaluation at $2/5$.
The same sufficient local estimate has rate
$2h-(h+1)\log_2 5<0$, so it supplies no multiplier-five conclusion.
Finite positive realizers check the actual value for both signs and
both multipliers. Each realizer is a separate integer; none supplies
an infinite integer realizing the ramp. Exact cyclic roots are retained
by the separate source controls. This result does not prove L3002,
L1467, or L527, and general H1 does not force the two-phase pattern.


**Verification.** Author-recorded mathematical argument. The shared finite evidence checks the stated examples and controls, without promoting the infinite conclusion.
