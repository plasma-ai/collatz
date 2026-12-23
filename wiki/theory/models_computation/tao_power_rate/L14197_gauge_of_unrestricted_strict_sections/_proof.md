---
name: theory/models_computation/tao_power_rate/L14197_gauge_of_unrestricted_strict_sections/_proof
desc: |
  Stop the unrestricted walk at the first cut past a prescribed
  duration to bound interval masses. For the upper bound, change
  a short final segment at a simultaneous merger and use the
  probabilities of the resulting lists to bound the cover cost.
tags: []
sources: []
created: 2026-12-22T21:32:10Z
updated: 2026-12-22T21:35:46Z
---

# theory/models_computation/tao_power_rate/L14197_gauge_of_unrestricted_strict_sections/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L14197_gauge_of_unrestricted_strict_sections/_index|L14197]].
We use the same walk on complete blocks for both bounds in (1).
For the lower bound we restrict it to control the number of odd
counts at each cut. For the upper bound we use the original walk
and count many lists whose projections lie in a single interval.
All comparison constants are independent of $v$.

## 1. Complete blocks

The admissible sequences form a compact set since each test
depends on a finite prefix. The series for the offsets converges
uniformly, bounded by $B=\tfrac13\sum_{j\ge1}2^{-\sigma j}$.
Padding finite words by zeros shows that $F(v)$ is also the
real closure of their offsets.

The successive addresses are
$$
 v_0=v,\qquad v_j=(v-Y(j))/w_j=(2v_{j-1}-b_j)/3^{b_j}.
$$
After a nonunit only zeros are possible. Words with finitely many
ones give a countable set of offsets.

Call $t$ a cut if $e_t<e_j$ at every later date $j$ in the word.
In a finite strict word both endpoints are cuts. The pieces
between consecutive cuts are its complete blocks. Indeed the
first block ends at the minimum over positive dates and the
same rule applies to the suffix. Distinct dates give different
heights by irrationality of $\theta$. This factorization is
unique and also works for infinite strict words with
$e_t\to\infty$. In a block ending at $t$, every date after its
starting cut and through $t$ has height at least $e_t$.

Appending a strict suffix preserves all earlier cuts and noncuts,
including the cut at the join. Conversely, a continuation
preserving the cut at $t$ has a strict suffix. The congruence
for that suffix is at address $v_t$, since its offset through
$j$ more bits is $(Y(t+j)-Y(t))/w_t$. Thus when $v_t$ is a
unit all such limits belong to
$$
                         Y(t)+w_t F(v_t).                       \tag{2}
$$

Use the probability walk of
[[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_proof|L14031, Section 1]]
before imposing any sign test on $W_t=t-2k_t$. Let $t_i$ be the
total digit duration of the first $i$ blocks, with $t_0=0$.
A cylinder specifies a list of complete blocks, including the
cuts. Each admissible list with unit addresses throughout has
probability $\asymp w_{t_i}$. Other lists have probability zero.
Dividing gives the same comparison for conditional extension
probabilities with relative weights. We condition only on
complete lists of positive probability. At block ends
$$
                M_i=W_{t_i}+\xi_i,\qquad |\xi_i|\ll1
$$
is a martingale for the filtration of successive blocks.

Given any complete past the next block has probability
$O(\exp(-cu))$ of length at least $u$, by
[[theory/models_computation/tao_power_rate/L14095_finite_measure_at_the_critical_gauge/_proof|L14095, Section 1]].
In particular, for some absolute $C_0$ large enough,
$$
       \mathbb E[(1+t_{2i})\mathbf1_{\{t_{2i}>C_0i\}}]
                         \ll \exp(-ci).                         \tag{3}
$$
Indeed for small fixed $\lambda>0$ the conditional exponential
moment of each length is bounded by a constant $K$. Iteration
gives $\mathbb E\exp(\lambda t_{2i})\le K^{2i}$. Absorb the
linear factor using half the exponent and take $C_0$ large.

## 2. Counting inverse words

For a prescribed length $j$ take one positive odd integer $z$
agreeing with $v$ modulo $3^{j+1}$. For all admissible words
of this length the inverse states
$$
        u_i=(z-Y(i))/w_i,\qquad 0\le i\le j,
$$
are positive integers. Each step doubles the preceding state
or takes it to $(2u_{i-1}-1)/3$. The congruences ensure
integrality and the extra trit gives $u_i\equiv v_i\bmod3$.
Thus $T^i u_i=z$ and the first $j$ forward parities of $u_j$
determine the word in reverse. In particular distinct words
give distinct endpoints for this lift.

Write $J_i(x)$ for the number of odd departures in $i$ steps
from $x$. In any $2^\ell$ consecutive positive integers the
first $\ell$ forward parities run through all words once.
Indeed iterating the affine steps shows that adding $2^i$ to
$x$ preserves the first $i$ parities and increases $T^i x$ by
$3^{J_i(x)}$. This toggles the next bit, proving the assertion
inductively.

In an interval of length $O(A)$ with $A\ge2^\ell$, at most
$O_\beta(A\exp(-c_\beta\ell))$ integers have at least
$\beta\ell$ ones in these parities, for fixed $\beta>1/2$.
In a full period the fraction is at most
$((1+u)/(2u^\beta))^\ell$ by weighting words by $u$ per one.
Take $u>1$ sufficiently close to one and cover the interval
by full periods.

## 3. The positive lower bound

A martingale increment has magnitude at most the next block
length plus a constant. By centering, Taylor expansion and the
conditional tail in Section 1, its conditional exponential
moment at $\lambda$ is at most $\exp(C\lambda^2)$ for small
$|\lambda|$. Stop the nonnegative supermartingale
$\exp(\lambda(M_i-M_0)-Ci\lambda^2)$ at the first crossing
or a fixed deadline. Applying this to both signs of $\lambda$
gives, for fixed $A$ and large $p$,
$$
 \Pr\!\left(\max_{i\le2^p}|M_i-M_0|>
             A\sqrt{2^p\log(2+p)}\right)
                       \ll (2+p)^{-c A^2}.
$$
Here $|\lambda|$ is a sufficiently small constant times
$A\sqrt{\log(2+p)/2^p}$.

Fix $A$ large, then $p_0$ so the sum of these bounds for
$p\ge p_0$ is less than one half. Restrict to the complement
of the union of the crossing events and normalize. Cylinder
probabilities remain $O(w_{t_i})$. Comparing successive powers
of two and using $t_i\ge i$ gives, with $D$ absolute,
$$
                       |W_{t_i}|\le D R(t_i)
$$
at every positive cut, using the bound at $p_0$ also for the
earlier blocks. Project the restricted probability onto $F(v)$.

For an interval of length $r=2^{-N}$ with $N$ large and real
put $T_0=\lceil N/\gamma+D'R(N)\rceil$. Stop at the first cut
$j=T_0+a$ at or after $T_0$. For $D'$ sufficiently large,
$$
 -\log w_j=\gamma j+\theta W_j/2
      \ge\gamma j-\theta D R(j)/2\ge N+\gamma a/2.
$$
Indeed $R(T_0)/R(N)\to1/\sqrt\gamma$ and $R'(u)\to0$.
At fixed $j,k_j$ the weight $w_j$ is fixed. By (2) and
$F(v_j)\subset[0,B]$ the lifted endpoints whose projection
can meet the interval lie in a range of length at most
$r/w_j+B=O(r/w_j)$.

Take $\ell=\lfloor\gamma a/2\rfloor$. The previous cut is
before $T_0$, so $j-\ell$ lies after the starting cut of the
last block. Hence $e_{j-\ell}\ge e_j$. The first $\ell$ forward
bits at the endpoint contain at least $(1-\sigma)\ell/\theta$
ones, with $(1-\sigma)/\theta>1/2$. Since $2^\ell\le r/w_j$,
Section 2 leaves $O((r/w_j)\exp(-ca))$ endpoints, including
bounded $a$. Each gives at most one list and costs $O(w_j)$
in probability. The bound on $W_j$ allows $O(R(j))$ counts.
The interval therefore has mass at most
$$
              C r\sum_{a\ge0} e^{-ca}R(T_0+a)\ll h(r).
$$
Here $R(T_0+a)\ll (1+a)R(T_0)$ and $R(T_0)\asymp R(N)$.
The bound rules out atoms. Summing it over the interval hulls
of any sufficiently fine cover gives the lower bound in (1).

## 4. Removing paths of small height

We now use the original walk of Section 1. First we show that
the offsets admitting a representation with $e_t\le\delta t$
infinitely often have measure zero for small fixed $\delta>0$.

Take $0<\delta\le\sigma(\gamma-\sigma)/8$. At such a date $t$
put $\ell=\lfloor\sigma t/2\rfloor$. Since $e_{t-\ell}\ge0$,
the first $\ell$ forward bits at the lifted endpoint contain
at least
$$
             \frac{(1-\sigma)\ell-\delta t}{\theta}
              \ge\left(\frac12+\frac{\gamma-\sigma}{2\theta}\right)\ell
$$
ones for large $t$, using $\ell\ge\sigma t/4$. At fixed count
$k_t$ the endpoints lie in a range of length $O(1/w_t)$ by
$0\le Y(t)\le B$, and
$$
                 2^\ell\le1/w_t\le2^{(\sigma+\delta)t}.
$$
Section 2 gives $O(2^{(\sigma+\delta)t}\exp(-ct))$ prefixes
per count, with $c>0$ independent of how small we take $\delta$.

Even away from a cut, the tail of the offset series is at most
$B2^{-\sigma t}$ by the absolute weight bound. Cover each prefix
by one interval of this length. The cost over all $t+1$ possible
counts is $O((t+1)R(t)2^{\delta t}\exp(-ct))$. Choose $\delta$
so that $\delta\ln2<c$. The costs are summable, proving the
measure zero assertion. Discard also the countable set in
Section 1. It suffices to cover paths with unit addresses and
$e_t>\delta t$ eventually. These factor into complete blocks
since $e_t\to\infty$.

## 5. A merger test after any complete past

At stage $p$ start just after block $i=2^p$. For large $p$ take
$$
 n=\lfloor i/1024\rfloor,\qquad s=\lfloor\epsilon n\rfloor,
 \qquad f=\lfloor aR(s)\rfloor .
$$
Fix $0<\epsilon<\min(1/2,\eta,\delta/(2\theta))$ with $\eta$
from L13814 (1). We choose the absolute constant $a>0$ below.

For a positive integer $X$ use the competitors
$$
      X'=3^dX+b,\qquad 1\le d\le f,\qquad
      1\le b\le3^d,\qquad 3\nmid b
$$
with integral $d,b$. The competitors may be even. Let $\rho_s$
be the fraction of all residues modulo $2^s$ for which $X$ is
odd and all these competitors satisfy
$$
            T^s X'=T^s X,\qquad d+J_s(X')=J_s(X).              \tag{4}
$$
These equalities depend only on the residue. Increasing $X$
by $2^s$ preserves both parity words and changes the final
states by $3^{d+J_s(X')}$ and $3^{J_s(X)}$, respectively.

We have $\rho_s\gg\exp(-C f^2/s)$. Indeed
[[theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_index|L13804 (2)]]
at duration $s$ and width $u=2f+2=o(s)$ gives a fraction at
least $\exp(-C(1+u^2/s))$ satisfying the simultaneous test for
all exponents through $u$ and shifts of absolute value at most
$2^u$, using large positive lifts. Increase even centers by one.
The new center was tested with exponent zero and shift one.
The shifted competitors were tested since
$3^d+b\le2\cdot3^f\le2^u$. This operation has multiplicity
at most two.

Fix a list through block $i$ and one positive odd lift $z>2B$
of $v_{t_i}$ modulo $3^{256n+1}$. For each integer $n\le l<2n$
take $z2^l<X\le z2^{l+1}$ in a passing class modulo $2^s$ and
the class $1$ modulo three. Count the strict integer arrivals
$$
 T^\tau X=z,\qquad T^j X>2^{\sigma(\tau-j)}z\quad(0\le j<\tau).
$$
The duration is unique since an earlier visit would violate
the strict inequality.

Use [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1)]]
with binary parameter $s-1$ and ternary parameter one, both
at most $\eta l$. At the two endpoints the counts through
$z2^{l+q}$, for $q=0,1$, are
$$
                       \frac{2^{l+q-s+1}}3(b_z+o(1))
$$
in each such class. The errors in parentheses tend to zero
uniformly in the class and in $z$ as $n\to\infty$. Since
$b_z\asymp1$ on odd units, subtraction gives $\gg2^{l-s}$
per class. Only now sum over the $2^s\rho_s$ passing classes
to get $\gg\rho_s2^l$ arrivals in the indicated interval.

The inequalities $X/2^\tau\le z$ and $X>2^{\sigma\tau}z$ give
$$
                     s<l<\tau<128(l+1)\le256n .
$$
Read the path backwards from $z$ as an extension of the list.
Write $Y_{\rm loc},w_{\rm loc}$ for its local offsets and weights.
At every $1\le j\le\tau$ its inverse integer satisfies
$$
  2^{\sigma j}z <
       (z-Y_{\rm loc}(j))/w_{\rm loc}(j)\le z/w_{\rm loc}(j).
$$
Thus the extension is formally strict. Its addresses are units
since $X$ is a unit, $T$ preserves units and the lift keeps
one extra trit through the entire extension. Its factorization
preserves the prescribed past. By Section 1 the conditional
probability of this extended list is comparable to
$$
           w_{\rm loc}(\tau)=(z-Y_{\rm loc}(\tau))/X\asymp2^{-l},
$$
since $Y_{\rm loc}(\tau)\le B<z/2$.

For this one lift, distinct $X$ give distinct extensions.
Summing over the $n$ disjoint intervals gives an expected
number $\gg n\rho_s$ of these prefixes on the walk. A path
has at most $256n$ of them, one per possible duration. Call
the stage successful if at least one occurs. Its conditional
probability after any complete past at block $i$ is therefore
$\gg\rho_s$. Since $f^2/s\le a^2 L(s)$ and
$L(s)=\log p+O(1)$, choose $a>0$ small enough to give
probability $\gg p^{-1/2}$. The test uses at most $256n<i$
further blocks. It imposes no condition on the eventual
height margin of Section 4.

## 6. Exceptional lists

For a complete list of duration $t$ with unit addresses use
(2) and the neighborhood estimate in
[[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_proof|L14031, Section 2, (3)]].
The closed $2^{-t}$ neighborhood of $F(v_t)$ has length
$O(1/\sqrt t)$ uniformly. It contains each interval of the
$2^{-t}$ mesh meeting this set, so $O(2^t/\sqrt t)$ intervals
suffice. Scaling by $w_t$ gives intervals of length $w_t2^{-t}$
between $2^{-2t}$ and $2^{-t}$. Their combined cost is
$$
            O\big((2^t/\sqrt t)w_t2^{-t}R(1+2t)\big)
                        =O(w_t\sqrt{L(t)}).
$$

Consequently the projections of any family of such lists through
block $2i$ with total probability $P$ have a cover of mesh at most
$2^{-2i}$ and cost
$$
                   O\big(P\sqrt{L(C_0i)}+\exp(-ci)\big)
$$
by the cylinder comparison and (3). The portion with
$t_{2i}>C_0i$ alone costs $O(\exp(-ci))$. Summing over stages
shows that paths exceeding this duration infinitely often
project to a set of measure zero.

For each large fixed $p_0$ the probability of no success from
stage $p_0$ through stage $p$ is at most
$$
       \prod_{j=p_0}^p(1-cj^{-1/2})\ll_{p_0}\exp(-c'\sqrt p).
$$
Indeed each previous test is decided by the start of the next,
so we may condition successively. The full event is decided
by block $2i$ with $i=2^p$. Its cover cost tends to zero since
$L(C_0i)=O(\log p)$. Take the countable union over $p_0$ to
discard paths with only finitely many successes.

## 7. The cover at successful cuts

On a remaining path take a sufficiently late success. Use a
witnessing extension with final cut at digit $t=t_i+\tau$.
Then $i\le t\le C_0i$ and $s\asymp t$. For each competitor
in (4) replace the reversed path from $z$ to $X$ by that from
$z$ to $X'$. The words agree through $t-s$ since their forward
images at $s$ agree. At $j=t-u$ for $0\le u\le s$, the counts
are $k_j=k_t-J_u(X)$ and $k'_j=k_t-d-J_u(X')$. Hence
$$
 e'_j=e_j+\theta(d+J_u(X')-J_u(X))
                   \ge e_j-\theta s>0.
$$
Indeed $j\ge t-s\ge i$, so $e_j>\delta j$ throughout this late
segment, and $\theta s<\delta i/2$. The competitor is a unit
since $3\nmid b$. The same lift preserves all unit tests.
This proves strictness from the original root. Factor the
entire modified word into complete blocks again. This does not
require the cut at the start of the test to survive.

The local offset of the replacement is $z-w'_{\rm loc}(\tau)X'$.
Its local weight is $3^{-d}w_{\rm loc}(\tau)$ by (4).
Multiplying the local offset difference by $w_{t_i}$ gives
$$
 w'_t=3^{-d}w_t,\qquad Y'(t)=Y(t)-bw'_t,\qquad
          \sum_{d,b} w'_t=\tfrac{2f}{3}w_t.                    \tag{5}
$$
There are $2\cdot3^{d-1}$ choices of $b$ for each $d$. Different
$d$ give different counts and different $b$ at fixed $d$ give
different offsets. These lists are distinct at equal duration.

Use the closed interval
$$
                      [Y(t)-w_t,\,Y(t)+Bw_t].
$$
By (2) and $bw'_t\le w_t$ it contains all continuations that
preserve the final cut of the original list or of any competing
list. Even its concentric fivefold dilate costs
$O(w_tR(t))=O(w_tf)$ since $\sigma t<-\log w_t\le t$ and
$s\asymp t$. By (5) this is at most a constant times the sum of
the **unconditional** probabilities of the competing lists.

Use all such intervals with the stated bounds from stages
$p\ge P$. Each remaining path has arbitrarily late qualifying
successes. Select disjoint intervals whose fivefold dilates
cover the union. Indeed the family is countable, so within
successive dyadic length classes from large to small enumerate
the intervals, keeping each one that meets none already chosen.
Even a shared endpoint counts as a meeting. Every rejected
interval meets one at least half its length and hence lies in
that interval's fivefold dilate.

For each selected interval keep one generating list and its
competitors. The charged lists form an antichain in the tree
of complete blocks. Within each group this follows from equal
duration and distinctness. Across disjoint intervals comparable
lists would share the projection of the longer list followed
by zeros, since this extension preserves both final cuts.
Thus the charged cylinders are disjoint, and the sum of their
probabilities is at most one.

The total cost is bounded absolutely. The mesh is at most
$5(1+B)2^{-\sigma 2^P}$ since $t\ge2^P$. Letting $P$ increase
and including the null sets of Sections 1, 4 and 6 proves the
upper bound in (1).
