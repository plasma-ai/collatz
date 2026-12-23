---
name: theory/models_computation/tao_power_rate/L14376_thresholds_for_one_unordered_parity_block/_proof
desc: |
  Forget the initial progression at the end of the unordered
  block. Average over its reverse gaps while retaining their
  duration. A second progression comparison gives the state
  threshold. Recover the rational starts from a fair suffix
  and handle the last denominator by rounding on a finer grid.
tags: []
sources: []
created: 2026-12-23T00:46:10Z
updated: 2026-12-23T00:46:10Z
---

# theory/models_computation/tao_power_rate/L14376_thresholds_for_one_unordered_parity_block/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L14376_thresholds_for_one_unordered_parity_block/_index|L14376]].
All logarithms below are to base two unless indicated otherwise.
We first keep the first $d$ bits and the count on $[d,s)$.
The residue at $s$ still depends on
the ordering of the hidden ones. We can make most of its
ternary digits uniform because that ordering is unobserved.

## 1. The progression estimates

We use L13794 with powers of three $q\le U^\beta$ for fixed
$\beta<1$ and the finite-place rational Subspace Theorem
assumed there. Compare a uniform integer in $(0,U]$ with a
uniform integer there in any class modulo $q$. For fixed
$\delta>0$ and $N=\log U$, the joint laws of count and endpoint
after $p\ge(\log q)/\gamma+\delta N$ departures differ by
$o(1)$ in total variation, uniformly. Also the mean of a fixed
bounded invariant function having a natural mean tends to that
mean uniformly in classes modulo $2^a q\le U^\beta$.

For $0\le p\le(\log q)/\gamma-\delta N$, the unrestricted
probability of **any** set of $O(U/q)$ endpoints tends to zero
uniformly. Here we use Section 8 of the proof of L13794.
To see the scope of that argument, pass to a subsequence with
$p/N$ convergent. For limit zero, at most $2^p$ inputs lead to
each endpoint and $2^p/q=o(1)$. For positive limit choose
$\xi>0$ smaller than half that limit with
$(1-\gamma)\xi<\gamma\delta$. At the last grid time
$t_*=p-\xi N+O(1)$ the unrestricted grid in that proof has
maximum atom $2^{-N+\gamma t_*+o(N)}$ or smaller for each
fixed grid choice before selection. A set $H$ takes at most
$2^{p-t_*}|H|$ preimages there. The resulting bound per choice
is at most
$$
 2^{-\log q+\gamma p+(1-\gamma)\xi N+o(N)}=o(1).
$$
The finite union and the approximation error $3\zeta+o(1)$
there use just the indicator of $H$. Let $\zeta$ tend to zero.
Discarding a small fixed initial fraction and then sending its
size to zero handles the interval starting at zero as in that
proof. No arithmetic form of $H$ is required.

## 2. The prefix and the hidden order

For any length $i$ word with $j$ ones the affine map is
$$
 y\longmapsto 3^j y/2^i+V_i,\qquad
 V_i=\sum_{\ell=1}^j 3^{\ell-1}2^{-L_\ell},
$$
where $L_\ell$ are the distances of successive ones from the
right end, starting at distance one. In particular
$0\le V_i\le (3^j-1)/4$. Adding $2^i$ to an input preserves
the first $i$ bits and adds the odd integer $3^j$ at date $i$.
Induction gives a bijection between words and classes modulo
$2^i$, also on rationals with odd denominator by reducing
modulo $2^i$. Thus the first $r$ bits of $X$ are fair.

If a positive integer starts at most $2^i D$ with $D$ integral,
it ends at most $3^jD$ after the word. At each step halve the
remaining power of two, and multiply the bound by three for an
odd input, using that it is at least one below the even bound.
For a uniform start through $2^i D$ the state given the word
is therefore uniform on a complete progression of step $3^j$
through $3^jD$. Its first term is at most $3^j$ by taking
$D=1$ for the positive representative.

Prescribe the first $d$ bits with $a$ ones. At $d$ we have
one class modulo $3^a$ through $U=2^{r-d}3^a$. For
$p=s-d$ and $|a-d/2|\le r^{2/3}$,
$$
 \log U=(1-\gamma u)r+o(r),\qquad
 \gamma p-\theta a=(\gamma v-u)r+o(r),\qquad
 \log U-\theta a=r-d .
$$
The last two margins are linear. Section 1 lets us start at
$d$ from an unrestricted uniform integer through $U$, at
$o(1)$ cost for the joint law of the prefix, hidden count
$\ell$ and state at $s$. We have compared the pair **after**
$p$ further steps. It determines every later datum needed in
(1) and (3), including the component. The discarded prefixes
have probability $o(1)$, and if $d=0$ the replacement is exact.

In the replacement the next $p$ bits are fair because $2^p$
divides $U$. Given their word the state at $s$ runs through
one complete class modulo $3^\ell$ in $(0,B_0]$, where
$$
 B_0=2^{r-s}3^{a+\ell}.
$$
Its residue is $V_p\bmod3^\ell$ for this word. We need a
comparison preserving the count $\ell$. Put $h=\lfloor\sqrt r\rfloor$.
In an infinite string of reverse fair bits, the distances
$L_i$ of the ones are partial sums of independent gaps with
mass $2^{-g}$. Set $Y_\ell=\sum_{i=1}^\ell 3^{i-1}2^{-L_i}$.
The subprobability law for exactly $\ell$ ones in the first
$p$ bits, retaining $Y_\ell\bmod3^\ell$, comes by weighting
the joint law of $(L_\ell,Y_\ell\bmod3^\ell)$ by
$$
 {\bf1}_{L_\ell\le p}\,2^{-(p-L_\ell)}.                       \tag{8}
$$
This excludes a further one before the end of the block.

For $\ell\ge h$ apply L13756 (a1), E2 at top precision $\ell$
and lower precision $h$. With $L_\ell$ kept, replacing the
residue by an independent uniform extension of its first $h$
trits modulo $3^\ell$ costs $O_A(h^{-A})$ in summed absolute
mass for each fixed $A>0$. The weight (8) is bounded by one,
so the same error holds before normalization for that count.
Adding the errors costs $O_A(rh^{-A})=o(1)$ with $A>2$.
The event $\ell<h$ has vanishing binomial probability.
Since $3^\ell\mid B_0$, lifting from the extended residue to
the complete class gives exactly one uniform progression in
$(0,B_0]$ modulo $3^h$ conditional on the low trits. There
was no division by the probability of a particular count.

## 3. The retained final word

Assume $\limsup e/r<(1-\gamma)v$. On the fair prefix and
hidden counts within $r^{2/3}$ of their respective means,
$$
 \log\frac{B_0}{2^b3^h}
     =\theta(a+\ell-h)-e=(1-\gamma)s-e+o(r)\gg r.              \tag{9}
$$
The class modulo $3^h$ visits each class modulo $2^b$ equally
up to one point. Hence the final word is fair up to total
variation $O(2^b3^h/B_0)$ uniformly in the low trits.
Given this word, the state at $s$ is uniform in one class
modulo $2^b3^h$ through $B_0$. By (9) the modulus is at most
$B_0^\beta$ for some fixed $\beta<1$. For each component its
indicator is invariant and by L13778 has mean $\mu(c)$.
Apply Section 1 to a finite list carrying arbitrarily near
full mass of $\mu$, bounding the omitted mass by the
complement. This proves (1) after averaging.

Suppose the final word has $m$ ones and offset $V$.
Put $k=a+\ell+m$, $D=3^k/2^e$ and $Q=3^{m+h}$. The image
at $n$ of the progression just obtained is uniform in one
class modulo $Q$ in $(V,V+D]$. This follows by applying the
affine formula to the full progression of step $2^b3^h$.
Since $V\le(3^m-1)/4$, moving to $(0,D]$ changes at most a
bounded number of points and costs $O(Q/D)$ in total
variation. This is small by (9), since $D/Q=B_0/(2^b3^h)$.
With probability $1-o(1)$ the final count also satisfies
$|m-b/2|\le r^{2/3}$, and then
$$
 \log Q=(1-\gamma)b+o(r),\qquad \log D\asymp r .
$$
Thus $Q\le D^\beta$ for some fixed $\beta<1$. Above the
threshold in (3), Section 1 replaces the class by the full
interval at cost $o(1)$ for the pair after $t-n$ steps.
Add the observed total $k$. Averaging over the observation
gives the upper comparison with $Y$.

For separation, use the original sample. Given $O$, the
original state at $s$ is at most $B_0$. Its residue modulo
$2^b$ is fixed, so there are at most $D/3^m+1$ possibilities
at $n$ and at most that many at $t$. Use as a joint test
that the state at $t$ is in this observation-dependent set.
For an impossible observation use the empty set. The original
sample passes with certainty. For a typical fair observation
use Section 1 with $U=D$, $q=3^m$, $\log q=(1-\gamma)b+o(r)$.
Below the threshold the model probability of this set is
$o(1)$ uniformly. This proves the lower comparison without
using the final count.

For (2), only fairness of the first $s$ bits is needed. If
$\liminf e/r>(1-\gamma)v$, then $2^b>B_0$ with probability
tending to one. The positive representative of the suffix
through $2^b$ then equals $T^s X$. The inferred component
is therefore correct except with probability $o(1)$ and
its marginal tends to $\mu$. Conditional on $O$ the inferred
label is a point mass, at distance $1-\mu(c)$ from $\mu$
for inferred value $c$. Averaging proves (2).

## 4. Shuffling, refreshing and cutting a fair word

For $e=0$ the two words in a shuffle are independent draws
conditional on $O$, by uniformity of the permutation within a
given count. Also $O$ has exactly its fair law. Hence (1)
bounds the mean conditional distance of the component law from
$\mu$ by $o(1)$. Taking two independent draws multiplies the
error by at most two. The same argument applies to (3) for
$t\ge5r$, since $1/\gamma<5$ by $3^5<2^8$ and $b\le r$.
It gives independent state and count draws in the model given
$k$, jointly with $O$.

For a union of components let $F$ be its indicator on the fair
word, centered by its finite mean. Expand in the orthonormal
basis $\chi_I=(-1)^{\sum_{i\in I}w_i}$. Conditional expectation
on the bits outside the block keeps exactly the terms whose
index sets avoid it. By (1) and boundedness,
$$
 \sum_{I\cap[d,s)=\varnothing}|\widehat F(I)|^2
  =\|\mathbb E(F\mid w_{[0,d)},w_{[s,r)})\|_2^2=o(1).
$$
Indeed forgetting the hidden count decreases the mean
absolute conditional bias. For a fixed $D$ use $D+1$ disjoint
blocks with $v_i=(\gamma/2)^i$, $u_i=(\gamma/2)v_i$ for
$0\le i\le D$. Every index set of size at most $D$ avoids
at least one. Thus the sum through degree $D$ tends to zero.

Refreshing with probability $\epsilon$ multiplies the conditional
expectation of $\chi_I$ by $(1-\epsilon)^{|I|}$ relative to its
initial value. The covariance of $F$ with its refreshed copy is
therefore at most $o(1)+(1-\epsilon)^{D+1}$. Let $D$ grow.
Weighted Cauchy-Schwarz gives the same vanishing for two
different centered indicators. Truncate to a finite set of
components of arbitrarily high mass as in Section 3. This proves
the product law and hence the claimed meeting probability.

At a cut $j$, the representative is
$1+((T^j X-1)\bmod2^{r-j})$ by lifting. For the finite list
of cuts, use (1) first with $d=0,s=j_1$. The proof of (1)
also applies to moving cut fractions with admissible limits,
since only strict linear margins were used. The retained count
and suffix give the first block count and all remaining data.
Repeat on the fair suffix, using $s$ equal to its entire length
for the last label. The fair counts are independent binomials
because the blocks are disjoint.

Average first over one uniform cut fraction and then over
two independent uniform cut fractions on the desired interval,
rounding down to dates. Outside a null set the limiting
fractions are distinct and below one. Bounded convergence gives
the first and second moments in (4), with rounding at the two
endpoints costing $O(1/r)$. At each fixed fraction less than
one the law of $P(x_j)$ is tight by L13778 and the minimum
occurs by $128r$, since $2^{i/128}T^i x_j\le x_j$ there.
Every finite list of heads that hit one has a common finite
time bound for doing so. Thus the probability of a hit that
the test at $r^2$ misses tends to zero. Averaging again proves
the replacement, since the errors are bounded.

## 5. One shared word at several denominators

Each $N_a$ is uniform through $2^r$ and $z_a\equiv X\bmod2^r$,
so lifting gives a common word. A positive rational of odd
denominator cannot halve forever. Thus the displayed powers of
three do eventually clear. Use $s=\lfloor\epsilon r/2\rfloor$,
$j=J_s$, $M=2^{r-s}$. For every $a\in I_r$ we have $a\ge j$,
and the integer
$$
 B_a=3^{a-j}T^s z_a=3^{a-j}V_s+N_a/2^s
      \equiv 3^{a-j}T^s X\pmod M
$$
has a residue known from $j$ and the suffix. The fair affine
recursion gives $\mathbb E V_s=s/4$, since the mean slope
is one and the mean addition is $1/4$. By Markov's inequality
and a union bound over the uniform numerators, with probability
$1-o(1)$,
$$
 V_s\le2^{\epsilon r/8},\qquad
 N_a/2^r\le1-2^{-\epsilon r/4}\quad(a\in I_r).
$$
On this event $3^{a-j}V_s/M\le2^{-3\epsilon r/8}$ and every
$B_a$ is its positive representative through $M$. Recover
$T^s z_a$ by division and continue deterministically. Apply (1)
with $d=e=0$ to these reconstructed data together with $J_r$,
then charge the reconstruction failure on the original sample.
This proves (5).

To prove (6), choose $\epsilon$ small enough in (5) to separate
$C_0$ from the remaining labels and $J_r$. When $m=0$ this
suffices, or use (1) with $s=r,d=e=0$ if $A$ is absent.
Otherwise stop just after the $a_1$-th odd departure at date
$H_1$. Except with probability $o(1)$,
$|H_1-2a_1|\le r^{2/3}$ by binomial concentration. Conditional
on each such stopped prefix, the remaining word of length
$R=r-H_1$ is fair. For all remaining exponents $a$,
$$
 R-\theta(a-a_1)\ge\gamma(1-2\alpha_1)r+o(r).
$$
The same reconstruction now gives $3^{a-a_1}T^{H_1}z_a$
as the positive representative through $2^R$ of
$3^{a-a_1}$ times the suffix representative. Indeed, take
$0<c<\gamma(1-2\alpha_1)$, so the left side is at least $cr$
eventually. With probability
$1-o(1)$ all $V_i$ for $i\le r$ are at most $r^4$ by summing
their first moments, and all these $N_a/2^r$ are at most
$1-2^{-cr/2}$. The offset divided by $2^R$ is then at most
$r^4 2^{-cr}$.

We charge this error unconditionally. Apply induction to the
ideal fair suffix given the stopped prefix, **before** selecting
any reconstruction event. The exponents become $a-a_1$ with
limiting ratios $(\alpha_i-\alpha_1)/(1-2\alpha_1)$ and final
ratio $1/2$ if present. The error is uniform over the indicated
stopping dates, since any sequence of them has these limits.
Add $a_1$ to the suffix count and average over prefixes.
Replacing the model marginal of the count and optional last
label by the actual marginal costs $o(1)$ by the same coupling.
This proves (6).

## 6. The last denominator

We prove (7) on the same probability space. The numerator
$N_A$ is uniform and induces the shared fair word. For its
affine offsets at deterministic dates $i\le r$,
$$
 T^i z_A=V_i+3^{J_i-A}N_A/2^i,\qquad
 \sup_{r,i\le r}\mathbb E\sqrt{V_i}<\infty .
$$
The square root bound follows by subadditivity since the mean
square root of a fair slope is $(1+\sqrt3)/(2\sqrt2)<1$.
Here and below the conditional errors in (7) are averaged.
Equivalently we estimate joint total variation with $\mathcal F$
retained, since both laws use its actual marginal.

Set $w=(rL)^{1/4}$, so $\sqrt L=o(w)$ and $w=o(\sqrt r)$.
The maximum binomial atom bound gives
$\Pr(|B|<2w)=O(w/\sqrt r)=o(1)$, and $B=o_{\Pr}(L)$ by
the choice of $L$. The last $L$ bits have count within $w/4$
of $L/2$ with probability $1-o(1)$. Thus up to negligible
probability, on the nonnegative side $r-L<H\le r-w$.
Indeed $J_{r-L}<A$ and $J_r-A>w$ there. On the negative
side $D'=A-J_r\ge w$ and $D'=o_{\Pr}(L)$.

### Early integer arrival

On the nonnegative side retain each stopped prefix to $H=i$
in the indicated range. The sign is then known and we impose
no restriction on the later bits. The numerator in this class
is $u+2^i m$, $1\le u\le2^i$, $0\le m<2^{r-i}$. Thus $T^i z_A$
is uniform on consecutive integers with first value
$V_i+u/2^i\in[1,1+V_i]$. Starting that interval at one costs
at most $\min(1,2^{i-r}V_i)$ in total variation. Its mean cost
over all these prefixes is at most
$$
 \sum_{i\le r-w}2^{(i-r)/2}\mathbb E\sqrt{V_i}\ll 2^{-w/2}.
$$
The interval lengths tend uniformly to infinity. Apply L13778
to get $\pi$ for the tilted head with error $o(1)$.

### Late arrival and rounding

On the negative side condition on $\mathcal F$ and the number
of ones in the final $L$ positions. Their order is uniform.
Put $q=3^{D'}$, $t'=128D'$. We may discard the negligible
cases $D'<w$ and $t'>L/2$. Integrality gives the exact formula
$$
 qT^r z_A=qV_r+N_A/2^r=\lfloor qV_r\rfloor+1,                  \tag{10}
$$
including the upper endpoint $N_A=2^r$. We compare this
numerator with masses $q^{-1}f(y/q)$ for all positive $y$.

Write $p$ for the proportion of ones in the final $L$ bits.
The cost of coupling their last $t'$ bits to fair ones is at
most
$$
 O\big(t'/L+\sqrt{t'}\,|p-1/2|\big).
$$
Indeed after $i$ draws without replacement the remaining
proportion has mean $p$ and variance $ip(1-p)/((L-i)(L-1))$.
Conditional Bernoulli divergence from a fair bit in natural
logarithms is at most four times the squared bias. The entropy
chain rule and Pinsker's inequality give the bound by summing
over $i<t'$. Since $\sqrt L|p-1/2|=O_{\Pr}(1)$ and
$t'/L=o_{\Pr}(1)$, the cost clipped at one tends to zero in
mean.

For the comparison use a stationary real recursion driven by
these fair bits with independent initial law $f$. To see
stationarity, expand its affine offset backwards under an
infinite fair sequence. The successive ones have positions
$L_i$, giving precisely the series defining $f$ in L13786.
The envelope $f(x)\ll(1+x)^{-2}$ gives a finite half moment.

The two older contributions at date $r$ must be controlled
on the scale $q^{-1}$. Restrict to $p\le13/25$, a loss of
$o(1)$. On any $i$ specified positions in the last $L$ bits,
the expected square root of the product of slopes is at most
$$
 \left(\frac{1+(\sqrt3-1)p}{\sqrt2}\right)^i
       \le (49/50)^i .
$$
Expand the product. The probability that $j$ specified bits
are ones is at most $p^j$ by sampling without replacement.
Sum the square roots of the older affine additions, each
bounded before propagation, and include $V_{r-L}$. The expected
square root of the part coming from before the last $t'$ bits
is at most $O((1+\sqrt{V_{r-L}})(49/50)^{t'})$. This does
not require independence of the two parts. The stationary
side has bound $O((49/50)^{t'})$ by the same estimate.

Consequently the probability of either older part exceeding
$q^{-2}$ is $O((1+\sqrt{V_{r-L}})q(49/50)^{t'})$ before
selecting a successful coupling. Its mean vanishes since
$D'\ge w$ and $3(49/50)^{128}<1$, using
$(1-1/50)^{128}\le\exp(-128/50)$. The stationary output lies
within $2q^{-2}$ of a boundary $j/q$ with probability
$O(q^{-1})$ by summing
the density envelope. Off these exceptional events the coupled
rounded cells coincide. Their stationary cell masses differ
from $q^{-1}f(y/q)$ in summed absolute error $o(1)$ as
$q\to\infty$. Indeed left continuity gives continuity almost
everywhere, and the envelope allows dominated convergence for
the right endpoint step functions. This proves the comparison
for (10) in mean.

### From a full grid to odd sites

Here is a reduction to the interval version of L13786. For
$D'\to\infty$, strip leading twos from $y/q$ with weights
$q^{-1}f(y/q)$ and take $D'$ actual odd returns. We show that
the resulting odd integer law tends to $\nu$ in summed
absolute error. Grouping by $j=v_2(y)$ gives on odd numerators
$z$ the weights $2H_j(z/q)/q$, where
$H_j(x)=f(2^j x)/2$. Their total is $O(2^{-j})$ uniformly in
$q$ by the decreasing envelope and integral comparison.
For each fixed $j$ the limiting mass is
$\int H_j=2^{-j-1}$ by Riemann sums and the envelope.
It suffices to treat each fixed $j$.

Consider first real inputs with density $H_j$ and independent
successive gaps with probabilities $2^{-g}$, acting by
$x\mapsto(3x+1)/2^g$. These almost surely enter $[1,2]$,
allowing time zero. The half moments stay bounded since the
mean square root multiplier is
$\sqrt3/(2^{3/2}-1)<1$. For $0<x<1$ two gaps of one suffice
to enter by the second step. For $2<x\le B_1$ a gap
$\lfloor\log(3x+1)\rfloor$ enters with probability at least
$1/(3B_1+1)$. Thus if $s_i$ is the mass still avoiding the
interval through step $i$, then for fixed $B_1>2$,
$$
 s_i-s_{i+2}\ge c_{B_1}\big(s_i-O(B_1^{-1/2})\big),
 \qquad c_{B_1}>0 ,
$$
where the implied constant is independent of $B_1$. Send $i$
and then $B_1$ to infinity.

For a fixed list of gaps giving first entry at step $i$,
the resulting subdensity $H'$ on $[1,2]$ is obtained by
restricting to the required intervals at each step and using
$$
 H(x)\longmapsto \tfrac13 H((2^g x-1)/3).
$$
The formula includes the gap probability and the Jacobian.
It gives a bounded Riemann integrable function there, including
the empty list case. On the actual odd grid the weights on
this list at step $i$ are **exactly**
$2H'(z/3^{D'-i})/3^{D'-i}$ on odd $z$, for $D'\ge i$.
Indeed the inverse numerator from denominator $3^{a-1}$ to
$3^a$ is $2^g z-3^{a-1}$. When positive it is odd and has
exactly the prescribed gap. The normalization accounts for
the factor $1/3$.

L13786 at final denominator one takes these weights through
the remaining $D'-i$ odd returns to $(\int H')\nu+o(1)$ in
summed absolute error. Its continuous density of bounded
variation suffices here by approximation. Approximate $H'$
in integral norm by nonnegative continuous piecewise linear
functions supported on $[1,2]$. The absolute errors also
converge in grid sums to their integrals by Riemann
integrability. Scale the result for a probability density
and use contraction under the remaining returns. Finitely
many first entry lists account for arbitrarily near full
mass in the real experiment. Their sampled masses converge
to the same integrals, so the remaining grid mass is also
arbitrarily small. Sum first over these lists and then over
$j$, using the uniform tail bound. This proves the reduction.

The resulting odd site is the first odd site at or after
date $H$. Each leading halving strictly decreases the tilted
value, so taking $P$ there gives precisely $P(T^H z_A)$.
Contraction gives $P_*\nu$ on the late side, proving (7).
Finally $2B$ has mean $r-2A$ and variance $r-L$. The binomial
central limit theorem, or concentration at infinite limits,
gives the weights $\Phi(t)$ and $1-\Phi(t)$. Taking components
preserves the label of the tilted head.

## 7. What the state comparison cannot distinguish

Let $G$ agree with $T$ off a fixed set $S$ having at most
$U^{o(1)}$ elements through $U$. First take uniform positive
starts through $U$ and a date $h$ with
$\gamma h\le(1-c)\log U$ for fixed $0<c<1$. If $T$ reaches
$S$ by then, the endpoint under $T$ belongs to
$$
 \{T^j y:0\le j\le h,\ y\in S,\ y\le 2^h U\}.
$$
The set has size $U^{o(1)}$. Section 1 with a power of three
of logarithm $(1-c/2)\log U+O(1)$ gives probability $o(1)$.

Use the assumptions of (3). Choose a fixed $0<\lambda<\eta$
small enough that $(1-\gamma)s-e-\gamma\lambda r\gg r$. Set
$$
 t_0=n+\lceil(1-\gamma)b/\gamma+\lambda r\rceil .
$$
For the original sample $r-\gamma t_0\gg r$. For the model,
uniformly on $|k-n/2|\le r^{2/3}$,
$$
 \log\lfloor3^k/2^e\rfloor-\gamma(t_0-n)
      =(1-\gamma)s-e-\gamma\lambda r+o(r)\gg r .
$$
Thus switching to $G$ costs $o(1)$ in each experiment up to
$t_0$, including all dates in the separation range. For later
dates in the upper comparison, apply (3) at $t_0$ with margin
$\lambda r$ and continue both exact states by $G$. The count
updates deterministically and the distance cannot increase.

We construct the two maps. Take a primitive word of length
$p$ ending in a one with $j$ ones and $3^j>2^p$. Its affine
map $(3^j x+B_1)/2^p$ fixes the negative rational
$\xi=B_1/(2^p-3^j)$ of odd denominator. Its parity word
repeats, since $3^j x+B_1\equiv0\bmod2^p$ specifies precisely
the required parity class. For any fixed $D\ge\max(2,p)$ let
$L=2^{D+p}$ and take $u_0$ arbitrarily large, positive, prime
to three and congruent to $\xi$ modulo $L$. Put
$$
 v_i=T^{p-1}u_i,\qquad
 u_{i+1}=\min\{u\ge T v_i:u\equiv\xi\bmod L\}.
$$
Then $u_{i+1}>(3^j/2^p)u_i$. The $v_i$ are odd. The two
maps change only their outgoing steps, sending $v_i$ to
$u_i$ and $u_{i+1}$ respectively. Different phases have
different length-$p$ words under $T$ by primitivity and the
precision $D\ge p$. At a fixed phase the inputs increase
geometrically by the common affine formula, up to its bounded
constant. Thus all changes occur at the intended sites and
there are $O(\log(2U))$ of them through $U$.

From $u_i$ one map cycles and the other escapes. At every
initial value both give the same parities forever, since after
the first changed site both repeat the same word. Both new
outputs agree with $T v_i$ modulo $2^D$ by the affine formula,
so every start keeps its first $D+1$ ordinary shortcut parities.
Indeed the map $T$ loses at most one bit of agreement at a
step, and each perturbation is divisible by $2^D$. For the
escaping map the change at an odd output is nonnegative and
less than $L$.

Finally $v_0$ is prime to three. If $j\ge2$ it follows an
earlier odd departure and subsequent halvings preserve this
property. For $j=1$ expansion forces $p=1$. By L13795 applied
to $v_0$ with no congruence restriction, a fixed fraction
$\delta>0$ of starts through $2^r$ reach $v_0$ under $T$ by
$8r$ for large $r$, since $3\ln2/\ln(4/3)<8$. They have
reached some changed site by then under either map. On the
periodic parity tail the mean of $w_i+w_{i+1}-1$ is
$2j/p-1>0$. For any initial ordinary segment of length $h$,
$1\le T^h X\le 2^{r+2J_h-h}$, so the sum of that score is
at least $-r-1$ by the two boundary bits. This also applies
up to the first changed site. Any partial period costs only
$O(p)$. Averaging through $K$ with $r=o(K)$ gives lower
limiting mean at least $\delta(2j/p-1)$ for both maps.
