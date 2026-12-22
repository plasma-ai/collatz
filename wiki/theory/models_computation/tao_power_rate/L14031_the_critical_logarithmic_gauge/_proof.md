---
name: theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_proof
desc: |
  Bound the cost of all continuations at a cut, then cover
  at a variable excess. A different law on the same tree
  gives the interval estimate.
tags: []
sources: []
created: 2026-12-17T03:34:07Z
updated: 2026-12-17T03:34:07Z
---

# theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_proof

[[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_index|..]]

***

Use binary logs, $\theta=\log 3$, $\gamma=1-\theta/2$ and
$\sigma=1/128$. For inverse shortcut bits let $k_i$ count
ones through step $i$ and put
$$
 W_i=i-2k_i,\quad w_i=3^{k_i}2^{-i},\quad
 Y(i)=\tfrac13\sum_{j\le i,\ j\text{ a one}}w_j,\quad
 e_i=-\log w_i-\sigma i .
$$
The positions of the ones are the $H_j$ of the
[statement](_index.md). Require $Y(i)\equiv v\bmod 3^{k_i}$
and $W_i\ge0$ at every prefix, including the empty one.
Then $w_i\le2^{-\gamma i}$. The space of such infinite words
is compact and the offset limit continuous. Finite words
can be padded by zeros, so these limits give exactly $E(v)$.
Words with finitely many ones give a countable set.

## 1. A walk on complete blocks

Call a finite word strict when $e_i>0$ at all positive dates.
Call $i$ a cut when $e_i<e_j$ at all later dates in the word.
A block is a nonempty strict word with no interior cut.
Strict words factor uniquely into blocks. The first block
ends at the last minimum over positive dates. Appending a
strict suffix preserves all cuts and noncuts up to the join.
For an infinite critical word $e_i\ge(\gamma-\sigma)i$,
so successive such minima exist and are unique by irrationality.
All its cuts give complete blocks. In a block ending at $t$,
$e_i\ge e_t$ for $1\le i\le t$. Hence $W_i\ge W_t$ there since
$e_i=(\gamma-\sigma)i+\theta W_i/2$. Thus testing nonnegative
excess at block ends suffices.

We construct a probability walk on blocks **before** testing
$W_i\ge0$. Its properties are as follows.

* A specified list of complete blocks of total length $t$
  has probability comparable to $w_t$ if its addresses
  $(v-Y(i))/w_i$ are units. All other lists have probability
  zero. A nonunit cannot precede another inverse one.
* The conditional mass of blocks of length $l$ is $O((1+l)^{-8})$.
* At the ends of blocks the accumulated $W$ plus a bounded
  function $b$ of the node is a martingale.

All constants are absolute. To prove this, start at an ordinary
positive integer $z$, use $u_0=z$, $T u_i=u_{i-1}$, and take
the bit $[u_i\text{ odd}]$. Here $T(2x)=x$, $T(2x+1)=3x+2$.
The test for integrality is just the prefix congruence at
$z$. The inverse formulas preserve positivity. For the moment
use $\log(u_i/z)-\sigma i$ in place of $e_i$ for strictness
and cuts. Indeed
$$
 u_i=(z-Y(i))/w_i,\qquad z/u_i=w_i B_i,\qquad
 B_i=\prod_{j\le i,\ j\text{ a one}}(1+1/(3u_j))\ll1
$$
on strict words by geometric summation.

Let $K_z(t,k)$ sum $z/u_t$ on strict words of duration $t$
and count $k$. Use the signed rows of
[[theory/g2_divergence/L14006_first_entry_clocks/_proof|L14006, proof (5)]]
and the duration tail in
[[theory/g2_divergence/L14003_odd_and_shortcut_counts/_proof|L14003, proof §1]],
extended to even and periodic terminals as in L14006. Then
$$
 K_z(t,k)=\sum_{a\le t,i\le a} E_{z,i}(a)
                   2^{-(t-a)}\binom{t-a}{k-i},\qquad
 \sum_{a\ge n,i}|E_{z,i}(a)|\ll(1+n)^{-8}.
$$
For the coefficient extract degree $t-a$ from
$(s/(2-s))^{k-i}/(1-s/2)$ for the free gaps and initial
halvings, using zero for $i>k$. The tail follows by splitting
at $i=n/10$ with the bounds $O((1+i)^{-9})$ on the row norm
and $O(6^i(3/4)^a)$ on its entries. Thus the total mass and
the signed first moment of $W_t$ tend uniformly to
$$
 \kappa_z=\sum_{i,a} E_{z,i}(a),\qquad
 d_z=\sum_{i,a}(a-2i) E_{z,i}(a).
$$
Both vanish on multiples of three, which admit only doublings.
Otherwise $\kappa_z\asymp1$ by
[[theory/models_computation/tao_power_rate/L14030_one_measure_for_critical_inverse_sections/_proof|L14030, proof §1]]
at odd units. At even units prepend a strict gap
$4\le g\le9$ with $2^g z\equiv4\bmod9$, ending at the odd
unit $(2^g z-1)/3$. The relative weight is bounded below.

For a block of length $l$, $u_1=2z$ and
$u_l\le2^{1+\sigma(l-1)}z$ by the minimum property.
Hence $l-\theta k_l\le\sigma l+O(1)$ by the bound on $B_l$.
Thus $W_l\le-c l+O(1)$ for some $c>0$. Its total block
mass at length $l$ is $O((1+l)^{-8})$ by the displayed
convolution. Shifts $a$ above a small fixed fraction of $l$
cost this much, and smaller shifts give an exponentially
small binomial tail.

Split at the first block and let duration tend to infinity.
Mass multiplies and excess adds. The block bound multiplied
by $O(1+l)$ is summable as both signed sums are bounded.
Writing $u$ for the block end and $W$ for its excess gives
$$
 \kappa_z=\sum_{\rm blocks}(z/u)\kappa_u,\qquad
 d_z=\sum_{\rm blocks}(z/u)(d_u+W\kappa_u).
$$
On units choose each block with probability
$(z/u)\kappa_u/\kappa_z$. The correction is $b_z=d_z/\kappa_z$.

Now take positive odd targets tending to infinity and tending
to $v$ in the ternary place. At every fixed depth, admissibility
and unit tests stabilize. The tilted log heights converge to
the original $e_i$, whose pairwise comparisons are strict.
Take a diagonal subsequence on which the bounded $\kappa,b$
at every unit prefix converge. The block tail passes both
normalization and the martingale identity to the limit by
truncation. Probabilities of complete lists telescope, with
$z/u_t$ tending to $w_t$. This proves the three properties.
A complete block prefix specifies cuts as well as bits.
Arbitrary extensions of the same bits need not keep the cuts.

## 2. A cover for the continuations

After a cut at time $t$, suffix weights satisfy
$w_{t+i}/w_t<2^{-\sigma i}$. Let $F(v)$ consist of limiting
offsets with the prefix congruences and $w_i<2^{-\sigma i}$
for all $i>0$, without the critical condition. We prove
uniformly in the ternary unit $v$ that
$$
              |F(v)^{[2^{-N}]}|\ll(1+N)^{-1/2},                \tag{3}
$$
where brackets mean closed neighborhood and bars mean length.

### The average over all addresses

Let $K_a$ be the closure of all admitted finite offsets at
$a\in\mathbb Z_3$, without any weight test. Let $L_k$ be the
integral of $|K_a^{[2^{-k}]}|$ against ternary Haar probability.
Distance to the section is measurable by taking an infimum
over the countable family with its clopen admission tests.
The supremum of $K_a$ has finite $3/2$ moment. At odd depth
$i$ the integral of the sum of $w^{3/2}$ over gap lists
ending at their $i$th one is $(\sqrt3/(2^{3/2}-1))^i$ by
admission probability $3^{-i}$. Sum the norms of the maximum
weights over depths.

On the product of the real line and $\mathbb Z_3$ use
$F_b(u)=(3^b u+b)/2$ for $b=0,1$, with integers acting
diagonally. Each scales product volume by $1/2$. The graph
of the sections is the union of its two images by the first
bit and closure. The fiberwise neighborhood at precision
$k+r$ therefore lies in the union of the $2^r$ images at
depth $r$ of the one at precision $k$. On pullback real
distances grow by at most $2^r$ and addresses stay equal.

In the latter source neighborhood discard absolute real parts
above $r$ at volume cost $O(r^{-1/2})$. Apart from a further
$O_\eta(r^{-1/2})$, every remaining point has a distinct
partner there related in one orientation by $v=3^d u+c$
with integers $0\le d\le\eta\sqrt r$ and $c$. Indeed all
integer translates of the dilates of the unpaired set by
these powers of three are disjoint up to null sets. In an
intersection the ternary coordinate forces the smaller power
to divide the shift difference. Self coincidences between
different powers have countably many possible real coordinates.
Each dilation preserves volume. Sum in $[0,1)\times\mathbb Z_3$.

We show below that a fair depth-$r$ image of a paired point
has multiplicity at least two with fixed probability at least
$p>0$, for small fixed $\eta$. The two words must differ by
injectivity. Partners can be selected measurably by enumerating
the relations. Multiplicity $j\ge2$ costs at most twice the
excess $j-1$, so integration gives
$$
               L_{k+r}\le(1-p/2)L_k+O(r^{-1/2}).
$$
Taking $r=\lfloor\delta k\rfloor$ with fixed $\delta>0$
small enough that $(1-p/2)\sqrt{1+\delta}<1$, iteration
and monotonicity give $L_k\ll(1+k)^{-1/2}$.

### Coupling the two words

For oriented points $v=3^d u+c$ choose a fresh fair bit $b$
on the first track and $b'=(b+c)\bmod2$ on the other. Each
track separately has independent fair bits. The new exponent
is $d'=d+b'-b$ and the shift is
$(3^{b'}c+b'-3^{d'}b)/2$. If $d'=-1$ reverse orientation
to get exponent one and shift $(1-3c)/2$. For $R=|c|3^{-d}$
the next value is at most $3^bR/2+1$, so
$$
  \mathbb E(\sqrt{R'}\mid\text{past})\le
          (1+\sqrt3)\sqrt R/(2\sqrt2)+1 .
$$
The coefficient is strictly below one.

Until exponent zero the exponent moves symmetrically exactly
at odd shifts. At fixed $d>0$ the mean wait for a move is
$O(1+\nu_2(3^d-1))$. For even shift the two possibilities
are $c/2,(3c+1-3^d)/2$. Below valuation $\nu_2(3^d-1)$ the
valuation drops by one. At or above it there is probability
one half of dropping to one below the threshold. The threshold
is one for odd $d$ and $2+\nu_2(d)$ for even $d$ by successive
squaring. Thus the sum of wait bounds over $1\le d<L$ is
$O(L)$. The simple symmetric walk from $d_0<L$ makes
$2\min(d_0,j)(L-\max(d_0,j))/L$ expected visits to $j$
before hitting $0,L$, by the second difference equation.
Thus exit takes mean $O(d_0 L)$ steps, and upper exit has
probability $d_0/L$. Taking $L\asymp\sqrt s$ gives probability
$O(d_0/\sqrt s)$ of missing zero through $s$ steps.

Initially $R\le2r$. In the first $\lfloor r/3\rfloor$ steps
reach exponent zero with $R\le r^5$ except with probability
$O(\eta)+O(1/r)$ by the last two bounds and a union bound.
From exponent zero with $R\le s^5$ run $\lceil C\log s\rceil$
more steps to bound $\mathbb E\sqrt R$ absolutely. Wait up to
$s'=\lceil\sqrt s\rceil$ steps for exponent zero, counting
the current time. With error $O((\log s)/\sqrt{s'}+(s')^{-3/2})$
this succeeds with $R\le(s')^5$. Iterate until $s$ falls below
a large fixed cutoff. The error sum can be made arbitrarily
small since in reverse order the arguments grow at least as
$s\mapsto(s-1)^2$. Added time is $o(r)$. Choose the cutoff
and small $\eta$ to leave probability at least one half.

At zero exponent reduce any remaining bounded positive $c$
(exchange if necessary) by a bounded sequence of legal choices.
For even $c$ take zeros on both tracks. For odd $c$ take
$(0,1)$, then paired zeros to strip factors of two from
$(3c+1)/2$, then $(1,0)$. The resulting exponent is zero
and the shift lies between zero and $(3c-1)/4<c$.
This finishes with uniformly positive probability. After
meeting use identical bits.

### Many cuts at half tilt

Take $n=\lfloor N/8\rfloor$ large. On each word for $F(v)$
put $s_i=-\log w_i-\sigma i/2$. Then $s_i\ge\sigma i/2$
and $s_{i+1}-s_i\le1$. The minimum over dates from $i$
onwards increases only when $s_i<s_j$ at all $j>i$, and
then by at most one. From $i=\lfloor\sigma n/4\rfloor$
to $n$ it increases by at least $\sigma n/4$. Thus at
least $\sigma n/4$ prefixes there leave a continuation with
$w_{i+l}/w_i\le2^{-\sigma l/2}$ for all $l>0$.

Choose a positive odd integer $z$ arbitrarily large agreeing
with $v$ modulo $3^{2n}$. All qualifying prefixes through
time $n$ are strict actual inverses from $z$ for large enough
$z$, since $(1-Y(j)/z)/w_j>2^{\sigma j}$ for the finitely
many tests. Each prefix gives a distinct integer
$x=(z-Y(i))/w_i$. Two durations from one integer are
impossible by strictness. We have $z2^{\sigma i}<x\le z2^n$
and $w_i\le z/x$.

Take $q=\lfloor c n\rfloor$ with $c>0$ small. Within each
class of $x\bmod3^q$ the continuation offsets lie within
$O(2^{-\sigma q/2})$ of $K_a$ for every address $a$ in
the class. Truncate after $q$ further shortcut steps, using
$i+q\le2n$ for the lift. Pulling back the original neighborhood
adds at most $2^{n-N}$. Let $H(x)$ be the class average of
$|K_a^{[2^{-\lfloor\sigma q/4\rfloor}]}|$. At this prefix the
enlarged offsets cost at most $(z/x)H(x)$ and also $O(z/x)$
by the geometric tail.

Write $x=2^e u$ with $u$ odd. For $e>\sigma^2 n/16$ sum
$z/x$ first over strict odd $u\le z2^n$ using
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (2)]],
then over $e$, giving exponentially small cost. Otherwise
$\log(u/z)\ge\sigma^2 n/8$ for large $n$. At each such $e$
and on each octave for $u$ the sum of $z/u$ in each ternary
class is $O(3^{-q})$ by L13814 (1) with binary depth zero.
Multiplication by $2^e$ permutes the classes. Thus the sum
of $(z/x)H(x)$ is $O(nL_{\lfloor\sigma q/4\rfloor})$ by
summing the geometric factors and $O(n)$ octaves. Each point
of the enlarged section is covered at least $\sigma n/4$
times by prefixes of a witnessing word. Division proves (3).

## 3. The zero measure assertion

Use the original walk. Write $t_n$ for elapsed duration after
$n$ blocks, $S_n=W_{t_n}$, $M_n=S_n+b_n$ with $|b_n|\le B$
for the correction at this node. Set $D=\inf\{n:S_n<0\}$.
Block lengths $L_j=t_j-t_{j-1}$ have uniformly bounded
conditional fourth moments. Hence
$$
              \Pr(t_n>C_0 n)=O(n^{-2})
$$
for large fixed $C_0$, by centering each length at its
conditional mean and taking the fourth moment of the sum.
Indeed for any martingale with uniformly bounded conditional
fourth moments of increments, changes over $l$ steps have
second moment $O(l)$ and fourth moment $O(l^2)$ conditionally
on any starting history. Expand the fourth power one step at
a time. The cubic term in the previous sum vanishes, and
the other added terms cost $O(l+1)$ per step.

For $M$ the second moment of the change is also $\gg l$
for large $l$. In any group of fixed $d>2B+1$ blocks there
is uniformly positive probability that all are one-step
doublings, by §1. This increases $M$ by at least one. Use
orthogonality of the changes across groups. Interpolation
gives absolute first moment $\gg\sqrt l$. The positive and
negative parts have equal expectation, so Cauchy-Schwarz
gives constants $p,c>0$ such that each direction has chance
at least $p$ of a change of size at least $c\sqrt l$ in that
direction, uniformly from any history.

### The cost of survival

Put $q_n=\Pr(D>n)$ and $K_n=1+2B+\mathbb E[L_D;D\le n]$.
Stopping $M$ at $D\wedge n$ gives
$\mathbb E[S_n;D>n]\le K_n$ since the overshoot is at most
the last block length. Take $\eta>0$ small enough that
$\alpha=\sqrt{1+\eta}(1-p)<1$, then $\delta>0$ small enough
that $c\sqrt{\lfloor\eta n\rfloor}>\delta\sqrt n+2B$ for
large $n$. For $N=n+\lfloor\eta n\rfloor$ a survivor with
$S_n<\delta\sqrt n$ dies by $N$ with chance at least $p$.
Writing $r_n=\sqrt n q_n$, splitting at this threshold gives
$$
 r_N\le\alpha r_n+C K_n,\qquad
 K_N\le K_n+C n^{-1/4}r_n .
$$
For the second inequality the conditional expected maximum of
the next $N-n$ lengths is $O(n^{1/4})$ by the fourth moments.
Only survivors can add a cost. Iterating at these geometric
dates yields $r_n\ll K_n$ by monotonicity of $K_n$, then
$K_n\ll1$ by the convergent product of $1+C'n^{-1/4}$.
Interpolation by monotonicity gives $q_n\ll1/\sqrt n$ at
all dates, and $\mathbb E L_D\ll1$.

### Large excess

At a cut of duration $t$ the offsets of all continuations
preserving the cut are contained in $Y(t)+w_t F(v_t)$ with
$v_t=(v-Y(t))/w_t$. By (3) a mesh of width $2^{-t}$ covers
the residual set with $O(2^t/\sqrt t)$ intervals. After scaling
by $w_t$ their lengths lie in $[2^{-2t},2^{-t}]$, so the
total cost in (1) is $O(w_t\sqrt t)$.

Fix $A>1$ and a minimum block number $J$. Stop at the first
surviving cut $n\ge J$ with $S_n\ge A\sqrt{t_n}$, or on
death. Let $H$ denote the successful time, infinite if none.
Stop also at a finite deadline, then let it increase. Off
success the stopped value of $M$ is at least $-B-L_D$.
Consequently
$$
           \sum_n\mathbb E[S_n;H=n]\ll1 .
$$
By the cost bound and §1 all successful paths can be covered
at cost $O(1/A)$ with diameters at most $2^{-J}$.

### Low paths

Let $U_n=\{D>n,H>n\}$ and $u_n=\Pr(U_n)$. From $U_n$ with
$t_n\le C_0 n$ and $S_n\ge\delta\sqrt n$ there is probability
bounded below, depending only on $A,\delta,\eta$, of success
by $N$ for all large $n$. To see this take a sufficiently
large fixed $R$ and $l=\lfloor\eta n/R\rfloor$. In each
of $R$ successive groups of $l$ blocks require an increase
of $M$ by at least $c\sqrt l$ and no downward fluctuation
from the group start larger than $\delta\sqrt n/2$. The latter
failure costs $O(l/(\delta^2 n))$ by the martingale maximal
inequality, leaving conditional chance at least $p/2$.
This keeps $S$ nonnegative, and $Rc\sqrt l>A\sqrt{2C_0n}+2B$
on increasing $R$. The probability of spending more than
$C_0 n$ additional steps is $O(n^{-2})$ by the same centered
length bound. Subtracting it proves the assertion.

Along the geometric dates above, first successes in $(n,N]$
are disjoint. Their contributions to the stopped sum dominate
$A\sqrt n$ times their probabilities. Hence
$\sqrt n\Pr(U_n,S_n\ge\delta\sqrt n)\to0$, including the
negligible duration exceptions. On the rest the negative
fluctuation gives death with probability at least $p$. Thus
$$
                  \sqrt N u_N\le\alpha\sqrt n u_n+o(1).
$$
This tends to zero on iteration. The cost of covering the
remaining paths at block $n$ is
$O(\mathbb E[\sqrt{t_n};U_n])=o(1)$ by Cauchy-Schwarz on
$t_n>C_0 n$ and the last bound elsewhere. Let $J$ and then
$A$ grow arbitrarily large, adding the countable exceptional
set at zero cost. This proves (1).

## 4. One probability across scales

First force a fixed number of one-step doubling blocks so
that $M$ exceeds $B+3$. Keep $Z=M-B-1$ positive by weighting
each next transition by the positive part of its ending $Z$
divided by the conditional mean of this positive part.
The denominator is at least the current $Z$ by convexity.
Hence on any surviving finite block history the new probability
is at most the old one times the ratio of final to starting
$Z$, beginning after the forced blocks. All block ends have
nonnegative excess, which suffices by §1.

In the old walk increments of $M$ are bounded above by $1+2B$
since the excess of a block is at most one. Their conditional
exponential moment at $0\le\lambda\le1$ is at most
$\exp(C\lambda^2)$ by Taylor's formula and the second moment.
The chance of gaining at least $a$ sometime in $N$ blocks is
therefore at most $\exp(-c\min(a^2/N,a))$, by stopping the
exponential supermartingale and optimizing. In the new walk,
to reach large level $a$ of $Z$ first cross $a/2$. Overshoots
are bounded. From this crossing through first reaching $a$
the likelihood ratio is at most three, and the required
gain is at least $a/4$. Thus the new chance of reaching $a$
by $N$ blocks is at most $3\exp(-c'\min(a^2/N,a))$.

Take $N=2^l$, $a=C_1\sqrt{2^l\log(2+l)}$ for $l\ge1$.
With $C_1$ sufficiently large the sum of exceptional probabilities
is below one half. Restrict to the complementary event and
normalize. Since block number is at most elapsed duration,
at every cut of duration $j$ the resulting law satisfies
$$
    0\le W_j\ll\sqrt{j\log\log(16j)},\qquad
    \Pr(\text{specified complete prefix})\ll (1+W_j) w_j .
$$
The prefix bound follows by telescoping, absorbing the fixed
initial blocks in the constant.

For an interval of length $r$ take $t=\lceil\log(1/r)/\gamma\rceil$
beyond the forced blocks, absorbing larger $r$ into the
constant. Select the first block end $j=t+a\ge t$.
The offset tail is $O(2^{-\gamma j})=O(r)$. Lift the address
to a positive odd integer $z$ agreeing modulo $3^j$. Each
prefix with this $j,k_j$ has an integral inverse
$u_j=(z-Y(j))/w_j$ determining the entire word by forward
iteration. The interval restricts these integers to length
$O(r/w_j)$, where $r/w_j\ge2^{\gamma a}$.

For $a>0$ the previous cut is before $t$. Thus
$e_{j-l}\ge e_j$ at $l=\lfloor\gamma a\rfloor$. For $l>0$
the first $l$ forward bits from $u_j$ have at least
$(1-\sigma)l/\theta$ ones, more than half. Cover the candidate
interval by consecutive blocks of $2^l$ positive integers.
Each contains each parity word once, since adding $2^i$ keeps
the first $i$ bits and toggles the next by an odd difference.
The binomial tail leaves $O((r/w_j)e^{-ca})$ candidates, also
valid for bounded $a$. Each word specifies at most one list
of complete blocks ending there.

Multiply by the prefix bound and sum over possible excesses.
The sum of $1+W_j$ over these values is $O(j\log\log(16j))$.
The interval therefore has mass at most
$$
 C r\sum_{a\ge0} e^{-ca}(t+a)\log\log(16(t+a))
                       \ll r m\log\log(16m),
$$
as asserted in (2).
