---
name: theory/g2_divergence/L13803_digit_sums_on_distinct_segments/_proof
desc: |
  Difference the exponential sums in time with a choice of
  shifts adapted to each frequency. The negative moment of
  the sites bounds the accumulated phase error.
tags: []
sources: []
created: 2026-12-12T17:05:04Z
updated: 2026-12-12T17:05:04Z
---

# theory/g2_divergence/L13803_digit_sums_on_distinct_segments/_proof

[[theory/g2_divergence/L13803_digit_sums_on_distinct_segments/_index|..]]

***

Use the notation of the statement. The mean in the proof
is over positions on the given segment. Logarithms without
a base are binary.

## 1. Rotations with an accumulated error

Let $\kappa=10/11$. On each segment we have
$$
 r_{i+1}=r_i+\omega+\xi_i\bmod1,\qquad
 0\le\xi_i\ll 1/x_i,\quad
 \sum_{i=0}^{N-2}\xi_i^\kappa\ll N R^{-\kappa}\le1,\quad
 \|h\omega\|\gg |h|^{-13.3}\quad(0\ne h\in\mathbb Z).           \tag{2}
$$
Here $\omega=-\log_3 2$ for $T$ and $\omega=\log_2 3$ for $S$.
The error on an odd departure is $\log_B(1+1/(3x_i))$, and on
an even departure it is zero. Use
[[theory/g2_divergence/L13799_occupation_at_future_minima/_index|L13799]]
for $\sum_i x_i^{-\kappa}\ll1$ at $R=N^{11/10}$.
At larger $R$ the moment bound follows from the choice of $R$.
On the odd clock the listed sites belong to a distinct segment
of $T$. Each intermediate positive even state determines its next odd
site, and all halvings within a single gap are strictly decreasing.
The lower bound follows from
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
for $\theta=\log_2 3$. For the
reciprocal, take a nearest integer $h'$ to $h/\theta$ and use
$|h-h'\theta|\gg |h'|^{-13.3}$ when $h'\ne0$.

Use binary logarithms below and write $e(t)=\exp(2\pi i t)$.
Uniformly in intervals $I\subset[0,N)$ and $J\subset[0,1)$,
$$
 \frac1N\sum_{i\in I}[r_i\in J]
          =\frac{\#(I\cap\mathbb Z)}N|J|+O(N^{-1/20}).          \tag{3}
$$
Indeed the sum of $e(kr_i)$ over $I$ for $k\ge1$ is
$O(k^{14.3})$ by summation by parts with the rotation, since
the multiplier from the errors has total variation $O(k)$.
Here $\sum\xi_i=O(1)$ follows from (2).
Erdős–Turán with cutoff $\lfloor N^{1/20}\rfloor$ gives (3),
since $14.3/20<1-1/20$. The inequality with normalization by
$N$ follows from the usual one for the interval multiplied by
its cardinality divided by $N$.

## 2. Cancellation on nearly the full range

For
$$
 F(A,u;I,J)=N^{-1}\sum_{i\in I}[r_i\in J] e(A m_i+ui),
 \qquad a=\log |A|,\quad s=\kappa(\log R-a),
$$
we prove, uniformly in real $u$, intervals $I,J$ and
$a,s\ge L^{1/3}/4$,
$$
                     |F|\ll 2^{-c L^{1/16}}                    \tag{4}
$$
for an absolute $c>0$. The constants are ineffective as in L13799.

For $u=0$ and $0<a\le L/100$, (3) gives
$$
             |F|\ll 2^{-a}+2^a N^{-1/20}.
$$
Indeed the integral of $e(A B^r)$ on $J$ is $O(1/|A|)$
by integration by parts and the total variation is $O(|A|)$.

For the reduction step set
$$
 b=\min(s,a/512),\qquad H=\lfloor 2^{.9 b}\rfloor .
$$
Take the integers $j\in[0,H]$ and a most populated interval
for $\{j\omega\}$ in an equal partition into $\lceil2^{.8 b}\rceil$
pieces. Use its $\gg 2^{.1 b}$ integers as shifts. For a nonzero
difference $h$ of two shifts let $w$ be $h\omega$ reduced to
the nearest signed residue. Then $|w|\le2^{-.8b}$ while
$|w|\gg H^{-13.3}$. At frequency $A'=A(B^w-1)$ this gives
$$
            a-13b\le a'=\log|A'|\le a-.75b                     \tag{5}
$$
whenever $b$ is sufficiently large.

Extend the summands by zero outside $I$. Here $H\le N^{.04}$
since $a\le15L$.
Average their translates
by the chosen shifts. Cauchy on at most $N+H$ integers and expansion
bound $|F|^2$ by at most twice the average absolute normalized
correlation at the shift differences. The diagonal costs
$O(2^{-.1 b})$. For a nonzero difference, take $h>0$ by conjugation
if necessary. At indices with $i,i+h\in I$ put
$E_i=\xi_i+\cdots+\xi_{i+h-1}$. By (2),
$$
 \frac1N\sum_i\min(1,|A|E_i)\ll
           h(|A|/R)^\kappa\le 2^{-.1 b}.                      \tag{6}
$$
This uses subadditivity at exponent $\kappa$. Discard $E_i>|A|^{-1}$
at this cost. Discard $r_i$ within $|w|+|A|^{-1}$ of zero modulo
one or either endpoint of $J$, costing $O(2^{-.1 b})$ by (3).
On the remaining indices $r_{i+h}=r_i+w+E_i$ with no wrap, and
the constraints on the two ranks reduce to $r_i\in J$. Thus
$A(m_{i+h}-m_i)=A'm_i+O(|A|E_i)$ and (6) bounds the mean error
in the exponential. The time twist is constant in the correlation.
Restoring discarded indices in the new sum gives
$$
  |F|^2\ll 2^{-.1b}
      +\max_{A'} |F(A',0;I\cap(I-h),J)|,                       \tag{7}
$$
taking the maximum over the pairs used in (5), including their
associated shifts $h$.

Apply (7) at least once, then stop on each branch as soon as
$a\le L/100$. At every step $a'\ge a/2$. If $b=s$ then
$s'\ge (1+.75\kappa)s>5s/3$, so there are at most
$\log_{5/3}(60L^{2/3})+1$ such steps on any branch since
$s\le15L$. Once $b=a/512$ it remains so, and $a$ drops by a fixed
proportion until stopping. This costs a bounded further number
of steps since $a\le15L$. If the initial $a$ was at most $L/100$,
one step suffices and $a'\gg L^{1/3}$. Otherwise the terminal
$a$ is at least $L/200$. All applications of (5) have
$b\gg L^{1/3}$.

Here are the losses in taking square roots. Bound the right
side of (7) by a constant times its larger term. The constants
in the resulting estimate for $F$ have product bounded by
$C^{1+1/2+1/4+\cdots}$. For the initial part where $b=s$,
the lower bound for $b_i/2^i$ at depth $i$ is
$(L^{1/3}/4)(5/6)^i$. At all these depths this is
$\gg L^{1-(2/3)/\log_2(5/3)}\gg L^{1/16}$. In the later part
if the initial $a$ was above $L/100$ then $b_i\gg L$ and
$2^i\ll L^{(2/3)/\log_2(5/3)}$. The terminal estimate has
the same saving after all roots, proving (4).

## 3. Joint digits

Omit $\lceil L^{1/3}\rceil$ positions at each end of
$1,\ldots,n$. Take $1\le p\le L^{1/20}$ distinct remaining
positions $j_1,\ldots,j_p$. Given digits $b_1,\ldots,b_p$ put
$D(i)=\prod_{l=1}^p[d_{j_l}(i)=b_l]$. We show, uniformly in
these choices and in $I,u$ as in (4),
$$
 \frac1N\sum_{i\in I} e(ui)(D(i)-B^{-p})
                    \ll 2^{-c' L^{3/50}}                       \tag{8}
$$
for some absolute $c'>0$.

Digit $j$ specifies an interval of length $1/B$ for
$\{B^{j-1}m_i\}$. Approximate its indicator by its Fejér
convolution of order $H=\lceil 2^{L^{3/50}}\rceil$. This
lies between zero and one. At distance at least $H^{-1/2}$
from the endpoints the error is $O(H^{-1/2})$, by integrating
the kernel bound $O(1/(H\|t\|^2))$ outside that neighborhood.
The average cost of the endpoint neighborhoods is also
$O(H^{-1/2})$, by Erdős–Turán with cutoff $H$ and (4)
applied to $k B^{j-1}$ for $1\le k\le H$. Here and below
$3/50<1/16$. The same approximation cost holds for Lebesgue
measure on $m\in[0,1]$ in place of the sample $m_i$, since
integer dilation preserves uniform measure modulo one.
Products cost at most the sum of the errors.

On multiplying the trigonometric polynomials in $m$, all
nonzero frequencies are integer multiples of $B^{j_{\min}-1}$
of absolute value at most $p H B^{j_{\max}-1}$. Hence
$a,s\ge L^{1/3}/4$ for large $N$. The sum of absolute
coefficients is at most $(C\log H)^p$, since a nonconstant
Fourier coefficient of an interval at $k$ is bounded by
$1/|k|$ and the Fejér weights are at most one. Its logarithm
is $O(L^{1/20}\log L)=o(L^{1/16})$. Thus (4) controls the
whole nonconstant part. The constant coefficient is the
integral of the product on $[0,1]$, equal to
$B^{-p}+O(pH^{-1/2})$ by independence of distinct positions
for Lebesgue measure. The total error satisfies (8), as
$pH^{-1/2}\ll 2^{-L^{3/50}/3}$. Taking the full interval and
$u=0$ and summing over the $B^p$ assignments gives the
assertion about total variation, decreasing the constant
in the exponent if necessary.

## 4. Passage to the process

Set the increments at the omitted positions to zero. The change
in the rescaled process in supremum norm is $O_g(L^{-1/6})$.
All fixed joint moments at finitely many times of the remaining
process agree up to $o(1)$ with the independent uniform digit
model with the same omissions. Indeed expand the powers,
group repeated positions and use (8). There are only polynomially
many terms in $L$ at any fixed degree. For the independent
model the ordinary central limit theorem on disjoint blocks
gives the finite-dimensional Gaussian limit. All fixed moments
converge as well since higher even moments are bounded by
expanding and omitting terms with singleton indices. The
Gaussian law is determined by its moments. This proves the
finite-dimensional convergence for the given segments.

For tightness, the sum over any $h\ge1$ consecutive positions
before rescaling has fourth moment $O_g(h^2)$, by the
independent fourth moment bound and (8). Thus increments
of the interpolated process have fourth moment
$O_g(|t-s|^2)$. At distances below $1/n$ use the slope
bound $O_g(\sqrt n)$, and at larger distances add the
two endpoint fractions to the intervening block. This proves
(1) by the fourth moment tightness criterion. The digit sum
including the leading digit in place of the last digit differs
by a bounded amount.

## 5. Entire digit sums on a lap

Write $K$ for the odd period and $P$ for the shortcut period.
Here $N=K$ or $N=P$. For the least site $M$ on either lap,
L328 and the product of the ratios around the cycle give
$$
   K^{-13.3}\ll P-K\log_2 3
       =\sum_{y\ {\rm odd\ on\ the\ lap}}\log_2(1+1/(3y))
       \ll K/M .
$$
The two minima agree since an even site has a smaller image.
Hence $M\ll N^{14.3}$ and $R=\max(M,N^{11/10})$ is admissible
for all sufficiently large $N$. The power mean is at least $M$.
Also $\max_i x_i\gg N^{11/10}$ by the negative moment bound.
Under the stated spread hypothesis, every digit length therefore
differs from $\lfloor\log_B R\rfloor$ by $o(\sqrt L)$ uniformly.
The resulting change of sum and of centering is $o(\sqrt L)$,
and the two normalizing factors have ratio tending uniformly
to one. The normal limit follows.
