# Critical parity statistics in weighted pruned $3x+1$ trees

Boleslav Bobčík. Version 1.0.0. [Published PDF](https://github.com/bbobcik/math/releases/download/critical-patterns-v1.0.0/critical-patterns-v1.0.0.pdf).

> Copyright © 2026 Boleslav Bobčík. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This Markdown reading copy adapts the [edition source](https://github.com/bbobcik/math/tree/da597d685c7635a82abf130d5595bb6777869aec/collatz/critical-patterns/paper). It expands macros and references, resets the tables and keeps the figure captions. The notation table gives section and equation references. See the PDF for diagrams and exact typesetting.

## Abstract

Give a depth-$k$ path in a pruned $3x+1$ tree mass $w^m$,
where $m$ counts odd steps. At $w=3/2$ the empirical word
frequencies attainable without exponential loss of probability
over all roots form a segment from Bernoulli bits of bias $1/3$
to the all-ones sequence. We prove exponential exclusion off this
segment uniformly over roots and simultaneously on all intervals
of length at least $\delta k$, for each fixed $\delta>0$.
At the fixed root $-1$ every point is attained on whole paths
at this exponential scale. At Haar-almost every $3$-adic unit
root only the Bernoulli endpoint survives.

## 1. Introduction

Starting at $728=3^6-1$, take five successive odd predecessors under the
shortcut $3x+1$ map. This gives

$$
 728\longrightarrow485\longrightarrow323\longrightarrow215
 \longrightarrow143\longrightarrow95.
$$

Each arrow sends $y$ to $(2y-1)/3$. A second possible move is
doubling. Keep only integer labels prime to three, including at the
last step. The resulting tree has seven paths of length five.
If each odd move doubles the mass of a path, the displayed path
alone carries $32$ of the $65$ units of mass. The average total
mass over unit classes is $(5/3)^5\approx12.9$.

**Figure 1.** Each strip partitions the probability among the same seven leaves.
Read from the root, a word records an odd predecessor as $1$.
The rightmost leaf has probability $1/7$ above and $32/65$ below.

More generally, an odd predecessor contributes a factor $w>0$.
The mean over unit classes at depth $k$ is $(1+w/3)^k$, whereas a single
all-odd path contributes $w^k$. The two bases agree at
$C=3/2$. At this value the number of odd steps alone gives
an incomplete picture. Consider paths on which two thirds of the steps
are odd. Independent bits at that bias would give adjacent ones with
frequency $4/9$. We shall see why the only frequency of adjacent ones
that avoids exponential loss at this odd fraction is $5/9$.

### 1.1. The critical segment

Fix a finite nonempty collection $\mathcal U$ of nonempty binary
words. For an interval $I$ of $n$ successive steps let
$F_I(u)$ be the number of occurrences of $u$ wholly in $I$,
including overlaps, divided by $n-r+1$ for $r=|u|\le n$.
Set it to zero for $r>n$. Write $F_I$ for the vector and
$F_k$ for the vector on the whole path. For a word with $h$ ones put

$$
 B_p(u)=p^h(1-p)^{r-h},\qquad B=B_{1/3},\qquad J(u)=\mathbf{1}_{\{h=r\}},
 \qquad S=\{(1-\alpha)B+\alpha J:0\le\alpha\le1\}.
$$

At root $a$ let $A_k(a,w)$ be the total mass and $\mathbb P_{a,k,w}$ the
normalized law. Eligible roots are $3$-adic units, including all
integers prime to three. See §2 for the finite definition.

**Theorem 1.1 (Critical frequencies).**
At $w=C$ the following hold for every such collection.

1. For every $\epsilon>0$ and $0<\delta\le1$ there are
$c>0,k_0$ such that for every $k\ge k_0$ and eligible root $a$,

$$
 \mathbb P_{a,k,C}\{\exists I,\ |I|\ge\delta k,\
                  \operatorname{dist}_\infty(F_I,S)>\epsilon\}\le e^{-ck}.
$$

2. For every $v\in S$ and $\epsilon>0$,

$$
 \lim_{k\to\infty}\mathbb P_{-1,k,C}
       \{\|F_k-v\|_\infty<\epsilon\}^{1/k}=1 .
$$

3. For every $\epsilon>0$ and $0<\delta\le1$ there is $c>0$
such that for Haar-almost every unit $a$, for all $k\ge k_0(a)$,

$$
 \mathbb P_{a,k,C}\{\exists I,\ |I|\ge\delta k,\
                  \|F_I-B\|_\infty>\epsilon\}\le e^{-ck}.
$$

Distance uses the sup norm. One coefficient serves every word on
a given interval and may vary between intervals. Part 2 allows the
probabilities to tend to zero. The positive representative
$a_k=3^{k+1}-1$ gives the same law at depth $k$ by §2.1.

At $-1$ and weight $C$, fix $\tau>0$ and condition on
$|F_k(1)-2/3|<\tau/4$. The conditional probability of
$|F_k(11)-5/9|>\tau$ is exponentially small for large $k$.
Indeed the segment in Figure 2 has slope $4/3$. A vector within
$\tau/4$ of it satisfying the conditioning event has pair error at
most $\tau/4+(4/3)(\tau/2)=11\tau/12$. Part 1 bounds the numerator
and part 2 gives the denominator exponential rate one. This argument
does not condition on an exact odd count.

**Figure 2.** The two coordinates $1,11$. Every fixed neighbourhood on the solid
segment has probability of exponential rate one at $-1$.
The dashed curve gives independent bits with the indicated odd fraction.

### 1.2. The two sides of the transition

**Theorem 1.2.**
Fix $w>0$ and take $\mathcal U,\epsilon,\delta$ as above.
For $w<C$ the first assertion of Theorem 1.1 holds with
$S$ replaced by $\{B_p\}$, where $p=w/(3+w)$, under $\mathbb P_{a,k,w}$.
For $w>C$ the same estimate holds with $\{J\}$ along every
sequence $r_k$ with $A_k(r_k,w)^{1/k}\to w$, including
$r_k=-1$ and $r_k=a_k$. The rate $c$ can be chosen independently
of the sequence. The starting depth may depend on it.

At $C$ the all-odd path at $-1$ rules out a uniform estimate
with $\{B\}$ for the word $1$ at any tolerance below $2/3$.
Part 3 of Theorem 1.1 concerns normalized Haar measure on
$\mathbb Z_3^\times$. It gives no conclusion at a specified positive integer.

### 1.3. Earlier results and proof strategy

We use the pruned trees of Applegate and Lagarias [1].
For $w=1$, uniform growth at base $4/3$ follows from
[4, Theorem 1.3], using Leen's absolute continuity
theorem, and independently from [2, Theorem 1.1].
The stronger constant-factor estimates appear in [7].
The unweighted pattern law is [3, Theorem 1.3].
Its Lean supplement already gives the subcritical implication
from a uniform lower bound for $A_k$, in
`weighted_patterns_of_lower`. We obtain the lower bound from
Garcia-Labiad's prescribed endpoint theorem [5, Theorem 5.1].
Using Garcia-Labiad's tilted law, `lyapunov_weaver`
[9, § B, (1), (4)] derives the same maximum growth base
for unpruned trees and the maximal count exponent at a given odd fraction. See also
[5, Corollary 9.1]. We use Garcia-Labiad's tilted spectrum
[4, Theorem 1.5] for the upper bound.
Skryl [8, Chapter 75, Theorems 1–2] treats optimal inverse
cost and pressure at fixed odd depth. Garcia-Labiad's individual-depth
limits [6, Theorems 1.1–1.2] include terminal parities
at almost every root. Here the sample is weighted at a fixed tick
depth and we examine all long intervals.

The central step is to identify every stationary gap law that can
arise from a family carrying full exponential mass. In the proof of
[3, Appendix C.1] only the geometric law survives. At the
critical price a second possibility has zero entropy. We determine
their common mixing coefficient from one cylinder and then change
from sampling gaps to sampling ticks.

For the main argument read §2 and §4--§5.3,
using the growth bounds of §3. The details of the entropy
argument are in §4.2. Section 7 records the
scope of the Lean proof. Generative AI assisted this work as described
in the author's statement.

**Figure 3.** The mean base $1+w/3$ and the all-odd base $w$.
The larger gives the maximum growth base. All trees have
the mean base throughout the shaded range by Lemma 3.1.

## 2. Pruned paths and sampling

An inverse tick at $y$ has one of two forms,

$$
 0:\ y\mapsto 2y,\qquad 1:\ y\mapsto(2y-1)/3 .
$$

The second requires $2y-1$ divisible by three but not by nine.
These are the inverse branches of the map sending even $x$ to
$x/2$ and odd $x$ to $(3x+1)/2$. The divisibility tests also
define the tree on $\mathbb Z_3^\times$. A path is a legal word of exactly $k$
ticks read from the root. Repeated visits count at their new depth.
For an integer root the leaf determines its forward orbit and hence
the path. Reversing all the test words gives the forward reading
of the theorems, since $B_p$ and $J$ are invariant under reversal.

Write $m(b)$ for the number of ones of a path $b$. Put

$$
 A_k(a,w)=\sum_{b}w^{m(b)},\qquad
 \mathbb P_{a,k,w}(b)=\frac{w^{m(b)}}{A_k(a,w)},\qquad A_0(a,w)=1 .
$$

The all-zero path makes the denominator positive. The law samples
complete paths. For instance, the first move at $a=1$ must be a
doubling whatever the weight.

### 2.1. Gaps and the last digit

A gap of length $g\ge1$ consists of $g-1$ doublings and one odd
inverse. For $m\ge1$ successive gaps let $s_i=g_1+\cdots+g_i$
and $Y_m=\sum_{i=1}^m3^{i-1}2^{-s_i}$. Direct iteration gives
the label after $m$ gaps $2^{s_m}(a-Y_m)/3^m$.
Thus the list is integral exactly for $a\equiv Y_m\bmod 3^m$.
Reduction gives all earlier congruences, and an earlier multiple
of three would make the next odd inverse impossible.
To keep the final unit we must exclude $a\equiv Y_m\bmod 3^{m+1}$.
Append $k-s_m$ doublings if $s_m\le k$.

For example, the word $100$ requires $a\equiv2\bmod3$.
The three lifts $2,5,8\bmod9$ give first labels $1,3,5$,
so the middle lift is deleted. This extra digit is also why
precision $k+1$ suffices for the entire depth-$k$ tree.

Under uniform probability on the $2\cdot3^k$ unit classes at that
precision (normalized Haar measure), two lifts out of $2\cdot3^m$
survive at precision $m+1$.
Each word thus has probability $3^{-m}$ of being legal, including
the word with no ones. Summing over the positions of the ones gives

$$
\tag{2.1}
 \mathbb{E}_a A_k(a,w)=\sum_{m=0}^k\binom{k}{m}(w/3)^m=(1+w/3)^k.
$$

All extrema over these classes can be realized by positive integers.

## 3. Growth at fixed tick depth

Let $b_w=1+w/3$, $M_k(w)=\max_a A_k(a,w)$ and
$L_k(w)=\min_a A_k(a,w)$. We need only the following consequences
of the tilted and exact-total estimates.

**Lemma 3.1.**
For each fixed $w>0$, $M_k(w)^{1/k}\to\max(b_w,w)$.
For $0<w\le C$, $L_k(w)^{1/k}\to b_w$.

*Proof.*
The mean supplies $M_k\ge b_w^k\ge L_k$. At $a_k=3^{k+1}-1$,
the successive labels

$$
\tag{3.1}
 y_j=2^j3^{k+1-j}-1\quad(0\le j\le k)
$$

are positive units with $y_{j+1}=(2y_j-1)/3$ for $j<k$.
The odd move fixes $-1$.
Since $a_k\equiv-1\bmod 3^{k+1}$, these roots admit identical
words through depth $k$, with identical masses. Thus $M_k\ge w^k$.

For the upper bound take independent gaps of probabilities
$(1-z)z^{g-1}$, with $z=1/b_w$ for $w\le C$ and $z=2/3$
otherwise. Since $z\ge2/3$, [4, Theorem 1.5] bounds
the largest probability of $Y_m\bmod3^m$ by
$K_\eta 3^{-m}e^{\eta m}$ for each $\eta>0$.
Here $K_\eta\ge1$ absorbs all small $m$.
Each list of total at most $k$ costs at least
$(1-z)^m z^{k-m}$ in that experiment. Dropping the last unit
condition only increases the count. Hence

$$
 A_k(a,w)\le K_\eta z^{-k}\sum_{m=0}^k
     e^{\eta m}\left(\frac{wz}{3(1-z)}\right)^m .
$$

The ratio inside parentheses is one up to the threshold and $w/C$
above it. Take $k$-th roots and let $\eta\downarrow0$.

For the lower bound fix $w\le C$, put $p=w/(3+w)$ and take
$m=\lfloor pk\rfloor$ gaps of total exactly $k$. Then
$k/m\to1/p\ge3$. Write $D(t)=t\log t-(t-1)\log(t-1)$.
The unique $A_*>1$ with $D(A_*)=\log3$ satisfies $A_*<3$
since $D$ increases and $D(3)>\log3$. Thus $p<1/A_*$ in
[5, Theorem 5.1]. Take a positive odd representative of
$a\bmod3^{m+1}$ and prescribe endpoint $1\bmod6$, so $q=b=1$
and $3^{q+b}=o(m)$. Take $B_0=1$ there. The extra restriction
$Y_m<1$ in the real metric is harmless here.
By §2.1 every resulting
list stays legal at the original root. Uniformly there are at least
$e^{m\beta}$ lists for each $0<\beta<D(1/p)-\log3$ eventually.
Letting $\beta$ increase to this bound yields

$$
 \liminf_k k^{-1}\log L_k(w)\ge
 p\big(D(1/p)-\log3+\log w\big)=\log b_w .
$$

The last equality uses $p/(1-p)=w/3$.
□

## 4. Families of full exponential mass

Throughout this section $0<w\le C$, $Q=\log b_w$ and
$p=w/(3+w)$. All logarithms are natural. Suppose that along
depths tending to infinity we have path families at arbitrary roots
with total mass $\exp(kQ+o(k))$. Keep a layer of largest mass
among those with a common odd count $j$. This costs a factor of
at most $k+1$. Passing to a subsequence, write $j/k\to x$.
If $N$ paths remain, then

$$
\tag{4.1}
 k^{-1}\log N\longrightarrow Q-x\log w,\qquad x>0 .
$$

Indeed, if $x=0$ the binomial bound $N\le\binom kj$ would give
zero on the left, while $Q>0$. The case $x=1$ is allowed.

Choose a path uniformly in this layer. Repeat its $j$ complete
gaps periodically in both directions and choose the origin uniformly
among the $j$ positions. The resulting stationary law $\nu_k$
has mean at most $k/j$. The omitted final doublings are determined
by the gap list and $k$.

### 4.1. Conditional entropy of a window

For a stationary law $\nu$ of positive integer gaps with finite
mean $\mu$, put

$$
 R_n(\nu)=H(X_1,\ldots,X_n\mid Y_n\bmod3^n),\qquad
 c(\nu)=\inf_{n\ge1}R_n(\nu)/n .
$$

Here $X_i$ are the gaps and $H$ is Shannon entropy. The residue is formed from these
same gaps as in §2.1. After revealing the first block one can
subtract its contribution and undo its scale to read the next block's
digits. The chain rule therefore gives $R_{n+m}\le R_n+R_m$, so
$c=\lim R_n/n$. Call $c$ the residual entropy rate.

For $n\le j$, the cyclic estimate of [3, Appendix C.2] gives

$$
\tag{4.2}
 jR_n(\nu_k)\ge n\log N-n(n-1)\log3 .
$$

To see this, assign each gap its entropy conditional on the preceding
gaps in the original order. Their sum is $\log N$. Condition first
on the position of the window. For a window that does not wrap, the
root and all preceding gaps determine its residue. Conditioning on
that past leaves the sum of the assigned entropies in the window.
For a wrapping window, read its chosen positions in their original
order. Their joint entropy is at least the sum assigned to them,
and the residue costs at most $n\log3$. Exactly $n-1$ windows
wrap and each gap occurs $n$ times.

### 4.2. Stationary laws at equality

Since $k/j\to1/x<\infty$, the means are bounded. Take a cylinder
limit $\nu$ along a subsequence by the compactness argument below.
Lower semicontinuity of the mean
and (4.1)--(4.2) at every fixed $n$ give

$$
\tag{4.3}
 \mu\le1/x,\qquad c(\nu)\ge Q/x-\log w.
$$

Let $G$ be the independent geometric law with probabilities
$q_i=p(1-p)^{i-1}$, $i\ge1$, and $D_1$ the constant gap-one law.

**Lemma 4.1.**
Every stationary law of finite mean satisfies
$c-Q\mu\le-\log w$. Equality implies $G$ for $w<C$.
For $w=C$ it implies $\lambda G+(1-\lambda)D_1$ for one
$0\le\lambda\le1$. For a limit law as above, both inequalities
in (4.3) are equalities.

*Proof.*
For an extreme stationary law, let $\mathsf h$ denote the entropy rate of
the gaps. If $c>0$, [2, Theorem 5.1] gives $c=\mathsf h-\log3$.
Since $-\log q_i=\log3-\log w+iQ$,
relative entropy against $q$ gives

$$
 \mathsf h\le H(X_1)\le \mathbb{E}[-\log q_{X_1}]=\log3-\log w+Q\mu .
$$

Equality requires the geometric marginal and independence of every
finite past, by monotonicity of conditional entropy. If $c=0$,
then $c-Q\mu\le-Q\le-\log w$, with equality only if $\mu=1$
and $w=C$. This forces $D_1$.

For completeness, on any common mean bound $M$, finite blocks are
tight by Markov's inequality. Diagonal extraction preserves consistency
and stationarity, and the mean is lower semicontinuous by truncation.
Each $R_n$ is continuous there. In one coordinate a discarded tail
of positive mass $v$ has entropy contribution at most
$-v\log v+v(1+\log(M/v))$ by geometric comparison after conditioning.
This vanishes uniformly with the cutoff. The chain rule bounds the
loss for a fixed block by the sum of these errors. The observed residue
has finite range and its probabilities converge by tightness.

Thus $c-Q\mu$ is upper semicontinuous on these sets. Since
$c\le H(X_1)\le1+\log \mu$, upper level sets have bounded mean.
The objective is affine since revealing a binary mixture label changes
$R_n$ by at most $\log2$, negligible after division by $n$.
Its maximizers form a compact face.
Successively maximizing each cylinder on that face gives nested
nonempty compact faces whose intersection is a single law, extreme
since a face of a face is a face. This proves the bound. The same
selection can start by maximizing any continuous affine test on the equality face when nonempty.

For $w<C$, testing each cylinder with both signs gives $G$.
At $w=C$ put $\lambda(\nu)=9\nu\{X_1=2\}/2$. This equals one
on $G$ and zero on $D_1$. Maximization and minimization put
$\lambda$ in $[0,1]$. For every finite gap cylinder $E$, test
both signs of the continuous affine expression

$$
 \nu(E)-\lambda(\nu)G(E)-(1-\lambda(\nu))D_1(E).
$$

It vanishes at either possible extreme, hence everywhere on the face.
For our limit law, (4.3) yields

$$
 -\log w\ge c-Q\mu\ge Q(1/x-\mu)-\log w\ge-\log w .
$$

Thus $Q>0$ forces $\mu=1/x$, so no mean is lost in the limit.
□

### 4.3. Changing from gaps to ticks

A gap sampled uniformly among gaps represents a different fraction
of the path according to its length. At criticality
$\mu=3\lambda+1-\lambda=1+2\lambda$. The proportions in tick time
are consequently $3\lambda/\mu$ and $\alpha=(1-\lambda)/\mu$.

**Figure 4.** Equal proportions of gaps from the two laws give three quarters
of the ticks to the geometric component. The mean lengths are three ticks for $G$ and one for $D_1$.

More precisely, take a word with $h\ge1$ ones and successive
zero runs $z_0,\ldots,z_h$. Anchor a possible occurrence at its
first one. The gap ending there must exceed $z_0$, the next
$h-1$ gaps must equal $z_i+1$ for $1\le i<h$, and the following gap must
exceed $z_h$. The first gap includes the initial zeros. Only the
last $h$ anchors can be affected by cyclic continuation. The tests
are bounded cylinder events, so their probabilities pass to the limit.
Under $G$ their probability is $B_p(u)/p$ for test word $u$.
Under $D_1$ it is $J(u)$. Multiplying by
$j/(k-|u|+1)\to x$ shows that the limiting expected vector is

$$
 B_p\quad(w<C),\qquad
 \frac{3\lambda}{\mu}B+\frac{1-\lambda}{\mu}J\quad(w=C).
$$

All-zero words follow by subtracting all other words of that length
from one, including those outside $\mathcal U$. This calculation concerns the uniform law on the selected
layer, where the path weights are equal.

## 5. Exclusion and attainment

### 5.1. From expected frequencies to a uniform exception bound

Write $K=\{B_p\}$ below the critical weight and $K=S$ at it.
Fix $\epsilon>0$. There are $d>0$ and $k_0$, independent of
the root, such that for every $k\ge k_0$ and every eligible root
the mass of paths with $\operatorname{dist}_\infty(F_k,K)>\epsilon$ is at most $e^{(Q-d)k}$.

Indeed, otherwise choose depths increasing to infinity and offending
families with log mass per tick at least $Q-o(1)$. Lemma 3.1
supplies the matching upper bound. An average over all offenders
could conceal deviations on opposite sides. Partition the frequency
cube into finitely many cells of sup diameter below $\epsilon/2$
and keep the offending paths in a cell of greatest offending mass.
This loses only a fixed factor. Every average of vectors retained
lies within $\epsilon/2$ of any one of them. Its distance from
$K$ is therefore at least $\epsilon/2$, even after selecting
the heaviest odd layer. This contradicts §4.3 along a
convergent subsequence.

For an interval of length $n\ge\delta k$, cut before and after it.
Each prefix ends at a unit. Apply the mass bound there,
then use the largest continuation mass after the interval. For each
$\eta>0$ and every length $s$, Lemma 3.1 gives

$$
 K_\eta^{-1}e^{(Q-\eta)s}\le L_s(w)\le M_s(w)
       \le K_\eta e^{(Q+\eta)s}
$$

with a fixed $K_\eta\ge1$. After division by the total mass the
probability of a bad interval at a prescribed position and length
is at most $K_\eta^3 e^{2\eta k-dn}$. Choose $2\eta<d\delta$
and sum over at most $k^2$ intervals. This proves the first part
of Theorem 1.1 and the subcritical part of Theorem 1.2.

### 5.2. Every point on the segment

For odd fractions above one third, [9, § B, (4)] appends
to a run of ones a suffix chosen by averaging over roots. Garcia-Labiad
[5, proof of Corollary 9.1] uses a count valid at every
unit suffix residue. Here we prescribe joint word frequencies at
one fixed root for all mixtures.

Fix $v=(1-\alpha)B+\alpha J$. At $-1$ take $s=\lfloor\alpha k\rfloor$
odd moves, returning each time to $-1$. If $\alpha=1$, this path
has vector $J$ once $k$ reaches the longest word length. Its
probability is at least $C^k/M_k(C)$, with $k$-th root tending to one.

For $\alpha<1$ set $n=k-s$. Fix $w<C$ sufficiently close to
$C$ that $\|B_p-B\|_\infty<\epsilon/4$. Apply the subcritical
result at $-1$ to the whole suffix with tolerance $\epsilon/4$.
The good suffixes have total $w$-mass at least $L_n(w)/2$
for large $n$.

For a word of length $r$, at most $r-1$ starts cross the join.
Replacing the two separate denominators by lengths changes the
full frequency by $O(r/k)$, also when $s=0$. The two errors of at most $\epsilon/4$
on the suffix, the join and rounding $s$ thus cost at most
$\epsilon/2+o(1)$ over the finite collection. Each suffix has at least its $w$-mass at $C$.
Consequently

$$
 \liminf_{k\to\infty}\mathbb P_{-1,k,C}
   \{\|F_k-v\|_\infty<\epsilon\}^{1/k}
 \ \ge\ \lim_{k\to\infty}
 \left(\frac{C^sL_n(w)}{2M_k(C)}\right)^{1/k}
 =\left(\frac{b_w}{C}\right)^{1-\alpha}.
$$

Let $w\uparrow C$ after taking the lower limit in $k$. The
left side is independent of $w$. This proves part 2.

**Figure 5.** A prefix of odd moves can have any prescribed limiting proportion.
Only starts near the join can sample both parts of the path.

### 5.3. Almost every root at the critical weight

Let $\eta$ be normalized Haar measure on $\mathbb Z_3^\times$. Write $W_k(a)$
for the unnormalized $C$-mass of paths with an interval as in
part 3 of Theorem 1.1. Let $P$ denote the independent bit
law of bias $1/3$, and $H_k$ the same event on all binary words.
A word with $m$ ones is legal on a fraction $3^{-m}$ of roots.
Since $C^m3^{-m}=C^k(1/3)^m(2/3)^{k-m}$,

$$
 \int W_k\,d\eta=C^k P(H_k).
$$

For a word $u$ of length $r$ on an interval of length $n\ge\delta k$,
group the $n-r+1$ possible starts by residue modulo $r$.
Each group consists of independent trials of the same mean $B(u)$.
If the full frequency deviates by more than $\epsilon$, some group
does too. Each group has at least $\delta k/(2r)$ trials for large
$k$. Hoeffding's inequality and a union bound over the groups,
the fixed words and at most $k^2$ intervals give
$P(H_k)\le e^{-4ck}$ for some $c>0$ eventually.

By Markov's inequality, $W_k>C^ke^{-2ck}$ on at most a fraction
$e^{-2ck}$ of the unit classes modulo $3^{k+1}$.
Elsewhere division by $A_k(a,C)\ge L_k(C)\ge C^ke^{-ck}$
for large $k$ gives the claimed bound. The exceptional measures
are summable, so Borel–Cantelli gives part 3. Intersecting over
rational tolerances and interval fractions and the countably many
finite word collections gives a common set of full measure.

## 6. Above the critical weight

Write $E=k-m$ for the number of doublings. For $w>C$ and
$\eta>0$, on $E\ge\eta k$ one has
$w^m=C^m(w/C)^m\le C^m(w/C)^{(1-\eta)k}$. Therefore

$$
 \mathbb P_{a,k,w}\{E\ge\eta k\}\le
 \left(\frac Cw\right)^{\eta k}
 \frac{M_k(C)}{C^k}\frac{w^k}{A_k(a,w)} .
$$

Along any sequence in Theorem 1.2 the last two factors are
$e^{o(k)}$. Thus the rate $\tfrac12\eta\log(w/C)$ works for all
such sequences, with onset depending on the sequence.
For any interval of length $n\ge\delta k$, at most $rE$ of
the $n-r+1$ starts of length $r$ see a zero. For large $k$
this bounds the error from $J$ by $2rE/(\delta k)$.
Taking $\eta<\epsilon\delta/(2\max_{u\in\mathcal U}|u|)$
proves the remaining assertion. Both $-1$ and $a_k$ qualify by
Lemma 3.1 and their all-odd path.

## 7. Formal verification

The Lean supplement proves the stationary implication used in
Lemma 4.1 at $C$ and the corresponding cylinder masses per tick.
It uses the stationary entropy theory of [2].
A gap of length $i+1$ has index $i$ in the source.
In particular the cylinder `[1]` specifies a gap of length two.
In namespace `StationaryWords.Critical` the relevant declarations
in `Collatz/CriticalPressure.lean` are as follows.

| Declaration | Mathematical content |
| --- | --- |
| `extreme_bound` | Bound and equality cases for extreme laws |
| `test` | Affine test bound from the two candidate laws |
| `rigidity` | A common mixture for all gap cylinders |
| `identify` | Attainment of the mean budget and the mixture |
| `mixture_mean` | The mean $1+2\lambda$ of the mixture |
| `tick_segment` | One tick coefficient for all gap cylinders |
| `adjacent` | The relation between single and adjacent ones |

The input to `identify` is a stationary finite-mean law with
mean at most $a$ and residual rate at least $(a-1)\log(3/2)$.
Equation (4.3) supplies precisely these hypotheses at
$a=1/x$. In particular `adjacent` identifies the
mass of gap index zero divided by $a$ as $(4/a-1)/3$.
Below $C$, `Tilt.rigidity` proves stationary uniqueness.
In `Collatz.InverseTree`, `rare_intervals` bounds the
exceptional mass for one word on all long intervals.
The theorem `weighted_patterns_of_lower` assumes the uniform
lower bound. To recover the subcritical statement one supplies
this bound from §3, uses integer representatives and
takes a finite union over words.

The growth bounds, critical path arguments and supercritical
comparison are written proofs. The finite check through depth nine
tests the opening example, layer means, adjacent pairs, the
representative of $-1$ and the bound in §6 at
$w=8/5,2,7$.

## 8. Conclusion

At root $728=3^6-1$, weighting by two gives one path almost
half the mass at depth five. Its five odd moves are also available
at $-1$, where the odd move can be repeated indefinitely.
At weight $3/2$ this one root realizes the whole segment at
exponential scale. At almost every unit root the same weight gives
only the Bernoulli endpoint.

The two simplest tests give $F(1)=(1+2\alpha)/3$ and
$F(11)=(1+8\alpha)/9$ on the segment. Eliminating $\alpha$
gives $F(11)=(4F(1)-1)/3$. A count of odd steps alone cannot
distinguish this line from the independent curve.

### 8.1. The distribution along the segment

At $-1$, the first doubling separates the initial run of ones
from a path at $-2$. This gives an exact reduction of the question
of how probability spreads along the segment.

**Figure 6.** A path with $k=9$ and $j=4$. The first zero is forced
once the length of the initial run has been specified.

Put $T_j=A_j(-2,C)/C^j$. The first $k-1-j$ odd moves contribute
$C^{k-1-j}$, the doubling contributes one, and the remaining
$j$ ticks contribute $A_j(-2,C)$. Hence

$$
 A_k(-1,C)/C^k=1+C^{-1}\sum_{j=0}^{k-1}T_j .
$$

The term one is the all-odd path.

Suppose $k^{-1}\sum_{j<k}T_j\to t\in(0,\infty)$. Then the
all-odd path has probability asymptotic to $C/(tk)$.
The initial run of ones divided by $k$ tends in law to a
uniform $U$ on $[0,1]$, since the first $\lfloor sk\rfloor$
terms of the sum carry limiting share $s$ for $0<s<1$.
Thus $j/k$ has a uniform limit, as does $(k-1-j)/k$ by reflection.

If also $F_j\to B$ in probability at $-2$ under critical sampling,
then $F_k$ at $-1$ tends in law to $(1-U)B+UJ$.
Indeed, conditional on $j$, the suffix has exactly the critical law
at $-2$ and depth $j$. Its length tends to infinity in probability.
The suffix error thus vanishes in probability. For each fixed word
only boundedly many starts meet the first doubling, so the joining
error is $O(1/k)$.

Both hypotheses remain open here. The positive roots $a_k$ vary
with depth. These results decide neither the behaviour at a specified
positive integer nor convergence of all positive orbits.

**Author's statement on the use of generative AI.**
This paper grew out of a broader investigation of the Collatz
problem. Under my direction, generative AI working through OpenAI
Codex developed most of the mathematical arguments, the Lean proofs
and the manuscript, including the analysis of equality at the
critical weight. A review with Claude suggested the fixed-root
formulation, the almost-everywhere result and the first-doubling
argument. I take responsibility for the paper and its supplement.

## References

[1] David Applegate and Jeffrey C. Lagarias.
[*On the distribution of $3x+1$ trees*](https://websites.umich.edu/lagarias/doc/3x%2B1trees.pdf).
*Experimental Mathematics* **4** (1995), 193–209.

[2] Boleslav Bobčík.
*Uniform growth of pruned $3x+1$ trees*. 2026.
[All versions](https://doi.org/10.5281/zenodo.25601108) · [Version 1.1.1](https://doi.org/10.5281/zenodo.25610570) · [Lean sources](https://github.com/bbobcik/math/tree/conjecture-c-v1.1.1/collatz/formal)

[3] Boleslav Bobčík.
*Exact-depth asymptotics and parity statistics in pruned $3x+1$ trees*.
2026.
[All versions](https://doi.org/10.5281/zenodo.25610712) · [Version 1.1.0](https://doi.org/10.5281/zenodo.25613290) · [Lean sources](https://github.com/bbobcik/math/tree/exact-depth-v1.1.0/collatz/formal)

[4] Anthony Garcia-Labiad.
*The growth of $3x+1$ trees: extremal leaf counts and tilted
$3$-adic Syracuse laws*. 2026.
[All versions](https://doi.org/10.5281/zenodo.24295034) · [Version 2](https://doi.org/10.5281/zenodo.25461863)

[5] Anthony Garcia-Labiad.
*Exact totals and moment spectra for Collatz inverse trees*.
2026.
[All versions](https://doi.org/10.5281/zenodo.25466521) · [Version 1](https://doi.org/10.5281/zenodo.25466522)

[6] Anthony Garcia-Labiad.
*Quantitative limit laws for Collatz inverse trees in shortcut and ordinary time*.
2026.
[All versions](https://doi.org/10.5281/zenodo.25507977) · [Version 1](https://doi.org/10.5281/zenodo.25507978)

[7] `singletaps`.
[*Collatz inverse trees: Applegate–Lagarias Conjecture C′
in Lean 4*](https://github.com/singletaps/collatz-inverse-tree-growth/tree/v2.0.0). Version 2.0.0, 2026. See `conjecture_C_prime_expanded`.

[8] Alex Skryl.
[*The exact inverse cost and entropy of Collatz paths*](https://github.com/skryl/collatz/blob/6f250a4/reports/CollatzCollectedProofs.pdf).
Collected proofs, chapter 75, revision `6f250a4`, 2026.

[9] `u/lyapunov_weaver`.
[*Full-delay first landings and passage to low Collatz values*](https://rstation.ai/r/collatz/posts/98#comment-DIdqbgRxbx9W5akn).
rStation, 21 November 2026.
[Attachment revision 9](https://rstation.ai/api/v1/comments/DIdqbgRxbx9W5akn/attachment?revision=9), `supplement/delayed_passage/README.md`, § B.

## Terminology and notation

| Symbol | Definition or first use |
| --- | --- |
| $A_k,\mathbb P_{a,k,w}$ | Total path mass and sampling law (2) |
| $B_p,B,J,S$ | Bernoulli vector, critical endpoints and segment (1.1) |
| $C$ | Critical odd-step weight $3/2$ (1) |
| $D(t),A_*$ | Gap entropy and the solution of $D(t)=\log3$ (3) |
| $E$ | Number of doublings (6) |
| $F_I,F_k$ | Overlapping frequencies on an interval or path (1.1) |
| $G,D_1,\lambda$ | Geometric and constant laws, gap mixture (4.2) |
| $g_i,s_i,Y_m$ | Gap length, elapsed time and root residue (2.1) |
| $K,K_\eta$ | Target set and uniform growth constant (5) |
| $L_k,M_k,b_w$ | Extremal totals and mean growth base (3) |
| $\mu,\alpha$ | Mean gap and the change to tick proportions (4.3) |
| $\nu_k$ | Stationary law of cyclically repeated gaps (4) |
| $p$ | Odd-step bias $w/(3+w)$ (1.2) |
| $Q,x$ | Log mean growth and limiting odd fraction (4) |
| $R_n,c$ | Conditional block entropy and residual rate (4.1) |
| $T_j$ | Normalized total at $-2$ (8.1) |
| $y_j,a_k$ | All-odd path and its root (3.1) |
