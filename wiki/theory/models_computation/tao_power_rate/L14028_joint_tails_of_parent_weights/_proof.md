---
name: theory/models_computation/tao_power_rate/L14028_joint_tails_of_parent_weights/_proof
desc: |
  Cut two inverse words at the same odd count.
  A common terminal state forces a prediction on
  matching blocks. Control the bounded remainder uniformly
  to obtain a constant term in the collision count.
tags: []
sources: []
created: 2026-12-17T00:40:56Z
updated: 2026-12-17T00:40:56Z
---

# theory/models_computation/tao_power_rate/L14028_joint_tails_of_parent_weights/_proof

***

Use the notation of the [[theory/models_computation/tao_power_rate/L14028_joint_tails_of_parent_weights/_index|statement]].
The argument has two parts. An estimate for simultaneous
large parent weights gives a moment bound. That bound
allows the pointwise comparison of finite and infinite
density sums to be integrated against the other parent.

## 1. Bringing both words to a common depth

For a word of inverse gaps put $w_i=3^i2^{-H_i}$.
Its cylinder at depth $i$ is $v\equiv Y_i\bmod 3^i$.
Use the records in
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_proof|L13779, (2)–(8)]].
Fix a sufficiently small positive rational $\sigma$ and
put $M_i=w_i2^{\sigma H_i}$, including $M_0=1$.
A word is a record if $M_i$ is largest at its end.
There are no ties. Write $\mathcal B(v)$ for the sum
of $w_i$ over all record words with $v$ in their cylinder,
including the empty word. Put
$$
             \bar A=\sum_{g\ge2} L_g\mathcal B,\qquad
             \bar B=L_1\mathcal B .
$$
We have $R_n,R\ll\mathcal B$ almost everywhere, uniformly
in $n$. The part of $\bar A+\bar B$ from words which
fail the record test after prepending their first gap
has bounded third moment. The other part is bounded by
$\mathcal B$, which has tail $O(t^{-2})$. In particular
$\bar A+\bar B$ has this tail. These assertions follow
from L13779 (7) and the estimate of the failed records
in the proof of (8).

For large $u$ put $N=\lceil\ln u\rceil$,
$Q=u^\epsilon$, with $\epsilon>0$ small
and fixed below. Define
$$
       a_0=u/Q,\qquad b_0=uQ,\qquad
       Y_*=2uQ^2,\qquad a_1=u/Q^8 .
$$
We show that $m\{\bar A>u,\bar B>u\}\ll u^{-2}/Q$.
The failed records cost $O(u^{-3})$ at threshold $u/2$.
The contribution to $\mathcal B$ from individual weights
at most $a_0$ has third moment $O(a_0)$ by L13779 (7).
Thus, except on measure $O(u^{-2}/Q)$, simultaneous
exceedance requires two records above $a_0$. Exactly
one has first gap one.

For independent tilted gaps with probabilities $3\cdot4^{-g}$,
the probability of a word of length $i$ and total $h$ is
$$
                  3^i4^{-h}=3^{-i}w_i^2 .                       \tag{1}
$$
The expected number of visits of $w_i$ to any interval
$[a,2a)$ is uniformly bounded under this law, as in
the proof of L13779 (4). Hence the sum of cylinder
measures of **all** words of weight above $t$, over
all lengths, is $O(t^{-2})$ by summing dyadic intervals.
Exclude any word above $b_0$, at cost $O(b_0^{-2})$.
By L13779 (4) with exponent eight, the sum of cylinder
measures of records with $w_i\ge a_0$ and $Y_i/w_i>Q$
is $O(a_0^{-2}Q^{-8})$. The remaining two offsets are
at most $Y_*$.

The lengths $i$ are $\gg N$ since $w_i\le(3/2)^i$.
They can also be taken $\ll N$. Indeed for
$\lambda=\mathbb E_{\rm tilt} w_1^{-1/2}<1$ the summed
measure for $i>C_1N$, $a_0\le w_i\le b_0$ is at most
$a_0^{-2}b_0^{1/2}\sum_{i>C_1N}\lambda^i$ by (1).
Choose $C_1$ large enough to make this $O(u^{-3})$.

### The cut of the longer word

Fix the smaller length $i$. We need the weight of the
other word **at this same length** to be at least $a_1$.
Prescribe any first $i$ trits of the target. At fixed
total $h$ there are at most $1+Y_*/w$ compatible
prefixes with $w=3^i2^{-h}$ and $Y_i\le Y_*$. Indeed
the integers $2^hY_i$ are distinct at fixed total by
successive inversion and agree modulo $3^i$.

For each such prefix the next target $(v-Y_i)/w$ is
Haar uniform given the prescribed trits. The conditional
probability of any extension to weight at least $a_0$
is $O((w/a_0)^2)$ by the summed cylinder bound. Thus
the cost of prefixes below $a_1$, conditionally on the
trits, is at most a constant times
$$
 \sum_{w<a_1}(1+Y_*/w)(w/a_0)^2
       \ll (a_1^2+Y_*a_1)/a_0^2\ll Q^{-4}.                    \tag{2}
$$
The weights in this sum are geometrically spaced.
Sum (2) against all possible shorter record cylinders
of total measure $O(a_0^{-2})$. No choice depending
on the higher trits was conditioned on.

## 2. Prediction from an exact meeting

We first prove a binary estimate. Give an odd shortcut
letter probability $p$ with $\log_3 2<p<1$, independently
at every date. For the application below $p=3/4$.
Compare $n$ letters on $x$ with $n+s$ on $2^s x+d$,
$s\ge0$ and $d$ integral. Align the final $n$ letters.
Retain classes $x\bmod 2^n$ with

* equal total numbers of odd letters, including the extra
  $s$ on the right,
* different last letters,
* equal terminal states.

The last test makes sense on a class because the slopes
in the remaining quotient are equal. The sum over these
classes of the geometric means of the two word probabilities
is $O_p(e^{-c_p n})$, uniformly in $s,d$, with $c_p>0$.

### Weights and conditional predictions

The extra right letters are fixed, so dropping their
probability can only increase the sum. After $i$ aligned
steps the left prefix fixes $x\bmod 2^i$. Indeed on
writing $x=x_0+2^i z$, the two current states $U_i,V_i$
have slopes $3^j,3^k$ in $z$, with $j,k$ the respective
odd counts including all earlier steps. Both are odd
slopes, so the next letters agree or disagree according
only to the prefix. This proves the prefix assertion by
induction and gives a permutation of aligned words.
An event of probability $a$ in either independent letter
law therefore contributes at most $\sqrt a$ by Cauchy–Schwarz.
Each row of the geometric mean has sum one on agreement
and $2\sqrt{p(1-p)}<1$ on disagreement. Dividing each row
by its sum gives a probability law, so more than $\zeta n$
disagreements cost exponentially little for any fixed
$\zeta>0$.

Put $r_i=3^{k-j}$ and $D_i=V_i-r_iU_i$, which is fixed
by the prefix. For left letters $e_i$ (odd equals one)
set
$$
 P_i(t)=\sum_{a=0}^{t-1}(1-e_{i+a}\log_2 3),\qquad
 W_i(t)=\tfrac13\sum_{a=0}^{t-1} e_{i+a}2^{P_i(a)} .
$$
Write $W_i=W_i(n-i)$ and use primes for the right aligned
word. The terminal value on the left is
$2^{-P_i(n-i)}(U_i+W_i)$, by composition. The equal
counts and terminal equality give $D_i=r_iW_i-W'_i$.
Whenever the next $b$ letters match,
$$
 D_i=(r_i-1)W_i(b)+2^{P_i(b)}(r_iW_{i+b}-W'_{i+b}).            \tag{3}
$$

### Large remaining offsets occupy few dates

Use either independent letter law. For some $\lambda>0$
and $\sigma_1>0$ we have
$\Pr(P_i(t)\ge-\lambda t)\le e^{-\sigma_1 t}$ by the
negative mean increment and an exponential moment.
Take $\lambda<1$. Call such an interval bad.

For any sufficiently large fixed integer $h$, the union
of bad intervals of length at least $h$ has size at most
$n/h^2$ except with probability $O_h(e^{-c_h n})$.
Indeed select disjoint intervals greedily from longest
to shortest. Tripling the selected intervals covers
the union. A larger union would supply $k$ disjoint
bad intervals of total length $l\ge n/(3h^2)$ with
$k\le l/h$. Each fixed list costs at most $e^{-\sigma_1 l}$
by independence. Listing ordered endpoints gives at most
$\binom{n+2k}{2k}$ lists. Its logarithm is
$O((l/h)\ln(2hn/l))=O(l\ln(h)/h)$.
Choose $h$ large and sum over $k,l$.

Outside this union $P_i(t)+\lambda t\le 2h$ for all
available $t$, using $P_i(t)\le t$ for $t<h$. Hence
$W_i\le K_h=C_\lambda 2^{2h}$ by geometric summation.
Apply the same argument on the right.

### Testing disjoint blocks

For any $b\ge1$ and real $y$,
$$
                  \Pr(|W_i(b)-y|\le 1/20)\le p .
$$
Indeed condition on all letters of this block except
the first. If $V$ is the inverse offset for those remaining
letters, $W_i(b)$ is either $2V$ or $(1+2V)/3$. Since
$V$ is zero or at least $1/3$, these differ by at least
$1/9$. At most one of the two initial letters works.

Set $\eta=(1-p)/2$. Choose $b$ a sufficiently large fixed multiple of $h$
so $2 K_h2^{-\lambda b}<1/20$ and $e^{-\sigma_1 b}\le\eta$.
Take $h$ large enough also for $2/h^2<\eta/(100b)$.
Partition the aligned letters into consecutive blocks
of length $b$, ignoring a final incomplete block.
At each block start put $y_i=D_i/(r_i-1)$ if $r_i\ne1$
and $y_i=0$ otherwise. Test whether
$$
         P_i(b)\ge-\lambda b\quad\text{or}\quad
                     |W_i(b)-y_i|\le1/20 .
$$
Under the independent left law the conditional probability
of failure is at least $\eta$ given the prefix. With
$B_*=\lfloor n/b\rfloor$, fewer than $\eta B_*/2$ failures
cost exponentially little. Indeed the conditional mean
of the exponential of minus the failure indicator is at
most $1-\eta(1-e^{-1})$. Iterate and use Markov's inequality.

On a retained class every matched block with both following
offsets at most $K_h$ passes. If $P_i(b)<-\lambda b$ and
$r_i=1$, (3) would give $|D_i|<1$. This integer cannot
vanish since the states would then agree through the
last letter. If $r_i\ne1$, use
$(r_i+1)/|r_i-1|\le2$ in (3). Thus except for the events
already bounded, there are at most $\zeta n+2n/h^2$
failures. Take $\zeta<\eta/(100b)$ to reach a contradiction
for large $n$. The binary estimate follows. In particular
the tests were made under a fresh left law, before imposing
any terminal condition.

### Returning to the inverse words

We now have two words of equal length $i\asymp N$,
with congruent offsets at most $Y_*$, both multipliers
in $[a_1,b_0]$ and exactly one first gap one. Order
the durations as $n,n+s$. Then $n\asymp N$ and
$0\le s\ll\ln Q$. Lift the common cylinder to any
sufficiently large positive odd integer $z$. The starts
$$
 x=(z-Y_i^{(1)})/w_i^{(1)},\qquad
 x'=(z-Y_i^{(2)})/w_i^{(2)}=2^s x+d,\qquad
 d=(Y_i^{(1)}-Y_i^{(2)})/w_i^{(2)}
$$
are positive odd integers, by successive applications of
$y\mapsto(2^g y-1)/3$. Thus $d$ is integral with
$|d|\le2Y_*/a_1$. In the shortcut map the two parity
words have $i$ ones each and differ at their last letters.
Their terminal states are both $z$.

At fixed $i,n,s,d$ an input class $x\bmod 2^n$ determines
both parity words. Each determines its gaps by reading
backwards. Under odd probability $3/4$ the geometric
mean of the word probabilities, including all $s$ extra
letters, is
$$
                  3^i2^{-2n-s}=3^{-i} w_i^{(1)} w_i^{(2)} .
$$
This is at least $a_1^2$ times the common cylinder measure.
Apply the estimate just proved at $p=3/4$. For fixed
data the summed cylinder measure is at most
$a_1^{-2}\exp(-c_1 N)$ up to a constant, with absolute
$c_1>0$ valid for all small $\epsilon$. The number of
possible data is $O(N^3Q^{10})$ by the bound on $d$.
Choose $0<\epsilon<\min(1/100,c_1/30)$. The sum and
the exceptions in Section 1 are $O(u^{-2}/Q)$ as claimed.
This proves the joint tail bound for $A,B$ by domination.

### The mixed moment

In the band $t\le\max(\bar A,\bar B)<2t$ put
$\nu=\epsilon/(4+2\epsilon)$. When the smaller value is
below $t^{1-\nu}$, the contribution to the integral of
$\bar A\bar B$ is $O(t^{-\nu})$ by the inverse square tail.
Otherwise the contribution is $O(t^{-\epsilon/2})$ by
the joint estimate at $t^{1-\nu}/2$. Dyadic summation gives
$$
     \int \bar A\bar B (1+\bar A+\bar B)^\xi\,dm<\infty          \tag{4}
$$
for $0<\xi<\nu$, proving the asserted moment.

## 3. Uniform convergence after the record

The mean comparison we need is
$$
      \sup_{l\ge b}\|R_l-R_b\|_1
         \ll \exp(-c_4(\ln b)^2) \qquad (b\ge2).                 \tag{5}
$$
For clarity, use the recursion in
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_proof|L13756, Step 1]].
Write $F_h=F_h^{(0)}$ there. It is the expected value
of $3\sum_{j=0}^2(p_j-1/3)^2$ for the conditional law
of digit $h$ of $Y_h$ given its preceding digits and $H_h$.
For $v=\lfloor h/12\rfloor\ge1$,
$$
       F_h\le F_{12v}\ll\frac{\ln(2v)}{v} F_v,\qquad F_v\le2 .
$$
Iterate $\lfloor\ln h/(2\ln12)\rfloor$ times. Each $v$
is at least a constant times $\sqrt h$. This gives
$F_h\ll\exp(-c_5(\ln h)^2)$. Forgetting $H_h$ only reduces
the mean square deviation. The preceding digits still have
the distribution of $Y_{h-1}$ modulo $3^{h-1}$. Hence
$\|R_h-R_{h-1}\|_1\le\sqrt{F_h}$ by Cauchy–Schwarz.
Sum over $h>b$ to get (5) with a smaller exponent constant.

Let $S_l$ be the sum defining $R_l$ restricted by $M_i<1$
for every $1\le i\le l$. We show that $S_l$ converges
uniformly, at the rate in (5) with a possibly smaller
constant. After a restricted prefix of length $k$, the
sum against any nonnegative function of the next target
of period $3^q$ costs at most $O_\sigma(k)$ times its
Haar mean for $q\le\sigma k/4$. This is the packing bound
in the proof of L13779 (2).

Fix $\epsilon'>0$ with $3\epsilon'<\sigma(1-2\epsilon')/4$.
Take large $l$ and $l\le l'\le(1+\epsilon')l$. Set
$k=\lfloor(1-\epsilon')l\rfloor$ and
$j=\lfloor(1-2\epsilon')l\rfloor$. First impose the restrictions
only through $k$. The difference of the two resulting sums
is bounded in absolute value by a constant times
$k\|R_{l'-k}-R_{l-k}\|_1$ by packing, since
$l'-k\le\sigma k/4$. Apply (5) with $l-k\asymp l$.

A violation at $i>k$ on either retained word implies
$M_i/M_j>1$. Keep the restrictions through $j$ and this
last test only. The test depends just on the next $i-j$
gaps. The function of the next target obtained by summing
the suffix density with this test has period dividing
$3^{l'-j}$. Its mean is the probability of the test under
the original gap law. For small $\sigma$ this is
$O(\exp(-c_6 l))$, since $i-j\gg l$ and
$\mathbb E\ln M_1=\ln3-2(1-\sigma)\ln2<0$ gives
$\mathbb E M_1^\tau<1$ for some $\tau>0$.
Packing applies at $j$ since $l'-j\le\sigma j/4$.
Summing over $i$ bounds the cost of restoring all tests.
The resulting estimate on each ratio window can be
summed along geometrically increasing lengths. Thus
$$
       \|S_l-S_\infty\|_\infty\ll \exp(-c_7(\ln l)^2)
                                                        \tag{6}
$$
for a bounded limit $S_\infty$.

## 4. The constant in the collision count

Take $\tau$ above so that $\mathbb E M_1^\tau\le\rho<1$
uniformly for all sufficiently small $\sigma$. For each
nonempty record $M_i>1$, so $H_i<i\log_2(3)/(1-\sigma)$.
Its cylinder measure equals its ordinary word probability
divided by $w_i$. Thus the total measure of record cylinders
at length $i$ is at most
$$
                  2^{\sigma i\log_2(3)/(1-\sigma)}\rho^i .
$$
We take $\sigma$ small enough from the start that this
decays exponentially. Let $E_n$ be the union of all record
cylinders of length greater than $n/2$. Then
$m(E_n)\ll e^{-\eta n}$ for some $\eta>0$.

Cutting at the unique maximum of $M_i$ expresses $R_n(v)$
as the sum over compatible records of lengths $j\le n$
of $w_j S_{n-j}((v-Y_j)/w_j)$. Off $E_n$ the same records,
all of lengths $j\le n/2$, occur in every sum of length
at least $n$. Their weights sum to $\mathcal B(v)$, finite
almost everywhere. Taking the limit and using (6) yields
$$
       |R_n-R|\ll \exp(-c_8(\ln n)^2)\mathcal B
                        \quad\text{off } E_n                    \tag{7}
$$
almost everywhere. The bound $O(\mathcal B)$ holds
almost everywhere without the exclusion.

Write $A_n=\sum_{g\ge2}L_gR_n$, $B_n=L_1R_n$. For
$1\le g\le n$ the exceptional set in (7) pulled back
under the argument of $L_g$ has measure $m(E_n)/3$.
On the union of these sets the integral of $\bar A\bar B$
is $O(\exp(-c_9(\ln n)^2))$. Indeed below
$\bar A+\bar B=e^{\eta n/4}$ use the measure bound,
and above it use (4). Outside the union, (7) controls the
product error for these branches by the same rate times
$\bar A\bar B$. Finally $\|\sum_{g>n}L_g\mathcal B\|_1
=2^{-n}\|\mathcal B\|_1$. Multiply by $\bar B$,
splitting at $\bar B=2^{n/2}$ and using (4) on the
upper part. Together these estimates give
$$
                \int |A_nB_n-AB|\,dm
                      \ll\exp(-c_{10}(\ln n)^2).               \tag{8}
$$

Put $T_n=\int R_n^2\,dm$. The diagonal terms in the
square of $R_{n+1}=\sum_{g\ge1}L_g R_n$ sum after
integration to $3\sum_{g\ge1}4^{-g}T_n=T_n$. For $h>g$
the two terms $L_gR_n,L_hR_n$ are $2^{1-g}$ times
$L_1R_n,L_{h-g+1}R_n$ evaluated at $2^{g-1}v$.
This change preserves Haar measure. Summing both orders,
$$
       T_{n+1}-T_n=2\sum_{g\ge1}4^{1-g}\int A_n B_n\,dm
                        =\tfrac83\int A_nB_n\,dm .
$$
By (8) the series $C_0=T_0+\sum_{n\ge0}(T_{n+1}-T_n-C)$
converges absolutely. Its tail from $n$ on has the stated
bound on reducing the exponent constant. This proves
the collision expansion.

## 5. A lower bound from two explicit words

We need a positive lower bound on $R$ almost everywhere
on the units. The limit $S_\infty$ in (6) is continuous
and $R\ge S_\infty$ almost everywhere. Its integral is
the probability that $M_i<1$ for every $i>0$ under the
original gap law. This is positive. Take the first gap
large enough to make $M_1$ small. Conditional on this
gap the chance of a later crossing is bounded by
$M_1^\tau\sum_{j\ge1}\rho^j$ as in Section 4. Thus
$S_\infty$ is bounded below by a positive constant on
some cylinder $a\bmod 3^l$. For every unit $v$ there
is a $1\le g\le 2\cdot3^l$ with
$2^g v\equiv1+3a\bmod 3^{l+1}$. Indeed $2$ has
order $2\cdot3^l$ there by successive cubing from $4$.
Use $R\ge L_gR$ and the finite range of $g$ to get the
bound $R\ge c_*>0$ almost everywhere on the units.

At depth $i\ge2$ take the gap words $(3,1,\ldots,1)$
and $(1,2,1,\ldots,1)$. Put $w=(3/2)^i/4$. The multipliers
are $w,2w$ and the offsets are $w-1/4,2w-1/4$ by summation.
On $v\equiv-1/4\bmod 3^{i+1}$ the two successive targets
after these words are $(v+1/4)/w-1$ and $(v+1/4)/(2w)-1$,
both units. Iterating the density equation gives
$A\ge c_*w$ and $B\ge2c_*w$ there almost everywhere.
Taking $i$ least with $c_*w>u$ gives
$$
 m\{A>u,\ B>u\}\ge 3^{-i-1}
        \gg u^{-\ln3/\ln(3/2)} .
$$
In particular $\int AB(1+R)^s\,dm$ diverges for
$s\ge\ln3/\ln(3/2)-2$ by integration of the tail of
$\min(A,B)$.
