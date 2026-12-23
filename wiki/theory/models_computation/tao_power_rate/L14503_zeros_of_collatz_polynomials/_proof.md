---
name: theory/models_computation/tao_power_rate/L14503_zeros_of_collatz_polynomials/_proof
desc: |
  Read the orbit from both ends to locate the outlying zeros.
  Extend a path by consecutive odd steps or reverse halvings to
  place zeros. Count prescribed blocks for mixtures of circles.
tags: []
sources:
  - "M. Hohertz and B. Kalantari, Collatz polynomials: an introduction with bounds on their zeros, arXiv:2001.00482v2 (2020), definition"
  - "M. Hohertz, Bounds for zeros of Collatz polynomials, with necessary and sufficient strictness conditions, arXiv:2012.08006v4 (2022), section 5, questions 3 to 5"
  - "C. P. Hughes and A. Nikeghbali, The zeros of random polynomials cluster uniformly near the unit circle, arXiv:math/0406376v3 (2007), Theorems 1 and 5 (comparison)"
  - "Z. Kabluchko and D. Zaporozhets, Universality for zeros of random analytic functions, arXiv:1205.5355v1 (2012), Theorems 2.9 and 2.10 (comparison)"
created: 2026-12-23T17:24:14Z
updated: 2026-12-23T17:24:14Z
---

# theory/models_computation/tao_power_rate/L14503_zeros_of_collatz_polynomials/_proof

***

For [[theory/models_computation/tao_power_rate/L14503_zeros_of_collatz_polynomials/_index|L14503]]
write $J_l$ for the number of odd departures before step $l$.
We use the strict arrival and first-minimum estimates in
the proof of L14158. Their statements in the paper are
`strict_bands_measure`, `strict_size_law` and `first_visit_minima`.
We give the reductions because uniformity in the target matters
for extending a path.

## 1. Suffixes of strict arrivals

Read a first visit backwards as $v_0=y,\ldots,v_t=x$.
Let $k_i$ count odd sites among $v_1,\ldots,v_i$. The product
bound `first_arrivals_uniform_size` gives
$$
 D_*y2^i3^{-k_i}\le v_i\le y2^i3^{-k_i}
$$
for an absolute $D_*>0$. The bound also holds on every subpath
with its own endpoint, since the sites are distinct. The visit
is strict if $v_i>2^{i/16}y$ for every $1\le i\le t$. Such
arrivals through $X$ number at most $CX/y$ and for fixed $y$
prime to three their density is at least $c/y$ for absolute
positive constants. The lower bound follows by integrating
the strict offset law over $(0,1/4)$.

Fix $0<\epsilon<1/4$. Among strict arrivals the cost of seeing
$|k_i-i/2|>\epsilon i$ or no adjacent odd pair in the first $i$
reversed steps for some $i\ge L$ is
$O_\epsilon((X/y)\exp(-c_\epsilon L))$. Here and below the
positive exponential constant may decrease.

To prove this, inspect the first $b=\lfloor r/64\rfloor$
forward bits at $v_r$ for large $r$. Call the block bad if
the odd fraction differs from $1/2$ by more than $\epsilon/2$
or there is no pair $11$. Let $q$ be the largest minimizing
index of $2^{-i/16}v_i$ for $r\le i\le t$. Put $u=v_q$.
The path from $x$ to $u$ is strict by this tie rule. So is
the path from $u$ to $y$ by assumption.

For $h=q-r\le r/64$ the bad block lies in the first $h+b\le q/16$
forward bits from $u$. The fraction of bad binary words is
exponentially small in $q$ by the binomial bound and by testing
disjoint pairs for $11$. For $h>r/64$ we have $h>q/65$.
Take $b'=\lfloor q/128\rfloor$. Minimality gives
$T^{b'}u\ge2^{-b'/16}u$, so the product bound gives
$3^{J_{b'}(u)}\ge D_*2^{15b'/16}$. For large $q$ this requires
more than $0.55b'$ odd steps. Again the proportion among fair
bits is exponentially small.

For fixed $q,r,k_q$ put $W=2^q3^{-k_q}$. Strictness implies
$W\ge2^{q/16}$. The affine formula gives
$u=(y-U)W$, with $0\le U<8$ because the odd step at depth
$i$ contributes $3^{k_i-1}2^{-i}\le2^{-i/16}/3$. Thus the
possible $u$ lie in an interval of length $8W$, covered by
complete parity periods of total length $O(W)$ for the bits
tested. Each word of a given length corresponds to one binary
residue by the parity bijection. Count all candidates there,
then use $u\ge D_*yW$ for admissible sites. This bounds their
reciprocal sum by $O_\epsilon(e^{-c_\epsilon q}/y)$. Each
contributes at most $CX/u$ starts. Sum over $k_q,r\le q$ and
$q\ge\lfloor\epsilon L\rfloor$.

For each $i\ge L$ the blocks starting at $r=i$ and successively
decreasing $r$ by $\lfloor r/64\rfloor$ until it drops below
$\lfloor\epsilon L\rfloor$ cover all but at most $\epsilon i$
sites. If none fails, the total error in the count is at most
$\epsilon i$ and there is an adjacent pair. For bounded $L$
use the strict upper bound.

## 2. The two series

For visits to one the first-minimum partition gives the cycle
and disjoint sets of strict arrivals at sites $y$ in a set with
summable reciprocals. Each has a fixed remaining path to one.
The strict upper bound shows that removing all but finitely many
sites costs arbitrarily little upper density. On the rest, deleting
the fixed suffix from any final segment of length at least $L$
changes its odd fraction by $O(1/L)$ and cannot introduce $11$.
Thus, letting $X$ and then $L$ tend to infinity, the probability
of a deviation above $\epsilon$ or absence of $11$ on some suffix
of length at least $L$ tends to zero among visitors.

Prescribing a reversed prefix of length at least three ending
at $u$ means visiting $u$, since $u$ lies off the cycle. Its
limiting conditional mass is $d(u)/d(1)$ by L14158, zero when
$3\mid u$ because only doublings can precede such a site.
These are the probabilities of L14174.

In a class modulo $2^a q$ with $q$ odd, $T^a$ sends the class
to a progression of odd step $3^j q$ for the prescribed count
$j$. The indicator of visiting a fixed site is invariant except
possibly there. Thus the visiting proportion in this progression
is $d(u)$, by the odd-class estimate `odd_residue_classes`.
Indeed delay by $\lfloor(\log_2 X)/4\rfloor$ steps and apply
L13897 on the interval of image values. Only $O(X^{1/4})$
values can encounter the defect earlier. The same holds for
visits to one. Refining the binary part of the class therefore
gives independent fair parities after its prescribed bits, jointly
in the limit with the same independent inverse path. For fixed
$i$, $(T^ix)/x=3^{J_i(x)}2^{-i}+O_i(1/x)$. This proves joint
convergence of finite lists of coefficients.

The long suffix estimate passes to the inverse path by testing
finite prefixes first and then taking their union. Thus $k_i/i$
tends to $1/2$ almost surely and an adjacent odd pair occurs.
The product bound gives radius $\sqrt3$ for $B$ and controls
the tails of the reversed polynomials on smaller disks by a
geometric series of ratio $r3^{-1/2+\epsilon}<1$ at each
fixed radius $r<\sqrt3$, for sufficiently small $\epsilon$.
These properties also hold in the fixed classes since the law
of the inverse path is unchanged and the conditioning event
has positive density.

For the first $b=\lfloor(\log_2 X)/2\rfloor$ parities the
full binary periods give the same frequency control, by summing
binomial tails over lengths from $L$ to $b$. The partial period
costs $O(2^b)$ starts. For $i>b$ subtract the last $n-i$ steps
from the total count. By the suffix bound the maximum suffix
count error is $o(n)$ in probability. Here $n\to\infty$ in
probability and $(\ln x)/n\to\ln R$ by the product formula,
so $n/b$ stays bounded with probability tending to one.
Thus $J_i(x)/i$ is uniformly close to $1/2$ for all long
prefixes with the same order of limits. Apply the product bound
through step $i$ and the strong law for the fair bits. This gives
the radius $R$ for $A$ and the uniform tail estimate on smaller
disks. Truncation gives joint convergence of the series. By the
uniform product approximation in the proof of L14174, one can
retain the correction as well. By L14174(2), for each fixed $P>0$
the phase $[-\log_2 D]_P$ almost surely determines the inverse
path. The path and phase are independent of the fair bits.

## 3. From series to zeros

Uniform convergence on compact sets to a function not identically
zero gives convergence of zero counts against continuous functions
of compact support, by small circles and the argument principle.
Both limits have constant term one. Use $z=2/w$ outside.

For $F(w)=A(2w/3)$ or $B(w)$, coefficients $a_j$ decrease weakly
from one to zero, with two adjacent strict drops almost surely.
These come from adjacent even steps in the first case and odd
steps in the second. In
$$
 (1-w)F(w)=1-\sum_{j\ge1}(a_{j-1}-a_j)w^j
$$
the drops sum to one. Cancellation for $|w|\le1$ requires
$w^j=1$ at every drop, hence $w=1$, where $F$ is positive.
For the finite reversed polynomial there is a final drop to
zero. The same argument excludes $|w|<1$, so $|z|\le2$ for
every original zero.

The number outside any fixed neighborhood of the circle of
radius $R$ is therefore bounded in probability by the convergence
of the two counting measures. For every fixed $j>0$ the sum
of the $j$th powers of the zeros is $O_j(1)$ by Newton's identities
since $P_x$ is monic and $T^{n-i}x\le2^i$. Dividing by $n$ and
using concentration of the moduli gives vanishing normalized
Fourier coefficients at nonzero integer orders. Trigonometric
approximation gives the uniform circle measure.

Adjoin $R$ to the finite list of moduli. By the preceding limit
this changes the extremes by terms tending to zero in probability.
Ignore the band $R-\eta<|z|<R+\eta$ at a further cost at most
$\eta$. Take a sequence $\eta\downarrow0$ on whose boundary
circles the limiting measures have no atoms almost surely. Such
radii exist by Fubini since each zero set is countable. Convergence
on the remaining compact regions gives the two independent limits.
Their strict bounds follow from local finiteness and the drop
argument.

## 4. Prescribing disks

For $F(u)=\sum c_i u^i$ equal to $A$ or $B$ take $(\beta,r_0)$
equal to $(3/2,R)$ or $(1,\sqrt3)$ respectively. In either case
$c_i^{1/i}\to 1/r_0$ almost surely. After any sufficiently long
prefix of positive probability we can realize an arbitrary finite
number of ratios $\beta$ with positive probability. For $A$ use
odd steps beyond the fixed bits. For $B$ double the last site,
which is off the cycle and prime to three after $1,2,4,8$.
Each resulting prefix has positive mass.

Fix $1/\beta<q<r_0$. After any such prefix ending at $n$ there
is positive conditional probability of having
$c_{n+i}/c_n\le Kq^{-i}$ for every $i\ge0$, with $K=K(q)$.
For $A$ independence gives the same law for the ratios and
the root limit makes their weighted supremum finite almost surely.
For $B$ let $y=V_n$. Work with unrestricted starts, since this
inverse law is common to all classes. Choose $0<\epsilon<1/4$
with $q<3^{1/2-\epsilon}$. The strict lower bound $c/y$ and
Section 1 leave lower density at least $c/(2y)$ of strict
arrivals at $y$ with odd fraction at least $1/2-\epsilon$ in
every suffix of length $i\ge L$ to $y$, for fixed $L$ independent
of $y$. They reach one by the given path from $y$. Thus
$V_{n+i}/(2^iy)\le3^{-(1/2-\epsilon)i}$ at these lengths
and is at most one otherwise. With $K=q^L$ this gives the
inequalities through any fixed depth together with the prefix
with probability at least $c/(2yd(1))$. Too-short starts are
finite for each fixed depth. Take the decreasing intersection.

In each of a finite list of open disks in $1/\beta<|u|<r_0$
choose a point of modulus distinct from the others. Order by
increasing modulus. Shrink the disks about these points so each
lies inside all subsequent circles. Suppose the condition of
at least $k$ zeros in each previous disk has positive probability.
Choose a realization satisfying it, the coefficient limit and
positivity of all its finite prefixes. At the next radius $s$,
freeze the coefficients through $m$ and take successive ratios
$\beta$ to the first $n>m$ with $c_ns^n\ge1$. As $m\to\infty$
we have $n-m\to\infty$ and $c_ns^n<\beta s$ eventually.
Fix $q$ between $s$ and $r_0$ and take any continuation satisfying
the bound just proved. The new function is
$$
 F_m(u)=F_{\le m}(u)+c_n u^n H_m(u),\qquad
 H_m(u)=\sum_{i=0}^{n-m-1}(\beta u)^{-i}
          +\sum_{i\ge1}(c_{n+i}/c_n)u^i.
$$
On $1/\beta<|u|<q$ the functions $H_m$ are locally uniformly
bounded, so $F_m$ converges to $F$ on compact subsets below
radius $s$ in the annulus. Earlier zeros persist in the required
numbers.

If some continuations fail for arbitrarily large $m$, choose
such a sequence with $c_ns^n$ convergent and $H_m$ locally
uniformly convergent after passing to a subsequence. The limit
$H$ has Laurent constant one. Choose $k$ distinct points on
the new arc at which both $F$ and $H$ are nonzero. Near each
point $u_0$ the equation
$$
 (u/s)^n=-F_{\le m}(u)/(c_ns^n H_m(u))
$$
has a solution for large $m$. Indeed the right side converges
uniformly on a small closed disk to a nonvanishing analytic
function, hence has analytic logarithms $g_m$ bounded uniformly
there. Choose integers $a_m$ with $s e^{2\pi i a_m/n}\to u_0$.
Then $s\exp((g_m+2\pi i a_m)/n)$ converges uniformly to $u_0$.
It has a fixed point inside by Rouché's theorem. Use disjoint
small disks to obtain $k$ roots. This contradicts failure. The
extension properties complete the induction.

Each given disk meeting the closed annulus contains an open disk
strictly on one side of $R$ in its interior. Use $A$ for the
inner list and $B$ after inversion for the outer list. Independence
gives positive joint probability. Having the prescribed counts
or more in the open disks is open for the two counting measures.
Convergence in law gives positive lower probability. The visitors
in the class have positive density, so this proves the lower density
claim. Testing additional disks in punctured neighborhoods gives
accumulation at every point of the annulus.

For the converse let $a_j=(2/3)^j T^jx$, $a_{n+1}=0$. At a
root of modulus $r<2/3$ put $v=3r/2$. The drop identity gives
$$
 x\le\sum_{j=0}^n|a_j-a_{j+1}|v^{j+1}
 \le vx+2\sum_{j=0}^{n-1}(a_{j+1}-a_j)_+v^{j+1}
 <vx+r/(1-r).
$$
Here the increase at an odd step is $(2/3)^j/3$. This gives
the stated finite bound and excludes accumulation below $2/3$.

## 5. Fixed degree

By L14149 the number of starts on level $n$ is $(4/3)^{n+o(n)}$.
For any nonempty subset of the level, let $p_i$ be the odd
probabilities at times $i<n$ under its uniform law. Since the
word and target determine the start, L14302 bounds the binary
logarithm of its size by $\sum g(p_i)+o(n)$. The concave
function $g$ has unique maximum $\log_2(4/3)$ at $1/4$.
Fix $\epsilon>0$. If $J_j-j/4\ge\epsilon n$ on the subset,
then $j\ge\epsilon n$ and the average probability on those $j$
times is at least $1/4+\epsilon$. Concavity gives a loss of at
least $c_\epsilon n$ in the entropy bound. The argument below
$j/4-\epsilon n$ is the same. Taking the union over $j$ costs
only a factor $2n$.

With $r=R_0$ for this sampling or $r=R$ for Section 2, the product
bound therefore gives
$$
           \ln T^jx=(n-j)\ln r+o(n)
$$
uniformly in $j$ in probability, with exponentially small exceptional
fraction at any fixed tolerance times $n$ in the fixed-degree case.
For fixed $v>0$ the log of the sum $P_x(v)$ differs from the log
of its largest term by at most $\ln(n+1)$. Dividing by $n$ gives
limit $\max(\ln r,\ln v)$. Subtract half the sum of the logarithms
of the constant and leading terms of $P_x(vz)$, divided by $n$.
This gives the asserted limit and boundedness gives convergence
in mean since $T^jx\le2^{n-j}$.

For zeros $\zeta_i$ the circle average of $\ln|P_x|$ at radius $v$
is $\sum\ln\max(v,|\zeta_i|)$, bounded by $\ln P_x(v)$.
Since $\prod|\zeta_i|=x$, we have
$$
 \sum_i|\ln(|\zeta_i|/v)|\le 2\ln P_x(v)-\ln x-n\ln v.
$$
For $v=R_0$ this proves radial concentration. Newton's identities
as in Section 3 give weak convergence along every sequence with
maximum count error $o(n)$. Hence each fixed weak neighborhood
contains every law with small enough fixed tolerance for large $n$.
Otherwise a diagonal sequence contradicts convergence. This gives
the exponential exceptional bound.

## 6. Mixtures

Take a finite distribution of distinct increasing interior radii
$r_i$ with positive masses $b_i$. Assign consecutive blocks of
length $b_i n+O(1)$, subdividing each as evenly as possible
into $\lfloor\sqrt n\rfloor$ pieces. In a piece of length $l$
prescribe exactly $\lfloor l p(r_i)\rfloor$ odd steps. Work
backwards from one. At each target prime to six, L14148 with
constant profile $\lfloor l p(r_i)\rfloor/l$ gives a set of starts
prime to six with every earlier site strictly above the target,
and size between $2^{l(f(p(r_i))-\eta_n)}$ and
$2^{l(f(p(r_i))+\eta_n)}$ for a common $\eta_n\to0$. Indeed
the fractions lie in a fixed compact interval inside $(0,p_*)$.
Multiplying these bounds gives the desired exponent. All resulting
paths are first visits and the forward path recovers every choice.

Rounding and a partial piece change cumulative counts by
$O(\sqrt n)$. Thus for the increasing step function $r(u)$
with values $r_i$ on intervals of lengths $b_i$, uniformly in $j$,
$$
 n^{-1}\ln T^jx=h(j/n)+o(1),\qquad
 h(t)=\int_t^1\ln r(u)\,du.
$$
The largest term for positive $v$ gives
$$
 n^{-1}\ln P_x(v)\to\max_t(h(t)+t\ln v)
             =\int\ln\max(v,r)\,d\lambda(r)=V(v).
$$
For any subsequential weak limit $\nu$ of the zero probabilities
write $U(z)=\int\ln|z-w|\,d\nu(w)$. Such limits exist by the
bound two. Average $\ln|P_x|/n$ over a circle about $z$ of radius
$\delta>0$. The kernel becomes $\ln\max(\delta,|z-w|)$, continuous
and bounded on the closed disk of radius two in $w$. By positivity
the average is at most $\ln P_x(|z|+\delta)/n$. Take limits and
then $\delta\downarrow0$ to get $U(z)\le V(|z|)$. At $z>0$
the average dominates the value at $z$, giving equality.
On each region off the prescribed circles $U-V$ is subharmonic,
nonpositive and zero at some interior point, hence identically zero.
The potentials agree almost everywhere. Since $V$ is the potential
of the prescribed mixture by the circle average, the distributional
identity $\Delta\ln|z-w|=2\pi\delta_w$ identifies $\nu$. This
argument holds for every choice of starts. Approximate an arbitrary
law by interior finite ones and choose successively longer degree
ranges with both weak error and exponent error tending to zero.

Conversely suppose the weak limit is the prescribed mixture. Then
$n^{-1}\ln P_x(v)\to V(v)$ for each positive $v$. For the upper
bound average on a small circle about $v$ as above and for the
lower bound average at radius $v$ about zero. At each non-atom
cut $v$ the derivative of $V$ with respect to $\ln v$ is
$t=\lambda((0,v))$. Every index $j$ of a largest term satisfies
$j/n\to t$. Indeed its normalized slope lies between the left
and right difference quotients of the normalized maximum log term
as a function of $\ln v$, which tends pointwise to $V$.
It follows that $n^{-1}\ln T^jx$ tends to
$\int_{r>v}\ln r\,d\lambda(r)$. By the product bound,
$$
 \frac{J_n-J_{\lfloor nt\rfloor}}n\to\int_{r>v}p(r)\,d\lambda(r).
$$
These limits are uniform over the sets by arbitrary selection.
Partition the radius range with finitely many non-atom cuts
including points beyond both ends. In the corresponding blocks
of times, the mean odd fractions under the uniform law tend to
the bin averages of $p$ for every positive-mass bin. Bins of zero
mass have zero length. Apply L14302 once to the entire word.
On each block concavity bounds its contribution per original
step by the bin mass times $g$ of the bin average, up to $o(1)$.
Refine the partition and use continuity. This gives the asserted
upper exponent.
