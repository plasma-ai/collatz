---
name: theory/models_computation/tao_power_rate/L13913_cube_root_gauges_for_inverse_sections/_proof
desc: |
  Cover at future minima. In the reverse direction,
  constrain the gaps in blocks of square length while
  keeping the sum of the trit errors finite.
tags: []
sources: []
created: 2026-12-16T10:51:38Z
updated: 2026-12-16T10:51:38Z
---

# theory/models_computation/tao_power_rate/L13913_cube_root_gauges_for_inverse_sections/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L13913_cube_root_gauges_for_inverse_sections/_index|the statement]].
Constants with subscript $s$ may change from line to line.
Write
$$
 U_i=H_i-si,\qquad w_i=3^i 2^{-H_i}=2^{-bi-U_i}.
$$
Call $U_i\ge0$ at all prefixes the barrier. Admission at $v$
means $v\equiv Y_n\bmod3^n$, which implies admission of all
shorter prefixes. A fixed nonempty word of length $n$ is
admitted at a Haar fraction $(3/2)3^{-n}$ of the units since
$Y_n\equiv 2^{-a_1}\bmod3$.

Every real limit in $E(v)$ is either a finite offset or given
by one infinite word. Indeed extract a subsequence of fixed
length or of lengths tending to infinity. Fix successive gaps
on further subsequences. If a gap tends to infinity, it kills
every subsequent term of fixed index. The remaining tails are
uniformly small since $w_i\le2^{-bi}$. This proves the assertion
and the converse follows by truncation.

For a positive odd lift $y$ of an admitted class the recurrence
$x_0=y$, $x_i=(2^{a_i}x_{i-1}-1)/3=2^{H_i}3^{-i}(y-Y_i)$
gives positive odd integers. Each step is the inverse of an
odd return with the indicated gap. Since $H_i\ge2i+1$ for
$i\ge1$,
$$
 Y_i\le (1-(3/4)^i)/2<1/2,\qquad
 (127/128)H_i-\theta i\ge 127/128+(127/64-\theta)i>1.
$$
Hence $x_i>2^{H_i/128}y$. At an intervening even site each
remaining halving to the next odd site costs a factor two
backwards, larger than $2^{1/128}$. This proves strictness.

## Geometric law and cuts

Use independent geometric gaps on the positive integers with
mean $s$, under $P_s$. Write $g(u)=uH_2(1/u)$ so $g=g(s)$.
A word of length $n$ has probability $2^{-gn-\lambda U_n}$.
We have $\lambda=g'(s)$, and $\alpha>0$ since
$g(s)-\theta-(s-\theta)g'(s)$ vanishes at two and has positive
derivative for $s>2$. Differentiation gives the minimum in
the statement at $a=(6A/\alpha)^{1/3}$. It suffices to prove
the two Hausdorff bounds at countably many positive $t$ tending
to $t_*$ from either side and use monotonicity.

## Strip estimate

Put $V=s(s-1)$. For every $a>0$ and fixed $m$,
$$
 \limsup_{n\to\infty} n^{-1/3}\ln P_s(0\le U_i\le a i^{1/3},\
                   m\le i\le n)\le -3A/a^2 .                  \tag{S}
$$
Use blocks ending at $n_k=R k^3$ for large fixed integer $R$. Each
block has length $R(3k^2-3k+1)$ and width $W_k=aR^{1/3} k$ suffices
throughout it. In space units $W_k$ and time units $W_k^2$ the time
tends to $\tau=3R^{1/3}/a^2$. Donsker's invariance principle with
variance $V$ and the closed strip give a limiting upper bound for
survival, uniform in the starting point by compactness and
subsequences. For the Brownian motion it is at most $C\exp(-A\tau)$
for $\tau\ge1$. Indeed on an interval of width $w$ translated to
$(0,w)$ the killed kernel is
$$
 \frac2w\sum_{j\ge1}e^{-A j^2 u/w^2}\sin(\pi j x/w)\sin(\pi j y/w)
$$
at time $u$, by the Dirichlet sine expansion of the heat equation.
Hitting the boundary before the end and staying in the closed
interval has zero probability, and the final position has no atoms.
Between compact interior intervals of positive length the probability
of surviving from the first and ending in the second is at least
$c\exp(-Au/w^2)$ for all sufficiently large $u$, by the first term.
This lower estimate transfers for open strips and open interior
endpoint intervals. One can run the interpolated walk on unit time
with variance scaled by the ratio of block length to $W_k^2$.

For all sufficiently large $k$ the block upper probability is at most
$2C e^{-A\tau}$. Multiply over the full blocks after $m$, ignoring
the final incomplete block. There are $(n/R)^{1/3}+O_{R,m}(1)$ such
blocks. Take $n$ to infinity and then $R$ to infinity. This gives
(S).

## Upper coefficient and the drop cost

Fix $0<t<t_*$. Choose $\theta<\rho<2$ so close to $\theta$ that
$g(\rho)<\theta$. This is possible since $H_2(1/\theta)<1$. Write
$d_n=H_n-\theta n=bn+U_n$. For a barrier word take a minimum $j\ge n$
of $H_i-\rho i$ over $i\ge n$. The real tail at $j$ is at most
$C_\rho 2^{-d_j}$ with $C_\rho\ge1$. Write $l=j-n$. Then
$$
             H_j-H_n\le\rho l,\qquad d_j\le bn+U_n+(\rho-\theta)l.
$$
At a minimizing $j$ the whole continuation lies in
$[Y_j,Y_j+C_\rho 2^{-d_j}]$, since $d_{j+i}-d_j\ge(\rho-\theta)i$
at all available later indices. For a prefix event through $n$,
include these intervals for all $j\ge n$ and all prefixes of
length $j$ passing the event, barrier, admission and
$H_j-H_n\le\rho(j-n)$. No test of continuability is needed.
For a given $j$ the Haar mean of the gauge cost is bounded
by a constant times the expectation under $P_s$ on the gap
constraints alone of
$\exp(-\alpha U_j+t d_j^{1/3})$. Indeed the admission factor
is $(3/2)3^{-j}$ and
$$
  3^{-j}2^{-D d_j}=2^{-gj-\lambda U_j}\exp(-\alpha U_j).
$$

Even after weighting, the cost of the drop decays exponentially. For $l\ge1$, the
total $h=H_j-H_n$ has $\binom{h-1}{l-1}$ compositions. Each has
weighted probability
$$
     P_s(\text{word}) e^{-\alpha(h-sl)}=2^{-g(s)l-D(h-sl)}.
$$
The sum through $h\le\rho l$ is at most
$$
   (\rho l+1)2^{l[g(\rho)-\theta-D(\rho-\theta)]}
       \ll_s e^{-c l},                                       \tag{T}
$$
since $\binom{h-1}{l-1}\le2^{l g(h/l)}$ and $g'(u)>1>D$ for $1<u<2$.
Thus the mean cost summed over $j$ is at most a constant times
$$
 e^{t (bn)^{1/3}}\,
 \mathbb E_s[{\bf1}_{\text{prefix event}}
               \exp(-\alpha U_n+t U_n^{1/3})].                 \tag{U}
$$
Indeed $\exp(t((\rho-\theta)l)^{1/3})$ is summable against the bound
in (T). Equation (U) holds also at $t=0$.

For $0\le a_-<a_+$ with $\alpha a_-+3A/a_+^2>t b^{1/3}$ take the
event that $U_n\ge a_- n^{1/3}$ under the strip of (S) with width
parameter $a_+$ from a fixed $m$. Equations (S) and (U) give summable
costs in $n$. By finite total expectation, almost surely the tail sum
of costs tends to zero. These countably many covers with rational
endpoints and positive integer $m$ work whenever
$\limsup U_n/n^{1/3}$ is finite. Indeed take the endpoints strictly
around that limit, allowing $a_-=0$ for limit zero. For infinite
limsup retain only $U_n\ge a_- n^{1/3}$ at arbitrarily large $n$,
with $\alpha a_-/2>t b^{1/3}$, absorbing $tU_n^{1/3}$ into half the
linear cost. All intervals shrink uniformly and finite offsets are
countable. This proves the zero assertion in (1) of the statement.

## A constrained law for the lower bound

Write $Z$ for the ternary limit of $Y_i$ and $Y$ for the real limit
when it exists. Under $P_s$ the gaps are independent
geometric variables on the positive integers with mean $s$. Write
$Z_i$ for trit $i$ of the address, starting at the units trit. With
$\nu=(1/3,1/3,1/3)$ we use
$$
 F_d=3\,\mathbb E_s\|P_s(Z_d=\cdot\mid Z_1,\dots,Z_{d-1}, H_d)-\nu\|_2^2
      =O_{s,M}(d^{-M})\qquad(M>0).                         \tag{B}
$$
This is the $F_d$ of
[[theory/models_computation/tao_power_rate/L13848_strict_arrivals_at_a_prescribed_duration/_proof|L13848, section 3]],
using $t=s$ in its gap law and any larger outer slope in that proof.
The required strict entropy margin is $g>\theta$. A fixed past of
$j$ gaps transforms the address of the subsequent gaps by
$z\mapsto Y_j+3^j2^{-H_j}z$. Hence after fixing the past the next
$d-1$ trits are equivalent to the first $d-1$ of the fresh address.
The next trit is permuted on each such prefix. Its conditional
squared defect is unchanged.

Fix $t>t_*$. Use $a$ attaining the minimum in the statement.
Choose $0<\delta<1/20$ small and put $w=1-6\delta$.
Use the blocks of the strip estimate with $R$ a large fixed
integer. On block $k$ of length $h_k=n_k-n_{k-1}$ write $u$
for $U_{n_{k-1}}$ and $S_i$ for the first $i$ centered
increments summed in this block, including $S_0=0$. Put
$\phi(x)=(1-|x|)_+$. Let $\chi_\delta$ equal one through
$1/2-3\delta$, decrease linearly to zero at $1/2-2\delta$
and vanish thereafter. Set
$$
 B_k(u)=\phi\left(\frac{u+S_{h_k}-W_k/2}{\delta W_k}\right)
        \chi_\delta\left(\frac{\max_{i\le h_k}|S_i|}{W_k}\right),
 \qquad Q_k(u)=\big(\mathbb E_s B_k(u)^2\big)^{1/2}.
$$
The conditional density of the block against $P_s$ is
$(B_k(u)/Q_k(u))^2$. Use a fixed initial word satisfying the
barrier and ending at $n_{k_0}$ with surplus within one of
$W_{k_0}/2$. Take ceiling increments of $si$ and increase
the last gap as needed. Choose $k_0$ large after fixing $R$.

Each successive block starts with
$|u-W_{k-1}/2|\le\delta W_{k-1}$. Throughout the block,
$$
       0\le U_i\le W_{k-1}\le a i^{1/3},
$$
since $(1/2-2\delta)W_k<(1/2-\delta)W_{k-1}$ for large $k$.
The required scaled endpoint $(W_k/2-u)/W_k$ is within
$2\delta$ of zero. On the open strip $|S_i|/W_k<1/2-3\delta$
with final value $S_{h_k}/W_k$ within $\delta/2$ of this scaled
endpoint, the squared weight is at least $1/4$. Thus uniformly
for large fixed $R$ and then all sufficiently large $k$,
$$
      Q_k(u)^2\ge c_\delta\exp(-A\tau/w^2)=c_0^2>0.
$$
Here $0<c_\delta<1$ may depend on $s$ but is independent of
$R$. Apply the interior lower bound for width $w$ in the strip
estimate, using finitely many smaller open intervals so that
each possible endpoint interval contains one of them.

The resulting law $P$ has both limits $Z,Y$. Given the first
$n$ gaps let $I_n$ be their cylinder. There are
$(n/R)^{1/3}+O(1)$ blocks, including a possible partial block,
where the same density bound follows by marginalization. The
fixed initial word costs a fixed factor. Since $\tau=3R^{1/3}/a^2$,
$$
 P(I_n)\le 2^{-gn-\lambda U_n}\exp(K n^{1/3}+O(1)),\qquad
 K=\frac{3A}{a^2 w^2}+\frac{\ln(1/c_\delta)}{R^{1/3}} .          \tag{C}
$$
Choose $\delta$ small and then $R$ large so that
$K+\alpha a<t b^{1/3}$. In the next two sections the
implicit constants may also depend on these fixed choices.

## Preserving the trit estimate under the path constraint

For trit $i$ in block $k$ let $d=\lfloor k^{1/4}\rfloor$, $j_i=i-d$,
ignoring finitely many initial indices. Put
$\mathcal F_{i,j}=\sigma(a_1,\ldots,a_j,Z_1,\ldots,Z_{i-1})$ for
$0\le j<i$. We claim
$$
 \sum_i \mathbb E_P\|P(Z_i=\cdot\mid\mathcal F_{i,j_i})-\nu\|_2^2<\infty . \tag{D}
$$

We compare finite joint measures on a context and one trit. The
integral of the squared conditional defect over the context marginal
is comparable, with absolute constants, to the squared Hellinger
distance from the product of that marginal with $\nu$. This follows
by factoring the difference of probabilities as a difference of
square roots times their sum. The latter lies between $1/\sqrt3$ and
$2$. Use Hellinger distance with no factor $1/2$. Projection
contracts it by Cauchy-Schwarz. By the triangle inequality, the
defect for a true law is bounded by a constant times the reference
defect plus a constant times the integrated squared difference of
their square-root densities before projection. Indeed the products
with $\nu$ differ by at most the distance of the original measures.
The reference need not be normalized.

Consider the window of $d$ gaps ending at $i$. Fix the past before
the block or two blocks touched, and use independent geometric gaps
on those whole blocks as the base measure. Any bounded reference
density depending only on the exterior gaps and the window total has
integrated defect $O_s(F_d)$ for the context in (D). Refine the
context by the exterior gaps and the total. At fixed values the
window retains its independent-law conditional distribution given its
total, followed by the trit conditioning in (B). The trit permutation
above applies. Integration costs at most the bound on the reference
density, and forgetting the extra information only lowers the defect
by convexity.

**Within one block.** Let $p$ and $q$ count the gaps before and after
the window in this block, $p+d+q=h_k$. In $B_k/Q_k$ replace the
maximum by the maximum omitting only the interior dates of the
window, retaining both ends. Keep the same denominator. The squared
result is an allowed reference density. Write
$$
 R_0=\max_{0\le h\le d}|S_{p+h}-S_p|.
$$
The change in square-root density is $O_s(R_0/k)$, and vanishes unless
a positive maximum or a negative minimum occurs in the window. In the
positive case the reversed past sums $S_{p-h}-S_p$ have maximum at
most $R_0$ and the forward future sums $S_{p+d+h}-S_{p+d}$ have maximum
at most $2R_0$. The negative case uses the opposite signs. Given the
window, these walks are independent.

For either sign of the centered geometric walk of length $l$, the
probability of maximum at most $x\ge0$ is at most
$C_s(1+x)/\sqrt{l+1}$. Here is a proof. The overshoot at first strict
crossing has bounded conditional mean by geometric memorylessness or
bounded positive jumps. Stopping the centered walk at the crossing or
$l$ gives
$\mathbb E[(x-S_l){\bf1}_{\{\max S\le x\}}]\le x+C_s$.
The surviving part ending within $\epsilon\sqrt l$ of $x$ has
probability at most $C_s(\epsilon+l^{-1/2})$ times the survival
probability through $\lfloor l/2\rfloor$, by independence of the
second half. Its largest atom is $O_s(l^{-1/2})$ by Fourier
inversion, since the geometric characteristic function has modulus at
most $\exp(-c_s t^2)$ for $|t|\le\pi$. The rest costs at most
$(x+C_s)/(\epsilon\sqrt l)$. Take $\epsilon$ small, then $l$ large
enough that the recursion coefficient is below $1/2$, and induct,
enlarging the constant for small $l$.

Thus the conditional probability of a relevant extremum is at most
$C_s(1+R_0)^2/\sqrt{(p+1)(q+1)}$. The fourth moment maximal inequality
and independence give $\mathbb E_s R_0^4=O_s(d^2)$. The integrated
squared change is at most
$$
       C_s \frac{d^2}{k^2\sqrt{(p+1)(q+1)}}.
$$
The sum of the last reciprocal square roots over positions is bounded
by a constant, by splitting at the midpoint.

**Across a boundary.** At fewer than $d$ positions the window crosses
from block $k-1$ to block $k$. Use the product of the two square-root
densities on the two whole blocks. In the second denominator use
$\max(Q_k(u),c_0)$ everywhere, which leaves the product unchanged
since the first weight enforces the starting band. For the reference
replace all centered increments of the window by zero in this
product, including the initial height passed to the second block. The
result is bounded and independent of the window. Endpoint cutoffs and
maxima change by $O_s(1/k)$ times the sum of the two maximum absolute
partial sums on the two pieces of the window, each starting at zero.
The function $Q_k$ is $O_s(1/k)$-Lipschitz by the reverse triangle
inequality in $L^2$, and the clipped reciprocal has Lipschitz
constant $O_s(1/k)$. The integrated squared change is $O_s(d/k^2)$ by
the second moment maximal inequality. No later blocks are needed for
the marginal in (D).

The total contribution of block $k$ is $O_s(k^2 F_d+d^2/k^2)$,
summable by (B). This proves (D).

## Simultaneous conditioning on the whole address

Write $p_{i,j}=P(Z_i=\cdot\mid\mathcal F_{i,j})$. For each $i$ this
is a vector martingale in $j$. Doob's squared maximal inequality and
(D) give
$$
 B=\sum_i\max_{0\le j\le j_i}\|p_{i,j}-\nu\|_2^2<\infty
 \quad P\text{-almost surely}.
$$
Set $j_i=0$ at any omitted initial positions. For a fixed $n\ge0$ and
$m\ge n$ define
$$
 L_{n,m}=\prod_{i=n+1}^m 3p_{i,n}(Z_i).
$$
Dividing each factor by $1+3\|p_{i,n}-\nu\|_2^2$ makes the product a
nonnegative mean-one martingale in $m$ under $P$, for the filtration
generated by the first $n$ gaps and first $m$ trits. This denominator
equals the conditional expectation of the factor. The maximal
inequality and summation of $(n+2)^{-2}$ show that almost surely,
simultaneously for all $n,m$, the normalized product is at most
$C(\omega)(n+2)^2$. For each $n$ there are $O_s(1+n^{1/12})$ indices
$i>n$ with $j_i<n$ since $i-n\le C_s i^{1/12}$ there. Each of the
corresponding denominators is at most three. All other denominator
products cost at most $\exp(3B)$. Absorbing random constants gives
$$
  \sup_{m\ge n} L_{n,m}\le C'(\omega)\exp(C_s(1+n^{1/12}))\,(n+2)^2 . \tag{E}
$$

For $n=0$ the finite likelihood ratio of $Z$ against additive Haar
probability on $\mathbb Z_3$ is $L_{0,m}$. On
$\{\sup_m L_{0,m}\le K\}$ the restricted address measure is bounded
by $K$ times Haar on cylinders, hence on all Borel sets. Exhaustion
proves absolute continuity. Write $f$ for the density. The finite
ratios converge to $f(Z)$, positive and finite $P$-almost surely, by
conditional expectation convergence and absolute continuity.

Given the first $n$ gaps, the first $n$ trits are fixed. For the
observed length $n$ gap cylinder $I_n$ and $m\ge n$, Bayes' formula
gives
$$
 P(I_n\mid Z_1,\ldots,Z_m)
   = P(I_n)3^n L_{n,m}/L_{0,m}.
$$
Use a regular conditional law $P_v$ of gaps given $Z=v$. Taking
limits for the countable family of gap cylinders, (C) and (E)
give the following along $P$-almost every path as $n\to\infty$,
since $bD=g-\theta$.
$$
 P_Z(I_n)\le 2^{-bDn-\lambda U_n}
                    \exp\{(K+o(1))n^{1/3}\}.                 \tag{F}
$$

## First crossing of a real scale

Almost surely for all large $n$, $a_n=O(\ln n)$ and
$$
 d_{n+i}-d_n\ge bi/2\qquad(i\ge C\ln n).
$$
Given the past at the beginning of the block containing $n$,
the joint density through the block containing $n+i$ is bounded
by $\exp(O(1+i^{1/3}))$ against the independent law. Indeed
there are $O_R(1+i^{1/3})$ blocks by concavity of the cube root.
Under independence the drop probability is exponentially small
in $i$ by the negative exponential moment. Sum over
$i\ge C\ln n$ and then $n$, taking $C$ large. The gap bound
uses a single block and the geometric tail. Since
$d_{n+i}-d_n\ge-(\theta-1)i$ at early dates, the whole tail
beyond $n$ is at most $2^{-d_n}n^{O(1)}$.

Stop at the first $n$ with $d_n\ge M$ for an integer $M$
tending to infinity. Then $M\le d_n\le M+O(\ln M)$ and
$n\sim M/b$ since $d_n=bn+O(n^{1/3})$. For almost every $v$
under the address law restrict $P_v$ to a positive-mass set
with uniform large-date cutoffs in these estimates and in (F),
allowing an arbitrarily small fixed slack in $K$. This is
possible by countable exhaustion. One may also bound the
finitely many initial gaps on the restriction. Push this
measure to $Y$. Its partial sums pass admission and the
barrier, so the measure is carried by $E(v)$.

A real interval of length $2^{-M}$ meets the images of only
polynomially many stopped cylinders in this restriction.
There are polynomially many pairs $(n,H_n)$. At fixed pair
distinct prefixes have offsets separated by at least
$2\cdot 2^{-d_n}$. Indeed use a common positive odd lift of
the first $n$ trits of $v$. The inverse formula gives distinct
positive odd sources since the forward gaps are unique.
The real tail is bounded by a polynomial times $2^{-M}$.

Rewrite the leading factor in (F) as
$2^{-D d_n}\exp(\alpha U_n)$. With $U_n\le a n^{1/3}$
eventually, the interval mass is bounded by
$$
   2^{-DM}\exp\{(K+\alpha a+\epsilon)(M/b)^{1/3}\}
$$
for any sufficiently small fixed $\epsilon>0$, choosing
smaller slack in (F) and taking $M$ sufficiently large.
Interpolation between successive scales and summation over
covers give positive Hausdorff measure at a coefficient
strictly smaller than $t$, hence infinite measure at $t$.

This holds on a measurable full set for the address law, hence a set
of positive Haar measure on units. One may take a Borel subset by
disintegration and regularity. Prepending a single gap
$a\ge\lceil s\rceil$ preserves the barrier and sends both limits to
$2^{-a}(1+3z)$ in the respective fields. The real similarity
preserves infinite measure at this gauge since for fixed $\gamma>0$
the ratio $\psi_t(\gamma r)/\psi_t(r)$ tends to $\gamma^D$. In the
ternary units the image at the first such $a$ has positive measure.
Its successive multiples by $1/2$ cover almost every unit. Indeed the
union is invariant modulo null sets under this measure-preserving
map, which acts transitively at each finite level by
$v_3(4^{3^h}-1)=h+1$. Conditional expectations on unit classes then
prove ergodicity. This proves the infinite side of (1) in the
statement.

## Finite scales

For the upper bound in (2) of the statement put
$d_i=H_i-\theta i$, $R_i=H_i-\rho i$, $a=(s-\rho)/4$.
Thus $R_i\ge(s-\rho)i$ and $d_i\le b R_i/(s-\rho)$.
Take $C_\rho\ge1$ in
the cut bound. Treat finite and infinite words together.

If some $i\le2N$ has $H_i\ge aL$, take the first such $i$.
After the prefix ending at $i-1$ the remaining real offset,
including step $i$, is at most
$$
 \tfrac13\sum_{j\ge i}2^{-\max(bj,aL-\theta j)}
       \le C_s2^{-baL/s}.
$$
Split the geometric sums at $j=aL/s$. Use one interval
of this last length per prefix. If the word ends before $2N$
without such a crossing, use one interval of length $2^{-bL}$
for the point. Each list has at most
$\sum_{l\le2N}\binom{\lceil aL\rceil}{l}$ intervals by counting
strictly increasing partial sums. The binary log of this number
is $O_s(\epsilon\log_2(1/\epsilon)L)$ for large $L$. Take
$\epsilon$ so small that both lengths are in range and both
lists together cost $O_s(2^{-c_s L})$ for some $c_s>0$.
These lists work for all addresses.

Otherwise $H_{2N}<aL$. If $U_n\ge N^{1/3}$ at some
$N\le n\le2N$, take such an $n$. If there is no such date
take $n=2N$ with the strip event $0\le U_i\le N^{1/3}$
throughout $[N,2N]$. In either case take a minimum of $R_i$
over available $i\ge n$ at $j$. Since $R_j\le R_n<aL$,
$$
     N\le j\le L/4,\qquad bN\le d_j\le bL/4.
$$
For each of the at most $N+2$ choices of event and date use
the lists of (U) restricted to these bounds on $j,d_j$.
They cover by the same cut estimate for finite and infinite
words. Their interval lengths lie in the allowed range for
large $L$. Apply (U) at $t=0$. For a high date the weight
saves a factor $\exp(-\alpha N^{1/3})$. For the strip event
split the interval into full blocks of length $\lceil N^{2/3}\rceil$.
Each block increment has absolute value at most $N^{1/3}$,
an event of probability bounded away from one by the central
limit theorem. The increments are independent, with
$\gg N^{1/3}$ full blocks. Thus even after summing over dates
the expected total $D$-cost is $O_s(\exp(-c_s N^{1/3}))$ with
some $c_s>0$. Markov's inequality gives the claimed upper
bound outside a summable fraction of classes. All lists are
finite and depend only on the first $L$ trits. They cover the
sections of all lifts.

For the lower bound fix $t_1>t_*$ and truncate after $L$ gaps or just
before the
first $H_i>sL$, whichever occurs earlier. Terms omitted through
$L$ sum to at most $2^{-sL}(3^L-1)/2$, and later terms cost
at most $C_b2^{-bL}$ by the barrier. Thus every point of $E(v)$
lies within $B_b2^{-bL}$ of $E_L(v)$ for a fixed $B_b$.

Expand each interval of a cover of $E_L(v)$ by that distance
on both sides. The length increases by at most a factor
$1+2B_b$, and the new maximum length tends to zero. By (1)
of the statement, for Haar almost every $v$ every such expanded
cover has $\psi_{t_1}$-cost at least one for all sufficiently
large $L$. Each expanded term is bounded by
$$
         (1+2B_b)^D |I|^D\exp\{t_1(bL)^{1/3}\}.
$$
This proves the lower bound, whose failure depends only on
$v\bmod 3^L$. By dominated convergence its exceptional
fraction tends to zero. The upper exceptions are summable,
so both estimates hold eventually for almost every unit.

Finally [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1)]]
counts the sampled strict arrivals per unit class modulo $3^L$
as $(b_z+o(1))X/(2^d3^L z)$, uniformly in the indicated range,
with $b_z$ bounded above and away from zero. Summing over the
exceptional and all unit classes proves the last assertion.
The finite offsets give strict arrivals at the sampled $v$,
which can be continued to $z$ by multiplying the tilt factors.
The additional sources need not be at most $X$.
