---
name: theory/models_computation/tao_power_rate/L14379_revealing_the_largest_odd_prime/_proof
desc: |
  Smooth along the progression and bound a Fourier expansion
  of the mark. A bilinear sum allows a prime cutoff chosen
  from the cofactor. Simulate the stopping rule before the
  largest factor and identify the input after its revelation.
tags: []
sources: []
created: 2026-12-23T00:45:22Z
updated: 2026-12-23T00:45:22Z
---

# theory/models_computation/tao_power_rate/L14379_revealing_the_largest_odd_prime/_proof

***

We prove [[theory/models_computation/tao_power_rate/L14379_revealing_the_largest_odd_prime/_index|the valuation laws and bilinear estimate of L14379]]
using the shift bound of L14135 and the variance and approximation
results of L14136 under its finite-place rational Subspace Theorem
hypothesis. Keep the notation of the card. Normalize $|f|\le1$
and extend it by zero at nonpositive arguments. Write
$N=|\mathcal X|=X/d+O(1)$ and $e(z)=\exp(2\pi i z)$.

## 1. Prime tails on a prescribed progression

For fixed $0<\epsilon,\eta<1/2$ we will use
$$
 \Pr(Q<X^\epsilon)\ll\epsilon+o(1),\qquad
 \Pr(Q>X^{1-\eta})\ll\eta+o(1),                               \tag{5}
$$
with absolute implied constants. Repeated prime factors above
or equal to $X^\epsilon$ and $2^{v_2(x)}\ge X^\epsilon/2$
each have probability $O(dX^{-\epsilon})$. Indeed count
multiples in the whole interval through $2X$, summing $2X/p^2$
in the first case and using the least eligible power in the second.

We give the elementary prime bounds for (5). For $Y\ge2$,
$$
 \sum_{p\le Y}\frac{\ln p}{p}\ll\ln Y,\qquad
 \prod_{p\le Y}(1-1/p)^{-1}\ll\ln Y .
$$
The first follows by counting factors in $\lfloor Y\rfloor!$
and using $\lfloor Y/p\rfloor\ge Y/(2p)$. For the second compare
with the product at exponent $1+1/\ln Y$, bounded by
$\sum_{n\ge1} n^{-1-1/\ln Y}\le1+\ln Y$. The difference
of logarithms is at most
$(\ln Y)^{-1}\sum_{p\le Y}(\ln p)/(p-1)=O(1)$ by expanding
in powers of $1/p$.

Write $g=\gcd(c,d)$, $d'=d/g$. Then $z=x/g$ runs over one
reduced class modulo $d'$. Each power $p^j\le2X$ coprime
to $d'$ divides $z$ with probability $1/p^j+O(1/N)$ and
the other powers never divide it. Thus
$$
 \mathbb E\sum_{p\le X^\epsilon}v_p(z)\ln p
 \le\sum_{p\le X^\epsilon}\frac{\ln p}{p-1}
      +O\left(\frac{X^\epsilon\ln(2X)}N\right)
 \ll\epsilon\ln X+o(1)
$$
for large $X$. This includes two. If $Q<X^\epsilon$ the
sum is $\ln z\ge\ln X-\ln g$, proving the first bound.

If $p>X^{1-\eta}$ divides $x$, then $p\nmid d$ eventually,
so $z=kp$ with $k\le2X^\eta/g$ and $(k,d')=1$. For each
$k$ the prime belongs to one reduced class modulo $d'$ and
is at most $B=2X/(gk)$. Set $M=B/d'$ and $Z=M^{1/8}$.
Here $M\ge X^{1-\eta-o(1)}$ and $p>Z$. On squarefree
$r\le Z$ with $(r,d')=1$ put
$$
 G=\sum_r\frac1{\varphi(r)},\qquad
 y_r=\frac{\mu_{\rm Mob}(r)}{G\varphi(r)},\qquad
 \lambda_u=u\sum_{r:\,u\mid r}\mu_{\rm Mob}(r/u)y_r ,
$$
where $\mu_{\rm Mob}$ is the Möbius function and all other
coefficients are zero. Then $\lambda_1=1$, $|\lambda_u|\le u$,
and $\sum_{u:\,r\mid u}\lambda_u/u=y_r$ by divisor inversion.
Sum $(\sum_{u\mid n}\lambda_u)^2$ over the class through $B$.
It counts each such prime with weight one. By the Chinese
remainder theorem the sum is
$$
 M\sum_{u,v}\frac{\lambda_u\lambda_v}{\operatorname{lcm}(u,v)}
       +O(Z^4)
   =M\sum_r\varphi(r)y_r^2+O(Z^4)=M/G+O(Z^4).
$$
The middle equality uses $\gcd(u,v)=\sum_{r\mid u,\ r\mid v}\varphi(r)$.
Factoring every integer up to $Z$ into its part supported on
primes of $d'$, a square and a squarefree part coprime to $d'$
gives
$$
 \sum_{n\le Z}\frac1n
   \le\frac{d'}{\varphi(d')}\left(\sum_{j\ge1}j^{-2}\right)G.
$$
The prime count is therefore $\ll X/(gk\varphi(d')\ln X)$,
including the error $Z^4=\sqrt M$. All prime factors of $d'$
lie below $2X^\eta$ eventually. Omitting them from the product
bound gives
$$
 \sum_{\substack{k\le2X^\eta\\(k,d')=1}}\frac1k
            \ll\frac{\varphi(d')}{d'}\ln(2X^\eta).
$$
Summing over $k$ and dividing by $N$ gives the second bound
in (5). The factors involving $\varphi(d')$ cancel.

## 2. Two averages in the progression index

Fix $a>0$ for (4), choose $\eta$ as above, and take
$0<\tau<\min(a,\eta)/4$. Write $x=dk+c$, $k\in I$, an
interval of $N$ indices. Put $s=v_2(d)$. The first $s$
parities are fixed. With their odd count $j$ we get
$$
 f(x)=G(k)=f(Ak+B),\qquad A=3^j d/2^s,\quad B=T^s c ,
$$
using $T(0)=0$ for this formula. Indeed both $A$ and $1+B$
are $X^{o(1)}$, $A$ is odd, and the first $s$ steps stay
above all exceptions by $T^i x\ge x/2^i$. The same holds
on the right translates of $I$ used below.

Let $A_R$ average over shifts $0,\ldots,R-1$. Set
$H=\lfloor X^\tau\rfloor$, $L=\lfloor X^{1-\tau}\rfloor$.
We claim, with means on $I$,
$$
 \operatorname{avg}|G-A_H G|\ll\sqrt\tau+o(1),\qquad
 \operatorname{avg}|A_H A_L G-\bar f|\ll_f\tau^{1/4}+o(1).
                                                                    \tag{6}
$$
For the first estimate use
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
with zero count offset, intercept $Ai$ for $0<i<H$, and
$r=\lfloor(\log_2 X)/2\rfloor$ steps. Agreement of site and
count at date $r$ depends only on the low $r$ bits of the
first input. Adding $2^r$ to both inputs adds the same
power of three to both endpoints whenever the counts agree.
Thus $A$ odd allows the bound on every full block of $2^r$
indices. The incomplete block costs $O(2^r/N)$. Through
date $r$ all sites exceed $X^{1/2-o(1)}$, so agreement
gives equal marks. The error bound from L14135 is
$O((1+\sqrt{\ln(2+AH)})/\sqrt r)$ as required.

The same proof with intercepts $0<i<A$ gives mean cost
$o(1)$ to replace $G(k)$ by
$$
                   \widetilde G(k)=\frac1A\sum_{i=0}^{A-1}
                                       f(Ak+B+i).
$$
This holds uniformly on translates through $H+L$, since
$H+L=o(N)$. The filled sites lie in a cube $[0,2^b)$ of
size $2^b\asymp AN$, with $b\sim\log_2 X$. The mean of
$\widetilde G$ on $I$ tends to $\bar f$ by subtracting
initial sums on the contiguous interval of length $AN$.
Here and below
[[theory/models_computation/tao_power_rate/L14136_joint_mark_law_after_binary_erasure/_index|L14136]]
gives the existence of the natural mean.

Each length $L$ average of $\widetilde G$ is a contiguous
average of $f$ over $AL$ sites. Replace $f$ by its means on
aligned cells of size $D=2^{\lfloor(1-2\tau)\log_2 X\rfloor}$.
The two boundary cells cost $O(D/(AL))=o(1)$. By the block
variance formula of L14136 the variance of these means on
the cube is
$$
 (d(f^2)-\bar f^2)\frac2\pi
          \arcsin\sqrt{(b-\log_2 D)/b}+o(1)
                         \ll_f\sqrt\tau+o(1),
$$
where $d(f^2)$ denotes the natural mean of $f^2$.
The cube mean tends to $\bar f$. At each fixed index shift
the filled average over $I$ weights every site by at most
$1/(AN)$. Thus Cauchy on the cube proves the second bound
in (6), also after averaging the shifts.

## 3. A Fourier approximation on the same indices

For every fixed tolerance $\epsilon>0$ and $\kappa>0$, on
$[0,2^b)$ the mark $f$ has a trigonometric approximation
with mean absolute error at most $\epsilon$ and sum of absolute
coefficients at most $2^{\kappa b}$ for all sufficiently large
$b$. We give the cost calculation since it needs more than
the variance conclusion of L14136.

Use `lem_rounded_terminal_mark` and `lem_low_degree_expansion`
in `paper/parts/p02_two_starts/erased_digits.tex`, the
approximation steps in the
[[theory/models_computation/tao_power_rate/L14136_joint_mark_law_after_binary_erasure/_proof|proof of L14136, Section 1]].
Take the auxiliary interval $[0,1/2)$ and $0<\delta<1/4$.
Use the expansion on one input before changing any shared
words. Choose the finite grids and omitted strips so that
the probability of an incorrect rounded mark is less than
$\epsilon/4$ for large $b$. At fixed grids and strips, use
$u$ nearly equal cells per retained interval. The $L^2$
error of the expansion from the rounded mark is
$O(u^{-1/8})+o_u(1)$, where the last term tends to zero at
fixed $u$ as $b\to\infty$. Since $|f|\le1$, the two errors
give the requested mean accuracy for large fixed $u$.

For each of the finitely many grid histories the terminal
factor is
$$
 f\left(\left\lfloor3^{t_*/2+j_*}2^{-t_*}x\right\rfloor\right),
 \qquad
 t_*=\frac{(1-\delta)b}{1-(\log_2 3)/2}+O(1),\quad
 j_*=O(\sqrt b),
$$
with $t_*$ even. It is constant on at most
$2^{\delta b+o(b)}$ intervals of the cube. Each other product
term uses at most $u^{3/4}$ cell words in each retained
interval, of total bit length $O(u^{-1/4}b)+O_u(1)$.
The number of terms and their bounds are fixed as $b$ grows.
By `def_input_count_map` and `erased_digits_permutation`, a
cell of length $l$ starting at even absolute time $t$ has word
$\lfloor Cx/D'\rfloor\bmod2^l$, with $D'=2^t$ and
$C=3^{t/2-\lceil b^{2/3}\rceil}$. The omitted initial strip
makes $t$ at least a fixed positive multiple of $b$, so $C$
is integral for large $b$. In a run of length $h$ with the
cell starting an even $v$ steps into it, reducing the run's integer
part modulo $2^h$ drops a multiple of $3^{v/2}2^{h-v}$
after scaling, divisible by $2^l$ since $v+l\le h$.
Thus each assignment is an interval test on $Cx\bmod D'2^l$
with $\log_2(D'2^l)=O(b)$.

On a cyclic group of order $M$ an interval has Fourier
coefficient sum $O(1+\ln M)$ in absolute value. At nonzero
frequency $h$ the normalized coefficient is bounded by
$1/(2\min(h,M-h))$ by the geometric sum. Composing with
multiplication by $C$ can only combine frequencies.
Apply this also to terminal intervals modulo $2^b$. Products
multiply the bounds on coefficient sums. Expanding over
assignments to the selected words and terminal intervals
therefore costs at most
$$
              2^{(\delta+O(u^{-1/4}))b+o(b)}.
$$
Choose $\delta$ below $\kappa/2$ first, then the grids and
strips, then $u$ sufficiently large. This proves the stated
approximation. The input from the finite-place rational
Subspace Theorem is the separation in `lem_sparse_input_words`
used for the two approximation lemmas.

Average this polynomial at $Ak+B+i$, $0\le i<A$. The
coefficient sum cannot increase. By the filled interval
estimate in Section 2 the result $P(k)=\sum_\xi c_\xi e(\xi k)$
approximates $G(k)$ on each translate of $I$ through $H+L$
in mean absolute error $O(\epsilon)+o(1)$, with
$\sum_\xi|c_\xi|\le X^{\kappa+o(1)}$. This transfer uses
the cube error on a set of comparable size.

## 4. The cofactor and prime sum

In (4) discard $p>X^{1-\eta}$ using (5). At each integer
there are at most $2/a$ distinct prime divisors $\ge X^a$
for large $X$, so the normalized cost is $O_a(\eta)+o(1)$.
This multiplicity bound also permits both mean approximations.
By (6) and Section 3 we may replace $f(mp)-\bar f$ by
$$
                 A_H(I_{\rm op}-A_L)P\big((mp-c)/d\big)
$$
with further normalized cost $O_{a,f}(\tau^{1/4}+\epsilon)+o(1)$.
Here $I_{\rm op}$ is the identity. Take $\kappa=\tau/16$.
Represent $\xi$ in $[-1/2,1/2]$. The multiplier on $e(\xi k)$
is $O(X^{-\tau/2})$ outside
$$
                  X^{-1+\tau/2}\le|\xi|\le X^{-\tau/2}.
$$
Use $O(L|\xi|)$ for the difference at low frequencies and
$O(1/(H|\xi|))$ for the short average at high frequencies.
This loss absorbs the coefficient sum.

Inside this range split into dyadic boxes $m\asymp M$,
$p\asymp P_0$ with $MP_0\asymp X$, and into residue pairs
modulo $d$ satisfying the progression condition. In one
such box and pair the phase is $e(\xi(mp-c)/d)$. Apply
Cauchy in $p$ to remove $v_p$. Now extend the outer sum
of squares to all integers in the box, dropping primality
and the residue restriction on $p$. The remaining restrictions
on $p$ for each pair $m,m'$ intersect in an interval, since
each cutoff only imposes a lower bound. Thus the box sum
$S$ satisfies
$$
 |S|^2\ll P_0 M\left(P_0+
       \sum_{1\le h\le2M}\min(P_0,1/\|h\xi/d\|)\right),
$$
where $\|\cdot\|$ denotes distance to the nearest integer,
using the bound $P_0$ at distance zero. For
$q=\lfloor d/|\xi|\rfloor$, in every block of
$\lfloor q/3\rfloor$ consecutive differences the phases
$h\xi/d$ have circular spacing $\gg1/q$. The sum per block
is $O(P_0+q\ln(2q))$ by ordering distances to zero. Hence
$$
 \frac{|S|^2}{(MP_0)^2}\ll
 \frac1M+\frac1q+\frac{\ln(2q)}{P_0}+\frac{q\ln(2q)}X .
$$
We have $M\gg X^\eta$, $P_0\gg X^a$ and
$X^{\tau/2}\ll q\ll X^{1-\tau/2+o(1)}$. Thus each sum
divided by $X$ is $O(X^{-\tau/4+o(1)})$. This saving
absorbs the coefficient sum, the dyadic boxes, at most
$d^2$ residue pairs and the factor $O(d)$ for normalization
by $N$. Send $X$ to infinity, then $\epsilon,\tau,\eta$
to zero in that order. This proves (4).

## 5. The hidden last factor

For fixed $\epsilon$ as in (5), except on mass
$O(\epsilon)+o(1)$ we have a unique representation
$$
         x=mp,\qquad p=Q\ge X^\epsilon,\qquad p>Q(m).
$$
Indeed remove small $Q$ and repeated large factors.
Take $a=\epsilon$ and $b(m)=Q(m)$ in (4). Testing by
an arbitrary sign on either $p$ or $m$ alone gives (2)
by taking the sign of the conditional error and then
letting $\epsilon$ decrease.

Let $S$ be any stopping cutoff in the increasing records
and $U$ any function of the stopped record with $|U|\le1$.
It suffices to use cutoff one and successive odd primes
through $2X$, with a final cutoff $2X$. Independent random
coins can be included by conditioning on them. Simulate
the same strategy on $m$, keeping the public sample fixed
and extending the strategy arbitrarily on impossible records.
The answers on $m$ and $mp$ agree strictly before $p$.
Hence $S(x)<p$ exactly when $S(m)<p$, and on this event
the stopped tests agree. Apply (4) with
$b(m)=\max(Q(m),S(m))$ and the simulated test as $u_m$.
After removing the same exceptions and letting $\epsilon$
decrease this gives, uniformly in $S,U$,
$$
              \mathbb E[(f(x)-\bar f)U1_{S<Q}]=o(1).            \tag{7}
$$

The event $S<Q$ may be hidden. Put
$D_y=\prod_{3\le p\le y}p^{v_p(x)}$ over primes. The observable
event $D_S\le2X^{1-\epsilon}$ agrees with $S<Q$ unless
$Q<X^\epsilon$ or $2^{v_2(x)}\ge X^\epsilon/2$. Indeed
before $Q$ a factor at least $X^\epsilon$ is missing and
afterward $D_S=x/2^{v_2(x)}$. Replace the event in (7),
condition on the stopped record, then replace it back.
The conditional mean there is $M_S$ since the decision to
stop is determined by the record and the independent coins.
The two replacements cost $O(\epsilon)+o(1)$, so (7) also
holds with $M_S$ in place of $f(x)$.

Take the first cutoff at which $|M_y-\bar f|\ge u$ for
fixed $u>0$, defaulting to $2X$, and take the sign of the
deviation for $U$. The probability of any such crossing
before $Q$ tends to zero. At $Q$, outside the same exceptions,
$D_Q>2X^{1-\epsilon}$. Another integer with that record
cannot have a larger prime since it would exceed $2X$.
Its odd part equals $D_Q$, and a positive odd part has at
most one dyadic multiple in $(X,2X]$. Thus the record at
$Q$ identifies the start with probability tending to one.
All later records preserve this. Boundedness gives (1).

## 6. Labels

For components, encode their countable set injectively by
bounded real numbers. This is an invariant mark. L14136
gives its limiting law in total variation, supported on
the same set of codes. For any label in the statement apply
the scalar bounds first to finitely many atom indicators.
Before $Q$ the remaining posterior mass is bounded by the
limiting tail mass plus the sum of those finitely many
absolute errors. After $Q$ the same singleton determines
all labels. Let the finite set increase to prove (3).
The same truncation proves the two separate estimates in
(2) for labels. By averaging, the label marginal approaches
$\mu$ in total variation. Integrating conditional distances
therefore also gives the asserted product comparison.

Finally, the visitor indicator at five changes only at five
itself. The disjoint visitor sets used on the card have
positive density by
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
since both targets are prime to three. Thus the posterior
law allows nonconstant marks.
