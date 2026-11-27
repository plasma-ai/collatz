---
name: theory/g2_divergence/L11555_mixed_reset_depth_floor/_proof
title: Arbitrarily deep paid sources after finite ancestor floors
desc: A mixed reset gives ordinary positive originals with input depth zero at the comparison cut, arbitrary source depth, and strict finite credit for thirty-nine unchanged originals.
tags: []
sources: []
created: 2026-10-29T13:31:21Z
updated: 2026-10-29T13:31:21Z
---

# Arbitrarily deep paid sources after finite ancestor floors

***

All orbits use the positive ordinary shortcut map $T$. Put
$d(y)=v_2(y+1)$, $J_9(y)=(y+1)^9/2^{8d(y)}$, and
$D(y)=\sup_{s\ge0}(3d(T^s y)-2s)$.
Define the entire odd ancestor

$$
\mathcal A(y)=2^v(y+1)/3^v-1,\qquad v=v_3(y+1).
$$

It is a positive integer, $T^v\mathcal A(y)=y$ along odd steps, and
$J_9(\mathcal A(y))=(2/3^9)^vJ_9(y)$.

For every integer $L\ge2$ we construct positive ordinary originals
$n=5h-1,m=2h-1$, with $h$ even and $h=2\pmod3$, and a clock $t$,
such that:

1. $d(n)=20$, $D(n)=60$, and $n$ eventually reaches the cycle $1,2$.
2. $J_9(m)/J_9(n)=2/5^9$; at the fixed paired clocks,
   $D(T^t n)=0$ and $d(T^{t+1}m)=L$.
3. $J_9(\mathcal A(T^s n))\ge J_9(n)$ for every $0\le s\le t+L$.
4. Every original in
   $\{2^kh-1:1\le k\le20\}\cup
   \{(n+1)/2^j-1:1\le j\le19\}$ retains strict whole finite credit
   through its native clock $t+L+20$, as defined below.

In particular the same source has complete depth at least $3L$ at the
quiet input cut. The originals vary with $L$. The statement concerns
finite floors and finite credit; it does not model a complete minimum
in $\mathrm{DIV}\cap H2$.

## The mixed reset and the ordinary original

Use the paths of
[[theory/g2_divergence/L11554_paid_two_reset_atlas/_index|L11554's paid two-reset construction]].
In addition, from $E:y=5x$ take the source/input words

$$
M_x=1110101001,\qquad M_y=1100000011.
$$

Their maps are $(729x+1361)/1024$ and $(81y+1325)/1024$.
The endpoint state is

$$
M:\quad y=(5/9)(x+1).
$$

A source odd/input even step sends $(a,b)=(a,a)$ to $(a/3,a/3)$.
Thus $x=9\,2^Lu-1,y=5\,2^Lu$, for positive odd $u$, gives $L$
source odd steps and $L$ input even steps on the actual same pair.
At these cuts the primitive slope denominator is $3^{L+2}$ at the
end of the excursion, and the shifted carry is odd. A bounded binary
valuation of that carry alone therefore gives no count-defect bound.

Write the input words

$$
W=1^{20}0101\,11000000101,\qquad
H=1^{20}0101\,1100000011.
$$

Their lengths are $35,34$, and both have $26$ odd letters. Follow
$W^NH$, starting with $x_0=3h-1,y_0=n=5h-1$, retaining original
$m=2h-1$. Set $t=35N+34$ and write its input branch as

$$
y_t=(P_N n+C_N)/2^t,\qquad P_N=3^{26(N+1)}.
$$

For a finite positive exponent $E$ divisible by four prescribe

$$
y_t=2^L(2^E-1)/3,\qquad
x_t=(3/5)2^L(2^E-1)-1.
$$

These are of the mixed form with $u=(2^E-1)/15$ positive and odd.
The original is exactly

$$
n=\frac{2^{t+L}(2^E-1)-3C_N}{3P_N},\qquad
h=(n+1)/5,\qquad m=2h-1.                         \tag{1}
$$

Integrality of $n$ is the complete ternary congruence

$$
2^E=1+3C_N2^{-(t+L)}\pmod {3P_N}.               \tag{2}
$$

The target is one modulo three. The elementary binomial lifting identity
$v_3(16^{3^j}-1)=j+1$ shows that powers of $16$ generate all such
units modulo every power of three. Thus (2) has $E=4e$; among the
three next lifts precisely one also gives $n=0\pmod3$. Indeed the
difference after division by $3P_N$ is a ternary unit times the lift
digit. A full period $4\cdot3^{26(N+1)+1}$ preserves this additional
condition and can make $E$ as large as needed.

At the formal mixed endpoint the source/input identity shows
$C_N=P_N\pmod5$ (equivalently substitute the two branch maps).
Since $E=0\pmod4$, (1) gives $n=-1\pmod5$, so $h$ is integral.
The source endpoint displayed above is also integral. Integrality of
the two full branch endpoints forces both complete binary words on
these **same** originals, because the linear branch coefficients are
odd. Sufficiently large $E$ makes $n,h,m$ positive. The word begins
with exactly twenty odd letters, so $d(n)=20$. Equations (1) and (2)
describe finite ordinary integers, not limits in a completion.

After the input's $L$ halvings the value is $(2^E-1)/3$, with depth
one. One odd step reaches $2^{E-1}$, followed by halvings to $1$.
Its full depth is three, so $D(y_t)=\max(0,3-2L)=0$.
The backward recurrence
$D(z)=\max(3d(z),D(Tz)-2)$ along $W^NH$ gives $D(n)=60$:
the first odd run has length twenty; subsequent runs are at most
twenty-one and start at clocks at least thirty-four. Meanwhile
$v_2(x_t+1)=L$, as required.

## The entire odd-ancestor floor

For $W$ set

$$
P=2541865828329=3^{26},\quad Q=34359738368=2^{35},\quad
A=P/Q>1,\quad C=2573110247401,
$$

and let $r=-C/(P-Q)=-2573110247401/2507506089961$.
This negative rational is only an affine calculation device.
It is never an original source or an object assigned a positive price.
For an internal prefix $f_\tau(z)=g_\tau z+c_\tau$,

$$
f_\tau(F_W^j(n))+1
=f_\tau(r)+1+g_\tau A^j(n-r).                    \tag{3}
$$

All denominators are ternary units, $r=2\pmod3$, and $n=0\pmod3$.
Thus $v_3(n-r)=0$. The following are finite exact rational inequalities
for the $36$ cuts of $W$ and the $35$ cuts of $H$; the local evidence
regenerates each one directly from the words:

- Every $f_\tau(r)+1$ is nonzero; the largest ternary valuation is $21$.
- $26+v_3(g_\tau)>v_3(f_\tau(r)+1)$ at every cut.
- In the first $W$ tile, excluding the endpoint counted in the next tile,
  $v_3(g_\tau)\ne v_3(f_\tau(r)+1)$, so no cancellation occurs in (3).
- The first-tile lower ancestor-price ratios are all at least one.
- After one buffer every lower ratio, for both $W$ and $H$, is greater
  than $2^{42}$; its minimum has integer part $6743163242055$.

The lower ratio used here, at a cut of depth $d_s$ and ternary order
$v_s$, is

$$
g_{\rm total}^{,9}2^{8(20-d_s)}(2/3^9)^{v_s}.   \tag{4}
$$

It is rigorous: shifted positive native steps satisfy
$T^s(n)+1\ge g_{\rm total}(n+1)$.
For $j\ge1$, (3) and the strict valuation inequality stabilize the
ternary order, whereas every additional $W$ multiplies (4) by $A^9>1$.
Thus all buffered and final-$H$ cuts satisfy the floor.

The rational image at the mixed endpoint is

$$
R=f_H(r)=-12799947079565/5015012179922.
$$

Its reduced denominator is a ternary unit greater than one, so every
$v_3(R+2^a)$, $0\le a\le L$, is finite. Choose $N\ge1$ with
$26(N+1)$ greater than their maximum. After $a$ halvings the ternary
order in (3) is exactly $v_3(R+2^a)$. Enlarge $N$ further until every
one of the finitely many positive ratios

$$
\left(\frac{2A^{N+1}}{2^a}\right)^9
2^{8(20-d_a)}(2/3^9)^{v_3(R+2^a)}
$$

is at least one, where $d_a=0$ for $a<L$ and $d_L=1$.
This proves the entire ancestor floor through $t+L$ for every fixed
$L$. Only after choosing this $N$ select a finite $E$ by (2).

## Whole original credit on the finite segment

For any positive original $b$, put $M=b+1$,
$G_b(s)=3^{O_b(s)}/2^s$, and

$$
\mathcal C_b(s)=M+
\sum_{\substack{0\le j<s\\T^j b\ {\rm even}}}\frac1{2G_b(j+1)}
\le M+2^s-1.                                     \tag{5}
$$

The credit assertion means exactly
$J_9(b)(\mathcal C_b(s)/M)^9<J_9(n)$; no endpoint is repriced.
The twenty cofactor originals have price ratios $2^k/5^9$, and
the nineteen dyadic originals have price ratios $2^{-j}$.
All their shifted original sizes are at least $(n+1)/2^{19}$.

Enlarge $E$ in its same congruence class until
$2^{t+L+20}\le(n+1)/(32\cdot2^{19})$. Then (5) is at most
$(33/32)M$ at every indicated native clock. Finally

$$
(33/32)^9\max(2^{20}/5^9,1/2)<1
$$

proves strict credit for all thirty-nine originals, including every
original head and every intervening deposit. This bound has no
all-time conclusion at one fixed $n$.

## Reproduction, controls and limits

The [[research/g2_original_source_carry/reset_retention/evidence/_index|evidence]]
retains exact finite exponents, symbolic integer formulas, complete modular
guards and every finite constant used above. Modular evaluation of
$(A_02^E+B_0)/D_0$ uses modulus $D_0M$ before dividing by $D_0$;
it does not approximate the original or discard an odd denominator.
The six sample pairs use $(L,N)=(4,0),(8,0),(16,0),(32,2),(64,7),(128,17)$.
The proof for arbitrary $L$ may use $N\ge1$.

For the signed map the same mixed words end at $(a,b)=(5/9,-5/9)$,
which is not $b=a$. For the quinary map their slope is $1/5$.
The literal ternary plus-map coefficients are essential here; native
signed and quinary cycles are replayed separately.

The family refutes a uniform depth-distortion bound from original depth
twenty, these finite ancestor floors and finite whole credit alone.
It does not refute a bound depending on the entire unchanged original
under complete global minimality, or establish that every member of a
larger paid bank has large complete depth. The
[[research/g2_original_source_carry/reset_retention/retention|enlarged-bank traces]]
keep those distinctions explicit.
