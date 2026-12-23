---
name: theory/models_computation/tao_power_rate/L14315_ancestry_of_heavily_visited_integers/_proof
desc: |
  Approximate visitor densities by positive sums on finite
  ternary cylinders. Identify their limit and compare all short
  inverse words on one ternary argument. Control the entire
  mass off a stopped path and couple nested stopping rules.
tags: []
sources: []
created: 2026-12-23T00:45:21Z
updated: 2026-12-23T00:45:21Z
---

# theory/models_computation/tao_power_rate/L14315_ancestry_of_heavily_visited_integers/_proof

***

We prove [[theory/models_computation/tao_power_rate/L14315_ancestry_of_heavily_visited_integers/_index|L14315]].
We use the tilted minimum law of L13778, the strict arrival and
progression estimates of L13814, and the ternary density law
of L13779. The first part constructs a common approximation for
integers and ternary Haar measure. The second part uses it on
all branches before conditioning on a large value.

## 1. Visitors before the minimum

Put $\rho=1/128$, $\theta=\log_2 3$, $\beta=1-\theta/2$,
so $c=\beta\ln2$. Let $h(x)$ be the first date minimizing
$2^{\rho i}T^ix$ and put $P(x)=T^{h(x)}x$. Since all states are
positive, $h(x)\le128\log_2 x$. There is no repeat through this
date. A repeat would put the minimizing site at an earlier date
with smaller tilted value. A head is a site $z$ with $h(z)=0$.
By L13778 the distribution of $P(x)$ for uniform starts through
$U$ converges in total variation to a law $\pi$ supported on
heads, with $\pi(z)\ll1/z$. Define
$$
 M(y)=\sum_z\pi(z)\mathbf1_{\{\exists i\ge0,\ T^iz=y\}}.
$$
This is the limiting probability of a visit at or after the
minimum. At a periodic site it already counts every visitor.
At a nonperiodic site a visit strictly before the minimum is
disjoint from a visit at or after it.

For odd $w$ write $\mathcal A_w$ for the odd strict arrivals
of L13814. They have $T^r x=w$ with
$T^i x>2^{\rho(r-i)}w$ for $0\le i<r$, including $x=w$ at $r=0$.
Write $S_U(w)$ for the proportion of **all** starts through $U$
making a strict arrival. With $b_w$ of L13814,
$$
 S_U(w)\ll 1/w,\qquad \lim_{U\to\infty} S_U(w)=2b_w/w.            \tag{5}
$$
In fact L13814 (1) gives the count of odd starts in the form
$(b_w+o(1))U/w$ as $U/w\to\infty$. For bounded $U/w\ge1$ the
length is bounded by $128\log_2(U/w)$, with at most two inverse
choices per step, and for $U<w$ the count vanishes.
Stripping initial powers of two preserves strictness since each
such step strictly decreases the tilted value. Summing the odd
counts with cutoffs $U/2^a$ gives (5) by a geometric majorant.
The constants $b_w$ are bounded above and below by positive
absolute constants on units modulo three, and vanish on nonunits.

For $j\ge0$, $k\ge1$ let $\mathcal W_{jk}(y)$ consist of odd
positive $w$ with
$$
 T^jw=(2^k y-1)/3,\qquad
 2^{\rho i}T^i w\ge w\quad(1\le i\le j),\qquad j+k<h(w).          \tag{6}
$$
On a visit to $y$ before the minimum choose the last odd departure
strictly before entry. Its site has the displayed form, with $k$
steps to $y$. If absent, the start is $2^a y$ and this case has
zero limiting density for fixed $y$. Through that odd site inclusive
take the first tilted minimum. Its site $w$ is odd since an even
step lowers the tilted value. The prefix to $w$ is strict and
the weak tests in (6) extend only to the last odd departure.
Conversely a strict arrival at date $r$ has its global minimum at
$r+h(w)$. Concatenating (6) gives the required visit, with the
two cuts forced. Thus at finite $U$ the contributions are disjoint
and have weights $S_U(w)$.

We justify taking limits over these cuts. Write
$U_{jk}(y)=\sum_{w\in\mathcal W_{jk}(y)}1/w$. For some absolute
$\delta>0$, on $I_Y=(Y,2Y]\cap\mathbb N$, $Y\ge1/2$, we have
$$
 yU_{jk}(y)\ll 3^j2^{-k},\qquad
 \sum_{y\in I_Y}U_{jk}(y)\ll(j+1)2^{-\delta j}.                   \tag{7}
$$
Indeed $(2/3)^j2^kY\ll w\ll 2^{\rho j}2^kY$ by
$Tu+1\le(3/2)(u+1)$ and (6). For a fixed $y$ there are at most
$2^j$ inverse choices, giving the first bound. Each $w$ determines
just one $y$ for fixed $j,k$, and we need only $O(j+1)$ octaves
of $w$.

In $[2^b,2^{b+1})$ take $i=\min(j,b)\ge j/128-1$. If $J_i$
counts odd departures, the affine formula gives
$T^i w\le3^{J_i}(2^{-i}w+1)$ by summing the odd additions.
Thus $\theta J_i\ge(1-\rho)i-1$. For large $i$ this requires
$J_i\ge3i/5$, since $\theta<8/5$. Every $i$-bit parity word
occurs once per complete block of $2^i$ starts. Indeed lifting
a length-$i$ prefix by adding $2^i$ to its start changes
the output by the odd integer $3^{J_i}$, giving the opposite
next bit. A fair binomial tail bounds
the fraction passing by $O(2^{-\delta_0 i})$ for some
$\delta_0>0$, including bounded $i$ with a larger constant.
Weighting by $1/w$ proves (7).

When $k>4j$ the first bound summed on $I_Y$ is
$O(2^{-(j+k)/3})$. For $k\le4j$ use the second. Thus the sum
over $I_Y$ and $j+k>J$ is $O(2^{-\delta_1 J})$ with some
absolute $\delta_1>0$. By (5) this suffices also at each fixed
site to pass to the limit in the finite decomposition. In
particular the natural densities exist, with
$$
 \lambda(y)=M(y)+\mathbf1_{\{y\ {\rm nonperiodic}\}}
       \sum_{j,k}\sum_{w\in\mathcal W_{jk}(y)}2b_w/w.              \tag{8}
$$

## 2. Removing the paths from heads outside a small set

The same parity count with $i=b$ shows that there are
$O(Z^{1-\delta_2})$ heads through $Z$ for some $\delta_2>0$.
Also for $s=\lceil\log_2(2Y+1)\rceil$,
$|T^s I_Y|\ll Y^\alpha$ for some $\alpha<1$. Indeed starts
with more than $3s/5$ odd steps are at most an exponentially
small fraction of the complete block through $2^s$, and the
rest have images at most $2\cdot3^{3s/5}$, with $3^3<2^5$.
Since $T$ is injective on the union of cycles, at most
$O(Y^\alpha)$ sites in $I_Y$ are periodic.

For $0<r\le1$, counting each site at most once per path even
on a cycle gives
$$
 \sum_{y\in I_Y}\min(M(y),r)
       \le r|T^s I_Y|+s\sum_z\min(\pi(z),r).                       \tag{9}
$$
First truncate to finitely many paths of finite length. Denote
their visitor weights clipped at $r$ by $b(y)$ and their source
weights by $\mu(y)$. Each visitor starts at $y$ or visits one
of its parents, so $b(y)-\sum_{Tx=y}b(x)\le\min(\mu(y),r)$.
These differences sum to zero, so their negative parts sum to
at most $\sum_z\min(\mu(z),r)$. Summing over $TJ$ for a finite
set $J$ bounds $\sum_J b-\sum_{TJ}b$ by this same quantity.
Iterate $s$ times from $I_Y$, use $b\le r$ and remove the
truncations by monotone convergence.

Splitting at $1/r$, the head count and $\pi(z)\ll1/z$ give
$\sum_z\min(\pi(z),r)\ll r^{\delta_2}$ by summing octaves.
With $r=Y^{-1+\xi}$ and $0<\xi<1-\alpha$, (9) saves an
absolute power of $Y$. Thus $yM(y)\le Y^{-\zeta}$ outside
$O(Y^{1-\zeta})$ sites for some $\zeta>0$. We decrease such
positive exponents below as needed.

Put $J=\lfloor\epsilon\log_2 Y\rfloor$ for a sufficiently small
fixed $\epsilon>0$. Let $F_J(y)$ be the sum in (8) restricted
to $j+k\le J$, dropping the condition $j+k<h(w)$.
If a term is introduced, $y$ is within $J$ forward steps of
a head at most $2^J y$, since each step divides by at most two.
This affects $O((J+1)(2^{J+1}Y)^{1-\delta_2})$ sites. Exclude
these and periodic sites. By (7), Markov's inequality on the
omitted terms, and (9), for some $\zeta>0$ we obtain
$$
 |Q(y)-yF_J(y)|\ll Y^{-\zeta}
 \quad\text{outside }O(Y^{1-\zeta})\text{ sites of }I_Y.          \tag{10}
$$

## 3. Positive approximations on ternary digits

For a forward word $u$ of length $n$ with $i$ ones write
$B(u)=3^i2^{-n}$ and
$$
 T^n x=B(u)x+2^{-n}A(u),\qquad
 I(u,z)=\frac{2^nz-A(u)}{3^i},\qquad 0\le A(u)\le2^n3^i.
$$
The map $I(u,z)$ reads $u$ in reverse from $z$. Its domain in
$\mathbb Z_3$ is one residue modulo $3^i$. At an odd inverse step
the next trit is prescribed, then division by three leaves the
remaining trits free. At an even inverse step multiplication by
two permutes the trits. This proves the domain assertion and
shows that the inverse argument is Haar uniform conditional on
admissibility under Haar measure. For positive integer $z$ the
same congruences suffice. Doubling gives an even predecessor and
an integral $(2z-1)/3$ is positive and odd. Terms containing $I$
below are zero off their domain.

For a forward word write $J_l$ for the count through length $l$
and set
$$
 D_l=l-\theta J_l,\qquad Z_l=D_l-\rho l.
$$
Use these also on a suffix with its counts restarted.
For integral $m\ge1$, L13814 (2) approximates $b_w$ at odd units by
$$
 \frac1{m\ln2}\sum_{x\in\mathcal A_w,\ x\le2^m w}w/x
                  =b_w+O(1/m).                                    \tag{11}
$$
Set the approximation to zero on multiples of three. Each strict
word here has length at most $128m$. For a ternary argument $z$
define $b^{[m]}(z)$ by the following finite version of (11).
Keep the same normalization and zero rule. Include the empty
word with weight one. For each nonempty admissible word of length
$n\le128m$ starting with a forward one, use weight $B(u)$ if
every nonempty suffix has positive $Z$ at its full length and
$D_n\le m$. These are the strict and cutoff tests with the affine
offsets omitted. The function uses at most $128m+1$ trits.

For fixed $m$ these tests are exact at sufficiently large odd
representatives of each class. Indeed a strict test on a suffix
of length $l$ with $i$ ones compares $2^l/3^i$ with $2^{\rho l}$.
Equality would require $2^{127l}=3^{128i}$. The cutoff compares
$2^n/3^{J_n}$ with $2^m$ and cannot tie on a nonempty word
since $J_n\ge1$. The weights tend to the indicated slopes.
Comparing any two depths at arbitrarily large odd representatives
of their common trit classes gives
$\|b^{[m]}-b^{[m']}\|_\infty\ll1/m+1/m'$ by (11).
Denote the uniform limit by $b_\infty$. It vanishes on nonunits
and is bounded above and away from zero on units by the same
comparison with $b_w$.

To model $yF_J(y)$ take forward words $u=u'10^{k-1}$ with
$|u'|=j$, $j+k\le J$. Require $Z_l<0$ for every nonempty prefix
of $u'$. This is the homogeneous weak test in (6) with no possible
tie. It forces the first bit to be one if $j>0$, and the next
odd departure in (6) supplies this bit if $j=0$. Define
$$
 W_J(z)=\sum_u 2B(u)b_\infty(I(u,z)),\qquad
 G_J(z)=\sum_u 2B(u)b^{[J]}(I(u,z)).                               \tag{12}
$$
In particular $G_J$ uses at most $129J+1$ trits and
$G_J=(1+O(1/J))W_J$ everywhere by positivity.

Here the replacements apply uniformly with $m=J$ at the growing
depth used in (10). To see this, each inverse slope or reciprocal
and each affine offset in these tests has size at most $2^{O(J)}$.
After raising a tilted comparison to power 128 and clearing
denominators, unequal integers differ by at least one. Factoring
the difference of powers leaves a gap at least $2^{-O(J)}$ in
the original slopes. The same lower bound holds for the cutoff
by clearing denominators. Every relevant $w$ is at least a
constant times $Y2^{-J}$ for large $Y$, by the inverse formula.
All slope errors after dividing by the respective starting or
terminal value, and all relative errors in the weights, are
$O(2^{O(J)}/Y)$. Choose $\epsilon$ small enough for these errors
to be less than the margins and $O(Y^{-1/2})$. This establishes
agreement of the tests in both directions. On units the error
in (11) is relative by the lower bound on $b_w$, and on nonunits
both terms vanish. All summands are nonnegative. Thus
$$
                  yF_J(y)=(1+O(1/J))G_J(y)                       \tag{13}
$$
without paying for the number of words.

## 4. The common Haar limit

We compute the mean under Haar probability. On fair independent
bits, $Z_l$ has positive drift $\beta-\rho$ and no ties between
different dates. Let $p$ be the probability that $Z_l>0$ for
all $l\ge1$, and $q_j$ the probability that $Z_l<0$ through $j$,
with $q_0=1$. The walk has a unique finite global minimum almost
surely. Reversing the increments through date $j$ gives probability
$q_jp$ that its minimum occurs there. Hence $p>0$ and
$\sum_{j\ge0}q_j=1/p$. A binomial tail at date $j$ gives
$q_j\ll e^{-c_0j}$ for some $c_0>0$.

In the mean of (11)'s homogeneous sum, the admissible fraction
$3^{-J_n}$ cancels the factor $3^{J_n}$ in each weight. Every
nonempty word counted starts odd, so its terminal trit is a unit.
The empty word contributes $O(1/m)$ after normalization.
For length $n>0$ the mean numerator is the fair probability of
the suffix tests, first bit one and $D_n\le m$. Without the
cutoff this probability tends to $p/2$. Reverse the word and
test positivity first for a fixed number of steps independent of
the final reversed bit. The probability of any later violation
is bounded by the sum of exponentially decreasing binomial tails.
The cutoff can be replaced by $n\le m/\beta$ with total error
$o(m)$ over $1\le n\le128m$. Outside any fixed relative
neighborhood of $m/\beta$ the errors are exponentially small
in $m$ by concentration of $D_n$ about $\beta n$, and the
neighborhood can then shrink. It follows that
$$
                        \mathbb E b_\infty=p/(2c).
$$

For fixed $j,k$ in (12), the Haar mean of the sum is
$2\mathbb E b_\infty\,q_j 2^{-k}$ by conditional uniformity
of the inverse argument. The last $k$ bits consist of one
specified odd departure and $k-1$ halvings. Summing gives
$$
 W_J\uparrow W,\qquad \mathbb E W=1/c,\qquad
                  \mathbb E(W-W_J)\ll 2^{-\delta_3J}               \tag{14}
$$
for some $\delta_3>0$. Combining (10), (12) to (14) and Markov's
inequality gives a common comparison for some $\zeta>0$,
$$
 \begin{aligned}
 |Q(y)-G_J(y)|&\ll J^{-1}G_J(y)+Y^{-\zeta},\\
 |W(z)-G_J(z)|&\ll J^{-1}G_J(z)+Y^{-\zeta}.
 \end{aligned}                                                     \tag{15}
$$
The first line holds outside $O(Y^{1-\zeta})$ integers of $I_Y$,
the second outside Haar probability $O(Y^{-\zeta})$.

We next identify $W$ on these very trits. For nonperiodic $y$,
its visitors apart from the start $y$ split disjointly between
its immediate predecessors. Thus
$$
 Q(y)=Q(2y)/2+\mathbf1_{\{y\equiv2\bmod3\}}
            \frac{3y}{2y-1} Q((2y-1)/3).
$$
On a uniform integer band take a ternary $z$ with the first
$129J+2$ trits of $y$ and independent remaining trits. Its law
has density $1+o(1)$ uniformly relative to Haar by residue
counting, decreasing $\epsilon$ if needed. The same $J$ works
for the parent bands of comparable height in (15), since changing
$J$ by a bounded amount preserves all the power savings and
margins. Each integer parent map is injective on its domain.
The trits suffice also at the parents, which under Haar have
conditionally uniform inverse arguments. Thus (15) replaces
all three variables simultaneously with errors tending to zero
in probability, using tightness from (14). Periodic sites have
vanishing proportion. Passing to the limit gives, almost everywhere,
$$
 W(z)=\tfrac12 W(2z)+\tfrac32\mathbf1_{\{z\equiv2\bmod3\}}
                                    W((2z-1)/3).                   \tag{16}
$$

Group (16) by the first odd predecessor. After $k$ even choices the
remainder $2^{-k}W(2^k z)$ tends to zero in first mean. Hence
$W=\sum_{g\ge1}\mathcal L_g W$, where
$\mathcal L_g f(z)=3\cdot2^{-g}f((2^g z-1)/3)$ on the admissible
class and zero elsewhere. Iterate $n$ times and condition on the
first $n$ trits. For a list of gaps $g_i$ and totals
$H_i=\sum_{l\le i}g_l$ its admissible class is
$z\equiv\sum_{i=1}^n 3^{i-1}2^{-H_i}\bmod 3^n$. The residual
argument there is Haar. Using (14) we obtain
$$
 \mathbb E[W\mid z\bmod3^n]=R_n(z)/c,\qquad
 R_n(z)=3^n\Pr\left(\sum_{i=1}^n3^{i-1}2^{-H_i}\equiv z\bmod3^n\right),
$$
where the gaps are independent with probabilities $2^{-g}$.
Conditional expectation convergence and L13779 give $W=R/c$
almost everywhere for its limiting density $R$. In particular
$$
 \Pr(W>t)\sim K/t^2,\qquad
 K=\frac{1}{2\gamma c^2}
   \int\sum_{g\ne g'}(\mathcal L_g R)(\mathcal L_{g'} R)\,dz,      \tag{17}
$$
with Haar probability $dz$ and ordered pairs as in L13779(a).

## 5. Simultaneous comparison through logarithmic depth

Let $N=\lceil 2L/d\rceil$. Now read inverse words $w$ starting at
$v$, and write $w^*$ for the reversal. Put $B_w=B(w^*)$ and
$I_w(z)=I(w^*,z)$. Define
$$
 A_w(z)=B_w W(I_w(z)),\qquad A_\varnothing=W,
$$
with zero for an inadmissible word. At an admissible integer
argument $v$ put $x_w=I_w(v)$. For $|w|\le N$,
$$
 x_w=(v/B_w)(1+O(3^N/X)),\qquad
                    X2^{-N-1}\le x_w\le 2^{N+1}X.                \tag{18}
$$
Indeed the numerator correction in Section 3 is at most $2^{|w|}3^N$.
Here and below take $a$ small enough in $t\le X^a$.

There are $O(N+1)$ possible dyadic octaves $I_Y$ in (18).
In each take $J_Y=\lfloor\epsilon\log_2 Y\rfloor$ as in (15).
Match
$$
                  q=N+\max_Y(129J_Y+1)
$$
initial ternary digits of $z$ to $v$ and supply independent Haar
digits thereafter. This determines admissibility through depth $N$
and gives $G_{J_Y}(x_w)=G_{J_Y}(I_w(z))$ for the appropriate $Y$.
Retain also the $l=\lfloor a\ln X\rfloor$ forward bits at $v$.

For the integer sample of the statement, the law of $z$ and these
bits has density $1+o(1)$ **uniformly** relative to the product
of Haar and the stated forward bit law. To check this, first
specify one class modulo $2^l3^q$, using parity lifting. For
binary classes of exact order $i<l$, strip $2^i$ and apply
L13814 (3) on $(X/2^i,2X/2^i]$ by subtracting endpoint counts
on the resulting odd class. Invariance preserves $E$ and
multiplication by $2^i$ permutes ternary classes. For the
all-zero class split by exact orders $l\le i\le
\lfloor(\log_2 X)/2\rfloor$ and do the same with just oddness
and the trits specified after stripping. Choose $\epsilon$
small compared with the progression exponent first, then
$a$ sufficiently small. Since $N\le 2a\ln X/d+1$, all digit
counts fit the range of L13814 down to scale $\sqrt X$ and
$2^l3^q=o(\sqrt X)$. The lengths of the progressions tend to
infinity uniformly. The remaining higher orders contribute
$O_E(X^{-1/2})$ in probability, negligible even relative to
one cell. As $E$ has fixed positive density the progression
errors are relative $o(1)$. Restricting the first forward
bit and normalizing gives the prescribed parity version.

Use (15) on every octave for every word, including the empty
word. The integer inverse is injective on its domain for each
word. Thus the probability of any integer exception is at most
$$
             O_E\big((N+1)4^N X^{-\zeta/2}\big)
$$
by summing the exceptional counts, using $Y\gg X^{1/2}$ and
dividing by a sample size comparable to $X$. For the Haar
exceptions sum over **all** these octaves for each word before
making any size selection. Conditional uniformity of $I_w(z)$
on admissibility under Haar, and the relative comparison just
proved, give the same bound. Multiplying (15) by $v/x_w$ or
$B_w$ costs at most $O(2^N)$ on the additive errors. By (18),
after choosing $a$ small compared with the resulting fixed
$\zeta$, there is an absolute $b>2a$ such that outside probability
$O_E(X^{-b})$,
$$
 |v\lambda(x_w)-A_w(z)|\ll A_w(z)/\ln X+X^{-b}
                         \qquad(|w|\le N).                        \tag{19}
$$
For absent words both sides being compared are set to zero.
This choice is possible since $4^N\ll X^{(2a/d)\ln4}$ and
$J_Y$ is comparable to $\ln X$ throughout the range.

The exceptional probability is $o(t^{-2})$. For the root, (19)
and (17) show that $Q(v)>t$ differs from $W(z)>t$ with
probability $o(t^{-2})$. Indeed the uncertain strip between
$t(1\pm O(1/\ln X))$ has this probability by (17).
This proves (1). More generally a Haar event, including forward
bits, restricted to $W>t$ has probability $O(t^{-2})$, so the
uniform relative comparison incurs only $o(t^{-2})$ absolute
error there. These arguments also hold at $ut$ for fixed $u\ge1$,
on the same tree with the same $N$.

## 6. The qualifying path to a stop

For the moment use Haar probability. Equation (16) gives
$A_w=A_{w0}+A_{w1}$ simultaneously for every word, almost surely.
There are only countably many substitutions, each preserving
null sets on its domain. Thus every finite complete cut of the
binary tree has leaf weights summing to $W$.

For $s>0$ put
$$
 f(s)=s^2\Pr(W>s),\qquad g(s)=s\,\mathbb E(W-s)_+.
$$
Both functions are bounded and tend to $K$ at infinity by (17)
and tail integration. Also $f(0+)=0$. Let $\nu$ be the product
law of bits with odd probability $3/4$. A word of length $n$
with $j$ ones has
$\nu(w)=3^j4^{-n}=3^{-j}B_w^2$. Conditional uniformity on the
admissible class gives
$$
 \begin{aligned}
 t^2\Pr(A_w>t)&=\nu(w)f(t/B_w),\\
 t\,\mathbb E(A_w-t)_+&=\nu(w)g(t/B_w).
 \end{aligned}                                                     \tag{20}
$$
In particular at level $N$ the expected number exceeding $t/2$,
multiplied by $t^2$, is
$4\mathbb E_\nu f(t e^{-S_N}/2)=o(1)$ by the positive drift $d$.
By (19), with conditional probability tending to one no integer
word qualifies at depth $N$. A visitor to a predecessor also
visits its successor, so every prefix of a qualifying word
qualifies. Thus $\Pr(D\ge N\mid Q(v)>t)=o(1)$, including infinity.

For $0<r<L$ stop at the first $S_n\ge L-r$ or at $N$.
Let $\mathcal F_r$ be this deterministic cut of all binary words.
Every leaf satisfies $t/B_w\ge(2/3)e^r$, since the last increment
is at most $\ln(3/2)$. We use either $r=L^{1/4}$ or the successive
limits with fixed $r$ first and then $r\to\infty$. In the latter
case a vanishing error means its upper limit tends to zero as
$r\to\infty$. For the number $M_t$ of leaves above $t$, summing
(20) using $\sum_{\mathcal F_r}\nu(w)=1$ gives
$$
 t^2\mathbb E M_t=K+o(1),\qquad
 t\,\mathbb E\sum_{w\in\mathcal F_r}(A_w-t)_+=K+o(1).
$$
The crucial pointwise inequality is
$$
 t(M_t-1)_+\le
 \Delta=(W-t)_+-\sum_{w\in\mathcal F_r}(A_w-t)_+.                  \tag{21}
$$
When some leaf exceeds $t$, the difference equals $t(M_t-1)$
plus the sum of all remaining weights at most $t$. Otherwise
it is nonnegative. Thus $\mathbb E\Delta=o(1/t)$ and
$\mathbb E(M_t-1)_+=o(t^{-2})$. Since any qualifying leaf
forces $W>t$, there is exactly one such leaf with conditional
probability tending to one. Its conditional law differs from
stopped $\nu$ by $o(1)$ in total variation. Indeed the first
line of (20) gives uniform relative error on the cut, and deleting
all multiple outcomes costs at most $2\mathbb E(M_t-1)_+$ in
unconditional mass.

On uniqueness, $\Delta=W-A_w$ for the selected $w$. By (21)
and Markov's inequality this is $o_{\Pr}(t)$ under the conditioning.
Every node incompatible with $w$ has weight at most $W-A_w$,
including a competing path that falls below threshold before its
own stop. All ancestors of $w$ have weight at least $A_w$.

For transfer to integers apply the argument to
$t'=(1+(\ln X)^{-1/2})t$ on the **same** cut. The discarded
root strip costs $o(t^{-2})$ by (17). With vanishing conditional
error all selected ancestors exceed $t'$ and every incompatible
node through depth $N$ has weight below $t/2$. By (19) these
ancestors qualify and the incompatible nodes fail at the integer
threshold $t$. The relative comparison of Section 5 retains
the forward bits jointly and independently in the limiting
product comparison. This proves (3)'s stopped law and uniqueness
through the stop. It also gives the fixed-$r$ version in the
successive limits. At any fixed $u\ge1$ use $ut'$ on the same
cut. Given $Q(v)>ut$ the selected leaf still qualifies at $t$,
and all incompatible nodes again fail at $t$ with vanishing
conditional error. In particular for any event of the selected
word at $t$ and the forward bits, intersecting with $Q(v)>ut$
multiplies its limiting product comparison by $u^{-2}$ under
the original conditioning, by (1).

## 7. The depth transition

Take $r=L^{1/4}$ and $n=\lfloor L/d+z_0\sqrt{\sigma^2L/d^3}\rfloor$
for fixed real $z_0$. Under $\nu$, $S_n$ has independent increments
of mean $d$ and variance $\sigma^2$. The difference
$\max_{i\le n}S_i-S_n$ is tight, by reversing the increments and
bounding the resulting maximum of a negative drift walk by its
almost surely finite supremum. Removing the last date changes
the maximum by at most a bounded increment. The central limit
theorem and $r=o(\sqrt L)$ therefore give
$$
              \nu(\text{length at the stop}\ge n)
                        \longrightarrow \Phi(-z_0),
$$
where $\Phi$ is the standard normal distribution function.
The stopped path supplies the corresponding lower bound on the
conditional probability of $D\ge n$.

For the upper bound sum (20) over level $n$ at threshold
$s=t(1-(\ln X)^{-1/2})$. The expected count multiplied by $t^2$
is
$$
               (t/s)^2\,\mathbb E_\nu f(se^{-S_n})
                        \longrightarrow K\Phi(-z_0).
$$
Indeed the probability of $|S_n-L|\le L^{1/4}$ tends to zero
by the same central limit theorem. On either side use the two
limits of the bounded function $f$. By (19) this bounds the
integer existence probability after the relative comparison
and an additive $o(t^{-2})$ error before conditioning. Dividing
by (1) matches the lower bound.

Thus given $Q(v)>t$, the events $D\ge n$ and stopped length at
least $n$ differ with probability $o(1)$, assigning failures
arbitrarily. This remains an additive $o(1)$ after intersection
with $Q(v)>ut$. The joint stopped comparison in Section 6 gives
limit $u^{-2}\Phi(-z_0)$ for the intersection. This proves (2)
including the independence.

## 8. One coupling for every tolerance

Use the fixed positive integer $r$ version of Section 6.
A qualifying continuation by $k$ steps beyond the crossing
of $L-r$ has small conditional probability for large $k$ at
fixed $r$. More precisely, consider all crossing leaves $w$
with $|w|+k\le N$ and all their extensions by $k$ bits.
By (19) and (20) the conditional probability of any qualifying
extension is at most
$$
 O\left(\mathbb E_\nu\sup_{0<s\le e^r} f(se^{-S_k})\right)+o(1).
                                                                    \tag{22}
$$
Indeed the Haar threshold $t/2$ suffices, $t/B_w\le e^r$
and the new increments under $\nu$ are independent of the
crossing prefix. The leaf probabilities sum to at most one.
Longer extensions reaching beyond $N$ cost $o(1)$ by Section 6.
The right side tends to zero as $k\to\infty$ after $X,t\to\infty$,
since $S_k$ tends to infinity and $f(0+)=0$. The tilted walk
itself takes a tight number of further steps to exceed $L$
from that crossing, by the same drift. Hitting the cap before
the crossing has vanishing tilted probability.

On the integer sample choose a deepest word deterministically
when $D<N$ and use the empty word otherwise. On the tilted walk
use the word through $\tau\wedge N$. On both finite word spaces
project to the first crossing prefix of $L-r$ or keep the entire
word if it does not cross. For $r=1,\ldots,\lfloor L\rfloor$
these partitions are nested, becoming coarser as $r$ increases.
For fixed large $r$, the laws of the two projections have
total variation distance with upper limit tending to zero as
$r\to\infty$. This follows from Section 6, since on its good
event the crossing leaf qualifies, all its prefixes are unique
and every deepest word extends it.

Match equal full words first. Inside each successive coarser
cell match the remaining masses as far as possible. Earlier
matches are internal to the cell and afterwards only one side
has any residual mass there. This realizes the maximal agreement
probability for every projection at once. Pair any final residuals
and restore the original samples by their conditional laws.
The probability that $\tau>N$ tends to zero by drift.

For finite $D$ take $m$ to be the longest common prefix length
through which the tilted word is the unique qualifying word at
each depth. Such a prefix includes depth zero. For any tolerance,
first take $r$ so large that the failures of the crossing and
projection comparisons have upper limiting probability below half
the tolerance. Then choose $k$ large in (22) and the corresponding
tilted continuation estimate. Except at the combined cost, all
deepest words agree with the tilted path through the crossing,
and their lengths and $\tau$ exceed that crossing date by at
most $k$. This proves (4) with a single coupling for all tolerances.

On finite trees the number of qualifying pairs exceeds $D+1$
by at most $2^{D-m+1}$, since beyond depth $m$ only descendants
of its unique qualifying node can qualify. This difference is
tight by (4), proving the count version of (2). Also the bounded
increments and (4) give $S_D=L+O_{\Pr}(1)$ simultaneously for
all deepest witnesses. By (18) their starts satisfy
$\ln(tx_w/v)=O_{\Pr}(1)$ and their odd counts equal
$(L+D\ln2)/\ln3+O_{\Pr}(1)$. These are tightness conclusions
only, with no control of moments on the exceptional samples.
