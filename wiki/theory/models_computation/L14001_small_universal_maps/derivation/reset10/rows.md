---
name: theory/models_computation/L14001_small_universal_maps/derivation/reset10/rows
title: Ten affine rules with one shared helper
desc: |
  The same multiplication returns from both floor operations. The
  narrow branch uses it once and the wide branch twice. Only exact
  exhaustion on the narrow branch reaches the reset.
tags: []
sources: []
created: 2026-12-17T20:40:35Z
updated: 2026-12-17T20:40:35Z
---

# Ten affine rules with one shared helper

***

This implements a passive division and two active floors with one shared helper
and a reset. The
[[theory/models_computation/L14001_small_universal_maps/derivation/reset10/_index|global construction]]
supplies a universal program satisfying these hypotheses.

## Program conditions

The passive operation H on a legal input $X>0$ is $X'=(X+b)/5$, where $b$ is a
fixed integer. Assume $X+b>0$ is divisible by five. The two active operations
$i=A,B$ have the form
$$
 X'=X+c_i+L_i(n-1),\qquad
 n=\left\lceil\frac{UX+\delta_i}{b_i}\right\rceil,\qquad
 d=b_i n-UX-\delta_i.
$$
Here $U,b_i$ are positive integers, all other parameters are integers,
$UX+\delta_i>0$, $b_i+U L_i>0$, and every nonhalting result is positive. The
program halts on an A input with $d=0$. For some fixed $k\ge2$ require
$$
 0<d<k\quad\text{on continuing A},\qquad
 k<d<2k\quad\text{on B}.
$$

Let the legal input residues modulo 5 be $r_H,r_A,r_B$, all distinct, satisfying
$$
 \frac{r_B-r_A}{r_H-r_A}\in\{2,3\}\pmod 5.
$$
In the application $r_H=0,r_A=2,r_B=1$. Use A for the jump J and B for the
increment C. In this page $C$ itself denotes the decision center. In addition
the A inputs, including halt, must have one common residue $a_0$ modulo 25.

## Rows

Use an initial coordinate $y$ with positive integers translated at the end. Take
$K=2k$, $s=K+1$ and a large integer $a>K$. Define
$$
 W_i=s(b_i+UL_i),\qquad
 h_i=s(a-j_i k+Uc_i-\delta_i-UL_i),\qquad j_A=1,\quad j_B=2,
$$
$$
 h_H=s(a-K+1)+1-K .
$$
Take $a$ large enough that all three biases are positive. Put $E=5^{K+1}$,
$I>10$ odd and $I\equiv1\bmod E$, $D=10/I$. Padding means multiplying an affine
rule by $D^N$ for a large common integer $N$. Only normalization, the helper and
the reset are unpadded.

| Parity / mod 5 | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| even | normalize | enter H or B | A loop | enter B or H | transfer or H exact |
| odd | shared helper | B loop | reset | enter A | H loop |

On normalization divide by $D$. The helper is $G(y)=gy$, with $g=2^k P$, $P$
positive odd, $g\equiv2\bmod5$. Take $o_B$ odd and $1\bmod5$, and
$$
 o_A=g o_B,\qquad C=g^2 o_B .
$$
Thus $o_A$ is even in column 2, $C$ is even in column 4, and $v_2(C)=K$.

At a visit write $y=o+2^x5^v\mu$, with $\mu$ a rational unit at 2 and 5. For a
slope $S=2^i5^jP'$ with $P'$ a unit at both primes write
$$
 [S]=2^{i-j}P'\pmod E.
$$
This is the factor of change in $m=2^{x-v}\mu\bmod E$. Factors multiply,
$[D]=1$, and $[g]=g$. With $i,j$ fixed the factor of a free slope can be
prescribed by CRT. There is no additional marker to manage at 2 because a unit
there is always odd.

Use the padded transfer
$$
 T(y)=C+S(y-C),\qquad S=2\cdot5^{-s}P_T,\qquad [S]=1.
$$
Set
$$
 o_H=C+(D^{1-K}-1)C/S.
$$
Then $o_H$ is odd and $o_H\equiv C\equiv4\bmod5$, since $s+1-K>0$. We have
$D^{K-1}T(o_H)=C$.

## Projection

The decision point for $X$ is
$$
 y=C+2^{a+UX}\mu,\qquad m\equiv-C V^{X-r}\pmod E,
 \quad V=1+q5^{K-1},
$$
where $5\nmid q$, and $r\equiv r_A\bmod5$ is adjustable modulo 25. The working
order of $y$ is exactly $K$. After $K-1$ normalizations we have an even input
with
$$
 y/D^{K-1}\equiv -2^{1-K}Cq(X-r)\pmod{25}.
$$
Indeed $m$ is the actual data term at scratch zero, and
$V^{X-r}\equiv1+q5^{K-1}(X-r)\bmod E$ by $K\ge4$. Put $t=-2^{1-K}Cq\bmod5$. The
ratio hypothesis permits assigning $t(r_H-r_A)$ and $t(r_B-r_A)$ the distinct
values 1 and 3. This fixes $q\bmod5$. On A, one more normalization gives an odd
input in column
$$
 (t/2)(a_0-r)/5\pmod5.
$$
Choose $r$ to make this 3. These two choices depend only on $C\bmod5$. In the
application $t=2$ gives columns 1 for H and 3 for B. The common lift $a_0=2$
lets us take $r=-13$.

Let $p_i$ be $K$ on A and $K-1$ on the other two branches. The entry rows are
the padded versions of
$$
 y\longmapsto o_i+D^{p_i} S_{\rm in}(y-C/D^{p_i}).
$$
Prescribe the slopes from the original decision point by
$$
\begin{array}{c|c|c}
 &S_{\rm in}&[S_{\rm in}]\\\hline
 H&2^{Ub-a}5^{h_H}P_H'&V^b\\
 i=A,B&2^{\delta_i-a}5^{h_i}P_i'&V^{c_i-L_i}g^{-j_i}
\end{array}
$$
All free multipliers are positive integers prime to 10.

## Returns

The three subtraction controls use the padded versions of $o_i+S_i(y-o_i)$, where
$$
 S_H=2^{-5U}5^{sU}M_H,\quad [S_H]=V^{-4},\qquad
 S_i=2^{-b_i}5^{W_i}M_i,\quad [S_i]=V^{L_i}\quad(i=A,B).
$$
At positive working and scratch orders the center selects the appropriate cell.

For H start with $(x,v)=(U(X+b),h_H)$, and make exactly $X'$ turns. At working
exponent zero the data are odd, so the H exact exit is even in column 4 and
takes the transfer formula. Use $N-(K-1)$ normalizations after this padded
application. It gives center $C$, working order $K$ and scratch
$$
 h_H+sUX'+K-1-s=s(a+UX'-K).
$$
Each further transfer adds one to the working order and consumes $s$ scratch.
Upon reaching scratch zero, the working order is $a+UX'$ and the marker is
$-C V^{X-r+b-4X'}=-C V^{X'-r}$.

On an active input start at $(UX+\delta_i,h_i)$. Use $N$ normalizations per
padded subtraction except on the final one where we use $N-d$. The result has
the form
$$
 D^d o_i+5^{h_i+W_i n+d}\nu
$$
with $\nu$ a unit at both primes. At $d=0$ we are on the A halt and reach odd
column 2. At positive depth we reach odd column 0. The shared helper and
normalization now give center $C$, working order $j_i k-d$ and scratch
$h_i+W_i n$. Explicitly, on A apply $G$ and normalize $d$ times. On B apply $G$,
normalize $k$ times, apply $G$ again and normalize $d-k$ more times. The
intermediate B visit has center term $D^{d-k}o_A$ and working order zero, hence
is again odd in column zero.

Direct substitution gives
$$
 h_i+W_i n=s(a+UX'-j_i k+d).
$$
The indicated number of transfer turns therefore returns to the required
exponents. The new marker is
$$
 -C V^{X-r+c_i-L_i+L_i n}g^{-j_i}g^{j_i}=-C V^{X'-r}.
$$
Every intermediate normalization with a division still due is forced, since its
final expression is integral at 2 and 5 and each outstanding factor of $D$
supplies one of each prime.

## Integer table

Fix all exponents, $I$ and $P$. The orders at 2 and 5 in the displayed slopes
and center ratios are fixed. Take $N$ above all depths and $K$, large enough
that the padding clears every denominator at 2 and 5 in the raw slopes and
constants. In the entry constants use $o_i-S_{\rm in} C$. Next choose all free
multipliers in their required residue classes, divisible by $I^{N+K}$ and large
enough for each raw slope to exceed one. This makes all padded slopes integral.
Finally $o_B$ can be taken divisible by any needed integer coprime to 10 to
clear the other denominators of the centers and raw constants, without changing
its prescribed parity or residue. Every constant in question is a rational
multiple of $o_B$.

Translate by $y=z+J$ with sufficiently large $J\equiv6\bmod10$. The reset cell
becomes $z\equiv1\bmod10$. Return 1 on that cell and use the conjugated raw rule
on all others. All nonreset slopes exceed one, so each nonreset step increases
every positive input after this translation. Initial markers can be computed by
CRT and made sufficiently large. Thus a single program of the stated type with
undecidable halting would suffice for both questions.
