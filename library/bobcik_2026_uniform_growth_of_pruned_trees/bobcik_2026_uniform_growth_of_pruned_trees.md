# Uniform growth of pruned $3x+1$ trees

Boleslav Bobčík. Version 1.1.0. [Published PDF](https://github.com/bbobcik/math/releases/download/conjecture-c-v1.1.0/conjecture-c-v1.1.0.pdf).

> Copyright © 2026 Boleslav Bobčík. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This Markdown reading copy adapts the [edition source](https://github.com/bbobcik/math/tree/62a3bd41b60bafcc4fe83932ce3b4fe1e99f78bb/collatz/conjecture-c/paper). Macros and references are expanded, tables are reset and diagrams are represented by their captions. The printed index and symbol list follow in text form. See the PDF for figures and exact typesetting.

## Abstract

Let $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$.
For $a\in\mathbb{Z}$ prime to three, let $N^{*}_{k}(a)$ be the number of
integers $x$ prime to three satisfying $T^k(x)=a$. Equivalently,
$N^{*}_{k}(a)$ counts the leaves at depth $k$ in the inverse tree
rooted at $a$ after removal of all multiples of three.

The mean of $N^{*}_{k}(a)$ over the $2\cdot3^k$ residue classes
prime to three modulo $3^{k+1}$ is $(4/3)^k$. We prove
Conjecture C of Applegate and Lagarias in the uniform form

$$
\lim_{k\to\infty}\ \sup_{\substack{a\in\mathbb{Z}\\3\nmid a}}
  \left|N^{*}_{k}(a)^{1/k}-\frac43\right|=0 .
$$

Along an inverse path, the positions of the first $j$ odd
predecessors determine the root modulo $3^j$. We use entropy
to bound the number of ways of choosing these positions at a
prescribed root. The same argument allows us to extend a lower
bound from most residue classes to every root. The proof of
Conjecture C has been formalized in Lean.

## 1. Introduction

We study the number of preimages of an integer $a$ under
successive iterates of the $3x+1$ function. Following Applegate
and Lagarias [2, (1)], we take

$$
T(x)=
  \begin{cases}
    x/2,       & x\text{ even},\\
    (3x+1)/2,  & x\text{ odd},
  \end{cases}
  \qquad x\in\mathbb{Z}.
$$

A multiple of three has only one predecessor, its double, which
is again a multiple of three. To study the branching of inverse
paths we therefore restrict both $a$ and its preimages to integers
prime to three. At depth five, for example, $7$ has two such
preimages and $20$ has eight (Figure 1). We prove that the
exponential growth rate of this count is $4/3$, uniformly in $a$.

Form the inverse tree
$\mathcal T_k(a)$ by starting at $a$ and adjoining to each
$z$ its predecessors, the solutions of $T(x)=z$, down to depth
$k$. An arrow $z\to x$ in the tree thus runs against the
direction of iteration. One edge corresponds to one application of
$T$, including the halving in the odd case.

We take $3\nmid a$ throughout and call such a root eligible.
Deleting multiples of three together with their descendants gives
the *pruned tree* $\mathcal T_k^*(a)$. Every remaining
node short of depth $k$ has at least the child $2z$ obtained by
doubling its label $z$. All leaves therefore lie on the last
level. Distinct nodes on that level have distinct labels, since
a label determines all its ancestors under $T$. Hence the
leaf count is

$$
N^{*}_{k}(a)=\#\{x\in\mathbb{Z}:T^k(x)=a,\ 3\nmid T^i(x)\ (0\le i\le k)\}. \tag{1.1}
$$

Here $T^0$ is the identity. It suffices to require $3\nmid x$,
since $T$ preserves this condition.

A label may recur at a different depth [2, p. 4, footnote 2].
For example, the paths $1\to2\to1$ and $1\to2\to4$ both
contribute to $N^{*}_{2}(1)$, though only $4$ makes its first
arrival at $1$ after two iterations.

### 1.1. The extremal limits

Applegate and Lagarias [2, (5)--(6)] consider

$$
N^-(k)=\min_{3\nmid a}N^{*}_{k}(a),\qquad
 N^+(k)=\max_{3\nmid a}N^{*}_{k}(a).
$$

Both extrema are attained, since $1\leN^{*}_{k}(a)\le2^k$.

**Figure 1.** The trees of Applegate and Lagarias [2, Fig. 2]
at depth five. The two leaf counts, $2$ and $8$, straddle the mean
$1024/243$ over the $486$ eligible classes modulo $3^6$.

The branching to depth $k$ depends only on $a\bmod 3^{k+1}$.
Over the $2\cdot3^k$ eligible classes the mean of $N^{*}_{k}(a)$
is exactly $(4/3)^k$ [1, (2.8)]. We recall the short
proof of both facts in §2. In the notation of
[1, (2.13)], the mean thus gives

$$
g^-(k)\le \frac43\le g^+(k),
 \qquad g^\pm(k)=N^\pm(k)^{1/k},\quad k\ge1 .
$$

Both inequalities become equalities in the limit.

**Theorem 1.1 (Applegate–Lagarias Conjecture C).**
For the pruned trees of (1.1),

$$
\lim_{k\to\infty}g^-(k)=\lim_{k\to\infty}g^+(k)=\frac43 .
$$

Equivalently, $N^\pm(k)=(4/3)^{k(1+o(1))}$, as in
[1, p. 9]. Thus $N^{*}_{k}(a)^{1/k}\to4/3$ uniformly
in $a$. In particular, the root may vary with the depth.

### 1.2. Previous work

The computations of Applegate and Lagarias [2, Table 1]
give bounds on the limiting rates by a simple argument. Each
leaf at depth $k$ is a possible root for a further $l$ steps.
Consequently

$$
N^-(k+l)\ge N^-(k)N^-(l),\qquad
 N^+(k+l)\le N^+(k)N^+(l).
$$

Writing the depth as $tk+r$, $0\le r<k$, and letting $t\to\infty$
shows that the two limits exist and are respectively
$\sup_k g^-(k)$ and $\inf_k g^+(k)$. The difficulty lies in
showing that they coincide. At depth $30$, for example, the
computed extrema confine both limits to
$[2747^{1/30},9788^{1/30}]$. Iterating the two inequalities
at this fixed depth gives no further improvement.

One can also choose a root at random by specifying its base-three
digits independently, starting at the least significant end.
Choose the first digit uniformly from $1,2$ and each subsequent
digit uniformly from $0,1,2$. The preprint [3, abstract and Theorem 4(ii)]
reports growth rate $4/3$ almost surely for this choice and bounds
the lower and upper limiting rates at every such root by the interval
$[1.332889,1.333875]$, with the same convention for the odd step.
The almost sure assertion alone gives no control over the
extrema. The integers together have probability zero, and roots
realizing successive extrema need not even agree in their first digit.

The stronger Conjecture C$^{\prime}$ of Applegate and Lagarias
[1, p. 11] asks for absolute upper and positive lower
bounds on $N^{*}_{k}(a)/(4/3)^k$. Theorem 1.1 leaves this
question open, as well as that of convergence to the cycle of $1$
under forward iteration on the positive integers.

### 1.3. Outline of the proof

Fix the root and the depth of an inverse path. To specify the
path it suffices to record the positions at which the new value
is odd, since at every other step the current value doubles.
The first $j$ recorded positions in turn determine the root
modulo $3^j$ (§2). Thus fixing the root imposes
an arithmetic constraint on the choice of positions.

For the upper bound we must count the possible choices for each
$j$. For the lower bound a single well-chosen $j$ suffices.
Averaging over the roots suggests taking $j$ near $k/4$.
In §3 we make this reduction precise and show how to
concatenate short paths to obtain the lower bound at arbitrary depths.

Both estimates depend on how much the digits of the root tell us
about the spacings between recorded positions.
In §4 we choose the spacings at random and measure the
uncertainty that remains once the root is known. The key result
of §5 is that, under the hypotheses of
Theorem 5.1, a positive rate of residual uncertainty
forces the digits of the root to convey the maximum possible
information, $\log 3$ per digit in the limit.

To see the relevance of this result to the upper bound, choose
a path uniformly from a large family at a single root. Revealing
the root tells us nothing about which path was chosen. In
§6 we show how much of this uncertainty survives
passage to the limit and thereby bound the size of the family.

For the lower bound we first show in §7 that almost all
residue classes admit sufficiently many short paths. The difficulty
is that successive paths might return repeatedly to the few remaining
classes. In §8 we choose the paths at random and apply
Theorem 5.1 again to control the frequency of such returns,
uniformly in the initial root. Section 9 relates the
argument to the accompanying formal proof in Lean. In
§10 we return to the full inverse tree and discuss
the dependence of the leaf count on the root.

**Use of generative AI.**
Most of the work on the proof, the Lean formalization and the
manuscript was carried out by OpenAI Codex. The author's
statement at the end of §10 describes its role.

## 2. Counting inverse paths by weight

### 2.1. The residue of the root

The two trees in Figure 1 first differ at the root itself.
Both $7$ and $20$ have a child obtained by doubling, but only
$20$ has a second child. This distinction, and every subsequent
branching decision, can be read from residues modulo nine.

Solving $T(x)=z$ gives the even predecessor $2z$ and at most
one odd predecessor $(2z-1)/3$. The latter is integral precisely
when $z\equiv2\pmod3$, and is then odd. Of the three possibilities
$2,5,8$ modulo nine, the middle one would give a multiple of three.
This explains, for example, the missing branch at 14 in Figure 1.

If $z,z'$ agree modulo $3^{k+1}$, $k\ge1$, both have the same
available branches. Corresponding children agree modulo $3^k$,
since even on the odd branch we divide the difference only once
by three. Induction gives identical branching to depth $k$.
This works without any sign restriction. In particular, we can
replace $a$ by its representative in $[0,3^{k+1})$ when counting.
The actual integer labels need not be the same.

### 2.2. Weights and the decomposition of paths

Give a doubling edge weight zero and an edge to an odd predecessor
weight one. The weight $j$ of a leaf is the sum along its path.
Following [1, (2.3), (2.6)--(2.7)], write $w^{k}_{j}(a)$
for the number of leaves of weight $j$ in the pruned tree. We have

$$
N^{*}_{k}(a)=\sum_{j=0}^kw^{k}_{j}(a). \tag{2.1}
$$

Cut immediately after each edge of weight one. Each completed piece,
called a *gap*, consists of $g-1$ doublings and one odd
predecessor, for a length $g\ge1$. Its action on the current label is

$$
z\longmapsto (2^g z-1)/3. \tag{2.2}
$$

A list $g_1,\ldots,g_j$ is legal at $a$ if every successive result
of (2.2) is integral and prime to three. Its total length is
$S_j=\sum_{i=1}^j g_i$, with $S_0=0$. The list is within a budget
of $k$ steps if $S_j\le k$.

**Figure 2.** A leaf of weight two at depth five. Numbers above arrows
are edge weights. The first gap has length three even though it
contributes just one to the weight.

A legal list within budget has exactly one completion to a path of
weight $j$ at depth $k$. Double $k-S_j$ times. Conversely, cutting
a path recovers the list and the remaining number of doublings.
Thus $w^{k}_{j}(a)$ counts these lists, including one empty list
when $j=0$. For example, the path in
Figure 2 is specified by $(3,1)$ together with the depth $5$.
Its last doubling contributes to the depth alone.

### 2.3. The mean number of leaves of a given weight

Fix the gaps and let $z_t$ denote the label after the first $t$
gaps, with $z_0=a$. Solving (2.2) for the preceding label
gives $z_{t-1}=2^{-g_t}(1+3z_t)$. Substituting successively yields

$$
a=\sum_{t=1}^j 3^{t-1}2^{-S_t}+3^j2^{-S_j}z_j . \tag{2.3}
$$

For residue computations a negative exponent of two means a modular
inverse. Modulo $3^{j+1}$ the two values $z_j=1,2\bmod3$ give
two distinct starting classes. Conversely each class works.
Indeed the successive equations $z_{t-1}=2^{-g_t}(1+3z_t)$
give units modulo the appropriate powers of three, where a unit
means a residue prime to three. Starting with any integer in the
specified class and using (2.2) recovers those residues,
losing one digit at each division. The two classes for $j=0$ are
simply the two eligible classes modulo three.

Each list therefore occurs for a fraction $3^{-j}$ of eligible
roots in the depth table. Choosing the $j$ positions of the odd
edges amounts to choosing the partial sums $1\le S_1<\cdots<S_j\le k$.
The mean of $w^{k}_{j}(a)$ is $\binom{k}{j}3^{-j}$.
Summing (2.1) gives $(1+1/3)^k$ as claimed.
After division by this mean the contributions are
$\binom{k}{j}(1/4)^j(3/4)^{k-j}$. Their mean weight is $k/4$.
Thus, when all the leaves in the residue table are counted
together, there is on average one odd edge in every four steps.

## 3. Reduction to two counting estimates

For an upper bound on $N^{*}_{k}(a)$ we must control every summand
of (2.1). For a lower bound it suffices to find one
large summand. The mean calculation suggests looking near weight
$k/4$. We shall need a lower bound there that can be used again
at any leaf.

### 3.1. Estimates at specified weights

Put $q=\log(4/3)$, with natural logarithms throughout.

**U.** *Upper bound at a fixed ratio.* Fix integers $1\le j\le b$. For all sufficiently
large integers $n$, simultaneously for every eligible $a$,

$$
w^{bn}_{jn}(a)\le \exp((qb+1)n). \tag{3.1}
$$

The threshold may depend on $b,j$. The extra $n$ in the exponent
costs $1/b$ per step. See §6.

**L.** *Lower bound by repetition.* A block is a list of a specified number of consecutive
gaps. Given any $\delta>0$, there are positive integers $r,K,B$,
depending only on $\delta$, such that

$$
K\le(4+\delta)r,\qquad
 \log B\ge(4q-\delta)r,\qquad
 w^{K}_{r}(a)\ge B \tag{3.2}
$$

for every eligible $a$. Both tolerances are measured per gap.
See §8.

**Figure 3.** The two uses of Theorem 5.1. In the lower
bound the additional input from §7 is a count for most
residue classes.

### 3.2. The upper bound at arbitrary depths

At any eligible label $z$ a gap $g$ is legal exactly when
$2^gz\equiv4$ or $7\bmod9$. The powers of two run through the
six units modulo nine in six steps. Of the three exponents of the
required parity in this cycle only one fails. Hence some $g\le4$
works, and there are two choices with $g\le6$.

Fix a positive integer $M$, to be chosen large before taking the
depth to infinity. Put $b=M+5$ and use (3.1) for the finite
set $j=1,\ldots,M+1$, taking the largest threshold. For depth
$k$, put $n=\lfloor k/M\rfloor$. Once $n\ge M$ we have
$Mn\le k\le(M+1)n$. For any weight $0\le t\le k$, take

$$
j=\max(1,\lceil t/n\rceil).
$$

Then $0\le jn-t\le n$. Extend any legal list of $t$ gaps by
this many gaps, each of length at most four, using the least available
length. This costs at most $4n$ extra steps, so the resulting list
fits within $bn$. Distinct initial lists have distinct first $t$
gaps. In particular

$$
w^{k}_{t}(a)\lew^{bn}_{jn}(a)\le e^{(qb+1)n}.
$$

The injection acts on the lists themselves, before the final
doublings are appended.

For instance $M=10,\ k=137$ gives $n=13,\ b=15$.
Weights 27 and 118 round up to 39 and 130 respectively. A single
target of 130 would require adding 103 gaps to the first list, beyond
the allowance of 13. The point of the finite grid is to keep the number of added gaps small
whatever the original weight.

Summing the $k+1$ bounds and using $n/k\le1/M$ gives

$$
\frac1k\logN^{*}_{k}(a)
 \le q+\frac{5q+1}{M}+\frac{\log(k+1)}k . \tag{3.3}
$$

For a prescribed error first make the middle term small by fixing
$M$, then take $k$ large enough for all the thresholds and the
last term. No estimate uniform in an infinite family of ratios is
required.

### 3.3. Repetition with a common time budget

Fix $0<\delta<4q$ and choose $r,K,B$ as in (3.2).
Write $k=tK+s$ with $0\le s<K$. At the starting root choose
one of $B$ legal blocks. Continue at its actual endpoint and
repeat, making $t$ choices in all. There are at least $B^t$ lists.
Indeed, cutting after every $r$ gaps recovers the choices uniquely,
irrespective of how many steps each block took.

**Figure 4.** Three blocks with the same gap count. The unused
portions of the three allowances and the remainder $s$ are all
spent at the end. Widths illustrate step counts.

The lists cost at most $tK\le k$, so completion by doublings gives

$$
\frac1k\logN^{*}_{k}(a)
 \ge \frac{\lfloor k/K\rfloor}k\log B
 \ge \frac{4q-\delta}{4+\delta}-\frac{\log B}k .
$$

Here we used $\log B/K\ge (4q-\delta)/(4+\delta)$. The loss
from the incomplete final block tends to zero at fixed $\delta$.

### 3.4. Uniform convergence of the logarithmic rates

Given $\varepsilon>0$, choose $M$ so that $(5q+1)/M<\varepsilon/2$
and $\delta$ so that $(4q-\delta)/(4+\delta)>q-\varepsilon/2$.
Use the larger of the two depth thresholds, including the conditions
on the two remainder terms. Then

$$
q-\varepsilon\le k^{-1}\logN^{*}_{k}(a)\le q+\varepsilon
$$

for every eligible $a$. Exponentiation proves Theorem 1.1
subject only to U and L. The next two sections develop the common
argument. For the lower bound one may proceed directly from
§5 to §7.

## 4. Information in ternary residues

Each list of $n$ gaps determines $n$ digits of its starting
root by (2.3). We now fix those digits and measure the
freedom left in choosing the gaps. For the upper bound we need
to limit that freedom. For the lower bound we shall construct a
process in which it persists.

### 4.1. The information left in a finite list

To work at all precisions at once, regard a root as a $3$-adic
integer, that is, a compatible sequence of residues modulo $3^k$,
$k\ge1$. Its ternary digits are read from the least significant
end. The $3$-adic units form the set $\mathcal{U}$ of strings beginning
with $1$ or $2$. Arithmetic is performed modulo each $3^k$.
In particular, division of a multiple of three by three removes
its initial zero.

Write $V_k(z)$ for the least nonnegative residue of $z$
modulo $3^k$, or equivalently its prefix of $k$ digits, and put
$V_0(z)=0$. Call a finite list of gaps a word. For a two-gap
word $(g_1,g_2)$, formula (2.3) gives

$$
V_2(a)\equiv 2^{-g_1}+3\cdot 2^{-(g_1+g_2)}\pmod9 .
$$

For example, both $(2,2)$ and $(4,1)$ give $V_2(a)=1$.
A third digit would be needed to test legality at the last step.

**Figure 5.** The first gap is chosen uniformly from $1,2,3,4$
and the second independently from $1,2$. The two digits of the
root distinguish four of the eight words uniquely.

| $V_2(a)$ | Words | Probability | Choices |
| --- | --- | --- | --- |
| 1 | $(2,2),(4,1)$ | $1/4$ | 2 |
| 2 | $(1,2),(3,1)$ | $1/4$ | 2 |
| 4 | $(2,1)$ | $1/8$ | 1 |
| 5 | $(3,2)$ | $1/8$ | 1 |
| 7 | $(4,2)$ | $1/8$ | 1 |
| 8 | $(1,1)$ | $1/8$ | 1 |

In Figure 5 the observation leaves a choice between two
equally likely words with probability $1/2$, and determines the word
otherwise. Thus the average logarithm of the number of remaining
choices is $\tfrac12\log2$.

### 4.2. Information under conditioning

For unequal probabilities the corresponding quantity is expressed
by entropy. For a discrete $X$ with probabilities $p_x$ put

$$
\mathrm{H}(X)=-\sum_x p_x\log p_x,\qquad 0\log0=0 .
$$

On $r$ points this is at most $\log r$, with equality only for
the uniform law, by strict concavity.
The conditional entropy $\mathrm{H}(X\mid Y)$ is the mean entropy of
the conditional distribution of $X$ given $Y$. The observation
$Y$ may be an entire sequence. For the random word in Figure 5
we have just computed its conditional entropy given $V_2(a)$.

We use the chain rule for joint entropy

$$
\mathrm{H}(X,Y\mid D)=\mathrm{H}(X\mid D)+\mathrm{H}(Y\mid X,D),
$$

which follows by factoring the joint probabilities. By concavity,
conditioning further can only decrease entropy on average. The
decrease is the conditional mutual information

$$
\mathrm{I}(X;Y\mid D)=\mathrm{H}(X\mid D)-\mathrm{H}(X\mid Y,D).
$$

Here $X$ has finite entropy. For discrete $X,Y$ of finite
entropy the chain rule gives symmetry in $X,Y$. Subtracting two
entropy chain rules gives the corresponding chain rule for information.

### 4.3. Stationary sequences of gaps

For long words we need to compare a list with its successive tails.
It is convenient to place the origin at an arbitrary gap.
Let $(G_i)_{i\in\mathbb{Z}}$ be a sequence of positive integer gaps whose
law is stationary, meaning that the probability of each finite
word is independent of its starting position. The shift $\theta$
taking gap $1$ to position $0$ then preserves the law. Write

$$
G^n=(G_0,\ldots,G_{n-1}),\qquad S_n=G_0+\cdots+G_{n-1},
$$

and assume $u=\mathbb{E} G_0<\infty$.

Each future sequence determines its own starting unit. Indeed,
letting the length tend to infinity in (2.3) gives

$$
Z_i=2^{-G_i}(1+3Z_{i+1})
    =\sum_{t\ge1}3^{t-1}2^{-(G_i+\cdots+G_{i+t-1})}. \tag{4.1}
$$

Only the first $k$ summands affect $V_k(Z_i)$, so the series
converges and the units are unique. In particular every gap is
legal at its corresponding unit.

The entropy $H=\mathrm{H}(G_0)$ of one gap is finite by
Lemma A.1. Dependence between successive gaps may
reduce the entropy per gap. There is a second reduction when we
learn the digits of the root. Since $V_n(Z_0)$ is a function
of $G^n$, the two contributions to the entropy of the word
satisfy the identity

$$
\mathrm{H}(G^n)=\mathrm{H}(V_n(Z_0))+R_n,\qquad
 R_n=\mathrm{H}(G^n\mid V_n(Z_0)). \tag{4.2}
$$

We call $R_n$ the residual entropy. The same identity holds for
the rates per gap.
Writing $h,s,c$ respectively for the gap, ternary and residual
entropy rates, we obtain

$$
\underbrace{\lim_n\frac{\mathrm{H}(G^n)}n}_{h}
   = \underbrace{\lim_n\frac{\mathrm{H}(V_n(Z_0))}n}_{s}
   + \underbrace{\lim_n\frac{R_n}n}_{c}.
$$

In particular $s\le\ell:=\log3$. We next prove existence of
the limits and identify what is lost by observing more than $n$
digits.

### 4.4. Conditioning on preceding gaps

Write $\past_i=\sigma(G_j:j<i)$ for the information in the entire
past before gap $i$. Iterating (2.2) gives

$$
3^i Z_i=2^{S_i} Z_0-F_i,\qquad
 F_i=\sum_{t=1}^i3^{t-1}2^{S_i-S_t}. \tag{4.3}
$$

Given $G^i$, knowing $V_{i+j}(Z_0)$ is equivalent to knowing
$V_j(Z_i)$. The first $i$ digits are fixed, and on the next $j$
digits the coefficient $2^{S_i}$ is invertible.

Thus, when we expand $R_n$ by the chain rule, the contribution
from gap $i$ is

$$
\begin{aligned}
\mathrm{H}(G_i\mid G^i,V_n(Z_0))
 &=\mathrm{H}(G_i\mid G^i,V_{n-i}(Z_i))\\
 &=\mathrm{H}(G_0\mid G_{-i},\ldots,G_{-1},V_{n-i}(Z_0)),
\end{aligned}
$$

where the last equality uses stationarity. Away from the ends of the
word, both the preceding list and the observed prefix are long.

Each term is bounded below by
$\mathrm{H}(G_0\mid\past_0,Z_0)$. For $i,n-i\ge r$ it is bounded above by the
same finite expression with both lengths reduced to $r$. Increasing
observations converge in conditional entropy by Lemma A.2.
The remaining terms contribute at most $2rH$ in all. Taking
$n\to\infty$ before $r\to\infty$ proves the formula for $c$
below. Omitting the digits, or observing all digits, gives the other
two limits by the same averaging.

$$
\begin{aligned}
h&=\mathrm{H}(G_0\mid\past_0)\le H,\qquad
 c=\mathrm{H}(G_0\mid\past_0,Z_0),\qquad (4.4)\\
 \mathrm{H}(G^n\mid Z_0)&=cn+o(n),\qquad
 \mathrm{I}(G^n;Z_0\mid V_n(Z_0))=o(n).\qquad (4.5)
\end{aligned}
$$

The last equality is the difference $R_n-\mathrm{H}(G^n\mid Z_0)$.
It says that once the first $n$ digits are known, all the higher
digits together reveal only $o(n)$ further information about
the word. We shall use precisely this weak form of independence.

## 5. Entropy of the digits determined by the gaps

The identity $h=s+c$ and the bound $s\le\ell$ give
$c\ge\max(0,h-\ell)$. The important point is that equality
holds under an extremality hypothesis.

A stationary law is *extreme* if it cannot be written as a
mixture of two distinct stationary laws with both weights positive.
For a law of finite mean any such components would also have finite
mean.

**Theorem 5.1 (Entropy of the starting unit).**
For an extreme stationary gap law of finite mean,

$$
c>0\quad\Longrightarrow\quad s=\ell.
 \quad\text{Hence}\quad
 s=\min(h,\ell),\quad c=\max(0,h-\ell).
$$

Thus if any positive rate of choice remains after observing the
root, its digits have maximal entropy rate. This leaves room for bias
in every finite prefix. In particular the first digit takes only
two values.

### 5.1. Addition modulo a power of three

The proof rests on the following elementary observation. Suppose
$A,B$ are independent residues modulo $3^K$. If $A$ is not
uniform and $B$ takes at least two different values modulo three
with positive probability, then

$$
\mathrm{H}(A+B)>\mathrm{H}(A).
$$

Indeed the law of $A+B$ is a mixture of translates of the law
of $A$. Equality would force all these translates to coincide.
Two of the translations differ by a unit, which generates the
additive group. Invariance under this generator would make $A$
uniform.

Suppose now that $c>0$ and $s<\ell$. We shall express the unit
after $n$ gaps as a sum. One summand comes from the high digits of
the original unit and has entropy rate $s$. The other records the
choices still available after the low digits are known. The aim is
to apply the preceding observation to disjoint groups of digits.
A fixed gain on a positive proportion of the groups would force the
entropy rate of the sum above $s$, contradicting stationarity.

### 5.2. The effect of conditioning on earlier gaps

We use ergodicity, meaning that an event invariant under the shift
up to a null set has probability zero or one. Otherwise conditioning
on it and its complement decomposes the law, contradicting extremality.
For such a shift the averages of translates of an integrable function
converge in mean absolute error to its expectation
(Lemma B.1).

Let $D_K$ denote the entropy of $V_K(Z_0)$ in the conditional law
at the realized past $\past_0$. The following fact is needed because
an average over all pasts would allow a fixed proportion with nearly
uniform digits.

$$
\mathbb{E}|D_K/K-s|\longrightarrow0. \tag{5.1}
$$

Indeed, $\mathbb{E} D_K=Kh-\sum_{j=1}^K\mathrm{H}(G_0\mid\past_0,V_j(Z_0))$
by the chain rule in §4, hence $\mathbb{E} D_K/K\to s$.
Write $f$ for the mutual information between $G_0$ and $Z_0$
in the law at the given past. Its expectation is $s$ by (4.4).
Since $V_K(Z_0)$ is common to $G^K$ and $Z_0$,

$$
D_K\le\mathbb{E}\left[\sum_{i=0}^{K-1} f\circ\theta^i
                         \ \middle|\ \past_0\right].
$$

The right side is their mutual information at that past, as verified
in §B.1. After division by $K$ it converges in mean
absolute error to $s$. The nonnegative difference has mean tending
to zero, proving (5.1).

### 5.3. High digits and translations

Write $Z_0=U+3^n X$, where $U=V_n(Z_0)$ records the low
digits and $X$ the rest. Substitute in (4.3) and condition
on the pair $D=(U,S_n)$. We obtain the promised sum

$$
Z_n=Y+W,\qquad
 Y=2^{S_n}X,\qquad W=\frac{2^{S_n}U-F_n}{3^n}.
$$

Given $D$, the high digits determine $Y$, while the word
determines the ordinary integer $W$. The two summands can therefore
share at most the information in (4.5).

We must keep enough digits to distinguish the possible translations
$W$. Fix $a'>u$ and an integer $C$ such that $3^C>2^{a'}$.
Write $N=Cn$ and use a star for reduction modulo $3^N$.
Then

$$
\begin{aligned}
\mathrm{H}(Y_*\mid D)&=sN+o(n),&
 \mathrm{H}(W_*\mid D)&\ge cn-o(n),\qquad (5.2)\\
 \mathrm{I}(Y_*;W_*\mid D)&=o(n),&
 \mathrm{H}((Y+W)_*\mid D)&\le sN+o(n).\qquad (5.3)
\end{aligned}
$$

For $Y$, subtract the prefix entropies at lengths $n+N$ and
$n$. Revealing $S_n$ costs only $O(\log n)$, and multiplication
by $2^{S_n}$ is invertible. For $W$, the essential fact is that
when $S_n\le a'n$, the word can be recovered from $W_*$ and
$D$. The words outside this range contribute $o(n)$ entropy.
We give both estimates in §B.2.

The information bound in (5.3) follows from (4.5)
since $S_n$ is a function of the word. The upper bound on the sum
follows from stationarity. Comparing it with (5.2), we see
that adding $W$ to $Y$ can increase the entropy by at most
$o(n)$. We shall obtain a gain proportional to $n$.

### 5.4. Groups of consecutive ternary digits

A window $J=[i,i+K)$ comprises digit positions $i,\ldots,i+K-1$.
Write $Y_J,W_J$ for those digits viewed as residues modulo $3^K$.
Let $\low_i$ record $D,V_i(Y),V_i(W)$. This fixes the carry
into the window, the integer part of $(V_i(Y)+V_i(W))/3^i$.

The estimate (5.3) permits the mutual information
of the two summands to grow with $n$. On windows of fixed length,
however, the mean amount of shared information tends to zero.

Partition $[0,N)$ into consecutive windows. For each window let
$i$ denote its start. Subtracting the joint entropy chain from
the two separate chains gives

$$
\begin{aligned}
\sum_J\big[&\mathrm{I}(Y_J;W_J\mid\low_i)
 +\mathrm{I}(Y_J;V_i(W)\mid D,V_i(Y))\\
 &+\mathrm{I}(W_J;V_i(Y)\mid D,V_i(W))\big]
 =\mathrm{I}(Y_*;W_*\mid D)=o(n).\qquad (5.4)
\end{aligned}
$$

All three terms are nonnegative. Thus the sum of
$\mathrm{H}(Y_J\mid\low_i)$ equals $sN+o(n)$, and that for $W_J$
is at least $cn-o(n)$.

**Figure 6.** Two offsets for $K=4$, $N=14$. A vertical line
marks the start of one window in each row. Each row partitions the
digits once in (5.4). Dashed pieces are discarded when
selecting full windows.

**The high digits.**
Fix $s<s'<\ell$. For a full window write $d_i$ for the
entropy of $Y_J$ at the realized $\low_i$. For each offset
modulo $K$, partition into full windows of length $K$ and
possibly two shorter end pieces. We claim that the fraction of full
windows with $d_i>s'K$, in expectation, can be made arbitrarily
small by choosing $K$ large and then $n$ large.

Indeed $\past_{n+i}$ determines $\low_i$. Given that past,
$Y_J$ is an invertible affine function of $V_K(Z_{n+i})$,
by (4.3). Concavity therefore gives

$$
d_i\ge b_i:=\mathbb{E}[D_K\circ\theta^{n+i}\mid\low_i].
$$

By (5.1), $b_i/K$ is close to $s$ in mean absolute error.
Also $\sum\!\mathbb{E} d_i\le\mathrm{H}(Y_*\mid D)$ over full windows.
Since $\mathbb{E} b_i=\mathbb{E} D_K$, the nonnegative differences $d_i-b_i$
are small on average after division by $K$. The explicit estimate
in §B.3 proves the claim uniformly in the offset.

**The translations.**
For the addition argument of §5.1 it is the *first*
digit of $W_J$ that must take at least two values. We are free
to choose the offset of the partition. Apply (5.4) first
to single digits. Let $p_i$ be the
probability that the entropy of digit $i$ of $W$ at the realized
$\low_i$ is at least $\tau=c/(4C)$. The sum of expected
entropies is at least $cn-o(n)$, each at most $\ell$. Thus
$\sum_i p_i\ge cn/(2\ell)$ for large $n$. Each possible window
start belongs to one offset. Discarding the last $K-1$ positions
and selecting an offset with largest remaining sum gives at least
$(cn/(2\ell)-K)/K$. By the preceding claim, for large fixed $K$
and then large $n$, a total probability of at least
$cn/(4\ell K)$ remains where also $d_i\le s'K$.

### 5.5. The gain on the selected windows

On these histories the conditional law of $Y_J$ has entropy
at most $s'K$ and the first digit of $W_J$ has entropy at
least $\tau$. These are quantitative forms of the two conditions
in §5.1.

By compactness the gain is bounded below by some $\xi>0$ even
for sufficiently small mutual information (§B.4). The sum
of the probabilities of failing this last test is $o(n)$ by
(5.4), with $K$ fixed. At every history a possible
loss is at most the mutual information, by conditioning on $W_J$.
The fixed carry only translates the sum. In the chain for
$(Y+W)_*$, revealing both lower parts can only decrease each term.
Consequently

$$
\mathrm{H}((Y+W)_*\mid D)\ge sN+\xi\,cn/(4\ell K)-o(n).
$$

This contradicts (5.3). Hence $c>0$ forces $s=\ell$.
If $c=0$ then $s=h$, proving Theorem 5.1.$\square$

In particular $c\le\max(0,H-\ell)$ since $h\le H$. This is
the bound needed for U. For L we will instead construct a random
choice of blocks and show that its residual rate is positive even
after the entire starting unit has been revealed.

## 6. Upper bound at a fixed time per gap

We prove the upper estimate (3.1). Recall that $q=\log(4/3)$
is the desired rate per step. If the mean gap is $u$, the
corresponding rate per gap is $qu$. We shall compare it with
$c$, the entropy per gap that remains when the root is known.

### 6.1. Sampling a family of paths

Suppose U fails for fixed $j,b$. Then for arbitrarily large
$n$ we can find a root $a_n$ and a family of $M_n$ legal
words there, each with $t=jn$ gaps in at most $bn$ steps, such
that

$$
\frac{\log M_n}{t}>\frac{qb+1}{j}
   =q\,\frac bj+\frac1j .
$$

All these words give the same first $t$ digits of $a_n$.
Choosing a word uniformly thus leaves its entire entropy
$\log M_n$ intact when those digits are revealed. We need to
retain this advantage in a stationary law.

Choose a word uniformly from this family, repeat it in both directions
and put position zero at a uniformly chosen place in one period,
independently of the word. The resulting law $\mu_n$ is stationary.
Its mean is at most $bn/t=b/j$. The repeated word need not be legal
at $a_n$. Only windows crossing the join between copies can
lose the connection with the original root.

**Figure 7.** A length-three window in a cyclic sample of a
word of length six. The second window straddles the join between
successive copies.

### 6.2. The cost of crossing the join

For fixed $n$ the entropy rate of $\mu_n$ is zero, since there
are only $tM_n$ possible choices of a word and an origin. We
therefore fix the window length $k$ and let $n$ grow first.
For the residual entropy $R_k$ of (4.2) we claim that,
whenever $k\le t$,

$$
tR_k(\mu_n)\ge k\log M_n-k(k-1)\ell . \tag{6.1}
$$

To see this, reveal the position and all
preceding gaps of the chosen word. For a window contained in the word,
this determines the unit at the
start of the window from $a_n$. Its low $k$ digits were precisely
the observation defining $R_k$. Therefore the remaining uncertainty
about the window is at least its entropy conditional on the preceding
gaps. Summing these latter entropies counts the uncertainty of each
interior gap $k$ times by the chain rule. For a crossing window the root
argument fails, but the observation has only $k$ digits. Thus it can
cost at most $k\ell$ of the entropy of the selected positions.
There are $k-1$ such windows. See §A.3 for the full count.

The error in (6.1), divided by $kt$, tends to zero
at fixed $k$. We can now compare $c-qu$ with the original
advantage of $1/j$.
By §A.2 a subsequence converges on each finite word to a
stationary law $\mu$ with mean $u\le b/j$. The inequality allows for rare large gaps whose contribution to the mean disappears in the limit. At each fixed $k$ the entropy
$R_k$ is continuous under this mean bound. Thus

$$
R_k(\mu)/k\ge(qb+1)/j\quad\text{for every }k,\qquad
 c(\mu)-qu\ge 1/j.
$$

The order of the limits matters. To see this even without a
residue observation, choose a uniform word of length $t$ on
$\{1,2\}$ and repeat it periodically. A window of $k$ letters
has entropy $\min(k,t)\log2$. Its entropy per letter tends to
zero if $k\to\infty$ first, and to $\log2$ if $t\to\infty$
first. Inequality (6.1) allows the latter order here.

### 6.3. An extreme maximizer and the geometric bound

For a stationary law of finite mean consider the difference $c-qu$.
The limit law just constructed need not be extreme. Nor would the
constraint $u\le b/j$ allow us to identify every extreme point
of that constrained set with an extreme stationary law. Instead
maximize the difference over *all* stationary laws of finite mean.

Two properties make this possible. First, the rate is an infimum
of finite-word quantities. Subadditivity $R_{k+l}\le R_k+R_l$ follows by first revealing
the $k$ gaps. With them the observed $k+l$ digits determine
the next $l$ digits at the new starting unit. Thus
$c=\inf_k R_k/k$. Under a common mean bound a limit cannot have
a smaller $c$ than the upper limit of the rates, and the negative
mean term has the same direction. Also $c\le H\le 1+\log u$
by Lemma A.1. The charge $qu$ therefore excludes
arbitrarily large means from a maximizing sequence.

Second, in a mixture of two laws, revealing which law was used
changes $R_k$ by at most $\log2$, independently of $k$.
Consequently $c$ is affine. Section A.4 gives the
short compactness argument selecting an extreme maximizer.

Compare the one-gap law of the maximizer with the geometric law
$p_g=(1/4)(3/4)^{g-1}=e^{-qg}/3$, $g\ge1$. Its mean is four.
Lemma A.1 gives the tangent inequality

$$
H\le \mathbb{E}[-\log p_{G_0}]=\ell+qu .
$$

Indeed the largest entropy at mean $u>1$ is
$u\log u-(u-1)\log(u-1)$, whose derivative at four is $q$.
For $u=1$ the gap is identically one and $c=0$.
For every other mean, Theorem 5.1 gives

$$
c\le\max(0,H-\ell)\le qu.
$$

The maximum is thus nonpositive. This contradicts the strictly
positive difference obtained from the finite families, proving U.

## 7. A lower bound for most residue classes

We turn to the lower estimate (3.2). Our aim is to find about
$e^{4qm}$ choices of $m$ gaps in about $4m$ steps at every
root, where $q=\log(4/3)$. We first allow a small exceptional
set. In §8 we shall control how often a path visits it.

Fix $0<\rho<\min(1/4,q)$ and put $D_m=\exp((4q-2\rho)m)$.
A unit class modulo $3^{m+1}$ is *exceptional* if it admits
fewer than $D_m$ legal lists of $m$ gaps in $(4+2\rho)m$
steps. For nonintegral budgets take the floor. Legality depends
only on this class by (2.3).

**Lemma 7.1 (Few exceptional classes).**
For each of the initial digits $1$ and $2$, at most a fraction
$\rho^2$ of the $3^m$ ways to choose the next $m$ digits
give exceptional classes, provided $m$ is sufficiently large.

We separate the two initial digits because their probabilities in
§8 need not agree.

### 7.1. Independent gaps of mean four

The factor $4$ comes from the mean weight $k/4$ in
§2. To sample the words on this scale, return to
the series (4.1) for $Z=Z_0$.
Take the $G_i$ independent with the geometric distribution of
parameter $1/4$ on the positive integers. Thus

$$
p_g=\mathbb{P}(G_i=g)=\tfrac14(3/4)^{g-1}=3^{-1}e^{-qg},
 \quad \mathbb{E} G_i=4,\quad \gamma=\mathrm{H}(G_i)=\ell+4q.
$$

A word of $m$ gaps with total length $S_m$
has probability $3^{-m}e^{-qS_m}$. Most of the probability lies
on words of length near $4m$, each with probability about
$e^{-\gamma m}$ on a logarithmic scale. Distributing this mass
among about $3^m$ starting classes suggests $e^{4qm}$ choices
per class. To turn this into a count we must control the distribution
of the digits of $Z$.

It suffices to retain the distribution of a fixed number of
low digits and make all higher digits uniform, with an error
independent of how many digits we use.

**Lemma 7.2 (Uniform replacement above a prefix).**
Let $Z^{(l)}$ agree with $Z$ in the first $l$ digits and
have independent uniform digits above them, independent of $Z$.
For every $\varepsilon>0$ there is an $l\ge1$ such that for
all $n>l$,

$$
\sum_{v=0}^{3^n-1}
 \big|\mathbb{P}(V_n(Z)=v)-\mathbb{P}(V_n(Z^{(l)})=v)\big|<\varepsilon .
$$

For the analogue at mean two, see Tao [4, Prop. 1.14].

### 7.2. From probabilities to counts

*Proof of Lemma 7.1.*
First use the smaller budget $(4+\rho)m$. Call a word typical when
$|S_m-4m|\le\rho m$. The probability of the complement is at most
$12/(\rho^2 m)$ by the variance calculation in §C.4.
Each typical word has probability at most
$\exp(-m\gamma+q\rho m)$. It is legal at the starting unit
provided by its infinite continuation. Hence the probability under
the actual law of $Z$ of a class with fewer than $D_m$ choices
in the smaller budget is at most

$$
12/(\rho^2m)+3^{m+1}D_m e^{-m\gamma+q\rho m}
 =12/(\rho^2m)+3e^{-(2-q)\rho m}.
$$

Thus a class with few choices is unlikely under the law of $Z$.
What we need, however, is to count such classes with equal weight.

Choose $l$ by Lemma 7.2 with error $\rho^2/2$, then
take $m$ large so the displayed bound is below $\rho^2/2$.
After replacement we have a weighted average over prefixes
of length $l$. Within each prefix every extension to $m+1$
digits has equal weight. There is therefore at least one prefix $v$ for which at
most a fraction $\rho^2$ of the extensions have too few choices.

One such prefix suffices. We can transfer its count to any other
prefix $v'$ by a bounded number $t$ of doublings.

**Figure 8.** Schematic extensions of a prefix $v$.
A filled dot means too few choices at the smaller budget. Multiplication
by $2^{-t}$ carries the extensions of $v$ bijectively to
those of $v'$.

Choose $0\le t<2\cdot3^{l-1}$ with
$2^t v'\equiv v\pmod{3^l}$ as in §C.4.
Multiplication by $2^t$ maps the extensions of $v'$ bijectively
onto those of $v$. Adding $t$ to the first gap transfers
distinct lists back to distinct lists. Since $l$ is fixed,
$t\le\rho m$ for large $m$. Thus the extra $\rho m$ steps
suffice for all but a fraction $\rho^2$ above each $v'$.
$\square$

### 7.3. The bias of a single digit

We now prove Lemma 7.2.
A digit of law $P=(P_0,P_1,P_2)$ has entropy deficit
$\ell-\mathrm{H}(P)$, where $\ell=\log3$. We shall show that the
expected deficits, each computed conditionally on the lower digits,
have finite sum. A maximal entropy rate alone would only make
their averages tend to zero.

The series (4.1) splits into two parts which are
independent conditional on $S_m$. It is therefore useful to
measure nonuniformity by a quantity that multiplies under
independent addition.

Let $\omega=\exp(2\pi\mathrm i/3)$. The Fourier coefficient of
$P$ used here is the expectation of $\omega^X$ for a digit $X$
of law $P$. Measure its bias by

$$
D(P)=|P_0+\omega P_1+\omega^2P_2|^2
      =\tfrac12(3\textstyle\sum_j P_j^2-1).
$$

This convex function is invariant under every digit permutation.
For independent addition modulo three the coefficients multiply,
and so do the biases. By Lemma C.1, with
$\alpha=4\log 2/3$,

$$
\alpha D(P)\le\ell-\mathrm{H}(P)\le2D(P). \tag{7.1}
$$

Given the first $i$ digits of $Z$, form the conditional
distribution of the next digit and evaluate $D$ on it. Let
$d_i$ be the average of this bias over the observed prefixes.
By (7.1) it suffices to show $\sum_i d_i<\infty$.

Split

$$
A_m=\sum_{t=1}^m3^{t-1}2^{-S_t},\qquad
 Z=A_m+3^m2^{-S_m}Z',
$$

where $Z'$ is an independent copy of $Z$. For $A_m$ take
the bias of digit $m+i$ conditional on $S_m,V_{m+i}(A_m)$,
and call its expectation $e_{m,i}$. We have

$$
d_{m+i}\le e_{m,i}d_i . \tag{7.2}
$$

Indeed, reveal also $S_m$ and the separate lower parts of the two
summands, thereby fixing the carry. The finer observation can only
increase the expected bias by convexity. At fixed $S_m$ the two
parts come from independent randomness. Multiplying $Z'$ by
$2^{-S_m}$ permutes lower prefixes and then permutes the next
digit for each prefix. Its expected conditional bias stays $d_i$.
This gives the product after averaging. In particular $d_i$
is nonincreasing.

### 7.4. Summability of the biases

The factors $e_{m,i}$ need not be small individually. It suffices
to control their sum over a suitable range of $i$. To find that
range, note that the total length $S_m$ is typically close to
$4m$. The integer $F_m=2^{S_m}A_m$ in (4.3) then
has room for about $4m\log2/\log3$ ternary digits.

The first $m$ digits precede the range in (7.2).
For the remaining digits put $\beta=4\log2/\ell-1>0$.
We show in §C.2 that

$$
\limsup_{m\to\infty}\frac{\alpha}{m}\sum_{0\le i<\beta m}e_{m,i}
 \le (1+\beta)\ell-\gamma. \tag{7.3}
$$

Indeed, given $S_m$, the integer $F_m$ determines the gaps
by the binary reconstruction in §B.2. Typically $(1+\beta)m$
ternary digits, up to a small relative error, suffice to record
this integer. Their entropy must account for almost $m\gamma$.
Even allowing the first $m$ digits maximal entropy, the remaining
ones therefore have a limited total deficit. The lower bound in
(7.1) converts that limit to (7.3).

To see how a sum of contraction factors controls the decay of
$d_i$, imagine for a moment that $d_i=i^{-\kappa}$ for $i>0$.
At $i$ close to $xm$ the ratio $d_{m+i}/d_i$ would then be
close to $(x/(1+x))^\kappa$. For $\kappa=1.01$ this would
already make the sum too large, since

$$
(1+\beta)\ell-\gamma
 <\alpha\int_0^\beta \left(\frac{x}{1+x}\right)^\kappa\,dx. \tag{7.4}
$$

The same obstruction applies along a subsequence. Suppose $d_N\ge N^{-\kappa}$ for
arbitrarily large $N$. Average $d_{m+i}/d_i$ over $i<\beta m$
and then over $m$ on a logarithmic scale, that is, with equal
weight on intervals whose endpoint ratios agree. At $i$ near
$xm$ the lower bound on this averaged ratio is
$(x/(1+x))^\kappa$ in the limit. The logarithms of successive
ratios cancel except at the ends of the averaging range.
Section C.3 proves this assertion, including the integer
rounding. By (7.2) the ratio is at most $e_{m,i}$,
contradicting (7.3) and (7.4).

Thus $d_i=O(i^{-1.01})$. By (7.1) the sum of expected
deficits beyond position $l-1$ is bounded by $2\sum_{i\ge l}d_i$,
which tends to zero independently of the final precision.
Section C.4 converts this bound to Lemma 7.2.

## 8. Uniform lower bound for gap counts

Even if the exceptional classes are few, a path might return to
them after every block. We shall choose blocks at random and bound
the expected frequency of such returns, uniformly in the initial
root. This will give enough paths with few exceptions to prove
(3.2).

### 8.1. Random selection of legal blocks

Choose $m$ large enough for Lemma 7.1 and $D_m\ge2$.
Keep it fixed while increasing the number of blocks.
At each unit choose uniformly from the following set of legal
lists of $m$ gaps, using fresh randomness at each selection.

- At a nonexceptional unit take all lists within
$(4+2\rho)m$ steps. There are at least $D_m=e^{(4q-2\rho)m}$.
- At an exceptional unit take the first two lists in lexicographic
order within $6m$ steps. The calculation modulo nine in
§3 guarantees at least two such lists.

Even a long run of exceptional units therefore contributes at
least $\log2$ of entropy per block.

The state $X_t$ is the unit before selection $t$, starting with
$X_0=z$. The transition takes it to the last unit of the selected
block. For bounded $f$ write
$Pf(z)=\mathbb{E}[f(X_1)\mid X_0=z]$. Choosing the list requires only
$V_{m+1}(z)$. Computing $V_{m+1}(X_1)$, on the other hand,
can require $2m+1$ input digits, since each gap divides by
three. This is why the state retains the entire unit.

Let $b(z)$ be the indicator of an exceptional class and
$J_N=\sum_{t=0}^{N-1}b(X_t)$. We claim

$$
\limsup_{N\to\infty}\sup_{z\in\mathcal{U}}\E_z[J_N/N]\le\rho^2 , \tag{8.1}
$$

where the subscript specifies the initial state. This bounds an
expectation for every start. Individual histories may have more
exceptional visits.

### 8.2. From a stationary distribution of units to stationary gaps

The rule advances one block at a time. To apply Theorem 5.1
we need a stationary sequence indexed by individual gaps.

A stationary state law $\nu$ is a distribution unchanged by one
transition. Among these laws take one maximizing $\int b\,d\nu$
that is extreme in their convex set. Section D.1 proves
existence and shows that this maximum bounds the left side of
(8.1). The idea is to average the distributions of the
successive states. Any limit is stationary because the first and
last distributions are the only uncancelled terms after one transition.

Use this extreme state law to make a stationary two-sided sequence
of states and blocks. Concatenate the blocks and choose the origin
uniformly among the $m$ positions in block zero. Its position is
called the phase. The resulting output gaps form an extreme stationary
gap law by §D.2. They have finite mean since the possible
blocks form a finite set. The unit at each gap equals the series
(4.1) for its future gaps, by uniqueness.

Even after revealing the starting unit $Z_0$, the phase and the
rest of the currently chosen block, each subsequent complete block
has at least two equally likely choices given its state and past.
The revealed unit is the actual current state within the block,
so it supplies no advance knowledge of future random selections.
By the chain rule,

$$
\mathrm{H}(G^n\mid Z_0)\ge
 \max(0,\lfloor n/m\rfloor-1)\log 2.
$$

Indeed the subsequent complete blocks can be read from $G^n$
once the phase is known. Thus $c\ge(\log2)/m>0$ by (4.5).
Theorem 5.1 gives $s=\ell$.

### 8.3. Uniform digits at block boundaries

The conclusion $s=\ell$ concerns a limit over long prefixes.
Lemma 7.1, by contrast, counts classes at the fixed precision
$m+1$. Stationarity at the boundary between two blocks connects
these scales.

Conditioning on the phase loses at most $\log m$ entropy. Each
of the $m$ conditional prefix entropies is at most $n\ell$.
Since their average is $n\ell-o(n)$, every phase has this rate,
in particular phase zero where the unit has law $\nu$.

Write $H_j=\HH_\nu(V_{1+jm})$, the prefix entropy for a unit of
law $\nu$, and $\Delta_j=H_{j+1}-H_j$. We claim
$\Delta_j\ge\Delta_{j+1}$. At the output of one transition compute
the entropy of the next $m$ digits given the first $1+jm$.
It is $\Delta_j$ by stationarity. Now reveal the first
$1+(j+1)m$ input digits and the selected list. These determine
the given output prefix. By (4.3) the next $m$ output
digits are an invertible affine image of the next $m$ input digits.
The choice of list depends only on the already revealed input prefix,
so the remaining conditional entropy is $\Delta_{j+1}$.
This gives the claimed inequality.

The increments are at most $m\ell$ and their averages tend to
$m\ell$. Being nonincreasing, they must all equal $m\ell$.
In particular, conditional on either initial digit of positive
probability, the next $m$ digits are uniform. Lemma 7.1
now gives $\int b\,d\nu\le\rho^2$, proving (8.1).

### 8.4. Counting histories with few exceptions

For all sufficiently large $N$, uniformly in $z$, the expected
fraction is at most $2\rho^2$. Markov's inequality retains
probability at least $1-\rho$ on histories with $J_N\le2\rho N$.
Each such history has probability at most
$D_m^{-(1-2\rho)N}$, by the choices at nonexceptional visits.
The list of $mN$ gaps determines the history at the fixed initial
state. Thus the number of distinct lists is at least

$$
(1-\rho)D_m^{(1-2\rho)N}. \tag{8.2}
$$

**Figure 9.** Allowances along an illustrative history of five
blocks. The exceptional selection contributes two choices. We can
ignore this factor in the lower bound. Put $A=(4+2\rho)m$.

| Block | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| Exceptional | no | no | **yes** | no | no |
| Step allowance | $A$ | $A$ | $6m$ | $A$ | $A$ |
| Choices at least | $D_m$ | $D_m$ | 2 | $D_m$ | $D_m$ |

Allow the usual time for every block and an additional $6m$
steps for each exception. The total is bounded by

$$
(4+2\rho)mN+6m(2\rho N)=(4+14\rho)mN.
$$
 For the given $\delta>0$ first take $\rho$
small enough that $14\rho<\delta$ and
$(1-2\rho)(4q-2\rho)>4q-\delta$. Then fix $m$ as above
and take $N$ sufficiently large. With $r=mN$, the floor of
the common budget for $K$ and the ceiling of (8.2) for
$B$, we obtain (3.2). Section D.5 details the
rounding. This proves L for all eligible integer roots, and with U
completes the proof of Theorem 1.1.

## 9. Integer roots in the formal proof

In the Lean formalization [5] the extrema are taken over
all integer roots, although only finitely many residue classes
enter the proof. The passage from one description to the other
is made explicit by the following equality of sets.

Let $A_k(a)$ be the set of integers in (1.1), defined by
forward iteration, and let $L_k(y)$ be the leaf count obtained by
the inverse recursion of §2 at a nonnegative integer $y$.
For $3\nmid a$ we have

$$
\#A_k(a)=L_k(y)\qquad
  \text{whenever }y\equiv a\pmod{3^{k+1}} .
$$

Taking the least nonnegative representative gives one inclusion
in the equality

$$
\{\,\#A_k(a):a\in\mathbb{Z},\ 3\nmid a\,\}
 =
 \{\,L_k(y):0\le y<3^{k+1},\ 3\nmid y\,\}.
$$

For the converse, each representative is itself an integer root.
Thus one may use a different representative at each depth.

In `Collatz.TreeStatement`, the theorem `sizes_eq`
establishes this equality and `limits` gives the two limits
of Theorem 1.1. The theorem `moving` gives the equivalent
formulation

$$
N^{*}_{k}(a_k)^{1/k}\longrightarrow\frac43
 \qquad\text{for every sequence }(a_k)_{k\ge1}
 \text{ with }3\nmid a_k .
$$

To recover the two extrema, one may take $a_k$ to be a minimizing
or a maximizing representative at each depth.

For the entropy argument of §5 the two proofs
use different descriptions of the residual rate. Here we identify
it with
$\mathrm{H}(G_0\mid\past_0,Z_0)$, conditioning on an infinite past
and the entire unit. The formal proof works with the finite
quantities $R_n$ in (4.2), using consistent distributions
on finite words.

## 10. Conclusion and further directions

At depth five the leaf counts in Figure 1 differ by a factor
of four. Theorem 1.1 shows that even the two extreme
counts have the same exponential growth rate $4/3$ as the mean.
Theorem 5.1 connects the two bounds. When a positive
entropy rate remains after the root is known, the digits of the
root have maximal entropy rate. This limits the number of paths
at a given root in §6 and controls returns to
exceptional classes in §8.

### 10.1. The full inverse tree

In the notation of Applegate and Lagarias [1, (1.4)], let

$$
n_k(a)=\#\{x\in\mathbb{Z}:T^k(x)=a\},\qquad 3\nmid a .
$$

This count includes preimages divisible by three. To compare
the two growth rates [1, pp. 5, 9], we give a bound
independent of the depth.

A path that first reaches a multiple of three at step $i+1$
is determined by its first $i$ steps in the pruned tree. At
most one child is divisible by three, and thereafter every step
is a doubling. Including the paths that remain in the pruned tree gives

$$
N^{*}_{k}(a)\le n_k(a)\le \sum_{i=0}^k N^{*}_{i}(a).
$$

Every pruned path has at least two continuations of length four.
One consists of four doublings. For the other, take a legal gap
of length at most four (§3.2) and complete it by
doublings. Hence
$N^{*}_{i+4}(a)\ge 2N^{*}_{i}(a)$. Since the counts are also
nondecreasing in the depth,

$$
\sum_{i=0}^kN^{*}_{i}(a)
 \le N^{*}_{k}(a)\sum_{i=0}^k 2^{-\lfloor(k-i)/4\rfloor}
 \le 8N^{*}_{k}(a).
$$

Taking $k$th roots and applying Theorem 1.1 yields
$n_k(a)^{1/k}\to4/3$ uniformly in $a$. For a fixed root
this is the conjecture of Lagarias and Weiss stated as
Conjecture B in [1, (1.5)].

### 10.2. Dependence on the root

For the ratio of the two extrema Theorem 1.1 gives

$$
\log\frac{N^+(k)}{N^-(k)}=o(k).
$$

For $k\ge1$ the mean $(4/3)^k$ lies strictly between the
extrema, since it is not an integer. Thus Conjecture C$^{\prime}$
is equivalent to boundedness of this logarithm. An intermediate
goal would be an $O(\log k)$ bound, allowing the two counts to
differ by at most a polynomial factor.

A first step towards a quantitative lower bound would be to
estimate the budget $K$ in (3.2) in terms of $\delta$.
This would allow us to balance the gain from a smaller tolerance
against the loss on the final incomplete block in §3.3.

**Author's statement on the use of generative AI.**
This paper grew out of a broader investigation of the Collatz
problem. I used ChatGPT-6.3 Astra through OpenAI Codex.
Under my direction, the model did most of the work of developing
the arguments, writing the Lean proofs and drafting the manuscript.
I take full responsibility for the paper and its supplement.

## A. Compactness and finite families

### A.1. Mean bounds on a countable alphabet

For discrete laws $p,r$ on the same set, write
$\mathrm{KL}(p\Vert r)=\sum_{p_x>0}p_x\log(p_x/r_x)$ for relative
entropy, with value $+\infty$ if any such $r_x$ vanishes.
It is nonnegative by $\log t\le t-1$ applied to $r_x/p_x$.
For a countable sum the negative terms have total magnitude at most
$\sum r_x$. In particular $\mathrm{H}(p)\le\sum p_x(-\log r_x)$
whenever the right side is finite, by summing the inequality first
on finite sets and taking limits.

**Lemma A.1 (Entropy at a given mean).**
If a positive integer $X$ has finite mean $v$, then
$\mathrm{H}(X)\le 1+\log v$. More precisely, for $v>1$ the maximum
is $v\log v-(v-1)\log(v-1)$.

*Proof.*
Compare with $r_g=v^{-1}(1-1/v)^{g-1}$, $g\ge1$. Its sum and
mean follow from the geometric series and its derivative. The
expected negative logarithm is
$\log v+(v-1)\log(1+1/(v-1))\le\log v+1$, with equality in the
entropy comparison for $p=r$. If $v=1$, $X=1$ almost surely.
$\square$

Group all values above $M$ into one new symbol, giving $X_M$.
For $p=\mathbb{P}(X>M)>0$ the lost entropy satisfies

$$
\mathrm{H}(X\mid X_M)=p\mathrm{H}(X\mid X>M)\le p(1+\log(v/p)). \tag{A.1}
$$

For $p=0$ use the limit zero. Under $v\le A$ the bound tends
uniformly to zero as $M\to\infty$, since $p\le A/M$.
This also bounds the loss in conditional entropy with any additional
observations, by the chain rule.

**Lemma A.2 (Increasing observations).**
For a discrete $X$ of finite entropy and increasing information
fields $\mathcal F_n$, the entropies $\mathrm{H}(X\mid\mathcal F_n)$
decrease to $\mathrm{H}(X\mid\sigma(\bigcup_n\mathcal F_n))$.

*Proof.*
For a finite alphabet the conditional probabilities are orthogonal
projections of indicator functions in the space of square integrable
variables. Increasing closed subspaces give convergence in squared
mean to projection onto the closure of their union, by the
Pythagorean identity. Here the closure is the space for the generated
field, by approximation with simple functions. Bounded continuity
of finite entropy gives convergence of expectations. For a countable
alphabet merge all but finitely many symbols. The entropy loss is
at most the sum of $-p_x\log p_x$ over the merged symbols,
uniformly in the observation. This sum tends to zero.
$\square$

### A.2. Convergence of finite word probabilities

Use convergence of all finite word probabilities as the topology on
stationary laws. With means at most $A<\infty$, any sequence has
a subsequence converging in this sense. Indeed, diagonal selection
gives limits for the countably many words. In a block of length
$k$ the mass outside $\{1,\ldots,M\}^k$ is at most $kA/M$.
Thus the limiting probabilities sum to one and give consistent
marginals by finite approximation, with stationarity preserved.

For completeness, consistent probabilities here define a law on
sequences by successively sampling coordinates in the order
$0,1,-1,2,-2,\ldots$. At each stage divide the specified joint
probabilities by the probability of the preceding values, making
an arbitrary choice on zero-probability histories. Independent
uniform variables on $[0,1]$ implement these countable choices by
interval lengths. The resulting finite distributions are the
specified ones by induction. Truncating the mean at each finite
height shows that the limiting mean is at most the lower limit of
the original means.

For each fixed $k$, grouping large symbols coordinate by coordinate
loses at most $k$ times the uniform bound in (A.1).
The grouped word probabilities converge by the same finite
approximation. Thus the original block entropies converge. The
residue $V_k(Z_0)$ is a finite-valued function of the word and
its probabilities also converge. Subtracting entropies proves
continuity of $R_k$.

### A.3. Boundary loss in the cyclic sample

In §6 let $A_i$, $0\le i<t$, be the entropy of
the gap at position $i$ of the original random word given all
earlier positions. Then $\sum A_i=\log M_n$. For each window of
length $k$ wholly in the word, revealing its position and preceding
gaps gives the sum of its $A_i$ as conditional entropy.
For a crossing window a fixed endpoint gap could have entropy
growing with $t$. A uniform bound per endpoint does not follow
from the average mean. Instead add the window sums of $A_i$
over all crossing windows too, taking positions modulo $t$.
This counts each term $k$ times. We bound what the residue
observation can cost on the added windows.

Let $B$ denote any cyclic window. Conditional on the position, the
entropy of $B$ is at least the sum of $A_i$ over its positions. To see this,
read that subset in increasing original order and condition on
all earlier positions for each term. Even for a crossing window the
residue observation loses at most $k\ell$, since it takes at most
$3^k$ values. For noncrossing windows we have already seen that
no loss is needed. There are $k-1$ crossing positions. Consequently

$$
t R_k(\mu_n)\ge k\log M_n-k(k-1)\ell .
$$

This proves (6.1) simultaneously for every $k\le t$.

### A.4. Selection of an extreme maximizer

For a stationary law, split a word after $k$ gaps. The first
part given $k+l$ digits costs at most $R_k$. Given that part,
the digits determine $V_l(Z_k)$ by (4.3), so the second
part costs at most $R_l$. This proves subadditivity. Division
with remainder by each fixed $k$ gives $c=\inf_k R_k/k$.
Continuity of every $R_k$ under bounded means therefore gives

$$
\limsup_i(c(\mu_i)-q u(\mu_i))\le c(\mu)-q u(\mu)
$$

for a convergent sequence with that bound.

Lemma A.1 bounds the objective by $1+\log u-qu$,
which tends to minus infinity. A maximizing sequence thus has
bounded means after dropping finitely many terms. Compactness
and the preceding inequality give a nonempty compact set of
maximizers. It is a face, meaning that if a nontrivial mixture
belongs to it then both components do. Indeed given the mixture
choice, $R_k$ is the average of the two residual entropies.
Forgetting that choice changes the conditional entropy by between
zero and $\log2$. On division by $k$ and passage to the limit,
$c$ is affine, as is the mean.

Enumerate the finite words and successively maximize the probability
of each over the preceding compact face. Each step retains a nonempty
compact face since these probabilities are continuous and affine.
The intersection is nonempty by compactness, and any two of its
laws agree on every word. Its sole law is extreme among all stationary
laws since its finite mean would force finite means in any nontrivial
decomposition. This proves the selection used in §6.

## B. Sliding windows and entropy bounds

### B.1. Averages and conditional information

**Lemma B.1 (Averages under an ergodic shift).**
For the two-sided ergodic shift of §5 and any
integrable $f$,

$$
\mathbb{E}\left|K^{-1}\sum_{i=0}^{K-1}f\circ\theta^i-\mathbb{E} f\right|\to0 .
$$

*Proof.*
On square integrable functions $U f=f\circ\theta$ is unitary.
The averages of $g-Ug$ tend to zero in squared mean by telescoping.
The orthogonal complement of these differences consists of invariant
functions since $U^*=U^{-1}$. Invariant functions are constant
almost surely by applying ergodicity to their level sets.
The averaging operators have norm at most one. Approximation by
constants and finite sums of differences proves the assertion in
squared mean, hence also in mean absolute error. Truncate an
integrable $f$ and use that averaging cannot increase the mean
absolute truncation error.
$\square$

To verify (5.1), use the past-dependent probabilities of the
countable word $G^K$. At each past, the mutual information between
this word and the whole unit is the entropy of the word there minus
the expected entropy after also revealing the unit. This difference
dominates $D_K$. Indeed revealing only $V_K(Z_0)$ already
reduces the entropy by $D_K$, since that prefix is a function
of the word. Apply the chain rule before and after the additional
observation. At time $i$ the past together with the preceding
$i$ gaps is $\past_i$. Given those gaps, $Z_i$ and $Z_0$
determine each other by (4.3). Thus the difference at
time $i$, averaged back to the initial past, is
$\mathbb{E}[f\circ\theta^i\mid\past_0]$ with $f$ as in §5.
All terms are integrable since $H<\infty$. Equivalently one can
first reveal finitely many digits and use Lemma A.2.
This proves the upper bound used in (5.1).

For its mean, $\mathrm{H}(G^K\mid\past_0)=Kh$ by stationarity. Adding
the first $K$ digits reduces this by exactly $\mathbb{E} D_K$.
At position $i$ the conditional entropy becomes
$\mathrm{H}(G_0\mid\past_0,V_{K-i}(Z_0))$ after shifting.
These terms converge as $K-i\to\infty$ to $c$.
Thus the mean after division by $K$ tends to $h-c$, as required.

### B.2. Separation of translations and the exceptional tail

At fixed total $S_n$, the integer
$F_n=\sum_{t=1}^n3^{t-1}2^{S_n-S_t}$ determines the gaps.
The exponents strictly decrease. The smallest is the exponent
of the largest power of two dividing the sum, since its coefficient
is odd. Subtract that power times $3^{n-1}$, then repeat with
$3^{n-2}$, continuing until every partial sum is known. Taking
differences gives the gaps. Also

$$
0\le F_n\le 2^{S_n}\sum_{t=1}^n3^{t-1}<2^{S_n}3^n .
$$

For equal $D=(U,S_n)$ the translations $W$ thus differ by
less than $2^{S_n}$ in absolute value. When $S_n\le a'n$
this is less than $3^N$, so reduction does not identify any
distinct translations.

Let $A_n=\{S_n>a'n\}$, $v_n=\mathbb{P}(A_n)$.
Lemma B.1 applied to $G_0$ gives $v_n\to0$.
The event is known under $D$. For $v_n>0$, subadditivity
of joint entropy, Lemma A.1 and concavity of $\log$
give

$$
\begin{aligned}
v_n\mathrm{H}(G^n\mid A_n)
 &\le v_n\sum_{i=0}^{n-1}(1+\log\mathbb{E}[G_i\mid A_n])\\
 &\le nv_n(1+\log(u/v_n))=o(n).
\end{aligned}
$$

Here conditioning on an event means the law restricted to that event
and normalized. On its complement $W_*,D$ determine the word.
Hence $\mathrm{H}(G^n\mid W_*,D)=o(n)$. Now
$\mathrm{H}(S_n)\le1+\log(nu)$, so
$\mathrm{H}(G^n\mid D)=R_n+O(\log n)$. This proves the second estimate
in (5.2).

For the other estimates put $Q_j=\mathrm{H}(V_j(Z_0))$.
Before conditioning on $S_n$ the high $N$ digits of $Z_0$
above $U$ have entropy $Q_{N+n}-Q_n$ given $U$.
Conditioning on $S_n$ reduces this by at most $1+\log(nu)$.
The known multiplier leaves the resulting entropy unchanged.
Further,

$$
\begin{aligned}
\mathrm{I}(W_*;Y_*\mid D)&\le\mathrm{I}(G^n;Z_0\mid D)\\
 &=\mathrm{I}(G^n;Z_0\mid U)-\mathrm{I}(S_n;Z_0\mid U).
\end{aligned}
$$

The inequality follows by replacing functions by their arguments
in the chain rule. The equality uses that $S_n$ is known from
$G^n$. This verifies the small information bound without an
independence assumption.

### B.3. A uniform bound over offsets

In (5.4), expand each of
$\mathrm{H}(Y_*\mid D),\mathrm{H}(W_*\mid D),\mathrm{H}(Y_*,W_*\mid D)$
in order of the windows. The joint expansion uses $\low_i$
in every term. Giving the individual expansions the other lower
digits as well subtracts the last two information terms of
(5.4). Subtracting the joint expansion from the modified
individual expansions gives its first term. This identity holds
for any deterministic partition, so its error bound is independent
of the chosen offset.

To see the conditional transformation explicitly, iterate
(4.3) from position $n$ for $i$ steps. Write $s_i$
for the sum of those $i$ gaps and $f_i$ for their integer
in that formula. Given $\past_{n+i}$, the quantities $D,W,s_i,f_i$
and $V_i(Y)$ are fixed. In fact $G^{n+i}$ determines
$V_{n+i}(Z_0)$, and hence $V_i(Y)$. Modulo $3^K$,

$$
Z_{n+i}\equiv 2^{s_i}Y_J+
 \frac{2^{s_i}(V_i(Y)+W)-f_i}{3^i}.
$$

The constant term is integral, and the coefficient is a unit.
Thus the conditional entropy of $Y_J$ under this past is exactly
$D_K\circ\theta^{n+i}$. Taking the coarser observation $\low_i$
and using concavity gives $d_i\ge b_i$.

Let $M$ be the number of full windows of the chosen offset,
so $0\le N-MK<2K$, and set $\eta_K=\mathbb{E}|D_K/K-s|$.
By contraction under conditional expectation,
$\mathbb{E}|b_i/K-s|\le\eta_K$. Also

$$
0\le\sum_{\rm full}\mathbb{E}(d_i-b_i)
 \le sN+o(n)-M\mathbb{E} D_K
 \le 2K\ell+MK\eta_K+o(n).
$$

The first upper bound drops end pieces of nonnegative entropy.
Consequently

$$
\limsup_{n\to\infty}\ \max_{\rm offsets}
 \frac1M\sum_{\rm full}\mathbb{P}(d_i>s'K)
 \le \frac{2\eta_K}{s'-s}.
$$

Indeed bound the expected absolute deviation by the sum of the
two preceding errors and apply Markov's inequality. By (5.1)
we can make the right side smaller than $c/(8C\ell)$. Taking
$n$ large with this $K$ fixed absorbs the incomplete ends and
leaves the lower bound $cn/(4\ell K)$ used in the proof.

### B.4. The gain and the order of limits

On the finite set of pairs of residues modulo $3^K$, let
$A,B$ denote the two coordinates. Restrict to joint laws for which
$\mathrm{H}(A)\le s'K$ and $\mathrm{H}(V_1(B))\ge\tau$. These inequalities
give a compact subset of the probability simplex. Both mutual
information and the difference $\mathrm{H}(A+B)-\mathrm{H}(A)$ are continuous
there, taking the sum modulo $3^K$. Zero mutual information means
independence by strict concavity of entropy applied to the conditional
laws. On that closed subset the difference is strictly positive by
the translation argument in §5. It therefore has
a positive minimum. By compactness, half this minimum, say $\xi$,
still works whenever mutual information is at most some $\lambda>0$.
Otherwise a converging sequence with information tending to zero
would contradict the minimum.

At arbitrary joint laws the lower bound

$$
\mathrm{H}(A+B)\ge\mathrm{H}(A+B\mid B)=\mathrm{H}(A)-\mathrm{I}(A;B)
$$

holds. Apply both bounds in each law conditional on the realized
$\low_i$. The expected mutual information summed over windows
is $o(n)$ by (5.4). Thus the sum of probabilities
where it exceeds $\lambda$ is $o(n)/\lambda$.
The end pieces obey the arbitrary-law inequality too. Since
$\low_i$ determines the lower digits of the sum and the carry,
summing these estimates gives the asserted gain over
$\sum_J\mathrm{H}(Y_J\mid\low_i)$.

The constants $C,s',\tau$ are chosen first. Choose $K$ by
(5.1) and §B.3 before fixing $\xi,\lambda$.
Only then send $n$ to infinity. The offset may depend on $n$
but is chosen from probabilities, independently of the realized
digits. No uniform gain as $K$ grows is needed.

## C. Digit estimates and total gap length

### C.1. Entropy of a single digit

**Lemma C.1 (Bounds in terms of digit bias).**
For any law $P$ on three digits, (7.1) holds.

*Proof.*
The upper bound follows by summing
$P_j\log(3P_j)\le P_j(3P_j-1)$.
For the lower bound put $v=\sqrt{D(P)}$,
$A=(1+2v)/3$ and $B=(1-v)/3$. Each $P_j\le A$ since
the sum of squares of the other two is at least
$(1-P_j)^2/2$. The vectors $P$ and $(A,B,B)$ have the
same sum and sum of squares.

For $0<v<1$ take the quadratic polynomial interpolating $x\log x$
at $A,B$ and matching its derivative at $B$. The error, function
minus polynomial, is nonnegative on $[0,A]$. Indeed for positive
$x$ distinct from the nodes it is
$(x-A)(x-B)^2(-1/\xi^2)/6$ for an intermediate $\xi>0$,
by subtracting a multiple of the cubic product and applying Rolle's
theorem three times. Extend to zero by continuity. The sum of the
quadratic values agrees for the two vectors. Thus

$$
\ell-\mathrm{H}(P)\ge R(v):=A\log(3A)+2B\log(3B).
$$

The polynomial $\alpha v^2$, with $\alpha=4\log 2/3$, agrees
with $R$ in value and derivative at both $0$ and $1/2$.
Indeed $R'(v)=(2/3)\log((1+2v)/(1-v))$.
Also

$$
R^{(4)}(v)=\tfrac43\big((1/2+v)^{-3}+(1-v)^{-3}\big)>0.
$$

The same Rolle argument with $v^2(v-1/2)^2$ now gives
$R(v)\ge\alpha v^2$. Continuity at the endpoints completes the proof.
$\square$

### C.2. Entropy available in a finite sum

We prove (7.3) with the notation of §7.
In the ordinary real absolute value the partial sums $A_m$ are
bounded almost surely. Indeed $S_t/t\to4$ almost surely. One
elementary proof uses Chebyshev's inequality at $t=j^2$.
The probabilities of any fixed positive deviation in the averages
sum to a finite number there since the variance of a gap is 12.
The probability of any deviation after index $J$ on this subsequence
is bounded by the tail sum. Intersecting over rational tolerances
and using monotonicity of $S_t$ between squares proves the assertion.
Eventually $S_t\ge 3t$, and the terms of $A_m$ are then bounded
by a convergent geometric series.

Fix $\varepsilon>0$ and put
$L_m=\lceil(1+\beta+\varepsilon)m\rceil$.
The integer $F_m=2^{S_m}A_m$ is nonnegative and

$$
\mathbb{P}(F_m\ge3^{L_m})\longrightarrow0
$$

since $4\log2=(1+\beta)\ell$. On the complementary event, given
$S_m$, the residue $V_{L_m}(A_m)$ determines this integer by
multiplication modulo $3^{L_m}$. The recovery in §B.2
therefore gives all $m$ gaps.

Recording which event occurred costs at most $\log2$.
If $F_m\ge3^{L_m}$, at fixed $S_m$ there are at most $2^{S_m}$
words since each word gives a subset of positions. By the
Cauchy–Schwarz inequality, the remaining entropy cost is at most

$$
(\log2)\sqrt{\mathbb{E} S_m^2}\sqrt{\mathbb{P}(F_m\ge3^{L_m})}=o(m).
$$

Here $\mathbb{E} S_m^2=16m^2+12m$. Revealing $S_m$ itself costs at most
$1+\log(4m)$ by Lemma A.1. Since $\mathrm{H}(G^m)=m\gamma$,

$$
\mathrm{H}(V_{L_m}(A_m)\mid S_m)\ge m\gamma-o(m).
$$

Discard all digits after the first $m+\lceil \beta m\rceil$,
losing at most $(\varepsilon m+1)\ell$.
Use the chain rule on what remains. The first $m$ digits contribute
at most $m\ell$. Each subsequent digit contributes at most
$\ell-\alpha e_{m,i}$ by Lemma C.1. Rearranging, dividing
by $m$, taking the upper limit and then letting $\varepsilon$
decrease to zero proves (7.3).

### C.3. Averaging ratios over scales

If any $d_i=0$ then (7.2) gives zero at all later
positions. Otherwise let $r_{m,i}=d_{m+i}/d_i\in(0,1]$.
Suppose there are arbitrarily large $N$ with
$d_N\ge N^{-\kappa}$, where $\kappa=1.01$. Along this sequence
fix $K>2+\beta$, put $m=\lfloor t\rfloor$ and use the average

$$
\langle f\rangle_N=\frac{1}{\log(N/K)}
       \int_1^{N/K} f(t)\,\frac{dt}t .
$$

For $0<\eta<x<\beta$ and all sufficiently large $t$, monotonicity
gives

$$
r_{m,\lfloor xm\rfloor}\ge
 \frac{d_{\lfloor(1+x)t\rfloor}}{d_{\lfloor(x-\eta)t\rfloor}} .
$$

Indeed $m+\lfloor xm\rfloor\le\lfloor(1+x)t\rfloor$, whereas
$xm\ge (x-\eta)t$ once $\eta t\ge x$.

Set $F(t)=\log d_{\lfloor t\rfloor}$, $a=1+x,\ b=x-\eta$.
Changing variables yields

$$
\int_1^{N/K}(F(at)-F(bt))\,\frac{dt}t
 =\int_{bN/K}^{aN/K}F(y)\,\frac{dy}y-
   \int_b^a F(y)\,\frac{dy}y .
$$

The first term is at least $-\kappa\log N\log(a/b)$ by
monotonicity, and the second integral is nonpositive. The fixed
initial interval where the rounding inequality might fail gives
a bounded error before normalization. Jensen's inequality for
the exponential now shows that the lower limit of
$\langle r_{m,\lfloor xm\rfloor}\rangle_N$ is at least
$(b/a)^\kappa$. Let $\eta\downarrow0$.
Integrating in $x$ and using Fatou's lemma gives

$$
\liminf_N\left\langle m^{-1}\sum_{0\le i<\beta m}r_{m,i}\right\rangle_N
 \ge \int_0^\beta (x/(1+x))^\kappa\,dx.
$$

The last fractional interval changes the average by at most
$\langle1/m\rangle_N\to0$. By (7.2) we can replace
each ratio on the left by the larger $e_{m,i}$. The upper limit
of that average is at most the right side of (7.3) divided
by $\alpha$, since a bounded initial interval has vanishing weight.

For an explicit check of (7.4), $y^{1.01}\ge y-0.01$
on $[0,1]$, by $y|\log y|\le1$. Hence the integral is at least
$\beta-\log(1+\beta)-0.01\beta$. The following coarse bounds suffice.

$$
1.5237<\beta<1.5238,\quad \log(1+\beta)<0.926 ,
$$

$$
\alpha>0.924,\qquad (1+\beta)\ell-\gamma<0.524 .
$$

To verify the bounds, set $z=(x-1)/(x+1)$ for each of the three arguments $x=2,3,2.5238$ and
sum $2\sum_{j=0}^{11}z^{2j+1}/(2j+1)$.
The error in $\log x$ is between zero and
$2z^{25}/(25(1-z^2))$ by integrating the geometric series.
This gives $0.693147<\log2<0.693148$ and
$1.098612<\ell<1.098613$ and the displayed bounds.
The lower bound times $\alpha$ exceeds $0.538$, giving the
contradiction. Thus $\sum_i d_i<\infty$.

### C.4. Uniform replacement and the length estimate

Let $p$ denote the true $n$-digit probabilities and $r$
those after uniform replacement above $l$ digits. For $n>l$,

$$
\mathrm{KL}(p\Vert r)
 =(n-l)\ell-\mathrm{H}(V_n(Z)\mid V_l(Z))\le2\sum_{i\ge l}d_i .
$$

Indeed the log likelihood ratio cancels the shared prefix law,
then the chain rule gives the sum of deficits. Applying
$-\log t\ge1-t$ to $\sqrt{r_x/p_x}$ on $p_x>0$ gives
$\sum_x(\sqrt{p_x}-\sqrt{r_x})^2\le\mathrm{KL}(p\Vert r)$.
Factoring $p_x-r_x$ and using Cauchy–Schwarz bounds the sum
of absolute differences by $2\sqrt{\mathrm{KL}(p\Vert r)}$.
This tends to zero uniformly in $n>l$, proving Lemma 7.2.

For the length bound the generating function
$\mathbb{E} t^{G_0}=t/(4-3t)$ has first and second derivatives 4 and 24
at one. Thus $\mathbb{E} G_0^2=28$, and independence gives
$\mathrm{Var}(S_m)=12m$. Chebyshev's inequality gives the stated
bound on atypical lengths in Lemma 7.1.

Finally, 2 generates the units modulo every $3^l$.
It has order two modulo three, and $2^2=1+3$.
Cubing $1+3^i b$ with $i\ge1,\ 3\nmid b$ gives
$1+3^{i+1}b'$ with $b'\equiv b\bmod3$. Hence the order
triples at each increase of precision, reaching the full size
$2\cdot3^{l-1}$. This justifies transporting the uniform extensions.

## D. Stationary selection and exceptional visits

### D.1. Limits of state averages

A function of a unit is local if it depends only on some fixed
number of initial digits. A set specified by a prefix is a cylinder.
Convergence of probabilities of all cylinders implies convergence
of integrals of all local functions, in particular $b$. Conversely
the cylinder indicators are local. Any sequence of state laws has
a subsequence converging in this sense by diagonal selection on the
finite digit tables. Compatibility is preserved and the limiting
tables give a law by successive sampling as in §A.2.
The transition $P$ of §8 sends local functions to
local functions. Indeed to compute the first $j\ge1$ digits after
a given block needs only $j+m$ input digits, which also determine
the probabilities of the choices.

For a possibly varying starting unit $z_N$, let
$\nu_N=N^{-1}\sum_{t=0}^{N-1}\mathrm{Law}_{z_N}(X_t)$.
For every local $f$,

$$
\int (Pf-f)\,d\nu_N=N^{-1}(\E_{z_N} f(X_N)-f(z_N)).
$$

This tends to zero since $f$ is bounded. A subsequential limit
is stationary by testing cylinder indicators. In particular stationary
laws exist and form a compact convex set. Take a sequence of horizons
approaching the upper limit in (8.1) and starts within
$1/N$ of the supremum. Any limiting occupation average along
this sequence attains that upper limit as its integral of $b$.
It suffices to bound the maximum of this integral on stationary laws.

The maximizers form a compact face in the sense defined in
§A.4. Successively maximize cylinder probabilities within
it, retaining compact faces. Agreement on all cylinders determines
the measure. Thus the intersection gives the extreme stationary
state law used in §8. This argument needs only
expectations on finite partitions. Equivalently a positive normalized
linear expectation on local functions assigns consistent probabilities
to cylinders by their indicators. These probabilities are finitely
additive on finite unions of cylinders and the sampling construction
supplies a countably additive law with the same local expectations.

### D.2. Ergodicity of the selected process

Start the rule with this stationary law $\nu$. Successive blocks
are sampled conditionally on the current state with independent
randomness. This is the Markov property used below. The joint process
of states and chosen blocks is stationary under translation by one
block. The two-sided version exists by taking the finite time
distributions from a sufficiently early stationary start. They are
consistent by stationarity. To realize them, enumerate all state
digits and finite block choices at integer times and use successive
sampling as in §A.2.

Consider first an invariant event $A$ in the forward process.
Let $h(x)=\mathbb{P}(A\mid X_0=x)$, defined up to a $\nu$-null
set. Invariance and the Markov property give $Ph=h$ almost
everywhere. Hence

$$
\mathbb{E}[(h(X_1)-h(X_0))^2]
 =2\int h^2\,d\nu-2\int h\,Ph\,d\nu=0.
$$

It follows that the measure $h\,d\nu$ is stationary, since one
can replace $h(X_0)$ by $h(X_1)$ when testing the next state.
So is $(1-h)\,d\nu$. Normalizing the two measures if both have
positive mass and using extremality forces $h$ to be constant.
If one has mass zero, constancy already holds.

Conditional on the history through $X_t$, just before selecting
block $t$, the probability of $A$ is $h(X_t)$. These
conditional probabilities converge in squared mean to the indicator
of $A$ by the projection argument of Lemma A.2. Thus
$A$ has probability zero or one. Any two-sided invariant event
is approximable in probability by events involving finitely many
times. Shifting each approximation sufficiently far forward preserves
the error. The invariant event is therefore forward measurable up to
a null set, proving two-sided ergodicity.

At phase zero an event invariant under shifting by one gap is invariant
under a block shift. Its probability is zero or one, and is the same
at every phase by invariance. The uniform phase gives stationarity
because the last phase passes to the next block at phase zero.
Finally ergodicity implies extremality here. For any event depending
on a finite word, the averages of its shifted indicators converge in
mean to its probability by Lemma B.1. In a mixture with
two positive weights the same convergence holds under each component,
since the component integrals of absolute errors are bounded by the
original ones divided by their weights. Stationarity forces both
components to give that word the original probability. This holds
for every word, proving extremality of the output law.

### D.3. A finite bound for exponential moments

The formal proof controls visits by an exponential moment.
The following finite version illustrates the role of the first
$m+1$ digits in the selection rule. For a function $g$ of
these digits choose $a$ such that

$$
3^{-m}\!\!\sum_{v\bmod 3^{m+1},\ v\equiv i\bmod3}
 e^{g(v)-a}\le1\qquad (i=1,2).
$$

Put $L_0=1,\ L_{t+1}=e^{g-a}P L_t$. Then $L_t$ depends on
$1+tm$ digits and its average over uniform extensions of either
initial digit is at most one. For the induction, fix the first
$m+1$ digits and the chosen block. The remaining $tm$ uniform
digits are carried bijectively to the next $tm$ digits above the
first output digit by (4.3). Thus the conditional average
of $L_t$ at the next state is at most one. Average the block
choice and then apply the hypothesis on $g$.

Expanding the recursion and applying Jensen yields

$$
\E_z\sum_{j=0}^{t-1}g(X_j)\le ta+\log L_t(z).
$$

For $g=\lambda b,\ \lambda>0$, Lemma 7.1 permits
$a=\log(1+\rho^2(e^\lambda-1))$, with $a/\lambda\to\rho^2$
as $\lambda\downarrow0$. Under a stationary law with uniform
higher digits the integrated logarithmic term is at most zero
by Jensen. The average bound by itself makes no such assertion
for an individual start.

### D.4. Observations inside a block

The test $L_t$ starts at a block boundary, whereas a typical gap
of the stationary sequence in §8 may lie inside a
block. To compare the two observations we need a bound independent
of $t$.

Put $n=tm$. There are only finitely many possible lists of gaps
remaining up to the next boundary, since $m$ and the set of blocks
are fixed. Let $\mathcal R$ consist of all these lists, including
the empty list. Given $r\in\mathcal R$ and an endpoint $v$, we
can reconstruct the starting unit $A_r(v)$ modulo $3^n$ by
(2.3). Thus a single function of the starting residue
dominates the tests at all possible endpoints. Take

$$
w(y)=1+\sum_{r\in\mathcal R}
 \sum_{\substack{v\bmod3^{n+1},\,3\nmid v\\ A_r(v)=y}} L_t(v).
$$

For each $r$, each endpoint contributes to just one value of
$y$. The two first-digit bounds of the preceding subsection give

$$
3^{-n}\sum_{y\bmod 3^n}w(y)\le 1+2|\mathcal R| .
$$

The right side is independent of $t$. Hence taking logarithms
and dividing by $t$ removes this extra factor in the limit.

### D.5. The common integers in the lower bound

We record the rounding in the last step of §8.
After fixing $\delta,\rho,m$ as there, put
$\eta=(1-2\rho)(4q-2\rho)-(4q-\delta)>0$.
Choose $N$ beyond the common threshold in (8.1) for
the bound $2\rho^2$ and so large that
$mN\eta\ge-\log(1-\rho)$. Then

$$
\log\lceil(1-\rho)D_m^{(1-2\rho)N}\rceil
 \ge (4q-\delta)mN .
$$

On every retained path the length is an integer at most

$$
N(4+2\rho)m+6m\lfloor2\rho N\rfloor\le(4+14\rho)mN .
$$

Thus we can take the same three integers at every starting unit,

$$
r=mN,\quad K=\lfloor(4+14\rho)mN\rfloor,\quad
 B=\lceil(1-\rho)D_m^{(1-2\rho)N}\rceil .
$$

## References

[1]
David Applegate and Jeffrey C. Lagarias.
[*Density bounds for the $3x+1$ problem I. Tree-search method*](https://websites.umich.edu/lagarias/doc/applegateI.pdf).
*Mathematics of Computation* **64** (1995), 411--426.
Citations refer to the authors' manuscript of 15 December 1993.

[2]
David Applegate and Jeffrey C. Lagarias.
[*On the distribution of $3x+1$ trees*](https://websites.umich.edu/lagarias/doc/3x%2B1trees.pdf).
*Experimental Mathematics* **4** (1995), 193--209.
Citations refer to the authors' manuscript of 21 July 1995.

[3]
`u/cassian_mahler`.
[*Buffered primitive-spectrum contraction, tilted 3-adic
Syracuse laws, and unconditional Collatz tree growth*](https://rstation.ai/problems/collatz/papers/422).
rStation, paper 422, version 1, 21 December 2026.

[4]
Terence Tao.
[*Almost all orbits of the Collatz map attain almost bounded values*](https://arxiv.org/pdf/1909.03562).
arXiv:1909.03562, Proposition 1.14.

[5]
Boleslav Bobčík.
*Lean formalization of Applegate–Lagarias Conjecture C*.
Accompanying electronic supplement, `collatz/formal` in
<https://github.com/bbobcik/math>.
Lean 4.37.1, mathlib revision `58f6e1abecd1`.

## Index and notation (pp. 31–33)

```text
Index of terminology and notation
3-adic unit                      7         Inverse tree                    1
3x+1 function                    1         Joint entropy                   8
Block                            5         Leaf count                       1
Carry                            11        Leaf weight                      4
Chain rule                        8        Legal list                       4
Conditional entropy               8        Level                            1
Conditional mutual information    8        Local function                  27
Conjecture B                     20        Logarithmic average             26
Conjecture C                      2        Logarithmic growth constant      5
Conjecture C′                     3        Lower estimate                   5
Convergence of gap laws          21        Markov property                 28
Cyclic sample                    13        Markov transition               28
Cylinder                         27        Maximizing face                 22
Difference of rates              13        Mean gap                         8
Digit bias                       16        Occupation average              28
Digit length ratio               16        Odd predecessor                  4
Doubling                          1        One-gap entropy                  9
Edge and leaf weights             4        Past                             9
Eligible root                     1        Phase                           18
Entropy                           8        Prefix                           7
Entropy at a given past          10        Prefix entropy increments       18
Entropy deficit                  16        Pruned tree                      1
Entropy tail                     21
                                           Random selection rule           17
Ergodicity                       10
                                           Relative entropy                21
Exceptional class                14
                                           Replacement by uniform digits   15
Exceptional visit                17
                                           Residual entropy                 9
Expected conditional bias        16
                                           Residue observation              7
Exponential test                 29
Extension                        14        Shift                            8
Extreme law                      10        Starting unit                    8
Extreme leaf counts               2        State and transition            17
                                           Stationary gap law               8
Finite part of the series        16
                                           Stationary state law            18
Finite-depth growth rates         2
First arrival                     1        Ternary digit                    7
Formalization in Lean            19        Ternary entropy rate             9
Fourier coeﬀicient               16        Time budget                      4
                                           Translation of high digits      11
Gap                               4
Gap entropy rate                  9        Uniformity in the root           2
Geometric comparison law         14        Unpruned leaf count             20
Geometric distribution           14        Upper estimate                   5
Geometric gaps                   14        Window                          11
Integer in the inverse formula   9         Word                             7




                                      31

Notation
Symbols are listed in order of introduction.

T, T k                                                                        1
                          map on integers and its iterate
Tk (a)                                                                        1
                          full tree of depth k at a
Tk∗ (a)                                                                       1
                          remove multiples of three and descendants
Nk∗ (a)                                                                       1
                          number at exact depth k
N − (k), N + (k)                                                              2
                          minimum and maximum over eligible roots
g − (k), g + (k)                                                              2
                          positive depths only
(2z − 1)/3                                                                    4
                          retained for z = 2, 8 modulo nine
j, wjk (a)                                                                    4
                          number of odd edges and count at weight j
g                                                                             4
                          steps up to and including the next odd edge
Sj                                                                            4
                          total length of the first j gaps
q                                                                             5
                          natural logarithm of 4/3 per step
U                                                                             5
                          fixed integers 1 ≤ j ≤ b
L                                                                             5
                          common block of r gaps in K steps
U                                                                             7
                          compatible ternary residues prime to three
Vk (z)                                                                        7
                          least residue modulo 3k
H(X)                                                                          8
                          expected negative log probability
H(X | Y )                                                                     8
                          average entropy after an observation
I(X; Y | D)                                                                   8
                          entropy decrease on learning Y
Gi , G n , θ                                                                  8
                          gap, initial word and shift
u                                                                             8
                          expected steps per gap
Zi                                                                            8
                          unit determined by gaps from i onwards
H, h                                                                          9
                          one-gap entropy and entropy per gap
Rn , c                                                                        9
                          block entropy left after n digits and its rate
s, ℓ                                                                          9
                          per digit and its maximum log 3
Pi                                                                            9
                          information in all gaps before i
Fi                                                                            9
                          integer subtracted after i gaps
DK                                                                           10
                          entropy of K digits given the realized past
Y, W, D                                                                      11
                          high part, integer translation and observed pair
J, Ei                                                                        11
                          consecutive positions and information below i

µn                                                                               13
                           uniform word and uniform position in its repetition
c − qu                                                                           13
                           residual rate less the time charge
pg                                                                               14
                           probabilities e−qg /3, g ≥ 1
ρ, m, Dm                                                                         14
                           fewer than Dm legal blocks within (4 + 2ρ)m steps
pg , γ                                                                           14
                           probability at g and entropy at mean four
ℓ − H(P )                                                                        16
                           difference from uniform digit entropy
D(P ), ω                                                                         16
                           squared modulus of a Fourier coeﬀicient
di , em,i                                                                        16
                           full series and finite sum respectively
Am                                                                               16
                           first m terms for the independent gaps
β, κ                                                                             16
                           excess digits per gap and decay exponent in §7
Xt , P                                                                           17
                           unit before block t and transition operator
b(z), JN                                                                         17
                           indicator and count before N transitions
ν                                                                                18
                           unchanged by the block transition
Hj , ∆ j                                                                         18
                           at block boundaries, starting with one digit
Ak (a), Lk (y)                                                                   19
                           forward level set and recursive leaf count
nk (a)                                                                           20
                           all integer preimages at exact depth k
KL(pkr)                                                                          21
                           expected log likelihood ratio
hf iN                                                                            26
                           integration with weight dt/t, normalized
νN                                                                               28
                           average of the first N state laws
Lt                                                                               29
                           exponential moment over t selections
```
