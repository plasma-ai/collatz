---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/band
title: "Counting short paths in the tree from five"
desc: |
  A mass bound and an entropy bound for the same binary split give the
  timed count through log base two of N equal to 769037.
tags: []
sources: []
created: 2026-12-20T04:11:06Z
updated: 2026-12-20T04:11:06Z
---

# Counting short paths in the tree from five

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

***

Let $h=\log_2 N$, and count odd integers $n$ strictly between $N/3$
and $N$ reaching 1 within both $\lfloor 10.42818\ln n\rfloor$ ordinary
Collatz steps and $\lfloor 3.47606\ln n\rfloor$ Syracuse steps. Here
the Syracuse step takes the odd part of $3n+1$. The ordinary step
applies $3n+1$ at odd numbers and halves at even numbers.

**Result.** At $h\ge2000$ the count exceeds $2^{0.9148h-14}$.
In particular it is at least $\lfloor N/2^{256}\rfloor$ for
$N\le2^{2840}$ and at least $\lfloor N/2^{65536}\rfloor$ for
$N\le2^{769037}$. Both include smaller $N$. The argument gives
a power law for all larger $N$ as well. It supplies the finite range
when a positive density estimate applies only above a threshold.

The idea is to pay for time by the entropy of the first crossing.
We keep two vectors on classes modulo a power of three. One bounds
the mass of a particular crossing, as in the
[Krasikov–Lagarias inequalities](https://arxiv.org/abs/math/0205002).
The other pays for the number of odd steps using the entropy of the
same split. The subtraction of the mean change of log size is
important when one branch takes almost all the mass and decreases
the current integer.

The integer calculations are in [band.cpp](evidence/util/band.cpp)
and [band.py](evidence/util/band.py). They are independent of any earlier
numerical certificates. This is a paper argument with finite checks.

## The two inequalities

Start at 5. At a site $x\equiv 2\pmod3$ the principal child is $4x$.
The secondary child is $(4x-2)/3$ at $x\equiv2\pmod9$, absent at
$x\equiv5\pmod9$, and $(2x-1)/3$ at $x\equiv8\pmod9$. Call the two
types long and short. These children are exactly the previous visits
to digit two on a path of the shortcut map $T$, which halves even
inputs and maps odd $x$ to $(3x+1)/2$. In particular each child
returns to its parent at the **next** digit-two visit. A principal
edge uses no odd departure and a secondary edge uses one. All sites
are distinct by forward determinism and nonperiodicity of 5.

Fix $k$, put $m=3^{k-1}$, $r=m/3$, and write $i=(x-2)/3\bmod m$.
Let $P_i=4i+2\bmod m$. At $i=3a$ the secondary child index lies over
$4a\bmod r$ and at $i=3a+2$ it lies over $2a+1\bmod r$. Write $S_i v$
for the minimum of the three entries of a vector $v$ over this residue.
Use zero when the secondary child is absent. Let $D_i=4/3,1,2/3$
respectively at $i=0,1,2\bmod3$, upper bounds for the ratio of sizes
on the secondary edge where present.

All logs below are binary unless denoted $\ln$. For positive $c_i$ and
principal probabilities $q_i$, with $q_i=1$ if there is no secondary
child, we require
$$
 q_i c_i\le 4^{-\alpha}c_{P_i},\qquad
 (1-q_i)c_i\le D_i^{-\alpha}S_i c .                         \tag{1}
$$
For a second vector $v_i$ we require
$$
 v_i\le (1+w)H_2(q_i)
         -w\{2q_i+(1-q_i)\log D_i\}
         -\beta(1-q_i)+ q_i v_{P_i}+(1-q_i) S_i v .           \tag{2}
$$
Here $H_2$ is binary entropy. The minima in (1) and (2) can occur at
different lifts. Both bounds hold for the actual child.

Stop at the first $u\ge Q$ going backwards, $Q>5$. The stopped
tree is finite since there are only finitely many integers below $Q$.
These crossings are pairwise incomparable on the forward path and
$Q\le u<4Q$. Splitting unit mass in the indicated proportions, (1)
implies
$$
 m_u\le \frac{\max c_i}{c_1}(5/u)^\alpha.
$$
Write $U$ for the random crossing and $J$ for the number of secondary
edges. By the entropy chain rule the mean sum of $H_2(q_i)$ before
stopping is $H(U)$, since each crossing determines its path.
The mean sum of the bracketed size bounds in (2) is at least
$\mathbb E\log(U/5)$. Thus (2) gives
$$
 \boxed{\beta\mathbb E J\le (1+w)H(U)-w\mathbb E\log(U/5)
                   +\operatorname{osc} v .}                 \tag{3}
$$
In particular, $H(U)\le\log(4Q)$ suffices. For an integer $Q$ divisible
by 3, there are at most $Q$ digit-two sites in the crossing interval,
so one can use $H(U)\le\log Q$.

## Choosing an odd start for every crossing

Take $Q=3N/32$ with $h\ge256$. Use just the crossings with $J\le th$, where $t=2.37$ for
$256\le h<2000$ and $t=2.40$ for $h\ge2000$.
If $8u>N+1$, use $n=(8u-1)/3$. Otherwise choose $e\in\{1,3,5\}$
so $y=(2^e u-1)/3$ has residue 2 modulo 3. Indeed $2^e u\bmod 9$ runs
through $1,4,7$. Put
$$
 n=\frac{2^{6-e} y-1}3=\frac{64u-2^{6-e}-3}{9}.
$$
These give odd integers in the required open interval. In the
second case $6N\le64u\le 8N+8$. Each forward orbit passes through
its own crossing, so all the chosen starts are distinct.

There are $j\le J+3$ odd departures through the first visit to 1,
including the departure from 5. All odd sites $z$ before that visit
are distinct. If $b$ counts halvings, telescoping gives
$$
 b+j=\log n+(1+\log 3)j+\sum_z\log(1+1/(3z))
     \le\log n+2.585j+\frac{1+\ln j}{3\ln2}.
$$
For both clocks one must compare to $\ln n$, which can be less than
$h\ln 2$. With
$j_*=th+3$, both
$$
 j_*<3.47606\cdot .693(h-1.585),\qquad
 2.585j_* + \frac{1+\ln j_*}{3\cdot .693}
  <(10.42818\cdot .693-1)(h-1.585)
$$
hold at the lower endpoint of the respective range and the right
derivatives exceed the left derivatives thereafter. For these
endpoint checks $\ln j_*$ is less than 7 and 9 respectively. These
bounds suffice since $\ln 2>.693$ and $\log n>h-1.585$.

## The counts

The table gives three separate certificates of (1) and (2), all
with $\beta=.484$. Write $R$ for an upper bound on $\max c_i/c_1$,
and take $L$ so that $R(160/3)^\alpha<2^L$.

| $k$ | $\alpha$ | $w$ | $R$ | $\operatorname{osc}v$ | $L$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 11 | .84 | 1 | 35 | 4.512 | 11 |
| 19 | .9092 | 2.5 | 732 | 24.234 | 15 |
| 20 | .9148 | 2.5 | 64 | 25.423 | 12 |

Since $[Q,4Q)$ contains at most $Q+1$ integers of residue 2 modulo 3,
$H(U)\le h-3$. Also $\log(U/5)>h-6$. Thus (3) gives
$.484\mathbb E J<h+31$. Markov's inequality gives retained mass at
least $1/64$ in the first range and at least $1/8$ in the second.
Each crossing has mass less than $2^{L-\alpha h}$. Consequently
the count exceeds
$$
  2^{\alpha h-L-6}\quad(256\le h<2000),\qquad
  2^{\alpha h-L-3}\quad(h\ge2000).
$$
For $k=20$ the first of these estimates handles both stated exponents
when $256\le h<2000$. For $h<256$ both floors are zero.

### A further bit by conditioning on the time

To sharpen the exponent in the second range, adapt the entropy
comparison just after *Entropy on a chain* in the December 19
[manuscript on Tate–Shafarevich groups](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex#L5595-L5615).
There the first bit records whether two draws agree before encoding
an index. Here it records whether the crossing took at most $2.40h$
secondary edges. Only the elementary entropy chain rule is needed.

Take $h\ge2000$, $k=20$. Suppose there were at most $K=2^{.9148h-14}$
timely crossings. Their mass $p$ would be at most
$$
 K\cdot64(160/3)^{.9148}2^{-.9148h}<1/6.
$$
Yet by conditioning on the time test,
$$
 H(U)\le 1+p\log K+(1-p)(h-3)
       \le h-3+1-.0852ph.
$$
Now (3) and $\mathbb E J\ge2.40h(1-p)$ imply
$$
 .484\cdot2.40h(1-p)\le h+31+3.5-3.5\cdot .0852ph.
$$
This forces
$$
 p\ge\frac{.484\cdot2.40-1-34.5/2000}{.484\cdot2.40-3.5\cdot.0852}
    >1/6.
$$
This contradiction proves the claim. The sharper count gives
$.0852\cdot2840+14<256$ and $.0852\cdot769037+14<65536$.

For a different application take $Q=3^n$ with $\log Q\ge2000$.
Then (3) gives $.484\mathbb E J<\log Q+32$. More than $1/8$ of the
mass crosses with $J\le2.4\log Q$. This uses only the table and the
first crossing. The subsequent choice of an odd start in $(N/3,N)$
is unnecessary here.

## Reproducing the certificates

The larger calculations use eight threads. The $k=11$ case is
a short check. The arrays at $k=19$ use about 3.4 GiB and
$k=20$ about 10.1 GiB. Run them successively.

The first calculation in C++ takes $B=2^{18}$ and $F=2^{16}$.
Use integers $p,l,s$ bounded above by $B$ times
$4^{-\alpha},(3/4)^\alpha,(3/2)^\alpha$ respectively.
Those three comparisons are checked by raising to integer powers
in [band.py](evidence/util/band.py). Write $E_i=l,0,s$ as $i$ runs through
$0,1,2\bmod 3$. Start $c$ constant, $2^{22}$ at the first two
depths and $2^{20}$ at the third. Update simultaneously by
$$
 c'_i=\left\lfloor\frac{p c_{P_i}+E_i S_i c}B\right\rfloor .
$$
At $k=20$ replace each new entry by its minimum with $64c_1$,
using the **old** $c_1$ on the whole pass. This cap reduces the
largest ratio that has to be paid at a crossing. The split check
below uses the uncapped right sides of (1). The table gives the
number of updates to construct $c$.

| $k$ | $p$ | $l$ | $s$ | Updates | $\min c$ | $\max c$ | $c_1$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 11 | 81810 | 205869 | 368516 | 79 | 913682 | 88714850 | 2576165 |
| 19 | 74327 | 201811 | 379002 | 129 | 493195 | 1368059913 | 1870858 |
| 20 | 73752 | 201486 | 379864 | 135 | 115918 | 29532928 | 461473 |

On the next pass put
$$
 a_i=\min\left(F,\left\lfloor\frac{p c_{P_i}}{4c_i}\right\rfloor\right),
 \qquad q_i=a_i/F .
$$
Check $a_i>0$ and $4(F-a_i)c_i\le E_i S_i c$ on every row.
Together with $B=4F$, this proves (1).

For (2), start from the zero vector. Work in thousandths of a bit.
Use the right side of (2) rounded down as the simultaneous update,
with the following conservative changes.

* Replace the two logs of secondary size ratios by $.416,-.584$.
  Use the initial $\beta_0$ in the next table.
* Lower bound $\log(F/x)$ for $x=a_i,F-a_i$ when positive.
  Normalize $F/x$ to $2^d z$ with $1\le z<2$ keeping $z$ rounded
  down on a $2^{-30}$ mesh. Square $z$, renormalize and round
  down, updating $d$ to $2d$ or $2d+1$ accordingly. After 16 steps
  $2^d z\le(F/x)^{65536}$, so $d/65536$ is a lower bound for the
  log. A zero entropy term is taken as zero. Form the weighted
  sum and round down to units of $1/(1000 F)$.
* In the same units round down the contribution from entropy, size
  and $\beta_0$ together. The remaining expectation of the old
  vector is exact in these units. At the end of the row round
  down to thousandths of a bit.

| $k$ | $\beta_0$ | Updates | $1000\min v$ | $1000\max v$ | $1000\min(v'-v)$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 11 | .500 | 99 | 302 | 4814 | 36 |
| 19 | .475 | 149 | −11952 | 12282 | 17 |
| 20 | .475 | 171 | −10655 | 14768 | 12 |

The final column is computed on one further pass. In all rows
$\beta_0+\min(v'-v)\ge .484$, so the actual vector $v$ satisfies
(2) at the claimed $\beta$, since $0\le1-q_i\le1$.

All arithmetic in these updates is integer. The calculation checks
the narrowing conversions for $c$ and $v$ on every row. The largest
index is below $3^{19}$, and the principal index uses a 64-bit
product before taking a remainder. The nonnegative products in the
first update sum to less than $2^{52}$. Squaring a normalized
mantissa uses less than $2^{62}$ in the fixed-point calculation.
The signed expectation, height and entropy terms before division
have absolute values below $2^{35}$.
