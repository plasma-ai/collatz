---
name: theory/models_computation/tao_power_rate/L14095_finite_measure_at_the_critical_gauge/_proof
desc: |
  Use two fluctuations of the inverse walk. The first
  protects the path above the barrier. The second supplies
  many nearby histories to pay for one interval.
tags: []
sources: []
created: 2026-12-18T01:51:17Z
updated: 2026-12-18T01:51:17Z
---

# theory/models_computation/tao_power_rate/L14095_finite_measure_at_the_critical_gauge/_proof

[[theory/models_computation/tao_power_rate/L14095_finite_measure_at_the_critical_gauge/_index|..]]

***

Use binary logarithms except for $\ln$. All comparison constants
below are independent of the ternary unit. Write $L(i)=\log\log(16i)$.
The two factors that give the full cost of a successful interval
are excess of order $\sqrt{iL(i)}$ and a sum of relative weights
of the same order. They come from separate parts of the path.

## 1. What one can charge to disjoint lists

Use the notation and walk of
[[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_proof|L14031, Sections 1 to 3]].
Put $\theta=\log 3$, $\gamma=1-\theta/2$, $\sigma=1/128$.
At inverse digit $t$ with $k_t$ ones so far put
$$
 W_t=t-2k_t,\qquad w_t=3^{k_t}2^{-t},\qquad
 Y(t)=\tfrac13\sum_{j\le t,\ b_j=1}w_j,\qquad
 e_t=-\log w_t-\sigma t=(\gamma-\sigma)t+\theta W_t/2.
$$
A strict word has $e_t>0$ at all positive dates. A cut has
$e_t<e_j$ at every later date $j$. The blocks between cuts
of a strict word are its unique factorization. A strict suffix
preserves all cuts and noncuts up to its start. Inside a block
each positive local excess is at least the excess at its end.

Take the unrestricted walk on complete blocks. Let $t_i$ be
its duration at block $i$, $S_i=W_{t_i}$, and $D$ the first
block with $S_i<0$. Unit addresses $(v-Y(t))/w_t$ throughout
give a complete list probability comparable to $w_{t_i}$.
This holds also for conditional extension probabilities with
the relative weight, by division. Critical paths with infinitely
many ones give surviving lists. The remaining paths project
to a countable set. At a complete cut every strict continuation
has offset within $Cw_t$ of $Y(t)$ by geometric summation.

By L14031, $M_i=S_i+b_i'$ is a martingale with $|b_i'|\le B$,
and the death block has bounded expected length. For every
antichain $\mathcal A$ of surviving complete lists,
$$
           \sum_{A\in\mathcal A}\Pr(A) S(A)\ll1 .                 \tag{1}
$$
Stop at the list, death or a deterministic deadline. The
negative part costs at most $B$ plus the death block length.
Let the deadline increase. Also, from any history, over $l$
further blocks each sign has probability at least $p>0$ of
a change in $M$ of that sign of size at least $c\sqrt l$ for
all large $l$, by the conditional moments in L14031.

We need an exponential tail on block durations. For a single
block of length $s$ lift the initial unit to a sufficiently
large positive odd $z$ in its class modulo $3^{s+1}$.
At fixed count the inverse integers $(z-Y(s))/w_s$ are
distinct by deterministic forward iteration and lie in an
interval of length $O(1/w_s)$. For $l=\lfloor\sigma s\rfloor$
and large $s$, $e_{s-l}\ge e_s$ forces at least
$(1-\sigma)l/\theta$ ones in the last $l$ inverse bits.
These are the first $l$ forward bits in reverse. This count
exceeds half by a fixed fraction. Parity coding on complete
periods of $2^l$ consecutive integers and the binomial tail
give $O(e^{-c_1s}/w_s)$ choices, as $1/w_s>2^{\sigma s}$.
Multiply by the block weight and sum over counts. The result
is uniform after any complete history.

In particular $t_i>C_0i$ costs exponentially little for
sufficiently large $C_0$, even with fixed powers of $t_i$,
by iterating the conditional exponential moment. The centered
martingale increments have conditional exponential moments at
most $\exp(C\lambda^2)$ for small $|\lambda|$ by Taylor expansion.
Using the exponential supermartingale with parameter of order
$H/i$ gives, for $1\le H=o(i)$,
$$
 \Pr\{\min_{0\le l\le i}(M_{j+l}-M_j)<-H\mid\mathcal F_j\}
              \le \exp(-c_2 H^2/i).                              \tag{2}
$$

## 2. Many competitors for one source

Write $T$ for the shortcut map and $J_j$ for the number of
odd departures in $j$ steps. Let $n\asymp i$ and put
$F=\lfloor a\sqrt{nL(i)}\rfloor$ with small fixed $a>0$.
For a uniform residue $X$ modulo $2^{2n}$ consider
$$
 X'=3^d X+b,\qquad 1\le d\le F,\quad
 1\le b\le3^d,\quad 2\mid b,\quad 3\nmid b.
$$
Use sufficiently large positive lifts. With probability at
least $p_i=\exp(-C_1 F^2/n)$ the center $X$ is odd and
simultaneously for all these pairs
$$
                T^{2n}X'=T^{2n}X,\qquad
                d+J_{2n}(X')=J_{2n}(X).                         \tag{3}
$$
Indeed apply [[theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_index|L13804 (2)]]
at duration $2n$ and width parameter $2F+2=o(n)$. If the
original center is even increase it by one. Both this new
center and its competitors were tested at the original
center, since $3^d+b\le2\cdot3^F\le2^{2F+2}$. This map has
multiplicity at most two. Since $F^2/n\to\infty$ the loss
is absorbed by increasing $C_1$.

For each pair put $D_j=d+J_j(X')-J_j(X)$. Under the
unconditioned law, given the low $j$ bits of $X$, the next
two parities are each fair. Multiplication by the odd
$3^d$ preserves the two lifts and the shortcut parity coding
is bijective. Thus $D_j$ is a martingale with differences
bounded by one. The exponential maximal inequality gives
$$
 \Pr\{\min_{0\le j\le2n}D_j<-B_1 F\}
          \le \exp(-B_1^2 F^2/(4n))=o(p_i)
$$
for a sufficiently large absolute $B_1$.

Call a pair good if it satisfies (3) and never dips below
$-B_1 F$ through that time. The available weight
$\sum_{d,b}3^{-d}$ is comparable to $F$. Integrating the
weight lost to dips costs $o(Fp_i)$ before conditioning.
Thus a proportion $\gg p_i$ of all residues modulo $2^{2n}$
are odd and satisfy
$$
                   \sum_{\text{good }d,b}3^{-d}\gg F .           \tag{4}
$$
These conditions test just the residue, since both counts
and all intermediate parities do. Under count equality in
(3) the terminal states have the same slope in $X$, so
their equality is independent of the lift.

## 3. A trial from any surviving history

Starting at any large block date $J$ use successive dates
$i,j=i+\lfloor\eta i\rfloor$. Fix $\eta>0$ so small that
$(1-p)\sqrt{1+\eta}<1$. Take $\delta>0$ small enough that
a negative change from Section 1 over $j-i$ blocks forces
death by $j$ if $S_i<\delta\sqrt i$. For a survivor with
$S_i\ge\delta\sqrt i$ and $t_i\le C_0 i$ we give a trial
ending by $j$.

First build a reserve of $2H$ with $H=A\sqrt{iL(i)}$.
Use $R=\lceil K A^2 L(i)\rceil$ successive groups of
$l=\lfloor\eta i/(3R)\rfloor$ blocks. In each require a
martingale gain at least $c\sqrt l$ and no dip greater than
$\delta\sqrt i/2$ from its start. The maximal inequality
costs $O(l/(\delta^2i))$ per group. Each group succeeds
conditionally with probability at least $p/2$ and the walk
survives. Choose $K$ large so $Rc\sqrt l>2H+2B$, then $A>0$
small so $(p/2)^R\ge(\log i)^{-1/8}$ eventually. Restrict
the additional duration to $C_0 i$ at exponentially small
cost. Write $w_0^*$ for the weight through this new cut.

Now put $r=\lfloor\varepsilon i\rfloor$ with
$2r/\sigma<\eta i/3$, then $n=\lfloor\beta r\rfloor$ with
$2\beta<\min(1/2,\eta_0)$ where $\eta_0$ is the progression
exponent of [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1)]].
Fix one large odd positive lift $z$ of the unit for each
reserve history, modulo $3^{\lceil2r/\sigma\rceil+2}$. Use
this same lift throughout the trial. For each integer
$r\le l<2r$ seek strict arrivals $X$ at $z$ with
$z2^l<X\le z2^{l+1}$, prime to three and satisfying (4).
There are $\gg p_i2^l$ such arrivals. Indeed apply L13814
at both endpoints and sum over the admissible classes modulo
$2^{2n}3$. The relative error is uniform per class.

Each duration $s$ lies between $r$ and $2r/\sigma$ by the
size ratio and the strict test. The inverse site after $u$
digits is $(z-Y(u))/w_u\le z/w_u$, so real strictness implies
symbolic strictness. Every address is a unit since $X$ is
prime to three and so is every forward iterate. The lift
preserves these unit tests for the entire extension. Its
weight $w=(z-Y(s))/X$ is comparable to $z/X$ because $Y(s)$
is bounded and $z$ is large. Distinct $X$ give distinct words.
Each is a list of complete blocks. One walk can have at most
$\lceil 2r/\sigma\rceil$ such prefixes. Sum the probabilities
over the $r$ octaves and divide by this multiplicity to get
conditional probability $\gg p_i$ of at least one.

Require also that the excess relative to the reserve cut
never falls below $-H/2$ through the extension. By (2), the
bounded correction and the block interior inequality, failure
costs $O(\exp(-c_4 A^2L(i)))$. Choose $a$ sufficiently small
after $A$ so $2B_1F\le H/2$, the failure cost is $o(p_i)$
and $p_i\ge(\log i)^{-1/8}$
eventually. Stop at the first qualifying complete cut. Success
depends only on the list through this cut. The path survives
with final excess at least $3H/2$. Both parts fit
before $j$. The conditional success probability is at least
$q_i=(\log i)^{-1/2}$ for large $i$.

## 4. Charging whole projections

Every good $X'=3^dX+b$ reaches the same $z$ at the same
duration $s$ because it has merged by $2n<s$. The new
extension has $d$ fewer ones, weight $w'=w3^{-d}$ and
offset
$$
                Y'(s)=z-w'X'=Y(s)-w3^{-d}b .
$$
Its unit tests hold since $3\nmid b$. At inverse time $s-u$
its relative excess equals the main one plus $2D_u$, by
subtracting the first $u$ forward counts from the totals.
Up to inverse time $s-2n$ the words agree. At changed
dates $s-u\ge r/2$ the excess is at least
$-H/2-2B_1 F\ge-H$. Thus $e_{s-u}>0$ by its positive
linear term, since $H=o(r)$. This proves relative strictness.
The reserve gives global survival and final excess at least
$3H/2$. Factor each new extension from the reserve cut. All
earlier cuts are preserved. Internal cuts may differ.

Each alternative has a different source, since $1\le b\le3^d$
and $X$ is large. These complete cylinders have common digit
duration and are disjoint. By (4) the sum of their probabilities
times final excess is at least a constant times
$$
                 w_0^* w F H \asymp w_0^* w\,iL(i).
$$
The offset difference is at most $w$ in relative coordinates.
After each final cut the additional relative offset lies in
$[0,Cw']\subset[0,Cw]$ for every continuation preserving the
cut. If $Y_*$ is the offset at the reserve, the interval
$$
                 Y_*+w_0^*Y(s)+w_0^* w[-1,C]
$$
therefore contains the entire critical projections of all
charged lists and the main list, including zero tails.
Even five times this interval costs $O(w_0^* w\,iL(i))$ in
gauge $h$, since total digit duration lies between $i$ and $O(i)$.

From the successful intervals at dates $i\ge J$ take disjoint
ones whose fivefold dilates cover the union, by the $5r$
covering lemma. Keep one generating main list and its competitors
per selected interval. Across distinct selected intervals comparable
charged lists would share a projected point. Indeed append
only zeros to the longer list, preserving all its cuts and
all earlier cuts of the shorter list. This contradicts
disjointness. Thus the charged lists form one antichain and
(1) gives total cost $O(1)$. The mesh tends to zero with $J$
since critical weights are at most $2^{-\gamma t}$.

## 5. Paths with no success

Let $u_i$ be the probability of surviving to date $i$ without
earlier success and $v_i$ its portion meeting the trial entry
conditions. First successful main lists are an antichain.
Their final excess and (1) give
$$
                  \sum_i q_i\sqrt{iL(i)}\,v_i<\infty .
$$
By the negative fluctuation and duration bounds,
$u_j\le(1-p)u_i+v_i+O(\exp(-c_5i))$. Multiply by
$q_j\sqrt{jL(j)}$ and sum, using the strict contraction in
Section 3 since the ratio of successive weights tends to
$\sqrt{1+\eta}$. This gives
$\sum_i q_i\sqrt{iL(i)}\,u_i<\infty$. But
$\sum_i q_i/\sqrt{L(i)}=\infty$ on these geometric dates,
so $\liminf_i\sqrt i L(i)u_i=0$.

For the remaining paths use a separate cover at block $i$.
At duration $t=t_i$, (3) in L14031 covers each residual
projection by $O(2^t/\sqrt t)$ intervals of length $w_t2^{-t}$.
These cost $O(w_t\sqrt t\,L(t))$ together. Sum using the walk
probability and the exponential duration tail. The total is
$O(\sqrt i L(i)u_i)+o(1)$ and tends to zero on a subsequence.
The successful cover has a uniform bound independent of $J$.
Sending $J$ to infinity proves the assertion.
