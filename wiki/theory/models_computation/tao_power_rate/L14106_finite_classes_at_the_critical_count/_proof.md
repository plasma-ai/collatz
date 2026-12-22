---
name: theory/models_computation/tao_power_rate/L14106_finite_classes_at_the_critical_count/_proof
desc: |
  Detect a new partner by a different last letter.
  Use two precisions to pass from a small chance of error
  to a bound covering every member of a class.
tags: []
sources: []
created: 2026-12-19T02:48:08Z
updated: 2026-12-19T02:48:08Z
---

# theory/models_computation/tao_power_rate/L14106_finite_classes_at_the_critical_count/_proof

[[theory/models_computation/tao_power_rate/L14106_finite_classes_at_the_critical_count/_index|..]]

***

## 1. The first joining time

Use $b=\log_3 2$ and $\theta=\log_2 3$. Every bit word
$w$ of length $n$ is realized on exactly one input class
modulo $2^n$. Indeed a lift by $2^i$ after $i$ bits
changes the current value by the odd number $3^{J_i}$.
Thus each next bit specifies one of two lifts. For the
input representative $x$ in $[1,2^n]$, varying the
quotient adds multiples of $3^h$ to its terminal $y$,
where $h=J_n$. So $w$ occurs at all sufficiently large
terminals with
$$
                2^n y\equiv B(w)\pmod{3^h}.
$$
In fact every positive terminal of this class works.
In reverse, a zero doubles and a one takes $z$ to
$(2z-1)/3$. Integrality holds at every stage by comparison
with a large lift, since each one consumes one trit.
All intermediate values remain positive.

At a common terminal, the source difference is exactly
$(B(w)-B(w'))/3^h$. Distinct words give different
differences. Thus $|C_n|$ is the class size. Appending
one common letter $e$ replaces $B$ by $3^eB+2^n e$ and
preserves the difference. Conversely equal last letters
can be removed while preserving the difference.
Consequently
$$
 F_n=\{C_n\ne C_{n-1}\}
$$
occurs exactly when the class contains both last letters.
Here a given difference cannot specify two different words
at the same terminal.

The proof estimates $F_n$ itself. A rule that seldom
predicts the last letter wrongly might still miss one
word in almost every large class. We use one precision
to limit how large such classes can be and a second
precision to rule out even a single wrong letter.

## 2. Two precisions

Read a word backwards. Its last $j$ ones with their following
zeros form a suffix
$$
             10^{g_j-1}\cdots 10^{g_1-1}.
$$
From a terminal of this suffix one can read a residue
modulo $3^j$ determined by the gaps. The last bit is
$\mathbf1_{g_1=1}$. We use the following elementary
estimate, proved in sections 4 to 6.

**Bit estimate.** Fix $b<p_*<1$. For independent gaps
of law $q(1-q)^{g-1}$, $b\le q\le p_*$, there is a rule
depending only on $q,j$ and the terminal residue modulo
$3^j$. It can decline to answer. Uniformly,
$$
 \Pr(\text{no answer})\ll e^{-c\ln^2 j},\qquad
 \Pr(\text{wrong answer})\ll e^{-c j^{1/5}} .                 \tag{3}
$$
Only an answer actually given counts in the second bound.

Choose an integer $L$ large and $L\le\sqrt n$. Suppose
$b-1/L\le p\le p_*$. On independent forward bits of
bias $p$, use the rule at $q=\max(b,p)$ on a prefix of
length $t\ge 3j$, where $j\le L$. Decline if there are
fewer than $j$ ones. The class at time $t$ determines
the answer since it gives the count and at least the
required trits when the count suffices.

Both bounds (3) still hold. Indeed the last $j$ gaps
are independent geometric gaps of parameter $p$ read
from an independent tape backwards, stopping if the
prefix runs out. Duration beyond $3j$ costs $O(e^{-cj})$
by the binomial lower tail, since $p$ exceeds $1/2$
by a fixed amount. Up to that duration the ratio of word masses at
$p$ and $q$ is at most $\exp(O(j/L))$ by taking logarithms.

Put $k=\lfloor L^{1/8}\rfloor$. Use $j=k$ at all dates
$3k,\ldots,n$. Except for mass $O(n e^{-c\ln^2 L})$,
every answer is given and correct. In one final class at
most $2^{3k}$ words have this property. Indeed the last
answer is fixed and, after removing the indicated letter
$e$, the preceding terminal is known modulo $3^{h-e}$
by applying $(2y-e)/3^e$. Continuing recovers the entire
suffix down to date $3k$.

Conditional on one final class the words are uniform.
In any class larger than $2^{3k+1}$ at least half its
words must fail this recovery. Hence the probability of
such classes is $O(n e^{-c\ln^2 L})$. Now take $j=L$ at
the terminal date. If an answer is given on a class
with both last letters it must fail on at least one
member. Thus
$$
 \Pr_p(F_n)\ll n e^{-c\ln^2 L}+2^{3k+1}e^{-c L^{1/5}}
                 \ll n e^{-c'\ln^2 L}.                          \tag{4}
$$

## 3. Consequences for a layer and for the maximum

For $p\ge b$ use $L=\lfloor\sqrt n\rfloor$ in (4) and
sum over the time of a change. This proves stabilization
and the claimed tail. To obtain arbitrary polynomial decay
at time $t\le n$ for $p$ in (1) of the statement take
$$
        L=\lfloor\min(\sqrt t,\exp(A\sqrt{\ln t}))\rfloor
$$
in (4) with $t$ in place of $n$. Then $p\ge b-1/L$.
Choosing $A$ sufficiently large makes the bound
$O_D(t^{-D-3})$, absorbing an initial range into the
constant. Conditioning on $J_n=h=np$ costs a bounded
factor for events on the first $t\le n/2$ bits. The
largest remaining binomial atom is $O(n^{-1/2})$ and
the conditioning atom is $\gg n^{-1/2}$ by Stirling.
For $t>n/2$ the cost is $O(\sqrt t)$. These comparisons
hold uniformly for large $n$ in (1). Summing for $t>m$
proves both finite tail estimates. Sampling the first
$m$ bits without replacement in the layer differs from
independent sampling by at most $\binom m2/n$, by coupling
until a repeated index. This proves (2). Let $n$ tend to
infinity at fixed $m$ and then increase $m$ to get the
limiting law at $b$.

Averaging $1/|C_n|$ counts one per occupied class, hence
gives $D(n,h)/\binom nh$ in the uniform layer. Finiteness
of $C_\infty$ gives $c_b>0$. At length three, $100$ and
$001$ coincide in residue and count. This gives a positive
chance of size at least two forever, so $c_b<1$.

The event $h_n(y)\ge h$ is equivalent to the availability
of count exactly $h$. Read an inverse path through the
$h$th one and finish by doubling. Thus the fraction
in a full period is $3^{-h}D(n,h)$. Expanding $v^{h_n(y)}$
by its successive differences gives for $p=v/(3+v)$
$$
 \frac{R_n(v)}{(3+v)^n}
  =\frac1v\left(\frac3{3+v}\right)^n
        +(1-1/v)\mathbb E_p\frac1{|C_n|}.                    \tag{5}
$$
This proves the maximum assertions by the independent
prefix estimates, with no conditioning cost. For fixed
$p\ge b$ in the stated range the error is $O(e^{-c\ln^2 n})$.


## 4. One regular scale

We prove (3) from scratch. The method uses the long
agreement test and the comparison of inverse durations
from *Decoding and collisions of inverse Collatz words*.
Here we need to decide just the last bit and may decline
on a set of residues.

At inverse depth $r$ write
$$
 H_i=\sum_{a=1}^i g_a,\qquad w_i=3^i2^{-H_i},\qquad
 Y_i=\tfrac13\sum_{a=1}^i w_a .
$$
Use $H_0=Y_0=0$, $w_0=1$. A suffix of $i$ gaps as
in section 2 carries its source $x$ to $w_i x+Y_i$.
Its terminal trits are $Y_i\bmod 3^i$, using the inverse
of two in the residue ring. Call another gap word
compatible if it gives the same $r$ trits. This implies
agreement of the first $i$ trits at every $i\le r$.

At fixed $i,H_i$ the integers $2^{H_i}Y_i$ are distinct.
For $i>1$ subtract $3^{i-1}$ and take the binary
valuation to get $g_i$, then divide out that power and
repeat. Duration fixes $g_1$. Thus at fixed trits and
duration at most $1+M$ words have $Y_i/w_i\le M$,
since their numerators are congruent modulo $3^i$.

Take $B=\delta\sqrt{r\ln r}$ with a small constant
$\delta>0$. Call the sample regular if
$$
                  \max_{i\le r}|H_i-i/q|\le B .
$$
Except on mass $O(e^{-cB})$ every compatible word satisfies
$$
                 w'_i\le 2^B\max_{a\le i} w_a
                   \qquad (1\le i\le r).                       \tag{6}
$$
Indeed a violation requires $d=H_i-H'_i>B$. Fixing the
competing prefix and $d$, the sampled prefix has
$Y_i/w_i\le i2^{d-B}$ and shares its trits. Each choice
has mass $(1-q)^d$ times that of the competing prefix.
Sum $(1+i2^{d-B})(1-q)^d$ over $d>B$, then use total
mass one for the competing prefixes and sum over $i$.
Here $2(1-q)\le2(1-b)<1$.

Since $\theta-1/q\ge0$, regularity gives
$\max_{a\le i} w_a\le 2^{2B}w_i$. Assume (6) as well.
At any inverse depth $i$ and duration difference
$d=H'_i-H_i$ we now have
$$
                    d\ge-3B,\qquad
          Y'_i/w'_i\le i2^{3B+d},\qquad Y_i/w_i\le i2^{2B}.
                                                                    \tag{7}
$$
Choose a fixed $A>1$ with $8[2(1-b)]^A<1$. At depth
$r$ the total mass of compatible words with $d>AB$,
relative to the sampled word, is at most
$$
       \sum_{d>AB}(1+r2^{3B+d})(1-q)^d\ll e^{-cB}.             \tag{8}
$$

We claim that outside a further set of probability
$O(e^{-cB})$, no compatible word with $d\le AB$ gives a
different last bit on a regular sample satisfying (6).
Consequently at every such good sample the conditional
probability of its bit given the trits is at least
$1-O(e^{-cB})$, by (8).

### Reducing to fixed shifts

Use a common large terminal for a proposed pair. Write the
shorter and longer durations as $m$ and $m+s$, and their
sources as $x$ and $2^s x+a$. By (7) at depth $r$,
$$
      r\le m\le m+s\le 2r,\quad
      0\le s\le (3+A)B,\quad |a|\le\exp(C_A B).
$$
Indeed $a$ is the difference of the two offsets $Y_r$
divided by the longer word's multiplier, with sign chosen
according to the ordering. The bounds hold for large $r$.

Fix $m,s,a$ and align the final $m$ letters. The extra
$s$ letters are fixed by $a$. In a class of $x\bmod 2^i$
the states after $i$ aligned steps have slopes $3^u,3^v$
in the remaining quotient, where $u,v$ are their counts,
including extra letters. Thus either aligned word runs
bijectively through all words of length $m$ as $x$ varies
modulo $2^m$. Whether the next bits disagree is known
before the next bit on the left is drawn.

We can bound the sampled mass by drawing independent
left letters of bias $q$ and counting the qualifying pairs
in this experiment. In fact the sampled gap word has the
mass of its forward bits. If it is on the right the extra
$s$ bits only reduce its mass, since both full words have
$r$ ones. At fixed data the left word determines both
words. We can ignore invalid gap lists. It suffices to
give a bound $O(e^{-KB})$ for any prescribed $K$ by taking
$\delta$ small, since there are at most $\exp(O_A(B))$
choices of the data.

## 5. Many tests after long agreements

Write $U,V$ for the aligned states. A mismatch is a
position with different letters. If there are $l$ mismatches
and $j$ ones in the extra letters, equal final counts
require $(l+j)/2$ left ones at mismatches. The mismatch
positions are predictable, so one may draw their bits
from a separate independent tape. The probability for
this count on its first $l$ bits is at most
$$
            [2\sqrt{q(1-q)}]^l (q/(1-q))^{j/2}.
$$
This uses no conditioning on reaching $l$ mismatches.
Since $j\le s=O_A(B)$, summing excludes more than $F B$
mismatches at cost $O(e^{-2KB})$, for fixed sufficiently
large $F$. All constants here may depend on $p_*$.

Call a maximal run of matches long at length at least
$r^{1/3}$. Long runs beginning with $u\ne v$ occupy
less than $m/4$ letters except on mass $O(e^{-cm})$.
Indeed $g$ matches require $U\equiv V\bmod 2^g$ by the
parity bijection. The dependence on the remaining
quotient has coefficient $3^u-3^v$ with valuation
at most $2+\log_2(2r)$ by factoring successive squares.
Thus at least $g-O(\ln r)$ left letters are prescribed,
at conditional cost at most $p_*^{g-O(\ln r)}$. For
disjoint fixed intervals these costs multiply by
successive conditioning, testing the unequal counts
at each start. There are at most $2r^{2/3}$ such long
intervals and $\exp(O(r^{2/3}\ln r))$ endpoint lists.

At a run beginning with equal counts there are $i$
ones remaining on both sides. Here $i\ge1$, since the
last letters differ. Both remaining strings have the
same length and consist of their $i$ complete inverse
gaps with possibly some initial zeros in forward order.
The number of such zeros is $O_A(B)$ on both sides.
To see this, after a common elapsed time from the end
the unused part of the sampled gap adjacent to these
$i$ gaps has length at most $1/q+2B$ by regularity.
When $i=r$ the sampled string has no initial zeros.
On the other side (7) bounds how much shorter the
$i$ gaps can be. Equivalently the common remaining
length $l$ satisfies
$$
                 H_i,H'_i\le l\le H_i+1/q+2B.
$$
The offsets of the two remaining strings are $Y_i,Y'_i$
and the common multiplier is $3^i/2^l$. By (6) and
regularity we get
$$
                   0<|U-V|\le \exp(C B).
$$
Equality of the states would force identical last
letters. The matches at this start therefore number
exactly $g=\nu_2(U-V)\le C'B$, known from the past.
Indeed $U-V$ is an integer independent of the remaining
quotient and the run must end in a mismatch.

Short runs occupy at most $(FB+1)r^{1/3}=o(r)$ letters.
This leaves at least $m/2$ letters in long equal-count
runs. There must be at least $c_1r/B$ such runs, with
$c_1>0$ independent of $\delta$ for all sufficiently
large $r$.

### Reading the next few letters

Search at the first aligned position and just after
each mismatch for an equal-count start with known
$g\ge r^{1/3}$ and enough room for $g$ matches and
$d_0=\lceil 3\log_2(2r)\rceil$ further letters. Require
$U\ne V$. After selecting such a run skip its matches
and the $d_0$ test letters before searching again.
At most one subsequent long run starts in each test,
and at most one lacks room at the end. Thus the pairs
being counted give at least $R=\lfloor c_1r/(3B)\rfloor$
selections. The search itself uses only exposed bits.

Given a selection and the left test letters, the number
$J$ of left ones in the $g$ matches is binomial with
parameters $g,q$. The difference after the matches is
$3^J(U-V)/2^g$ up to the chosen sign. A proposed right
test word fixes this difference modulo $2^{d_0}$. The
factor $(U-V)/2^g$ is odd, and 3 has order $2^{d_0-2}>2r$
modulo $2^{d_0}$ by successive squaring. At most one
$J$ is possible. The largest binomial atom is $O(g^{-1/2})$
by Stirling, uniformly on this bias range. Choose
$0<\xi<1/2$ with $3H_2(\xi)<1/24$. The chance of at most
$\xi d_0$ mismatches in the test is at most
$$
            2^{d_0 H_2(\xi)}O(g^{-1/2})\le r^{-1/10}
$$
for large $r$, by the binomial bound on the number of
possible right words. The bound holds given the past
at selection, before reading the run.

If half the first $R$ tests have more mismatches, their
total exceeds $F B$ for sufficiently small $\delta$,
since $r\ln r/B^2=\delta^{-2}$. Otherwise successive
conditioning and a union over subsets cost at most
$2^R r^{-R/20}$, again $O(e^{-2KB})$ by taking $\delta$
small. One imposes that each selected test exists when
using its bound. This proves the claim of section 4.

## 6. Finding a scale

We give the argument yielding the two different error
bounds in (3). Take all powers of two $r$ between $\sqrt j$
and $j$. The chance that none is regular is $O(e^{-c\ln^2 j})$.
To see this let $X_i=H_i-i/q$. For a block of length $l$
write $U$ for the maximum absolute centered partial sum
in that block divided by $\sqrt l$. For $0\le s\le c_0\sqrt l$,
$$
                 \mathbb E e^{sU}\le C e^{Cs^2}.
$$
Indeed for either sign the one-step exponential moment at
$2s/\sqrt l$ is at most $e^{Cs^2/l}$ by the geometric tail
and centering, with $c_0$ sufficiently small. Stopping at
the first crossing and using that the remaining exponential
moment is at least one gives
$\Pr(U>u)\le 2\exp(Cs^2-2su)$. Integration gives the claim.

Use the independent blocks $(2^{i-1},2^i]$ for $i\ge1$
and the first gap for $i=0$, with maxima $U_i$. Put
$N=\lfloor\log_2 j\rfloor$. Sum the normalized maxima
$r^{-1/2}\max_{a\le r}|X_a|$ over the chosen powers.
By the triangle inequality this is at most
$\sum_{i=0}^N d_i U_i$ where
$$
              d_i\le C\min(1,2^{(i-N/2)/2}).
$$
This follows by summing the ratios of square roots of
block length and prefix length. Irregularity at all these
scales requires a sum $\gg_\delta N^{3/2}$. Take the
exponential moment at $\lambda=\epsilon\sqrt N$. Each
$\lambda d_i$ is in the preceding range for large $N$,
including on the first blocks. The log moment is at most
$O(N+\epsilon^2 N^2)$. Exponential Markov with sufficiently
small fixed $\epsilon$ proves the bound.

Each shorter residue is obtained by reducing the available
trits. Use the first scale where some last bit has conditional
probability at least $1-e^{-2j^{1/5}}$ given that scale's
residue, and otherwise decline. At any regular scale
$\sqrt j\le r\le j$ the estimate in section 4 suffices for
this threshold for all large $j$ apart from mass $O(e^{-cB})$.
A union bound and the preceding maximal estimate control
indecision. For a wrong answer at a fixed scale, sum the
conditional error over just the residues meeting the threshold.
A union bound over the scales gives the other part of (3).
No conditioning on which scale was chosen is needed.

## 7. Sharp approximation at a fixed count

For $p=h/n\in[b,p_*]$, write $\mu_{n,h}$ for the law
on the layer. In total variation norm,
$$
 \mu_{n,h}
   =\mu(p)-\frac{p(1-p)}{2n}\mu''(p)+O(n^{-2}).               \tag{9}
$$
In particular its distance from $\mu(p)$ has order $1/n$
uniformly here. The conclusion concerns the entire law.
A given scalar average may have a zero first correction.

Indeed put $Q_t=\delta_{C_t}-\delta_{C_{t-1}}$ for $t\ge1$
and $Q_0=\delta_{\{0\}}$, using unit point masses. Then
$\mu(p)=\sum_{t\ge0}\mathbb E_p Q_t$. A word of weight $i$
at length $t$ has probability $P=p^i(1-p)^{t-i}$.
Its derivative of any fixed order $r$ is bounded by
$O_r((1+t)^r P)$ on the given compact interval. Since
$Q_t$ vanishes off $F_t$ for $t>0$, (4) permits termwise
differentiation of all orders in the norm, with right
derivatives at $b$.

On the uniform layer the probability of the same prefix,
for $t\le n^{1/4}$, is
$$
 \frac{(h)_i(n-h)_{t-i}}{(n)_t}
   =P-\frac{p(1-p)}{2n}P''+
                   O((1+t)^4 P/n^2),
$$
where the factorials are falling. Divide by $P$ and expand
the products through first order. The coefficient at $1/n$
is $\binom t2-\binom i2/p-\binom{t-i}2/(1-p)$, and the
sum of absolute first-order factors is $O(t^2/n)$.
This proves the displayed uniform error by the product
expansion. Sum against $Q_t$. Larger $t$ give an error
smaller than any fixed inverse power, by (4) and the
conditioning bounds in section 3. This proves (9).

To check that $\mu''(p)$ cannot vanish, write
$f_d(p)=\Pr_p(d\in C_\infty)$ for positive integers $d$,
and $(\Delta_a f)_d=f_{ad}-f_d$. A shift $2d$ preserves
the initial bit and becomes $d$ after zero or $3d$ after
one. For the converse, prepending $e$ to a suffix $v$ gives
$B(ev)=e3^{J(v)}+2B(v)$ with $J(v)$ its number of ones.
A suffix shift $3^e d$ therefore gives shift $2d$. Thus
$$
 f_{2d}=(1-p)f_d+p f_{3d},\qquad \Delta_2 f=p\Delta_3 f.
$$
The sequences $f,f',f''$ tend to zero as $d\to\infty$,
by dominated convergence for the finite variation measures
on finite sets. If $\mu''(p)=0$, differentiating the identity
twice gives $\Delta_3 f'=0$, hence $f'=0$ by decay along
each ray $d,3d,\ldots$. Differentiating once then gives
$\Delta_3 f=0$, hence $f=0$. But $001$ has the partner
$100$ at shift one. Compactness now gives a uniform positive
lower bound on the norm of the correction in (9).
