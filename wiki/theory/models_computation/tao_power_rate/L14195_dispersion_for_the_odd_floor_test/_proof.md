---
name: theory/models_computation/tao_power_rate/L14195_dispersion_for_the_odd_floor_test/_proof
desc: |
  Invert the actual odd floor through the gap list. Group
  missed sources by equal return time. Cut at large derivative
  jumps to bound preimages, then average finite sums by rotation.
tags: []
sources: []
created: 2026-12-22T22:27:51Z
updated: 2026-12-22T22:30:20Z
---

# theory/models_computation/tao_power_rate/L14195_dispersion_for_the_odd_floor_test/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L14195_dispersion_for_the_odd_floor_test/_index|L14195]].
We first invert each term of the probability. After grouping the
sources, the only estimate needed for dispersion is a power sum
over the groups. All periods used for averaging will be finite,
even if the set of extra cycles is infinite.

## 1. The moving upper limit

By [[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]],
$Y$ is finite almost surely. Its density $f$ is continuous at
each positive integer and $f(v)\asymp(1+v)^{-2}$ for $v>0$.
The sampling formula there at denominator one gives
$\sum_{x>0\ {\rm odd}} f(x)=1/2$. Thus $W\le1/2$. Every odd
miss contributes positive mass, and every even start reaches
its odd part. This proves the equivalence concerning $W=0$.

The $i$th summand of $Z$ lies in $3^{i-1}\mathbb Z_3$, so the
ternary series converges. The function $g$ is continuous, even
and periodic of period one, with range $[2\sqrt2-2,1]$.
Take $m\ge5$, so that $w_m h_m(y)\le2(6/7)^5<1$.
Fix the first $m$ gaps and let $A$ be the sum through those
gaps. Then
$$
 Z\equiv A\bmod 3^m,\qquad Y=A+3^m2^{-H_m}Y',
$$
where the series $Y'$ restarted after these gaps is independent
of them and has density $f$. Both occurrences of $A$ use the
same gaps.

Apply the correspondence of
[[theory/models_computation/tao_power_rate/L13865_a_floor_test_on_two_values_of_one_series/_proof|L13865, Section 1, before (5)]]
to each candidate positive odd floor $y\equiv A\bmod 3^m$.
Starting at $y$, apply $z\mapsto(2^{g_i}z-1)/3$ in order
$i=1,\ldots,m$. At step $i$ the current $z$ is congruent
modulo $3^{m+1-i}$ to $2^{-g_i}(1+3A')$, where $A'$ is the
remaining prefix sum on $g_{i+1},\ldots,g_m$ restarted at zero
total. The numerator is positive, odd and divisible by three.
The next integer is congruent to $A'$ modulo $3^{m-i}$, and
its odd return gap is exactly $g_i$ since $z$ is odd.

The result is $x=2^{H_m}(y-A)/3^m$. Put
$x_i=S^i x$ and $G_m(x)=\sum_{i=0}^{m-1}v_2(3x_i+1)$.
Then $x_m=y$ and $G_m(x)=H_m$. Conversely, each positive odd
$x$ gives exactly one pair by reversing its first $m$ gaps and
taking $y=x_m$. The affine identity gives the congruence.

Since $Y-y=3^m2^{-G_m(x)}(Y'-x)$, substituting
$u=(Y-y)/w_m$ gives
$$
 Y'=x+\lambda_m(x)u,\qquad
 \lambda_m(x)=2^{G_m(x)}(2/7)^m,\qquad 0<u<h_m(x_m).
$$
The whole interval stays at the chosen floor. Distinct floors
for a fixed list give disjoint events. The list has probability
$2^{-G_m(x)}$ and $(7/2)^m2^{-G_m(x)}\lambda_m(x)=1$. Thus
$$
 U_m=\sum_{x>0\ {\rm odd}}\int_0^{h_m(x_m)}
                    f(x+\lambda_m(x)u)\,du .                    \tag{2}
$$

The integral is $O(x^{-2})$ uniformly, since the argument is at
least $x$ and the upper limit is at most two. After a hit the
gap stays two, so $\lambda_m(x)\asymp_x(8/7)^m$. The integral
is at most $1/\lambda_m(x)$ and tends to zero. On a miss all
$x_i\ge3$, giving
$$
 2^{G_m(x)}x_m=x\prod_{i<m}(3+1/x_i)\le x(10/3)^m,\qquad
 \lambda_m(x)\le x(20/21)^m .
$$
Continuity at $x$ gives an error $o_x(1)$ on replacing the
integrand by $f(x)$, uniformly in the upper limit in $[0,2]$.
Summable domination therefore gives
$$
                 U_m=\sum_{x\in\mathcal M}f(x)h_m(x_m)+o(1).
$$
This proves boundedness, since the first four terms are finite,
and gives $U_m\to0$ for $W=0$.

## 2. The power sum over all classes

Group all positive odd integers by $x\sim x'$ if
$S^j x=S^j x'$ for some **common** $j\ge0$. Equality persists
at all later dates. The estimate we use is
$$
              \sum_D\left(\sum_{x\in D}x^{-2}\right)^p
                  <\infty,                                     \tag{3}
$$
including the classes entering cycles. For $p=0.4531555$ this
is the equal odd return assertion of
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]].

We specify the inputs to this use of L14098. Its separation
estimate uses the finite-place rational Subspace Theorem for
fixed dimension and fixed independent rational forms at each
of $\infty,2,3$. Its local estimates use the following three
strict bounds. In the row notation of
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_proof|L14098, Section 1, (2)]],
each line requires a positive integer vector $X$ satisfying
$$
 \sum_\beta
 \left(z^{s_i}X_{I(i,\beta,0)}
        +z^{r-s_i}X_{I(i,\beta,1)}\right)^q
                   <(V X_i)^q
$$
on every row $i$. Here $r$ counts points, $b$ is initial
precision in bits, $s_i$ counts the odd arguments on branch
zero and $I(i,\beta,e)$ is the child on lift $\beta$ and
branch $e$. Sum over both lifts for pairs. For four points
require the inequality separately on each class of four lifts.

| $r$ | $b$ | $q$ | $z$ | $V$ |
| ---: | ---: | ---: | ---: | ---: |
| 2 | 13 | 10 | $861/500$ | $3.97089988$ |
| 2 | 12 | 11 | $839/500$ | $3.81937414$ |
| 4 | 5 | 6 | $38/25$ | $6.37675795$ |

The [[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/evidence/_index|full calculation for L14098]]
constructs and checks these vectors. We use its bounds without
repeating that calculation.

The strict image exponent in
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_proof|L14098, Section 6]]
matters at this particular $p$. For some fixed positive integer
$K$ and $1/2<\xi<2p=0.906311$, the uncorrected endpoints after
$K\ell$ shortcuts from $1\le x\le2^\ell$ number at most
$2^{\xi\ell}$ for all large $\ell$. Choose $\xi<q'<2p$ and
$0<\eta\le1/128$ with $\xi+\eta K<q'$. On each orbit let $z$
be the site at the first global minimum of $2^{\eta i}T^i x$.
It exists since the tilted values tend to infinity, and $z$
is odd because a halving decreases the tilted value.

For $2^{\ell-1}<z\le2^\ell$ the next $K\ell$ sites are at least
$2^{-\eta K\ell}z$. With $J$ odd departures in those $K\ell$
steps, multiplication of the factors $1+1/(3T^i z)$ at the odd
departures gives
$$
 0\le 2^{K\ell}T^{K\ell}z/3^J-z
 \le z\big(\exp(K\ell\,2^{\eta K\ell}/(3z))-1\big)
 \ll_K \ell\,2^{\eta K\ell}.
$$
There are at most $K\ell+1$ choices of $J$ per endpoint.
Thus the number of possible $z$ in the shell is
$O_K(\ell^2 2^{(\xi+\eta K)\ell})=O_K(2^{q'\ell})$
for large $\ell$. If the minimum occurs after $j$ odd
departures then $S^j x=z$, so $(z,j)$ determines one class.
By [[theory/models_computation/tao_power_rate/L14035_meetings_at_positive_odd_count_differences/_proof|L14035 (6) and (7)]],
the reciprocal square mass for each pair $(z,j)$ is
$O_\eta(z^{-2}2^{-\eta\theta j/(1-\eta)})$. Subadditivity of
the $p$th power bounds the sum in (3) by a constant times
$$
      \sum_{\ell\ge0}2^{(q'-2p)\ell}
         \sum_{j\ge0}2^{-p\eta\theta j/(1-\eta)} .
$$
Counting visits on just one path would not give this class
estimate across all components.

Alternatively, the elementary range after (7) in L14035 gives
(3) for $2p>H_2(1/\theta)$, with
$H_2(t)=-t\log_2 t-(1-t)\log_2(1-t)$. To use $p=19/40$,
observe $1/2<147/233<1/\theta$ and $H_2(147/233)<19/20$ by
$$
 3^{147}<2^{233},\qquad
 233^{20\cdot233}<2^{19\cdot233}147^{20\cdot147}86^{20\cdot86}.
$$
Entropy decreases on this range. This choice dispenses with
the image estimate and all three vector bounds.

## 3. The phases of missed sources

Assume $W>0$. A class meeting $\mathcal M$ is contained in
$\mathcal M$ since one is fixed under $S$. For each such
class put $a_D=\sum_{x\in D}f(x)$. Then
$\sum_D a_D=W$ and $\sum_D a_D^p\ll1$ by (3) and the bound
on $f$.

An odd orbit either repeats and becomes periodic or tends to
infinity. On escape the sites $x_i$ are in distinct classes,
since equality after a common number of returns would force
a repeat. Thus (3) gives $\sum_i x_i^{-2p}<\infty$. As $2p<1$,
also $\sum_i x_i^{-1}<\infty$. Hence
$$
 Q_x=\lim_{m\to\infty}2^{G_m(x)}x_m/3^m
       =x\prod_{i\ge0}(1+1/(3x_i))\in(0,\infty).
$$
If $S^j x=S^j x'$, then $Q_x/Q_{x'}=2^{G_j(x)-G_j(x')}$.
Put $u_{D,m}=\log_2 Q_x\bmod1$ on this class, independent of
$m$. We have $\log_2 x_m=m\theta-G_m(x)+\log_2 Q_x+o(1)$.

For an extra cycle extend the eventual odd states periodically
to all dates as $z_{D,m}$. The extension agrees throughout the
class since the tails agree at equal dates. Take
$u_{D,m}=-\log_2 z_{D,m}\bmod1$. Evenness of $g$ gives
$h_m(z_{D,m})=g(u_{D,m})+g(m\theta+u_{D,m})$. On escape the
same formula for $h_m(x_m)$ holds up to $o_x(1)$ by continuity
and periodicity. Summing first over the original sources with
the summable bound $2f(x)$ gives
$$
 U_m=U_m^*+o(1),\qquad
 U_m^*=\sum_{D\subseteq\mathcal M}a_D
             \big(g(u_{D,m})+g(m\theta+u_{D,m})\big).           \tag{4}
$$
The sum defining $U_m^*$ converges uniformly and lies between
$(4\sqrt2-4)W$ and $2W$. There is no uniform entry time or
period assumption.

## 4. Length of a preimage on the circle

Keep finitely many missed classes with retained weight at least
$W/2$. Now take a common period $P$ of their phases $u_{D,m}$.
On each residue of $m$ modulo $P$ the truncated sum in (4) is
$F(m\theta\bmod1)$ for a function
$$
           F(t)=C+\sum_D a_D g(t+u_D)
$$
using the retained classes. The constant and the phases depend
on the residue. Off the corners,
$g''(t)=(\ln2)^2(2^{\{t\}}+2^{1-\{t\}})$, so
$F''\ge b=\sqrt2(\ln2)^2 W$. At a corner of a term the
derivative drops by $2(\ln2)a_D$. Coincident drops add.

Take a Borel target $B$ of length $0<r<1$ and choose $s>0$.
Cut at zero and at the corners of terms of weight $a_D>s$.
There are at most $1+\#\{D:a_D>s\}$ intervals. In one interval
write $J$ for the sum of the magnitudes of the remaining jumps.
Add their cumulative magnitudes through $t$ to the right
derivative of $F$ at $t$. The corrected function is continuous
in the interval and increases by at least $b$ times distance.
Its preimage of $[-s,s+J]$ has length at most $(2s+J)/b$.
On the portion to the left $F'\le-s$ almost everywhere, and
on the portion to the right $F'\ge s$ almost everywhere.
Since $F$ is continuous and piecewise smooth, each portion has
an inverse of Lipschitz constant at most $1/s$ on its image.
Thus each contributes at most $r/s$ in length to $F^{-1}(B)$.

Sum over the intervals and take $s=\sqrt{Wr}<1$. With
$|\cdot|$ denoting length we obtain
$$
 \begin{aligned}
 |F^{-1}(B)|
 &\le(1+\#\{D:a_D>s\})(2s/b+2r/s)
       +\frac{2\ln2}{b}\sum_{a_D\le s}a_D\\
 &\ll W^{-1}\left(s+\sum_D\min(s,a_D)\right)\\
 &\ll W^{-(1+p)/2}r^{(1-p)/2}.
 \end{aligned}                                                  \tag{5}
$$
Indeed $r/s=s/W$ and $\min(s,a_D)\le s^{1-p}a_D^p$.
The last bound uses (3), uniformly in the truncation, residue
and phases.

## 5. A limiting law uniform in the initial date

For a fixed truncation and residue the successive arguments
of $F$ advance by $P\theta$ modulo one. This number is irrational
by unique factorization. Averages of each nonconstant character
tend to zero uniformly in the initial phase by the geometric
sum formula. Uniform approximation by trigonometric polynomials
gives convergence to the circle integral for each continuous
test composed with $F$. Each residue has proportion
$1/P+O(1/H)$ in every interval of $H$ dates. Thus the truncated
sequence has limiting law the average of the $P$ image laws
of uniform circle measure, uniformly in $M$ for each test.

Exhaust the missed classes by increasing finite sets. The
truncated sums lie in $[0,2W]$, and their tails are bounded
uniformly by twice the omitted weight. By uniform continuity
the integrals of each continuous test against the truncated
laws are Cauchy. Compactness therefore gives a weak limit
$\mu$, and the same tail bound gives convergence of the time
averages of the model to $\mu$, uniformly in $M$. For $U_m$
itself use boundedness and (4). Outside a fixed initial segment
the error in the test is arbitrarily small, and the initial
segment has proportion tending to zero uniformly in $M$.

Each truncated law satisfies (5). For an open target of length
strictly between zero and one, its $\mu$-mass is at most the
lower limit of the masses under the truncated laws. Approximate
any Borel target of length $r<1$ from outside by open sets of
length tending to $r$. This proves the first bound in (1),
including null sets, and absolute continuity.

Fix $\epsilon$ in the second bound of (1). If the upper limit
is positive, choose intervals with $H\to\infty$ and centers
for which the frequencies approach that limit. By boundedness
of $U_m$ the centers have a subsequence converging to some $v$.
On this subsequence the bands eventually lie in the fixed closed
interval $[v-2\epsilon,v+2\epsilon]$. By weak convergence on
these time intervals the upper frequency is at most the
$\mu$-mass of that closed interval. Use the first bound in
(1) for $4\epsilon<1$ and the bound one otherwise. This proves
the estimate with both suprema.

## 6. Both signs of the increments

Choose $\epsilon>0$ so small that the upper frequency bound
in (1) is below one. For some fixed $L$ the range in every
block of $L$ dates exceeds $\epsilon$. Otherwise one of those
blocks would fit in a single tested band for arbitrarily large
$L$. In any $n$ consecutive such blocks the sum of absolute
increments exceeds $n\epsilon$, while the absolute net change
is at most $\sup_m U_m$. Choose $n$ so large that this is
less than $n\epsilon/2$. Each sign then accounts for more than
$n\epsilon/4$ in total magnitude among fewer than $nL$ increments.
Both signs with magnitude greater than $\epsilon/(4L)$ therefore
occur in every block of $nL$ dates, as claimed.
