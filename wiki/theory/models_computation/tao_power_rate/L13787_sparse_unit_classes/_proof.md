---
name: theory/models_computation/tao_power_rate/L13787_sparse_unit_classes/_proof
desc: |
  The joint real and ternary law is singular by disjoint
  translates. A missed orbit would rotate a positive mass
  through every unit class at a positive rate.
tags: []
sources: []
created: 2026-12-12T06:53:02Z
updated: 2026-12-12T06:53:02Z
---

# theory/models_computation/tao_power_rate/L13787_sparse_unit_classes/_proof

[[theory/models_computation/tao_power_rate/L13787_sparse_unit_classes/_index|..]]

***

Use the real series and its pointwise density $f$ from
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_proof|the proof of L13786]].
Extend $f$ by zero on the nonpositive line. It is continuous
at positive rationals of odd denominator and away from the
dyadics. For $x>0$,
$$
 f(x)\asymp(1+x)^{-2},\qquad
 f(x)=\tfrac13\sum_{a\ge1} f((2^a x-1)/3).
$$
On positive odd integers $\pi(z)=2f(z)$ is a probability law.

## 1. Singularity of the pair

Use independent gaps of probabilities $2^{-a}$ for $a\ge1$,
with partial totals $H_i$. Evaluate
$$
                       \sum_{i\ge1}3^{i-1}2^{-H_i}
$$
in the reals and in $\mathbb Z_3$, giving $U$ and $Z$ respectively.
Write $\gamma$ for the law of the pair, $m$ for ternary Haar
probability and $\lambda$ for Lebesgue measure times $m$.
Scalars added to pairs stand for diagonal translates. Grouping
fair bits up to each successive one gives exactly these gaps.
Thus $\gamma$ is stationary under the two maps
$$
                 F_0(u)=u/2,\qquad F_1(u)=(3u+1)/2
$$
chosen with equal probability.

Suppose $\gamma$ has a nonzero absolutely continuous part.
Each map carries null sets to null sets and scales volume by
$1/2$ on its injective image. Thus the absolutely continuous
part, normalized to a probability, is stationary too. For its
density $h$ the stationarity equation says that $h(v)$ is the
sum of $h(u)$ over the branch preimages of $v$, almost
everywhere. In particular $h(F_i u)\ge h(u)$ almost everywhere
for both $i$. Under the stationary probability the two random
variables $h(u)$ and $h(F_i u)$, using a fair independent $i$,
have the same law. Therefore equality holds almost surely.

Take a Borel set $A$ of full stationary probability with
$0<h<\infty$ where these equalities and the stationarity
equation hold, also after every finite string of maps. This
is possible since each branch sends the stationary probability
to a measure bounded by twice that probability. Take $A$ to
be the intersection imposing all these conditions, so both
branches preserve membership. Then $F_0 A$ and $F_1 A$ are
disjoint. At a common image the two positive preimage values
would both equal their sum. Injectivity now implies disjointness
for all distinct words of the same length.

We check that $u,v\in A$ cannot satisfy $v=3^d u+c$ for
integers $d\ge0,c\in\mathbb Z$ other than $(d,c)=(0,0)$.
Apply a branch to each point, writing $ij$ for the choices on
$u,v$ in that order. We will reach equality using different
choices at least once.

- For $d>0$, if $c=0$ use $11$ to create the nonzero offset
  $(1-3^d)/2$. Remove factors of two from a nonzero even
  offset by $00$. At an odd offset use $10$ to replace
  $(d,c)$ by $(d-1,(c-3^{d-1})/2)$. Repeat until $d=0$.
- At $d=0$ interchange the two points if necessary to make
  $c\ge0$. Halve positive even offsets by $00$. At positive
  odd $c$ use $01$ to give exponent 1 and offset $(3c+1)/2$.
  Remove factors of two by $00$ and use $10$. The exponent
  returns to zero with offset between 0 and $(3c-1)/4<c$.

The equal final points lie in the images of two distinct words
of the same length, a contradiction. Now $3^d A+c$ for all
$d\ge0$ and $c\in\mathbb Z$ are pairwise disjoint. Indeed,
on equating two images the difference of the integer offsets
must be divisible by $3$ to the smaller exponent by the ternary
coordinate. Divide through to get the excluded relation.
Multiplication by three preserves product volume, and the
strips $[0,1)\times\mathbb Z_3$ translated by the integers
partition the space. Intersect all the disjoint images with
the initial strip. Summing their volumes over $c$ at each
$d$ gives $\lambda(A)>0$, impossible for infinitely many $d$.
This proves $\gamma\perp\lambda$.

## 2. Singularity at each positive odd integer

Write $Z_s$ for the first $s$ terms of the series and
$P_s=2^{H_s}Z_s$ as an ordinary integer. The joint density in
the real coordinate for $Z\equiv b\bmod3^s$ is
$$
 f_{s,b}(v)=3^{-s}\sum_{a_1,\ldots,a_s:\ Z_s\equiv b\bmod3^s}
                  f((2^{H_s}v-P_s)/3^s).                       \tag{4}
$$
This follows by the real change of variables on each prefix.
The sum over all $b$ equals $f(v)$ pointwise. For $v>0$ choose
successive gaps starting at $v$, replacing the current point
$x$ by $(2^a x-1)/3$ with probability $f((2^a x-1)/3)/(3f(x))$.
The cylinder probabilities for the ternary series under this
inverse law are exactly $f_{s,b}(v)/f(v)$ by telescoping.
For positive odd $z$ let $\nu_z$ be the law of $z-Z$ using
this inverse law at $z$. It gives the units positive mass since
$Z\bmod3$ equals $2^{-a_1}\bmod3$ and the first gap can have
either parity.

Each summand of (4) is continuous away from dyadic points,
and also at positive odd integers since $P_s$ is odd for
$s>0$ and the argument then has odd denominator and is nonzero.
The subseries and its complement are lower semicontinuous at
these points, and their sum is continuous. So $f_{s,b}$ is
continuous there too.

Choose $z$ with probability $\pi(z)$ and then use its inverse
law. After $r$ gaps the new point is $v=y/3^r$ with $y$ positive
odd. Each such $y$ occurs once across all starting points and
gap lists. Indeed the numerators obey
$$
             u_0=z,\qquad u_i=2^{a_i}u_{i-1}-3^{i-1}.
$$
Starting with $u_r=y$, remove all powers of two from
$u_i+3^{i-1}$ to recover $u_{i-1}$ and $a_i$. Let $Z'$ use
the remaining gaps with indices reset. Telescoping gives
$$
 \Pr(v=y/3^r,\ Z'\equiv b\bmod3^s)=2\cdot3^{-r} f_{s,b}(y/3^r).
                                                                    \tag{5}
$$
For a finite union $E$ of bounded open positive real intervals
times ternary cylinders, $\Pr((v,Z')\in E)\to\gamma(E)$ by
Riemann sums of mesh $2/3^r$ at the midpoints, using (4).

Given $\epsilon>0$, choose such an $E$ with $\gamma(E)>1-\epsilon$
and $\lambda(E)<\epsilon$. This follows by covering a compact
part of a null carrier by finitely many rectangles inside an
open set of small volume. Write $E_v$ for the section at $v$.
The law $\eta=\sum_z\pi(z)\nu_z$ gives mass at least
$\Pr((v,Z')\in E)$ to the union over the points $y$ in (5) of
$$
                     z-Z_r-3^r 2^{-H_r} E_{y/3^r}.
$$
Its Haar volume is bounded by
$3^{-r}\sum_{y>0\ {\rm odd}}m(E_{y/3^r})\to\lambda(E)/2$,
where the limit applies to the bound. Taking summably small
$\epsilon$ and then sufficiently large $r$ gives sets of
summable Haar volumes with summable missed masses. Their
lower limit has full $\eta$ mass and zero Haar volume.
Thus each $\nu_z$ is singular, since every $\pi(z)>0$.

## 3. Sampling by words

On positive odd integers write $Sx=(3x+1)/2^{g(x)}$ with
$g(x)=v_2(3x+1)$, $G_k(z)=\sum_{i<k}g(S^i z)$ starting at
$i=0$, and $V_k(z)=2k-G_k(z)$. Let
$$
                \Lambda_k=\sum_z\pi(z)(2^{V_k(z)})_*\nu_z,      \tag{6}
$$
where the star denotes multiplication of a random variable
by the indicated unit. Each $\Lambda_k$ gives mass $2/3$ to the units.
Indeed this mass is independent of $k$. In the mixture at
$k=0$ the offset is divisible by three exactly when the first
inverse predecessor is integral. Its numerator in (5) at $r=1$
is then $3x$ for a positive odd $x$, giving total mass $1/3$.

For fixed $s$, uniformly for $1\le k\le K$, we claim
$$
       p(K,k,s,a)=\Lambda_k(a+3^s\mathbb Z_3)+o_s(1)            \tag{7}
$$
as $K\to\infty$. We also give a bound usable at growing $s$.

Put $d=3K$, $r_k=3^k2^{-d}$. For the fair pair $U,Z$, use all
odd positive $y$ with $Z\equiv y\bmod3^k$, and record
$$
          u=(U-y)/r_k,\qquad 4^k(y-Z)/3^k\bmod3^s.
$$
Multiply probabilities by $2^{d+1}$. For $u>0$ the density
in $u$ at residue $a$ is
$$
       2\sum_{z>0\ {\rm odd}}
             f_{s,z-2^{-V_k(z)}a}(z+2^{G_k(z)-d}u).             \tag{8}
$$
Indeed inverting the first $k$ gaps at $y$ gives a positive
odd integer $z$. The congruence gives integrality at each
step by reduction modulo the successive powers of three,
and $(2^a y-1)/3$ is positive and odd whenever $y$ is positive
odd and this predecessor is integral. Conversely every $z$
occurs once, with $y=S^k z$ and $H_k=G_k(z)$. For the fresh
remaining pair $U',Z'$,
$$
 U-y=3^k2^{-G_k(z)}(U'-z),\qquad
            4^k(y-Z)/3^k=2^{V_k(z)}(z-Z').
$$
The real Jacobian $2^{G_k(z)-d}$ cancels the prefix probability
$2^{-G_k(z)}$ up to the common normalization, giving (8).

The density summed over all residues is bounded by
$C\sum_{z>0}z^{-2}$ for $u>0$. Also $2^{G_k(z)}\le4^k z$
by telescoping $3x+1\le4x$ along the integer orbit. Thus
$2^{G_k(z)-d}\le z2^{-K}$. At fixed precision (4) is continuous
at $z$ for every one of the finitely many residues. By summable
domination, integrating (8) over $0<u\le1$ gives the right
side of (7) uniformly in $k$.

Expose the first $n$ fair bits in reverse order as the word
in (1). Then $U_n=P/2^n$ is the real truncation and it gives
the ternary residue of $Z$ through $k+s$ digits whenever
$l\ge k+s$. As an ordinary real number
$U-U_n=3^l2^{-n}U''$ with an independent copy $U''$. Its half
moment is $C\beta^n$ with $\beta=(1+\sqrt3)/(2\sqrt2)$ by
the binomial law and the quadratic density bound. Outside
$l<k+s$ and $U-U_n>r_k/K$, the finite test using $U_n$ in
both coordinates can differ from the infinite one only on
$0<u\le1/K$ or $1<u\le1+1/K$. For these windows there is
at most one eligible $y$. The strips cost $O(1/K)$ by (8).
The two exceptional probabilities, after normalization, total
at most
$$
       2^{d+1+K+s}(3/4)^n+C'\sqrt K\,2^{3d/2}\beta^n .          \tag{9}
$$
Use the expectation of $2^{-l}$ for the first. Both terms
decay exponentially even for $s=O(\log K)$, since
$\beta^2<15/16$ and $(15/16)^{16}<3/8$.

The finite test is exactly $P=2^ny+3^k t$ with $1\le t\le L$,
giving (1) and weight $2/L$ per word. In (1) the resulting
odd $y$ must be positive since $P\ge0$ and $3^k L<2^n$.
This proves (7). For the mean count on the card apply (7)
at $s=1$ to sum all the unit classes, at any finer precision.
Each depth contributes $2/3+o(1)$ uniformly. There are
$h_s=2\cdot3^{s-1}$ units and $K=4h_s$ depths in (3), giving
the stated mean after multiplication by $L/2$.

## 4. Fixed precision

Under full convergence every $V_k(z)$ is eventually constant
since $g(1)=2$. By summability of $\pi$, (6) converges in total
variation to a countable mixture of unit multiples of the
$\nu_z$, singular to Haar. Equation (7) gives assertion 2
on the card, which implies assertion 3.

Suppose a positive odd $z$ misses 1. This covers every possible
exception by first removing powers of two. Every odd state is
at least 3, so $3x+1\le(10/3)x$ along the orbit. Hence
$$
 V_0(z)=0,\qquad V_{k+1}(z)-V_k(z)\le1,\qquad
 V_k(z)\ge\alpha k-\log_2 z,\qquad
                    \alpha=2-\log_2(10/3)>1/4.                \tag{10}
$$
The powers of two run through $D_s$ with period $h_s$, since
$v_3(4^{3^j}-1)=j+1$ by successive cubing and $2$ has order
two modulo three.

By singularity and positive unit mass, choose a fixed $s$, a
set $B\subset D_s$ and $\epsilon>0$ with
$$
                 \pi(z)\nu_z(B)>|B|/h_s+\epsilon .
$$
Here sets of residues denote their full cylinders. Cover a
compact Haar null subset of the units of positive $\nu_z$
mass by a clopen neighborhood of sufficiently small volume.

Let $t_j$ be the first time $V_k(z)=j$ for $j\ge0$.
By (10) these times are finite and strictly increasing.
On each block $[t_{ih_s},t_{(i+1)h_s}]$ choose a translate
$wB$ of mass at most $|B|/h_s$ under $\Lambda_k$ at its
left endpoint, by averaging over all units $w$. Within that
block $2^{V_k(z)}$ visits $w$, so the $z$ summand alone then
gives $wB$ mass above $|B|/h_s+\epsilon$. Thus the sum of
successive distances on the units at that precision costs
at least $\epsilon$ per block. By time $M$ there are at least
$\lfloor(\alpha M-\log_2 z)/h_s\rfloor$ full blocks.
The missing initial step costs a bounded amount and the
mean replacement error in (7) with $K=k$ tends to zero.
This contradicts (2).

## 5. Growing precision

Take $K=4h_s$. Write $E$ for the set of odd starts missing 1,
$q=\pi(E)$, $D=\mathbb Z_3^\times$ and $m_s$ for the minimum
in (3) on the card. The mass of $D$ from the $E$ summands
in (6) is $2q/3$. Indeed the nonunit mass at $k=0$ from these
starts is $q/3$ by the same calculation as in Section 3,
using $Sx\in E$ exactly when $x\in E$.

The summands from the complementary starts converge in total
variation to a singular measure with unit mass $2(1-q)/3$.
For $\epsilon>0$ cover all but $\epsilon$ of its mass on $D$
by unit cylinders at some fixed precision $b$, occupying at
most an $\epsilon$ fraction of the units in Haar volume. For
$s\ge b$ at least $(1-\epsilon)h_s$ unit classes lie outside
this cover. By (7) at precision $b$ and Cesàro averaging, the
sum in (3) added over those classes is bounded above by
$K(2q/3+\epsilon+o(1))$. Dividing by the number of classes
and then sending $\epsilon$ to zero gives
$\limsup_s m_s\le8q/3$.

For the lower bound use the terms in (8) coming from $z\in E$
with $V_K(z)\ge h_s$. For each such $z$ select its first
visits $k_j$ to $j=1,\ldots,h_s$ by $V_k(z)$. For a fixed
unit $a$, the $z$ term at depth $k_j$ selects inverse prefixes
with $z-Z\equiv2^{-j}a\bmod3^s$. Thus each unit prefix
is used once. Terms for different $z$ add at any depth.

For such a prefix with positive contribution at $u=0$ let
$x_i$ be the successive inverse points from $z$. They satisfy
$x_i\ge3^{-i}$. When $0<u\le1$, the argument $x_s$ in (4)
is replaced by $x_s+\Delta$ with
$$
 \frac{\Delta}{x_s}
 =\frac{2^{G_k(z)-d}u}{z}\prod_{i=1}^s(1+1/(3x_i))
 \le 2^{s-K}3^{s(s-1)/2}=:\theta_s\to0.                      \tag{11}
$$
This uses $2^{H_s}z=3^s x_s\prod_{i=1}^s(1+1/(3x_i))$.
Each odd numerator $y=3^s x_s$ occurs only once across the
whole selection by the inversion in Section 2. Hence for
fixed $u$ the loss on replacing the values at zero by the
actual terms is at most
$$
 D_s^*=\frac2{3^s}\sum_{y>0\ {\rm odd}}
         \left[f(x)-\inf_{x\le v\le(1+\theta_s)x} f(v)\right],
                  \qquad x=y/3^s .
$$
We have $D_s^*\to0$. Regard the brackets as a step function
on the intervals of length $2/3^s$ centered at $x$. It tends
to zero at each positive nondyadic point by continuity and
is dominated by a constant times $(1+t)^{-2}$ at argument $t$.

Integrate on $1/K<u\le1$. All these hits count in the
finite test except for the errors in (9), still $o(1)$
summed over $K$ depths. Uniformly in $a$ this gives
$$
 m_s\ge (1-1/K)
    \left(\sum_{z\in E:\ V_K(z)\ge h_s}\pi(z)\nu_z(D)-D_s^*\right)
    -o(1).
$$
Each fixed $z\in E$ qualifies eventually by (10), so
$\liminf_s m_s\ge2q/3$. Together the bounds prove assertion
4 equivalent to $q=0$, hence to full convergence.
