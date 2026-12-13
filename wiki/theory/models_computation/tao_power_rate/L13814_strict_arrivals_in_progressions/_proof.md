---
name: theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_proof
desc: |
  The number of strict arrivals at one odd target has a
  uniform asymptotic even with binary and ternary digits
  of the start prescribed. This gives relative estimates
  for rare invariant sets.
tags: []
sources: []
created: 2026-12-13T00:16:02Z
updated: 2026-12-13T00:16:02Z
---

# theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_proof

[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|..]]

***

## 1. Inverse words

Put $\theta=\log_2 3$, $\alpha=\theta/(1-\sigma)$ with
$\sigma=1/128$. Invert odd returns from $x_0=z$ by positive
gaps $g_i$. With $H_j=\sum_{i\le j}g_i$ put
$$
 w_i=3^i2^{-H_i},\quad Y_j=\sum_{i=1}^j w_i/3,\quad
 D_j=1-Y_j/z,\quad
 x_j=(2^{g_j}x_{j-1}-1)/3=zD_j/w_j .
$$
The initial values are $H_0=Y_0=0$, $w_0=D_0=1$.
Integrality throughout is equivalent to $Y_j\equiv z\bmod3^j$.
Reduce modulo three, invert the first gap and repeat.
Each integral inverse is positive and odd, with the given gap.
Call a word strict if also $x_i>2^{\sigma H_i}z$ for
$1\le i\le j$. This checks every required inequality as
halving strictly decreases the tilted value. No two such
words, even at different lengths, give the same start.
A second qualified time at $z$ would violate the test
at the earlier time.

On a strict word,
$$
 w_i<2^{-\sigma H_i},\qquad H_i>\alpha i\quad(i\ge1),
 \qquad D_j=\prod_{i=1}^j(1+1/(3x_i))^{-1}\gg1 .
$$
Indeed the sum of the reciprocals is bounded geometrically.
Also $Y_j\ll1$. For nonnegative $F$ of period $3^q$,
$q\le p/400$, the packing bound is
$$
          \sum_{\text{strict length }p}w_p F(x_p)
                       \ll p\,\operatorname{av}F                \tag{5}
$$
for $p\ge1$, using a full period mean. At fixed total
$H_p=u\le10p$ the integers $2^uY_p$ are distinct. Subtract
the final term $3^{p-1}$, recover the last gap by valuation
at two and repeat, using the total to fix the first gap.
Each residue of $x_p$ fixes this integer modulo $3^{p+q}$,
so the cost at this total is $O(1+3^qw_p)$ times the mean.
This is bounded by a constant times the mean.
For the tail, give independent gaps probabilities $2^{-g}$
at $g\ge1$. The cost is at most
$3^{p+q}\Pr(H_p>10p)\operatorname{av}F$, exponentially
small by $\mathbb E(4/3)^{g_1}=2$.

## 2. Digits beyond the length of the word

For $q\ge1$ put
$$
 R_q(v,u)=3^q\Pr(Y_q\equiv v\bmod3^q,\ H_q=u).
$$
For an absolute $\epsilon>0$, integers $0\le D\le\epsilon q$
and any residue $b$ modulo $3^D$,
$$
 \operatorname{av}_{v\bmod3^{q+D}}\sum_u
 \left|3^{q+D}\Pr(Y_q+3^q2^{-u} b\equiv v\bmod3^{q+D},\
          H_q=u)-R_q(v,u)\right|\ll q^{-10}.                    \tag{6}
$$
Given $u$, the translation permutes the lifts of each lower
class. For the required range use the recursion in
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_proof|L13756, Step 1]].
Specifically $J_h(n)$ is the mean of $3\sum_i(p_i-1/3)^2$
for the conditional probabilities of digit $h$ of $Y_n$,
given lower digits and $H_n$. There
$F_h^{(i)}=J_h(h-i)\le2$ is nonincreasing in $h>i$, and
$$
             F_{12v}^{(i)}\ll(\ln(2v)/v) F_v^{(i)}
                         \qquad(v>i\ge0)
$$
with absolute constant. For clarity, the split at $10v$
bounds $F_h^{(i)}$ by $J_h(10v) F_{h-10v}^{(i)}/2$ for
$11v<h\le12v$. The budget $\sum_h J_h(10v)\ll\ln(2v)$
over this range in that proof is independent of $i$.
Thus the recursion holds before any restriction to square
root excess. Start at $v=\lfloor q/12^{26}\rfloor$ and
iterate 26 times for $i\le q/(2\cdot12^{26})$ and large $q$.
This gives $J_{q+i}(q)\ll q^{-24}$. Replacing the extra
digits from highest to lowest costs at most the sum of
the square roots of these bounds by Cauchy–Schwarz, proving
(6) after reducing $\epsilon$ if needed.

## 3. Position and prescribed digits

Use base two for the position. Form finite measures
$$
   K_j=\sum_{\text{strict length }j}(z/x_j)
                         \delta_{\log_2(x_j/z)},\qquad K_0=\delta_0 .
$$
Let $K_j^a$ restrict to starts in the given class
$a\bmod2^{d+1}3^e$ and multiply by $2^d3^e$.
The residue modulo $2^{d+1}$ fixes the first $d+1$ parities.
This is a bijection since changing input bit $i$ preserves
earlier parities and flips parity $i$ by the odd numerator
of the slope. Let $\ell$ count the prescribed ones, at positions
$0=k_1<\cdots<k_\ell\le d$. Let $\nu$ be the law of
$d+G-\theta\ell$ with $\Pr(G=g)=2^{-g}$ for $g\ge1$.

For some absolute $\epsilon_0>0$, whenever $n\ge1$ and
$\ell+e\le\epsilon_0 n$, we have
$$
            K_{n+\ell}^a=K_n*\nu+O(n^{-7})                     \tag{7}
$$
against functions of absolute value and Lipschitz constant
at most one. Throughout, constants are uniform in the target.
The restriction concerns the number of ones, independently
of the size of $d$.

Indeed the $\ell$ prescribed forward gaps end at time
$v=d+G>d$, the next odd time. An arrival with $n+\ell$
gaps must be later than $d$. The weights $2^{d-v}$
sum to one over $v>d$. Put
$$
   q=\lfloor n/10000\rfloor,\quad p=n-q,\quad D=\ell+e .
$$
Take $\epsilon_0$ small enough that $D\le\epsilon q$,
$q+D\le0.00011p$ for all relevant $n$, which we can take
large. In reverse order there are $p$ initial gaps, $q$
free gaps and then the prescribed gaps in reverse.
For fixed $v$ the latter give the forward map
$(3^\ell x+P)/2^v$ with $P=\sum_i3^{\ell-i}2^{k_i}$,
where the exponent in term $i$ is the position of its one.
Thus the condition after the free gaps is precisely
$$
                x_n\equiv b=(3^\ell a+P)2^{-v}\pmod{3^D}.
$$
It gives integral inversion and all the prescribed trits.
The binary class follows from the itinerary.

For each strict prefix of length $p$, temporarily omit all
further strict tests. For free total $u$ the condition is
$x_p\equiv Y'_q+3^q2^{-u} b\bmod 3^{q+D}$, where the prime
denotes free gaps alone. The extension weights
$2^d3^e w_{n+\ell}/w_p$ summed at $u,v$ therefore give
$2^{d-v}$ times the first density in (6) evaluated at $x_p$.
For the comparison side use $2^{d-v}R_q(x_p,u)$.
After multiplication by $w_p$, the total absolute cost of
replacement summed over prefixes and $u,v$ is $O(pq^{-10})$
by (5) and (6). This allows arbitrary further prefix
restrictions and bounded factors depending on prefix and
both totals.

Discard prefixes with $H_p<(\alpha+10^{-4})p$.
For the restricted side bound the original strict weights
by a constant times the normalized $w$ weights, drop all
strict tests after $p$, then apply the replacement just proved.
On the comparison side the remaining cost is exponentially
small. Indeed at $p-l$ with $l=\lfloor p/1000\rfloor$,
strictness implies
$$
            H_p-H_{p-l}\le \alpha l+10^{-4}p<1.8l
$$
for large $p$. Apply (5) at $p-l$ to the last $l+q$ gaps
with this restriction. The period exponent is at most
$(p-l)/400$. The mean of these weights is at most
$\Pr(H_l<1.8l)$, exponentially small by a geometric
lower tail estimate, since each extension word is admitted
on one residue class.

On every retained prefix, for $0\le r\le q+\ell$,
$$
 H_{p+r}-\alpha(p+r)\ge10^{-4}p-(\alpha-1)r\gg p .
$$
Consequently the additional offset is exponentially small,
$D_{p+r}$ is exponentially close to $D_p$ and every integral
extension passes the remaining strict tests. Replace $D$
at the final index in both mass and position by $D_p$.
The total error is exponentially small since (5) and (6)
bound the two total extension sums after weighting prefixes
by $O(p)$. Both tests now take their values at
$$
            H_p+u+v-\theta(n+\ell)+\log_2 D_p .
$$
Apply the replacement with prefix factor $1/D_p$.
This proves (7).

## 4. Adding the lengths

Take $d=e=0$ in (7), so $\ell=1$ and $\nu=\lambda$ is the
law of $G-\theta$, with mean $h=2-\theta>0$. Put
$$
   M_0=K_0,\qquad M_{j+1}=K_{j+1}-K_j*\lambda .
$$
Then
$$
 \left|\int g\,dM_j\right|\ll (1+j)^{-6}
                   \quad (|g(0)|\le1,\ \operatorname{Lip}(g)\le1).
                                                                    \tag{8}
$$
Indeed clip at height $20(j+1)$ and apply (7) after scaling.
All positions are at least $1-\theta$ and at most the total
of the gaps, with the extra independent gap in the convolution.
The tail cost is exponentially small by $3^j$ times the
geometric sum tail moment using $4/3$ as in (5).
This also controls each fixed small $j$ uniformly in $z$.

The total masses of $K_j$ therefore tend uniformly to
$\kappa_z=\sum_j M_j(\mathbb R)\ll1$. For $3\nmid z$
we have $\kappa_z\gg1$ by the lower construction in
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_proof|L13778]].
Indeed that proof chooses one bounded gap $a$ from $z$
to $(2^a z-1)/3$ in a fixed ternary class, then words
of total $w$ weight at least $1/3$ for each sufficiently
large length. Its strict inequalities for the preceding
sites use no condition on the future of $z$. The first
gap costs a factor $3\cdot2^{-a}$ and $z/x_j\ge w_j$.
For $3\mid z$ only $K_0$ is nonzero.

We give the renewal details to make the uniformity precise.
Put $U_N=\sum_{i=0}^N\lambda^{*i}$ and $U=U_\infty$.
Then
$$
 \sup_T U([T,T+1])<\infty,\qquad U((-\infty,T])=T_+/h+O(1),
 \qquad U(T+ds)\ \longrightarrow\ ds/h                         \tag{9}
$$
where the last limit is against continuous compactly supported
functions as $T\to+\infty$. After first entering a unit
interval the expected number of subsequent visits is at
most the sum of the probabilities of displacement at most
one. This is finite by a small negative exponential moment.
For $T\ge0$ the first strict crossing above $T$ has finite
mean time by the same argument. Its overshoot has bounded
mean by geometric memorylessness. The expected displacement
to the crossing is $h$ times the mean time by summing independent
increments with the indicators of no earlier crossing.
This proves the second estimate since all positions before
crossing are counted and later visits have bounded expectation.
For negative $T$ use the exponential bound directly.

For the last limit, the mass at $v-\theta j$ in row $j\ge1$
is $\binom{v-1}{j-1}2^{-v}$ for $v\ge j$. It is at most
$$
 C j^{-1/2}\exp(-c\min((v-2j)^2/j,|v-2j|))
$$
by Stirling for $1.5j\le v\le2.5j$ and exponential moments
outside, decreasing $c$ to absorb the prefactor.
Within bounded distance of $T$, each row has boundedly many
atoms. The contribution of $|j-T/h|>B\sqrt T$ is therefore
small in upper limit as $B\to\infty$, by Gaussian tails
for $T/(2h)\le j\le2T/h$ and exponential tails elsewhere.
In the remaining rows Stirling gives mass per atom
$$
       (4\pi j)^{-1/2}\exp(-(T-hj)^2/(4j))+o_B(T^{-1/2})
$$
uniformly for fixed $B$. The displayed weights sum to $1/h$
in the limit $T\to\infty$ then $B\to\infty$ by Gaussian
integration. They vary by $o_B(T^{-1/2})$ within blocks of
$\lfloor T^{1/4}\rfloor$ rows. For a compact continuous
test $f$, the sums $\sum_v f(v-\theta j-T)$ average on these
blocks to $\int f+o(1)$ uniformly in phase. Approximate the
continuous periodization by trigonometric polynomials and
sum the geometric series, using irrationality of $\theta$.
This proves (9).

## 5. Recovering the sharp cutoffs

Take a smooth test $\phi$ agreeing outside a bounded interval
with $2^{-s}[s\ge0]$ or with $[s\ge0]$. The finite identity
$$
    \sum_{j=0}^N K_j*\phi(T)
      =\sum_{j=0}^N M_j*(U_{N-j}*\phi)(T)                       \tag{10}
$$
follows by telescoping. The functions $U_i*\phi$ have a
common Lipschitz bound by (9) since the suprema of
$|\phi'|$ on consecutive unit intervals are summable.
They are bounded on each left half-line uniformly in $i$,
and everywhere uniformly for the decaying test. Thus (8)
permits passage to infinity on the right at each fixed $T$.
For fixed $j$ the integrals converge by domination since
the positions in $M_j$ are bounded below.

For the decaying test, $U*\phi(T)\to\int\phi/h$ by (9)
and the summable tail. Hence the limit of the left side
of (10) as $N\to\infty$ then $T\to\infty$ is
$\kappa_z\int\phi/h$, uniformly in $z$. Indeed (8) bounds
the sum over large $j$ uniformly, and at any fixed $j$ the
variations of $M_j$ have uniformly small tails by the same
geometric estimate as in (8). For the step test subtract
$U*\phi(T)$ inside each $M_j$ integral. By (8) the summed
differences cost $O(1)$ independently of $T,z$. The constants
give $\kappa_z U*\phi(T)=\kappa_z T_+/h+O(1)$.

Sandwich the sharp kernels between smooth tests that differ
only arbitrarily close to zero, with integrals of the differences
arbitrarily small. For $T=\log_2(X/z)$ each arrival in the
decaying count contributes $z/X$, and in the step count $z/x$.
This proves (2) and the unrestricted (1) with
$$
                         b_z=\kappa_z/(h\ln2).
$$

To keep the class in (1), fix the decaying smooth envelopes.
Choose $c>0$ small, then $\eta>0$ sufficiently small depending
on $c,\epsilon_0$. Rows $j<cT$ contribute $o(1)$ uniformly.
In fact below position $T/2$ the cost per row is
$O(2^d3^e 2^{-T/2})$ by the bounded masses of $K_j$.
Higher positions require $H_j\ge T/2$ and cost at most
$$
                 O(2^d3^e 3^j 2^j(3/4)^{T/2})
$$
by the geometric moment. Both bounds are exponentially
small. For $j\ge cT$ we have $n=j-\ell\ge cT/2$ and
$\ell+e\le\epsilon_0 n$ since $\ell\le d+1$. Apply (7)
and sum the errors. Restore the comparison terms with
$0\le n<cT-\ell$ at exponentially small cost by the same
argument, using $H_n+d+G$ as position upper bound and
$3^n$ as the factor on the geometric law. The resulting
sum is the unrestricted smooth sum evaluated at
$T-d-G+\theta\ell$ and averaged over $G$. It is bounded
for all real arguments by (8)–(10), and the argument tends
to infinity in probability uniformly. The two envelopes
therefore give (1).

## 6. Passing to sets of targets

Since $P(2x)=P(x)$, the first minimum is odd. Among odd
starts the class $P(x)=z$ for $P(z)=z$ is exactly
$\mathcal A_z$. Removing the even starts from L13778 at
cutoff $X$ subtracts the count at $X/2$, giving
$2b_z=z\pi(z)$ for these $z$.

Call the fixed points of $P$ heads. For some absolute
$\beta>0$,
$$
                 \sum_{z>Y,\ P(z)=z}1/z\ll Y^{-\beta}.          \tag{11}
$$
Indeed on $[2^r,2^{r+1})$ a head stays at least
$2^{(1-\sigma)r}$ through $r$ steps. For large $r$ all
these sites exceed 16. With $k$ odd departures this forces
$(49/16)^k\ge2^{(1-\sigma)r}$ by the product formula.
Thus $k\ge3r/5$. The parity bijection and binomial tail
bound give (11) by summing over shells.

For the class in (3) normalize counts by $2^{d+1}3^e/X$.
The normalized total is $1+O(2^{d+1}3^e/X)$. The heads
above $\sqrt X$ cost $O(2^{d+1}3^e X^{-\beta/2})$ by
(11) and the unrestricted $O(X/z)$ bound of (1), extended
to bounded $X/z\ge1$ by (2). Their limiting mass is
$O(X^{-\beta/2})$. For $z\le\sqrt X$ prime to three use (1)
with $\delta\le\eta/2$, giving relative error $o(1)$
uniformly since $b_z\gg1$. Among smaller heads divisible
by three there are at most $\sqrt X$ arrivals as only the
head itself qualifies. Taking $\delta$ sufficiently small
makes both discarded terms $o(X^{-\delta})$.
Since $x\in E$ exactly when $P(x)\in E$ and $\pi(E)=\rho$
by L13778, this proves (3).

For each head $z$ prime to three integrate (2) at cutoff
$z e^u$ against $t e^{-tu}\,du$ on $u\ge0$. This gives
$$
       \sum_{x\in\mathcal A_z}x^{-1-t}
                   =z^{-1-t}(b_z/t+O(1)).
$$
The left side is comparable to $z^{-1-t}/t$ throughout
$0<t\le1$, using $x=z$ when $t$ is bounded away from zero.

A head $v$ divisible by three has first odd gap one, since
$(3+1/v)\le10/3<2^{2(1-\sigma)}$. Its image $u=(3v+1)/2$
determines $v$ and has $z=P(u)$ prime to three. The start
$u$ is a strict arrival at $z$, say with $j$ gaps and
time $H_j$. By the head test at $v$,
$$
              z\le u\le2v\le2^{1+\sigma(H_j+1)}z .
$$
Thus $H_j\le\alpha j+O(1)$ by $u/z=D_j/w_j$ and $D_j\gg1$.
For $l=\lfloor j/1000\rfloor$ and large $j$, strictness
at $j-l$ forces the final $l$ inverse gaps to have total
at most $\alpha l+O(1)<1.8l$. Applying (5) at $j-l$
as in Section 3 shows that these $z/u$ weights sum to
exponentially little in $j$. Bounded depths cost $O(1)$.
Since $v\ge u/2$, all these $v^{-1-t}$ at a given $z$
sum to $O(z^{-1-t})$ uniformly. Also $v\in E$ implies
$z\in E$. Hence these heads cost a relative $O(t)$.
Sum over the other heads and use $2b_z=z\pi(z)\asymp1$
there to obtain both comparisons in (4).
