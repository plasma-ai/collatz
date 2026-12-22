---
name: theory/g2_divergence/L14038_counts_for_prescribed_inverse_blocks/_proof
desc: |
  Compute the surviving characters, bound the scalar sums by
  repeated differencing and reverse each accepted word.
tags: []
sources: []
created: 2026-12-17T07:37:19Z
updated: 2026-12-17T07:37:19Z
---

# theory/g2_divergence/L14038_counts_for_prescribed_inverse_blocks/_proof

[[theory/g2_divergence/L14038_counts_for_prescribed_inverse_blocks/_index|..]]

***

We use the notation of the statement. All powers of two in
denominators are invertible modulo powers of three.

## The scalar sums

For a complex root of unity $\zeta$ of exact order $3^h$ put
$$
 S(\zeta)=\frac1L\sum_{a=1}^L\zeta^{2^a}.
$$
For $h\ge1$, two has order $2\cdot3^{h-1}$ modulo $3^h$.
Indeed the exponent giving one is even, and $v_3(4^j-1)=1+v_3(j)$.
For $u\equiv1\bmod3$, cubing increases the valuation of $u-1$
by one since $u^2+u+1\equiv3\bmod9$. Raising $u$ to a power
prime to three preserves the valuation by the geometric sum.

For $1\le h\le B$ we sum complete periods of units. Subtract the
sum over multiples of three from the sum over all residues. This gives
$$
 S(\zeta)=-1/2\quad(h=1),\qquad S(\zeta)=0\quad(2\le h\le B).
$$
For $h>B$ the sum never vanishes. Put $m=3^{h-1}$. Reduce the
exponents $2^a$ modulo $3m$ into $[0,3m)$ to obtain a polynomial
of degree below $3m$. Vanishing would make it divisible over the
rationals by $1+X^m+X^{2m}$, irreducible by Eisenstein at three
after shifting by one. Indeed the shifted polynomial reduces to
$X^{2m}$ modulo three and has constant term three. The quotient
would have degree below $m$. Thus coefficients at $i,i+m,i+2m$
would agree for every $0\le i<m$. But $2^a$ for $1\le a\le L$
are distinct even modulo $m$ by the order formula.

## Exact distribution and rank

Writing the independent labels in order as $a_1,\ldots,a_N$ gives
$$
 Y=3^{2N}2^{-K}z+
 \sum_{j=0}^{N-1}9^j2^{-A(j+1)}(2^{a_{N-j}}+3)\pmod{3^H}.
$$
This shows the independence of the lift. Reduction modulo three
shows that $Y$ is a unit.

Write $e_i(x)=\exp(2\pi\mathrm i x/3^i)$. For a signed measure $\nu$ on
input classes write $\widehat\nu(k)=\sum_z\nu(z)e_q(kz)$.
Extend measures on units by zero off the units. Use $e_H$ for outputs.
Independence gives
$$
 \widehat{\nu P}(k)=\widehat\nu(k2^{-K})\prod_{j=0}^{N-1}
     \zeta_j^3S(\zeta_j^{2^e}),\qquad
 \zeta_j=e_H(k9^j2^{-A(j+1)}).
$$
For a character of order $3^h$ these roots have orders
$3^{\max(h-2j,0)}$, unchanged by raising to $2^e$.

At $h=0,1$ the product is respectively $1,-1/2$ and the input
factor is the total mass. For $2\le h\le B+2N-2$ the product is
zero. If $h>B$, take $j=\lceil(h-B)/2\rceil$ to obtain exponent
$B$ or $B-1$, both at least two. Otherwise use $j=0$.
At $h>B+2N-2$ every factor survives. The uniform probability
measure on output units has coefficients $1,-1/2,0$ at orders
one, three and all higher orders, respectively.

Put $b=\min(q,B-2)$. As $k$ runs over the surviving high orders,
$k2^{-K}\bmod3^q$ runs over exactly the input frequencies of
order greater than $3^b$. In fact for $h>2N$ the input order is
$3^{h-2N}$, and every such input frequency has a lift. Fourier
inversion now shows that a probability input gives uniform output
exactly when its transform vanishes at these frequencies. This
is equivalent to being constant on classes modulo $3^b$, since
these are the functions invariant under translation by $3^b$.
Each unit class has $3^{q-b}$ lifts. This proves the support and
single-row assertions. For a signed measure to give zero output
one must also have total mass zero. The kernel therefore has
dimension $u_b-1$, giving the stated rank.

## A quantitative estimate

Suppose positive integers $d_0,J$ give
$$
 d_i=(d_0+1)2^i-1,\quad t_i=B-3d_i-4\ge1\quad(0\le i<J).
$$
Set $d_J=(d_0+1)2^J-1$, $H_J=B$ and $H_i=H_{i+1}+t_i$.
We claim that $|S(\zeta)|\le3^{-d_i}$ whenever $2\le h\le H_i$.
The complete periods prove the case $i=J$.

For $i<J$ it suffices to treat $B<h\le H_i$. Put $d=d_i$,
$t=t_i$, $s=2\cdot3^{t-1}$, $Q=3^{2d+1}$ and $f(a)=\zeta^{2^a}$.
Let $M$ average $f(a+js)$ over $1\le a\le L$ and $0\le j<Q$.
Only the ends of each shifted range change, so
$$
 |S(\zeta)-M|\le 2Qs/L=2\cdot3^{-d-3}.
$$
For $0\le k<j<Q$ the correlation over $a$ is
$S(\zeta^{2^{js}-2^{ks}})$. The exponent difference has
valuation $t+v_3(j-k)$ by the order calculation. The new root
has order $3^g$ with
$$
 d+5=B+1-t-2d\le g=h-t-v_3(j-k)\le H_{i+1}.
$$
The induction bound on its correlation is $3^{-d_{i+1}}=1/Q$.
The opposite ordering gives the conjugate. By Cauchy-Schwarz,
$$
 |M|^2\le\frac1L\sum_{a=1}^L
      \left|\frac1Q\sum_{j=0}^{Q-1} f(a+js)\right|^2
 \le\frac{Q+Q(Q-1)/Q}{Q^2}\le\frac2Q.
$$
The induction follows since $\sqrt{2/3}+2/27<1$.

When $H_0\ge H$, each surviving high order has $N$ factors
bounded by $3^{-d_0}$. Inverting at a unit $r$ gives
$$
 \left|P(z,r)-\frac{3}{2\cdot3^H}\right|<3^{-Nd_0}
$$
for every $z$, including nonunits. Indeed the low orders give
the uniform law, and strictly fewer than $3^H$ remaining terms
are divided by $3^H$.

For the finite parameters take $d_0=18$, $J=13$. Then
$t_i=327501-57\cdot2^i\ge94029$ for $i<J$, and
$$
 H_0=327502+13\cdot327501-57(2^{13}-1)=4118128,\qquad
 Nd_0=4320000 .
$$

## Prescribing the first inverse blocks

For the growing parameters put
$$
 n=\lceil N/\log_2 N\rceil,\qquad k=N-n,\qquad W=q+2n,\qquad l=\log_2 n.
$$
First apply the estimate with just $n$ free blocks, keeping $H=q+2N$
in the required accuracy. Choose
$$
 J=\lfloor l-2\log_2 l\rfloor,\qquad B=\lceil W/J\rceil,
 \qquad d_0=\lceil 2H/n\rceil .
$$
For sufficiently large $N$, $J\ge1$ and $2^J\le n/l^2$.
Since $q\ge N$, we have $H\le3q$ and $6H+6n\le18W$. Thus
$$
 \sum_{i<J}(3d_i+4)=3(d_0+1)(2^J-1)+J
 \le (6H+6n)/l^2+l<W/l\le B .
$$
Every $t_i$ is positive and $H_0>JB\ge W$.
Write $P_n$ for the transition probabilities at this free depth.
For any input $z$ and any unit $v$ modulo $3^W$,
$$
 \left|P_n(z,v)-\frac{3}{2\cdot3^W}\right|<3^{-2H}.
$$
Also $\log_3 K=B+\log_3 N+O(1)$. As $W/q=1+O(1/\log_2 N)$ and
$J\sim\log_2 N$, we have $\log_3 K\sim q/\log_2 N$ uniformly.

Fix a positive target $x$ prime to three. For a block in this prefix at a
unit $v$, we need $(2^A v-2^a-3)/9$ to be integral and prime to three. Equivalently
$2^a$ agrees with $2^A v-3$ modulo nine but disagrees modulo 27.
The congruence modulo three also makes $(2^{A-a}v-1)/3$ integral.
In every 18 consecutive labels three satisfy the first congruence
and one of these agrees modulo 27. Since $18\mid L$, there are exactly
$L/9$ choices. All these inverse steps give positive odd integers.

Thus there are $(L/9)^k$ legal prefixes $p$ of $k$ inverse blocks ending
at a unit $v_p$. They specify the last $k$ forward blocks. By the slope
$9^k2^{-kA}$, for each such prefix the final congruence modulo $3^H$
is equivalent to agreement with $v_p$ modulo $3^W$ after the free blocks.
Reversing a successful congruence loses one trit per inverse step,
as shown below. Thus the prescribed part is integral and ends at a
unit since the free blocks output a unit.
Consequently
$$
 P(z,x)-\frac{3}{2\cdot3^H}
 =L^{-k}\sum_p\left(P_n(z,v_p)-\frac{3}{2\cdot3^W}\right).
$$
The absolute error is below $9^{-k}3^{-2H}$, even if several prefixes
end in the same residue. For one prescribed prefix and any $z$, the
number of successful words is $L^nP_n(z,v_p)>L^n3^{-W}$.

## Finite prescriptions

Keep $B=327502$ and $N=240000$. For $J=12$ and $d_0=D\le52$
the scalar estimate has
$$
 H_0(D)=4257514-12285(D+1),\qquad
 \min_{i<J} t_i=327501-6144(D+1)\ge1869 .
$$
Again put $W=q+2n$ and $k=N-n$. At free depth $n$ each surviving
high order has $B<h-2j\le W-2j$ for every $0\le j<n$.
Split the indices into four consecutive quarters. In quarter
$i=0,1,2,3$ the upper bound is $W-in/2$. Choose $D$ separately
in each quarter.

| Largest $q$ | $n$ | Four values of $D$ | Four values of $H_0(D)$ |
| --- | --- | --- | --- |
| 3638128 | 100000 | 33, 37, 41, 45 | 3839824, 3790684, 3741544, 3692404 |
| 3561250 | 80000 | 42, 45, 49, 52 | 3729259, 3692404, 3643264, 3606409 |

In each row every $H_0(D)$ exceeds the corresponding $W-in/2$.
The sum of the four choices of $D$ times $n/4$ is $3900000$ and
$3760000$, respectively. Fourier inversion gives free entry errors
below $3^{-3900000}$ and $3^{-3760000}$. Both are below $3^{-W}/2$
in their respective ranges, giving the same count $L^nP_n(z,v_p)>L^n3^{-W}$
for each prescribed prefix.

For the full matrix average all $N$ labels. Use the estimate with
$d_0=18$ and $J=13$ on factors $0\le j<k$. On the rest write
$j=k+j'$ so $h-2j\le W-2j'$ and apply the table. The resulting
exponents are $18\cdot140000+3900000=6420000$ and
$18\cdot160000+3760000=6640000$. This extra saving uses the
average over the prescribed part.

## From labels to odd starts

In both ranges the error is below $3^{-H}/2$. Fix a positive
integer $x$ prime to three and any class $z\bmod3^q$.
More than $L^N3^{-H}$ words give $Y\equiv x\bmod3^H$.

For each such word undo the blocks from last to first. In each
block with label $a$ apply $I_{A-a}$ and then $I_a$, where
$I_s(v)=(2^sv-1)/3$. Indeed the forward block applies
$u\mapsto(3u+1)/2^a$ followed by $u\mapsto(3u+1)/2^{A-a}$.
For an arbitrary lift of $z$ these forward values are formal
elements of $\mathbb Z[1/2]$. After the first departure all are
units at three.
Starting at $x$, agreement with those states loses at most one
trit per inverse step. More precisely, congruence modulo $3^j$
to a forward output makes the inverse numerator divisible by
three and gives agreement modulo $3^{j-1}$ with the forward input.
After $2N$ steps there are still $q$ trits. Each inverse value
is a positive odd integer and all except possibly the last are
prime to three.

The reconstructed odd start determines the word. Its first $2N-1$ odd transitions
have exact gaps given by the forward exponents because their
outputs are odd. The remaining gap is determined by the pair sum.
Thus distinct words give distinct starts. The ordinary map
$C(u)=u/2$ on evens and $3u+1$ on odds reaches $x$ at time
$K+2N$, and the shortcut reaches it at time $K$. The last
complete odd return ends at the odd part of $x$ and uses
$v_2(x)$ additional halvings. If $e=3$, each gap is at least
four, so each inverse value strictly exceeds its input.
Within a gap all intermediate shortcut states are powers of
two times the next output. Hence every state before arrival
exceeds $x$.

For $e=0$ the finite calculation gives the common-total count of
[[theory/g2_divergence/L13549_common_total_modular_bridge/_index|L13549]]
through the stated larger range of $q$. In particular at
$q=3561250$ it gives the strict inequality in
[[research/g2_divergence/positive_density_constant/entropy_route/s14_joint_information_density|Section 14.4, (84)]]
with the same word set and clock.
