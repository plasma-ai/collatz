---
name: theory/models_computation/tao_power_rate/L13810_entry_times_from_one_parity_bit/_proof
desc: |
  Retain the total time in the comparison on odd grids.
  Subtract at consecutive denominators. A decreasing
  difference of two gap laws measures the centered odd
  counts before entry to the cycle of one.
tags: []
sources: []
created: 2026-12-12T22:43:37Z
updated: 2026-12-12T22:43:37Z
---

# theory/models_computation/tao_power_rate/L13810_entry_times_from_one_parity_bit/_proof

[[theory/models_computation/tao_power_rate/L13810_entry_times_from_one_parity_bit/_index|..]]

***

## 1. The difference of two grids

Use binary logarithms. Let $e(x)$ indicate odd parity at
two on rationals of odd denominator. Use the same shortcut
formula $T x=(3^{e(x)}x+e(x))/2$. Agreement modulo $2^{n+1}$
gives the same parities through time $n$ by induction. For
$k\ge0$, let $a_k(n)$ be the average of $e(T^n x)$ on
$x=u/3^k$ with $u$ odd in $(0,2\cdot3^k)$. In the higher
grid the multiples of three give exactly the lower grid.
Thus
$$
                       X_r/r=a_r(n)-a_{r+1}(n).               \tag{4}
$$

For a density $V$ on the positive ray, extended by zero,
let $Q_h V$ assign mass $2V(y/3^h)/3^h$ to $y/3^h$ for
positive odd $y$. We use this also on differences of
densities. Put $G=\tfrac12{\bf1}_{(0,2]}$, so $Q_kG$ gives
the average defining $a_k$.

For independent gaps with probabilities $2^{-g}$ at
$g\ge1$, write $p_i$ for the law of the sum of $i$ gaps,
including $p_0$ at zero. Let $G_{i,t}$ be the density after
$i$ updates $x\mapsto(3x+1)/2^g$ of the real input of
density $G$, including the probability of total time $t$.
One gap acts on densities by
$$
             L_g V(w)=\tfrac13 V((2^g w-1)/3).
$$
At displayed denominator $3^{h+1}$ do an actual odd return,
using $g=v_2(3x+1)$. For final numerator $y$ at denominator
$3^h$ the inverse numerator is $2^g y-3^h$. It is odd and
the only restriction is positivity. This proves that
$$
 P_{i,h}(t,\cdot)=Q_h G_{i,t}
$$
is the law of total time and site after $i$ actual returns
from $Q_{h+i}G$. No coprimality with three is required.

Use the density $f$ of
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]].
The $Q_h f$ are probability laws, and one actual return
takes $Q_{h+1}f$ to $Q_h f$ by the same inversion and
$\sum_g L_g f=f$. We have $G\ll f$. Also $G$ dominates
a positive constant times a continuous probability density
of bounded variation on $[1,2]$ supported in its interior.
By L13786 the laws obtained from this last density at any
fixed final denominator tend to $Q_h f$ in total variation.

## 2. Keeping time in the comparison

Write $*$ for convolution in time. Define
$$
 E_{i,t}=G_{i+1,t}-(p_1*G_{i,\cdot})(t).
$$
For any nonnegative integers $b,A$ we claim
$$
 \begin{aligned}
 \sum_t(1+i+t)^b\|Q_h E_{i,t}\|_1
    &\ll_{b,A}(1+i)^{-A},\\
 \sum_t(1+i+t)^b\left|\sum_z Q_h E_{i,t}(z)\right|
    &\ll_{b,A}(1+i+h)^{-A}.                                  \tag{5}
 \end{aligned}
$$
The first norm sums absolute masses. In the second line
sum over the sites before taking the absolute value.

Start with the first line at $b=0$ and large $i$. Set
$a=\lfloor i/2\rfloor$. First compare $G_{a+1,t}$ and
$(p_1*G_{a,\cdot})(t)$ on the grid of exponent $h+i-a$.
The remaining $i-a$ actual returns contract summed absolute
mass with time included.

On the real line use identical last $a$ gaps, with a first
independent gap applied to the site only in the first law
and counted in the total in both. Smooth the final densities
by the uniform law on $[0,2^{-a^{1/4}}]$. Translating this
law by $u$ costs at most $2\min(1,2^{a^{1/4}}|u|)$ in first
norm. Bounding the minimum by the square root gives a
summed cost
$$
         O(2^{a^{1/4}/2}\alpha^a),\qquad
            \alpha=\frac{\sqrt3}{2^{3/2}-1}<1 ,
$$
since the mean square root of one slope is $\alpha$ and
the initial discrepancy is bounded. Both laws have bounded
half moments by the same contraction and the geometric
sum of the contributions from the additive terms.

Here are the details for removing smoothing with the
total retained. Treat $l=a,a+1$ actual gaps separately,
convolving afterwards with the free gap where needed.
Keep $|t-2l|\le\eta l$ for a small fixed $\eta>0$,
losing exponentially little continuous mass by the
geometric exponential moment. In the notation of
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_proof|the proof of L13786]],
let $F_{d,j}(\xi)$ be the Fourier transform of the image
of zero under $d$ fair shortcut bits, restricted to $j$
ones and including the probability of that count. Write
$M_d=\sum_j|F_{d,j}|$, $\theta=\log 3$ and $c=2-\theta$.
The transform of $G_{l,t}$ has modulus
$$
 \tfrac12|\widehat G(3^l 2^{-t}\xi)|\,|F_{t-1,l-1}(\xi)|.
$$
Indeed the leading bit is one and contributes a fixed
translation given the remaining count. Each word has
weight $2^{-t}$.

Below $|\xi|=2^{a^{1/4}/2}$ use the smoothing difference
multiplier $O(2^{-a^{1/4}}|\xi|)$, giving exponentially
small squared integral in $a^{1/4}$. Up to
$R_*=2^{(c+2\eta)l}$ use (4) in Section 2 of that proof,
$$
 \int_R^{2R}M_d(\xi)^2\,d\xi\ll_P(\log R)^{-P}
      \quad\text{when }d\ge(1-\delta_P)2\log R/c .
$$
Choose $P$ as large as needed and then $\eta$ so small
that this holds for $d=t-1$ up to $R_*$. Summing over
dyadic intervals costs at most $O(l)$ times the largest
bound. Above $R_*$ use
$|\widehat G(3^l2^{-t}\xi)|\ll2^{-\eta l}R_*/|\xi|$.
The squared integral of $F_{t-1,l-1}$ over each period
of length $2^{t-1}$ is at most one by the fixed count
injectivity in the same proof. Use this on the first
partial period and sum inverse squares on the rest,
taking $R_*<2^{t-1}$. The negative frequencies have the
same bounds. Plancherel, summing $O(l)$ second norms
and Cauchy–Schwarz on a polynomial interval give any
desired inverse power in first norm. Use the half moments
outside that interval, choosing its degree before $P$.

To pass to the grid, the sum of variations over retained
totals is $O(2^{(2+\eta)l}3^{-l})$, since each word acts
on $G$ by an affine change and factor $3^{-l}$, and at
total $t$ there are at most $2^t$ words. For discarded
totals compare the starting grid of exponent $h+i-a+l$
with fair bits conditioned to start with one. Each parity
word of length $j$ corresponds to one class modulo $2^j$,
since flipping the next input bit flips the next parity.
At $j=\lceil(2+\eta)l\rceil+2$ its grid mass is
$O(2^{-j}+3^{-(h+i-a+l)})=O(2^{-j})$ by counting.
These bits decide whether the $l$th return is early or
late. Hence the grid tail is exponentially small too.
For the retained totals the mesh $2\cdot3^{-(h+i-a)}$
times the variation bound is exponentially small, also
after the free convolution. Comparing each grid value
with the average over its mesh interval now proves the
first line of (5) at $b=0$.

The gap at exponent $s\ge1$ under $Q_s f$ has a uniform
exponential tail. For $g\ge j$ use the one class modulo
$2^j$ fixed by $3x+1=0\bmod 2^j$. Summing the quadratic
bound for $f$ gives $O(2^{-j}+3^{-s})$. This suffices
through $j=4s$. Beyond that use $2^g\le3^s(3x+1)$ and
the quadratic tail. Thus each gap has bounded moments
of every fixed order by stationarity and $G\ll f$.
Minkowski gives moments of order $b$ of the total bounded
by $O_b((1+i)^b)$, including a possible free gap.
Cauchy–Schwarz restores the weights in (5) by increasing
the power in the unweighted estimate.

For the second line it remains to consider $i\le h/4$
with $h$ large. Through $t\le h$ use $\int E_{i,t}=0$
and summed variation $O(2^h)$ from the same word count.
The grid error is $O((2/3)^h)$ before polynomial weights.
For $t>h$ use the first $h+1$ bits at starting exponent
at least $h$, with bounded density relative to fair
bits starting with one. Conditioning first on any free
gap gives the same comparison for the tail event.
The sum of $i+1$ fair gaps exceeds $h$ with exponentially
small probability. Restore the weights as above.
This proves (5).

## 3. Subtracting the clocks

Put $m_{l,h}(t)=\sum_z P_{l,h}(t,z)$. Telescope to get
$$
 P_{l,h}=p_l Q_hG+\sum_{i<l}p_{l-i-1}*Q_h E_{i,\cdot}.
$$
By (5), summing out time gives a limit in first norm
$$
          \pi_h=Q_hG+\sum_{i,t}Q_hE_{i,t}.
$$
This is a probability law by the grid interpretation.
The comparisons with $f$ and the continuous density in
Section 1 show that $\pi_h$ is bounded above and below
by positive constant multiples of $Q_h f$. In particular
$\pi=\pi_0$ satisfies $\pi(z)\asymp z^{-2}$ on positive
odd integers.

Use $p_l(t)=2^{-t}\binom{t-1}{l-1}$ for $t\ge l\ge1$
and zero for $t<l$. Set $K_l=p_l-p_{l+1}$. We claim
$$
 \begin{aligned}
 |m_{l,h}(t)-p_l(t)|&\ll_A (1+l)^{-1}(1+h)^{-A},\\
 \|P_{r,0}-P_{r+1,0}-K_r\otimes\pi\|_1&\ll r^{-1}.             \tag{6}
 \end{aligned}
$$
The last norm sums over time and site. For a first
difference $\partial$ in time, unimodality and Stirling
give $\|\partial p_l\|_1\ll l^{-1/2}$ for $l\ge1$.
By convolution of two comparable parts,
$\|\partial p_l\|_\infty+\|\partial^2p_l\|_1\ll l^{-1}$.
Also $\|\partial K_l\|_1\le2\|\partial^2p_l\|_1$ by
averaging a shift of mean two.

In the telescope subtract $p_l\pi_h$ and sum over sites.
For $i<l/2$ compare $p_{l-i-1}(t-u)$ with $p_l(t)$ by
replacing $u$ by an independent total of $i+1$ gaps.
The cost is $O((1+i+u)/l)$ at each time for large $l$.
Sum against the absolute values of the signed site totals
in (5). For $i\ge l/2$ use the same estimate (5) at a
larger power to cover both tails. This proves the first
line of (6), with bounded $l$ covered directly by (5).
In the difference of the two telescopes at $h=0$ use
$K_{r-i-1}(\cdot-u)$ and $K_r$ for $i<r/2$. Their summed
absolute difference costs $O((1+i+u)/r)$ by the bound
on $\partial K$. The first line of (5) now applies,
including for the remaining tails. This proves (6).

Before return $r$ the odd dates are precisely the
successive totals of $l<r$ returns. At return $r$ the
state is an odd positive integer even if the fraction
became integral earlier. Therefore
$$
 a_r(n)=\sum_{l<r}m_{l,r-l}(n)+
       \sum_{t\le n,z}P_{r,0}(t,z)e(T^{n-t}z).
$$
The first sum differs from $\sum_{l<r}p_l(n)$ by
$O(1/r)$ by (6), splitting at $r/2$. Subtract the
corresponding expression for $r+1$ at the same $n$.
By (4) and (6),
$$
 X_r=-r p_r(n)+
       \sum_z\pi(z)\sum_{j\ge0}r K_r(n-j)e(T^j z)+O(1).       \tag{7}
$$

## 4. Summing the centered bits

For $w_j=rK_r(n-j)$ one has
$$
 K_r(t)=\frac{2r-t}{r}p_r(t),\qquad
 \sum_{j\ge0} w_j=r2^{-n}\binom nr=n p_r(n)
$$
for large $r$. The total counts exactly $r$ ones in $n$
fair bits by subtracting the two cumulative gap laws.
Thus centering the bits in (7) at $1/2$ leaves a constant
term $(n/2-r)p_r(n)=O(1)$ by Stirling.

The weights $w_j$ are nonnegative and nonincreasing.
For $r\le t<n$ the comparison $K_r(t+1)\ge K_r(t)$
reduces to $(2r-t)(2r-t-1)\ge2r$, which holds by the
choice of $n$. Stirling gives $w_j\asymp1$ throughout
$0\le j\le\sqrt r$ for large $r$, and the total is
of order $\sqrt r$. Hence
$$
       \sum_{0\le j<l}w_j\asymp\min(l,\sqrt r)
                       \qquad(1\le l\le\infty).               \tag{8}
$$

Let $U_k(z)=\sum_{j<k}(e(T^jz)-1/2)$.
For $l=\min(k,\tau(z))$, every odd input before time
$l$ is at least three. Thus if there are $q$ such
inputs, $1\le T^l z\le z(10/3)^q 2^{-l}$. From time
$\tau(z)$ the bits alternate. Consequently
$$
 \left(\frac1{\log(10/3)}-\frac12\right)l
      -\frac{\log z}{\log(10/3)}-1
       \le U_k(z)\le l/2+1 .
$$
The coefficient of $l$ on the left is positive.
Sum against $w_{k-1}-w_k$ for $k\ge1$. The additive
errors cost $O(1)$ on averaging with $\pi$ because
$w_0\ll1$ and $\sum_z\pi(z)\log z<\infty$. The weighted
sum of $l$ is $\sum_{j<\tau(z)}w_j$. By (7) and (8)
this proves (1) with $A$ restricted to odd starts.
For odd $z$ use $\tau(2^i z)\le i+\tau(z)$ and sum
with weights $4^{-i}$ to obtain (1) as stated.

If all entry times are finite, dominated convergence
gives $A(R)/R\to0$. Any infinite entry time contributes
a fixed positive lower bound to that ratio. This proves
(2). Monotone convergence gives the bounded subsequence
criterion. Finally for $1\le t\le\infty$,
$$
 \sum_{j\ge1}2^{(b-1)j}\min(t,2^j)\asymp_b t^b
$$
by splitting the geometric sums at $2^j=t$. Interchange
the nonnegative sums in (1) to obtain (3).

## 5. The unscaled limit

In fact $X_r$ has a limit in $\mathbb R\cup\{+\infty\}$.
If $\sum_z\tau(z)/z^2=\infty$ this follows from (1).
In the other case we refine (7).

First the pre-return part of (7) has error $o(1)$ after
multiplication by $r$. To see this put $d_{l,h}=m_{l,h}-p_l$
and in the two sums compare at equal $h$. For $1\le h\le r$
the remaining differences are $d_{r-h,h}-d_{r+1-h,h}$.
The additional $d_{0,r+1}$ is zero. We have
$$
 \|d_{l,h}-d_{l+1,h}\|_\infty
            \ll_A(1+l)^{-3/2}(1+h)^{-A}.                       \tag{9}
$$
Indeed use the difference of the telescopes as in (6) with
the signed site totals from the second line of (5).
The comparison of $K_{l-i-1}(\cdot-u)$ with $K_l$ now costs
$O((1+i+u)l^{-3/2})$ in sup norm for $i<l/2$ by
$\|\partial K_j\|_\infty\ll j^{-3/2}$. This last estimate
follows by splitting $\partial^2 p_j$ into three convoluted
parts, two differences in first norm and a mass function in
sup norm, then averaging the geometric shift. The remaining
terms use (5) at a larger power. Summing (9) costs
$O(r^{-3/2})$ before multiplication.

Next write $R_r=P_{r,0}-P_{r+1,0}-K_r\otimes\pi$.
The same proof as in (6) gives
$$
 \|\partial R_r\|_1\ll r^{-3/2},\qquad
 \lim_{Z\to\infty}\limsup_{r\to\infty}
      r\sum_{z>Z,t}|R_r(t,z)|=0 .
$$
For the derivative use $\|\partial^2 K_j\|_1\ll j^{-3/2}$
by three differences of the gap law on comparable parts.
For the tail the comparison cost after multiplication by $r$
is bounded by the sum of $(1+i+u)|Q_0 E_{i,u}(z)|$ over
$z>Z,i,u$, up to a constant and a vanishing remainder from
$i\ge r/2$. This sum tends to zero by (5). At each fixed
$z$ the centered bits have bounded partial sums after any
finite entry time, hence also from time zero. Summation by
parts through $t=n$ therefore gives a vanishing error for
the centered bits from $R_r$ after multiplication by $r$,
first on finitely many sites and then by the tail bound.

For the constant half of the bits we need the signed sum
of $R_r$ over $t\le n$. Put $S_j(v)=\sum_{t\le v}K_j(t)$.
In the comparison for $i<r/2$ let $V$ have law $p_{i+1}$.
Then with $j=r-i-1$,
$$
 \begin{aligned}
 S_j(n-u)-S_r(n)
    &=\mathbb E[S_j(n-u)-S_j(n-V)]\\
    &=(2i+2-u)K_r(n)
          +O((1+i+u)^2r^{-3/2}).
 \end{aligned}
$$
Indeed replace each summand in the difference by $K_j(n)$
using the sup bound on $\partial K_j$ and the second moment
of $V$. The replacement of $K_j(n)$ by $K_r(n)$ uses that
bound once more. Since $w_0\to c_*=e^{-1/2}/\sqrt{2\pi}$
by Stirling, (5) and the telescope give
$$
 r\sum_{t\le n,z}R_r(t,z)\longrightarrow
 c_*\sum_{i,u,z}(2i+2-u)Q_0 E_{i,u}(z).
$$
As before both tails with $i\ge r/2$ are negligible.

It remains to take the limit of the main terms in (7).
The constant from centering is $-w_0/2$. For each fixed
$z$ with $l=\tau(z)<\infty$,
$$
 \sum_{j\ge0}w_j(e(T^j z)-1/2)
   \longrightarrow c_*\left(U_l(z)+\frac{2e(T^l z)-1}{4}\right).
$$
Indeed each fixed weight tends to $c_*$, and twice the
alternating sum from $l$, starting with a plus sign, differs
from $w_l$ by the alternating sum of $w_j-w_{j+1}$ starting
at $l$. This error is $O(r^{-1/2})$ by summation by parts
and $r\|\partial^2 K_r\|_1\ll r^{-1/2}$. Monotonicity bounds
the original centered sum by $O(l+1)$ in absolute value.
This is integrable against $\pi$ by hypothesis. Dominated
convergence completes the proof.
