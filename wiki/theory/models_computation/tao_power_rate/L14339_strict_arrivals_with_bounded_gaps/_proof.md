---
name: theory/models_computation/tao_power_rate/L14339_strict_arrivals_with_bounded_gaps/_proof
desc: |
  Control the conditional entropy of ternary digits for a
  truncated geometric law. Transfer typical lists of inverse
  words to every target, adjust the duration in blocks of six
  and average over target classes for the upper bound.
tags: []
sources: []
created: 2026-12-23T00:46:19Z
updated: 2026-12-23T00:46:19Z
---

# theory/models_computation/tao_power_rate/L14339_strict_arrivals_with_bounded_gaps/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L14339_strict_arrivals_with_bounded_gaps/_index|L14339]].
Write $\log=\log_2$, $\theta=\log 3$ and measure entropy in bits.
Section 4 uses L13847 at a fixed block length. Sections 1 and 5
use the [[theory/models_computation/tao_power_rate/L14339_strict_arrivals_with_bounded_gaps/evidence/_index|rational inequalities and finite enumeration]].

## 1. Gap probabilities

The function $\sum_{g=1}^G3^{s-1}2^{-sg}$ is strictly convex,
exceeds one at zero and is below one at one. It takes the value
one at exactly one $\sigma\in(0,1)$. For independent gaps of law
$p_g=3^{\sigma-1}2^{-\sigma g}$ set
$$
 t=\sum_g gp_g,\qquad
 e=H(p)-\theta=\sigma(t-\theta),\qquad
 D=t-H(p)=(1-\sigma)(t-\theta).
$$
We use the following strict bounds.

| $G$ | $\sigma$ | $t$ | upper bound on $D$ | $\delta$ |
| --- | --- | --- | --- | --- |
| $6$ | $(0.935,0.936)$ | $(1.969,1.973)$ | $0.0253$ | $0.24$ |
| $\ge7$ | $(0.969,1)$ | $(1.944,2.05)$ | $0.0145$ | $0.22$ |

Test the two endpoints at six and the lower endpoint at seven.
Adding terms raises the sum. For weights proportional to $r^g$
the mean increases with the cutoff and with $r$ by the likelihood
ratio ordering. Thus from seven on, bound the mean below using
seven terms at $r=1/2$ and above using all terms at $r=2^{-0.969}$.
The finite inequalities use $1.584<\theta<1.585$. In both rows
$$
 (1+\delta)\theta<t,\qquad
 1.56D(1+\delta)<\delta^2,\qquad t/(t-\theta)<6.                 \tag{1}
$$
These strict inequalities and $0<e<1$ persist for the law
$p_g(s)=2^{-sg}/\sum_{a=1}^G2^{-sa}$ near $s=\sigma$, with its
own $t$, $e=H(p(s))-\theta$ and $D=t-H(p(s))$. We use this
neighborhood through Section 4. The formulas involving $\sigma$
are needed only at the root.

## 2. Extra ternary digits

Read gaps backwards from $y$. An integral inverse step
$(2^g y-1)/3$ from a positive odd site gives a positive odd
integer with odd return time $g$. Put
$$
 H_j=\sum_{i=1}^j g_i,\qquad
 B_j=\sum_{i=1}^j3^{i-1}2^{-H_i},\qquad N_j=2^{H_j}B_j .
$$
The site after $j$ inverse gaps is $x_j=2^{H_j}3^{-j}(y-B_j)$.
The congruence $y\equiv B_j\bmod 3^j$ suffices for integrality
at all earlier steps by reduction modulo $3^i$ for $i\le j$.
Each intermediate site from which another step is possible is
prime to three. At the last site this requires one further trit.

The first $j$ trits, read from low to high, of the convergent
ternary series $B_\infty$ are those of $B_j$. To estimate a
longer prefix of $B_m$ put $\ell=\lfloor(1+\delta)m\rfloor$.
We claim
$$
 \ell\theta-H(B_m\bmod 3^\ell\mid H_m)\le mD+o(m).               \tag{2}
$$
Indeed $N_1=1$ and $N_j=3^{j-1}+2^{g_j}N_{j-1}$ is odd.
Subtracting $3^{j-1}$ and taking the binary valuation recovers
$g_j$ and then $N_{j-1}$ for $j\ge2$. The total gives $g_1$.
Thus $H(N_m\mid H_m)=mH(p)-O_G(\log(m+1))$.

Let $L=\max_{i\le m}|H_i-ti|$. The square maximal inequality for
the centered sums gives $\mathbb E L=O_G(\sqrt m)$. An attaining
index and its partial total determine $L$, costing $O_G(\log(m+1))$
bits. As real numbers $B_m\le m2^L$ and $N_m\le m2^{tm+2L}$.
Given the residue in (2), $H_m$ and $L$, the integer $N_m$ lies
in one class modulo $3^\ell$. The log of the number of choices
is at most $tm-\ell\theta+2L+\log m+1$ by (1). Subtract the
resulting upper bound for the remaining entropy from
$H(N_m\mid H_m)$ to obtain (2).

## 3. A density on the units

For a trit law $q$ put $J(q)=3\sum_b(q_b-1/3)^2$. Then
$$
 J(q)\le (9\ln 2/4)(\theta-H(q))\le 1.56(\theta-H(q)).
$$
To see this, minimize $\sum_b q_b\ln(3q_b)-(4/9)J(q)$.
A small transfer to any zero coordinate decreases this expression.
At an interior minimum $\ln q_b-(8/3)q_b$ is constant, so there
are at most two different masses. For $(a,(1-a)/2,(1-a)/2)$
the first sum is binary divergence from $1/3$ in natural units.
Its second derivative is at least four, so it is at least
$2(a-1/3)^2=(4/9)J(q)$. The constant bound follows by summing
$2\sum_{i\ge0}3^{-2i-1}/(2i+1)$ for $\ln 2$ through $i=2$
and bounding the remainder by a geometric series.

Let $I_j(m)$ be the mean of $J$ for the conditional law of trit
$j$ of $B_m$ given the lower trits and $H_m$, numbering from
one. Put $F_j=I_j(j)$. The chain rule and (2) give
$$
              \sum_{j\le\ell} I_j(m)\le1.56Dm+o(m).
$$
For $u\ge1$ decompose the series at $m$ as
$B_{m+u}=B_m+3^m2^{-H_m}B'_u$, with independent remainder.
Condition on the two totals and the lower $m+u-1$ and $u-1$
trits of the respective summands before scaling. This determines
the lower trits of the sum and all carries into the next trit.
That trit is a translate of the sum modulo three of two
conditionally independent trits, one multiplied by a unit.
Since $J(q)=2|\sum_b q_b\exp(2\pi i b/3)|^2$, the resulting
statistic is half the product. The two conditioning records are
independent. Convexity on forgetting the extra information gives
$$
                     2F_{m+u}\le I_{m+u}(m)F_u.                  \tag{3}
$$
Taking $m=1$ and using $J\le2$ shows that $F_j$ is nonincreasing.

For large $n$ take $m=\lfloor n/(1+\delta)\rfloor$, so
$\ell\le n$. Assume $F_u\le K u^{-p_*}$ at smaller indices.
Weighting (3) by $u^{p_*}$ yields
$$
       2F_n\sum_{u=1}^{\ell-m}u^{p_*}\le K(1.56Dm+o(m)).
$$
The limiting coefficient of $K n^{-p_*}$ in this bound for
$F_n$ is $1.56D(p_*+1)(1+\delta)^{p_*}/(2\delta^{p_*+1})$.
At $p_*=1$ it is below one by (1). Fix $p_*>1$ sufficiently
close to one and increase $K$ for the finite initial segment.
This proves the induction and $\sum F_j<\infty$.

Let $\nu$ be the law of $B_\infty$ and $\mu$ uniform measure on
the ternary integers. Relative entropy of a trit from uniform,
in natural units, is at most $J$ by $\ln z\le z-1$. Forgetting
the totals and applying the chain rule shows that all finite
projections have relative entropy at most $\sum F_j$.
For any finite union $A$ of cylinders, grouping $A$ against
its complement gives
$\nu(A)\ln(1/\mu(A))\le\ln 2+\sum F_j$.
Increasing unions and outer regularity imply $\nu\ll\mu$.

In fact the two measures are equivalent on units. Put
$E=\{d\nu/d\mu>0\}$ and $U_a=a+3\mathbb Z_3$ for $a=1,2$.
The first-gap recursion gives $2^{-g}(1+3E)\subset E$ up to
null sets for each permitted $g$. For $a,b\in\{1,2\}$ and
each class modulo nine in $U_a$, choose the unique $1\le g\le6$
with $2^g y\equiv1+3b\bmod9$, using the order six of two.
The map $y\mapsto(2^g y-1)/3$ sends that class bijectively
onto $U_b$ preserving normalized uniform measures. Its preimage
of $E$ lies in $E$ almost everywhere. For $a=b$ the three
branches together preserve measure on $U_a$, giving equality
up to null sets. Iterating them partitions $U_a$ into all
successive ternary cylinders since each inverse branch contracts
by a factor of three. The proportion of $E$ is thus the same
in every such cylinder and must be zero or one. The two
cross-trit maps force equal proportions on $U_1$ and $U_2$.
Both are one since $\nu$ is supported on their union.

## 4. Lists at every target

Fix $0<\epsilon<e/4$. For large $r$ all but a vanishing fraction
of unit classes modulo $3^{r+1}$ admit at least
$K=\lfloor2^{(e-\epsilon)r}\rfloor$ words of $r$ gaps ending
at a unit with $|H_r-tr|\le\epsilon r$. Indeed a draw of
$B_\infty$ admits its own prefix, with the extra trit giving a
unit because $B_\infty-B_r=3^r2^{-H_r}B'_\infty$. With
probability tending to one the duration condition holds and
the word probability is at most $2^{-r(H(p)-\epsilon/2)}$
by the law of large numbers. Hence the failing classes have
$\nu$-mass at most
$o(1)+2\cdot3^r K2^{-r(H(p)-\epsilon/2)}=o(1)$.
Equivalence on units transfers this to uniform measure, also
conditional on either first trit.

Keep $K$ words at each successful class. At every class include
two more choices reaching the two different unit trits. Take
$r-1$ legal unit steps with gaps through six and use the final
step to choose the trit by the calculation modulo nine. All
choices can be made using only the first $r+1$ trits. Give the
retained words score zero and any additional words score
$-4r/\epsilon$, counting each word just once.

With the terminal uniform modulo $3^{mr+1}$ on units, choose
uniformly among retained words wherever possible and otherwise
take a fixed permitted word. Given the read trits and choices,
the unread trits stay uniform since changing the current site
by $3^{r+1}u$ changes the next by $3\cdot2^{H_r}u$.
Let $\eta$ be the larger failure fraction conditional on the
first trit. The expected score plus entropy conditional on
the terminal, averaged over terminals, is therefore at least
$m((1-\eta)\log K-4r\eta/\epsilon)$ by the entropy chain rule.

At each terminal the optimum equals the log of the sum of
$2^{\text{total score}}$ over paths, by taking probabilities
proportional to these weights. Apply
[[theory/models_computation/tao_power_rate/L13847_entropy_weights_on_inverse_words/_index|L13847]]
at entropy weight one to this fixed finite alphabet. The limiting
minimum per block equals the limiting mean. Take $r$ large at
fixed $\epsilon$, then $m$ sufficiently large. At every terminal
the weight sum is at least $2^{mr(e-2\epsilon)}$. Paths with
more than $\epsilon m$ penalized choices contribute at most
$(K+2)^m2^{-4rm}$, negligible since $e<1$. Every remaining
weight is at most one. All partial durations on these paths
differ from $t$ times their index by $O_G(\epsilon mr+r)$,
allowing for the penalized blocks and one incomplete block.
Pad with fewer than $r$ legal gaps for other lengths. Let
$\epsilon$ decrease diagonally after the length thresholds.
For every sufficiently large $n$ and every terminal we get
at least $2^{en-o(n)}$ distinct words with
$$
                   \max_{j\le n}|H_j-tj|=o(n)                    \tag{4}
$$
uniformly in the terminal.

## 5. Exact duration and strictness

For each unit, six inverse gaps through six realize every
total from 19 through 23 with the resulting source a unit.
The [[theory/models_computation/tao_power_rate/L14339_strict_arrivals_with_bounded_gaps/evidence/_index|enumeration]]
runs over the $6^6$ words and forms $N_6$ by the recursion
in Section 2. Each word covers exactly the two terminal classes
$$
 y\equiv2^{-H_6}(N_6+b3^6)\pmod{3^7},\qquad b=1,2 .
$$
For each of the five totals every one of the $2\cdot3^6$ unit
classes occurs. Consequently for $\ell$ a positive multiple of
six we can fill every integer total in $[19\ell/6,23\ell/6]$
by concatenation.

Return to the root law. For any prescribed integer $H=tn+o(n)$
with uniform error we construct at least $2^{en-o(n)}$ strict
inverse words of length $n$ and duration $H$ at every target.
Pick $s'>\sigma$ sufficiently close, and denote the mean and
entropy excess for $p(s')$ by $t',e'$. The mean decreases
strictly since its derivative is $-(\ln 2)\operatorname{Var}(g)$.
Take $\ell$ a multiple of six within six of $\beta n$, with
$$
                \beta=\frac{t-t'}{7/2-t'} .
$$
First take $k$ inverse steps always using the largest gap at
most six giving a unit. This is at least three since the two
choices for the two unit trits have the same parity. Choose
$k\to\infty$, $k=o(n)$, dominating the error in (4) at the
new law for all lengths in $[n/2,n]$. For example if $E_n=o(n)$
bounds these errors, take $k=\lceil\sqrt{n(1+E_n)}\rceil$.

From that site choose the next $m=n-k-\ell$ gaps by (4) for
$p(s')$, with $m\ge n/2$ eventually. The remaining duration is
$$
 H-H_{k+m}=tn-t'(n-\ell)+o(n)=7\ell/2+o(n).
$$
At fixed $s'$ this lies in the available interval for large $n$.
Choose one completion for each middle word. Different middle
words give distinct sources, since the forward odd returns
recover the entire word at fixed length.

To check strictness define $D_j=(127/128)H_j-\theta j$. We have
$D_j\ge j$ in the initial segment, and for $0\le i\le m$,
$$
 D_{k+i}\ge k-o(k)+((127/128)t'-\theta)i.
$$
The coefficient of $i$ is positive. Each final gap loses at
most $\theta$ in $D_j$. Choose $s'$ so close that
$((127/128)t'-\theta)(1-\beta)>\theta\beta$. Then throughout
the completion $D_j\gg n$. Viewed in the reals, the part of
$B_j$ after $k$ is bounded by $\sum_{i>k}2^{-D_i}/3$ through
the end of the word. The middle gives a geometric sum
$O(2^{-k+o(k)})$ and the completion is exponentially small.
Thus uniformly
$$
 B_j\le\sum_{i\ge1}3^{i-1}2^{-3i}+o(1)=1/5+o(1),\qquad
 \frac{x_j}{2^{H_j/128}y}=2^{D_j}(1-B_j/y)>1\quad(j\ge1).
$$
Every intermediate backward doubling multiplies this ratio
by $2^{127/128}$, starting with ratio one at the target.
This covers every earlier shortcut date. The count has lower
exponent at least $(1-\beta)e'$ per gap. Let $s'$ decrease to
$\sigma$ after taking the lower limit to obtain $e$.

## 6. Placing and averaging the sources

For each $y$ continue the initial deterministic choices forever
and call their real sum $B_\infty^{\rm det}/y=c_y$. Then
$0\le c_y\le1/5$. Section 5 shows $B_n/y=c_y+o(1)$ uniformly
since the unused deterministic tail is $O((3/8)^k)$.
Choose $n=\log R/(t-\theta)+O_w(1)$ and an integer $H$ with
$$
 \log R+\tfrac13\log w
  < H-\theta n+\log(1-c_y)
  < \log R+\tfrac23\log w.
$$
A fixed finite segment of multiples of the irrational $\theta$
has all circular gaps smaller than $\tfrac13\log w$, as does
each translate. This gives the choices uniformly, with
$H=tn+O_w(1)$. For large $R$ the sources lie in $[Ry,wRy]$
and $H<6\log R$ by (1). Their lower exponent in $R$ is
$e/(t-\theta)=\sigma$.

For the upper bound put $Z_n=H_n-\theta n$. On a counted path
$$
 0\le\ln\frac{2^{H_n}y}{3^n x}
  =\sum_{j=1}^n\ln(1+1/(3x_j))
  \le\tfrac13\sum_{j\ge1}2^{-j/128}
$$
by strictness and $H_j\ge j$. Thus $Z_n$ is in
$I=[\log R,\log R+C_w]$ for a fixed $C_w$. Average over one
positive odd representative per unit class modulo
$3^{1+\lceil6\log R\rceil}$. Since $n\le H_n\le6\log R$,
each candidate word permits a unit source on exactly the
fraction $3^{-n}$ of these classes before the size and
strictness tests. It specifies the first $n$ trits and permits
two lifts at the next trit.

The root law gives this word probability $3^{-n}2^{-\sigma Z_n}$.
The average count therefore does not exceed
$$
          2^{\sigma C_w}R^\sigma\sum_{n\ge1}\Pr(Z_n\in I).
$$
After the first entry into $I$, the expected number of later
visits is at most $\sum_{j\ge1}\Pr(Z_j\le C_w)$ by independence
of subsequent increments. This sum is finite since
$\mathbb E\exp(-a(g-\theta))<1$ for small $a>0$ by positive
drift. The minimum is bounded by the average. This proves the
upper bound with a target that can depend on $R$.
