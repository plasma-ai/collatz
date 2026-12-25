# Exact-depth asymptotics and parity statistics in pruned $3x+1$ trees

Boleslav Bobčík. Version 1.1.0. [Published PDF](https://github.com/bbobcik/math/releases/download/exact-depth-v1.1.0/exact-depth-v1.1.0.pdf).

> Copyright © 2026 Boleslav Bobčík. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This Markdown reading copy adapts the [edition source](https://github.com/bbobcik/math/tree/049c92fb47b2acc3a6fa73bf113ce32bfe32bec8/collatz/exact-depth/paper). It expands macros and references, resets the tables and keeps the figure captions. The notation table gives section references. See the PDF for diagrams and exact typesetting.

## Abstract

Choose a leaf uniformly at depth $k$ in a pruned $3x+1$ tree.
For almost every fixed $3$-adic unit root $a$, the number of
odd steps has total variation distance $O_a(k^{-u})$ from
$\mathrm{Bin}(k,1/4)$ for every $0<u<1/25$. We obtain the same
range of exponents in mean and almost surely for the normalized
tree size and for the sum of absolute errors over all odd counts.
The proof retains the elapsed time at each ternary digit and
compares the two count distributions before summing the digit
increments. This recovers Garcia-Labiad's individual-depth limit.
For every unit root, empirical parity frequencies on all intervals
of length at least a fixed fraction of the path approach their
Bernoulli values outside an exponentially small fraction of leaves.

## 1. Introduction

For the $3x+1$ function

$$
  T(x)=\begin{cases}x/2& x\text{ even},\\ (3x+1)/2& x\text{ odd},\end{cases}
  \qquad x\in\mathbb{Z},
$$

let $N^{*}_{k}(a)$ count the integers $x$ prime to three for which
$T^k(x)=a$. We call $a$ eligible if $3\nmid a$ and assume this throughout. The inverse tree at
$a$ has an edge from each label to each of its predecessors.
Pruning removes multiples of three and their descendants.
Since $T$ preserves the condition $3\nmid x$, the remaining
labels at depth $k$ are exactly the integers counted above.
Each label determines its path to the root, so it occurs only once
at a given depth, even on a cycle [1, (2.1), (2.7) and p. 6].
For example, $N^{*}_{2}(1)=2$ counts both the return of $1$
and the first arrival of $4$.

The mean of $N^{*}_{k}(a)$ over the unit classes modulo $3^{k+1}$
is $(4/3)^k$. Even the smallest and largest counts have this
exponential growth rate. This was Applegate and Lagarias's
Conjecture C, proved in [4, Theorem 1.3] and
[3, Theorem 1.1]. The rate alone leaves open how the ratio

$$
\tag{1.1}
 W_k(a)=(3/4)^kN^{*}_{k}(a)
$$

varies with the depth.

To follow a single root through successive depths, choose its
base-three digits once, starting at the least significant end.
Choose the first uniformly from $1,2$, and each subsequent digit
independently and uniformly from $0,1,2$. At depth $k$ only the
first $k+1$ digits matter. We prove that for almost every such
choice, $W_k(a)$ tends to a finite, strictly positive limit.

### 1.1. The choice of root

Every $z$ has predecessor $2z$. The odd predecessor
$(2z-1)/3$ survives precisely for $z\equiv2,8\pmod9$.
Each division by three loses one digit of precision. Thus $k+1$
digits suffice for $k$ steps including the final unit test.

**Figure 1.** Successive choices of the residue of one root.
The highlighted classes give $a\equiv2\pmod3$, then
$a\equiv2\pmod9$, then $a\equiv11\pmod{27}$.
The class $5\bmod9$ has only the doubling branch.

A compatible sequence of these residues is a *ternary unit*.
Write $U=\mathbb{Z}_3^\times$ for the space of such sequences and $\eta$
for the probability just described. The finite digit test extends
$N^{*}_{k}(a)$ and $W_k(a)$ to all of $U$. A *cylinder* of precision
$n\ge1$ specifies one class modulo $3^n$ and has probability
$1/(2\cdot3^{n-1})$. All statements about almost every root use
$\eta$. Each integer specifies a single sequence, so even the
whole set of integer roots has measure zero.

**Theorem 1.1 (Individual depths).**
There is a probability density $f$ with respect to $\eta$,
positive almost everywhere, such that for each $0<u<1/25$

$$
 \int_U |W_k-f|\,d\eta=O(k^{-u}),\qquad
 |W_k(a)-f(a)|=O(k^{-u})\quad\text{for almost every }a.
$$

In the second estimate the starting depth may depend on $a$.

The density is nonconstant. Its integrals on the classes $1,2$
modulo three are $3/7,4/7$, respectively (§4).

### 1.2. Previous work

Garcia-Labiad [6, Theorem 1.1] already gives the
individual-depth limit above. His live shortcut count is
$N^{*}_{k}(a)$, and his density $F$ uses Haar probability on
$\mathbb{Z}_3$, so $f=(2/3)F$ on $U$. He gives an $L^2$ error of
order $O(k^{-1/525})$. This implies the same rate
in $L^1$ on the probability space $U$. Our faster $L^1$
estimate does not give a corresponding $L^2$ rate.
We keep the weights separate throughout the maximal estimate
and obtain an explicit almost-sure rate.

The terminal law in [6, Theorem 1.2] concerns words
of logarithmic length at almost every root. Here we count odd
steps on the whole path and study frequencies on all long
intervals. The exact totals in [5, Theorems 1.1 and 8.1]
fix the time of the last odd step and allow a multiple of three
at the endpoint. Our weight classes allow trailing doublings,
require a unit endpoint and enter a single sum of absolute errors.

Applegate and Lagarias [2, §6, Theorems 6.1 and 6.2]
consider a different order of limits. Fix the first $n$ digits
of $a$, and write $P_n$ for the average over the corresponding
cylinder. They first let the tree depth $k$ tend to infinity and
then let $n$ increase. The resulting cylinder averages form a
martingale in $n$. In our notation their conclusion concerns
the left side of

$$
\tag{1.2}
 \lim_{n\to\infty}\lim_{k\to\infty} P_n W_k(a)
 \;=\;f(a)\;=\;\lim_{k\to\infty} W_k(a)
 \quad\text{for almost every }a.
$$

Theorem 1.1 gives the right side. It also identifies the
two limits. Indeed, convergence in mean gives
$P_nW_k\to P_nf$ on every fixed cylinder, and $P_nf\to f$
almost everywhere by martingale convergence. On the right
$W_k=P_{k+1}W_k$, so the precision grows with the depth.
The Limit Function Conjecture of [2, p. 28] asks for
everywhere convergence of the cylinder limits to a continuous,
nonvanishing function. This follows from the uniform bounds
of [9] and [4, Theorem 7.2], as explained in
§10. It does not imply convergence of $W_k(1)$.

Leen [7, Theorem A] proves absolute continuity of the
distribution in §4 and an $O(n^{-1/25})$ error
in mean for approximation of its density by cylinder averages.
This rate concerns precision $n$. Our comparison with trees at
depth $k$ requires a digit estimate conditional on the elapsed
time as well as the preceding digits.

The rStation paper by `u/cassian_mahler`
[8, Theorem 1, parts 2 and 3] proves that the
averages $D^{-1}\sum_{k<D} W_k(a)$ have a positive limit
for almost every unit. The density there relative to Haar probability
on $\mathbb{Z}_3$ must be multiplied by $2/3$ on $U$ to give the
density relative to $\eta$. With this convention the limiting
functions agree. Theorem 1.1 gives convergence through all
depths and a rate. It leaves open the behavior of $W_k(1)$.

### 1.3. Weights and parity patterns

Give a leaf weight $j$ if its path uses $j$ odd predecessors.
Once $a$ is given, choose a leaf uniformly at depth $k$.
Write $M_k$ for its weight and $\mathbb{P}_a$ for this sampling law.
The total variation distance of two laws on the integers is half
the sum of the absolute differences of their masses.

**Theorem 1.2 (Leaf weights).**
For almost every fixed $a$, the total variation distance between
the law of $M_k$ and $\mathrm{Bin}(k,1/4)$ is
$O_a(k^{-u})$ for every $0<u<1/25$.

Record a doubling as $0$ and an odd predecessor as $1$.
In a block of $n$ steps count overlapping occurrences of a word
of length $r$ and divide by $n-r+1$ when $n\ge r$.
Call the result its frequency, with value zero for $n<r$.

**Theorem 1.3 (Uniform pattern frequencies).**
Fix a binary word of length $r\ge1$ containing $h$ ones, and
fix $\epsilon>0$, $0<\delta\le1$. There exist $c>0$ and
$k_0$ such that for every $k\ge k_0$ and every $a\in U$,
the probability that some interval of at least $\delta k$
steps has frequency differing from
$(1/4)^h(3/4)^{r-h}$ by more than $\epsilon$ is at most
$e^{-ck}$.

Here the root may vary with $k$. The conclusion includes $a=1$,
where the first inverse step is always a doubling. It concerns
empirical frequencies along the path. We may choose $k_0$
so that $\delta k_0\ge r$.

### 1.4. Outline of the proof

Sections 2 and 3 relate leaf counts of each
weight to a single distribution on roots. The difficulty is to
control all the digits revealed by a path of a given length.
In §4 we retain the time at which each digit becomes
known. This gives a summable estimate for its contribution.
Section 5 uses it to control whole intervals of depths
at once. In §6 we first sum signed increments over digits.
One binomial convolution then handles every depth in a dyadic block.

**Rates and proof status.**
Each entry is a strict upper endpoint for positive exponents.
The joint estimate controls total variation at almost every fixed
root. We give no explicit starting depth and make no claim of sharpness.

| Proof | Tree size | Joint error and total variation |
| --- | --- | --- |
| Written, Appendices A.3 and B.3 | $1/25$ | $1/25$ |
| Written, Appendices A.2 and B.3 | $1/40$ | $1/40$ |
| Written, Lean digit bound and B.3 | $53/10000$ | $53/10000$ |
| Lean, unconditional | $53/10000$ | $53/10106$ |
| Lean, assuming [6, Lemma 3.1] | $1/25$ | $1/27$ |

Appendix A establishes the digit bounds.
Appendix B proves the maximal estimates and compares
the two choices of cutoff. Appendix C proves the
entropy equality case for patterns.

The uniform result in §7 uses a different argument.
An exceptional family large enough to violate the estimate would
have to attain equality in an entropy bound from [3].
Equality determines the frequencies. Section 8
relates the stronger uniform bounds of Conjecture C$^{\prime}$
to the density $f$. Sections 9 and 10
give the scope of the Lean formalization and the remaining questions.

**Use of generative AI.**
Under the author's direction, OpenAI Codex carried out most of the work
on the mathematics, Lean proofs and exposition. The author's statement closes
§10.

## 2. Leaf counts of a given weight

Write $w_j^k(a)$ for the number of leaves of weight $j$,
following [1, (2.3), (2.6)--(2.7)]. In the table of
all roots modulo $3^{k+1}$ one can sample leaves in two ways.
At depth one the six trees have eight leaves in all.

**Figure 2.** The six trees at depth one. Each solid edge is a
doubling. The two dashed edges lead to odd predecessors.

A uniform choice among all eight leaves gives probability $1/4$
of weight one. A uniform choice of root followed by a uniform choice
of leaf gives $(2/6)(1/2)=1/6$. The first experiment favors
larger trees. In Theorem 1.2 the root is held fixed.

### 2.1. The admissible residues

A *gap* consists of the steps up to and including the next
odd predecessor. If the positions of the ones are
$s_1<\cdots<s_j$, the gaps have lengths $s_t-s_{t-1}$, with
$s_0=0$. The final $k-s_j$ doublings are unrestricted. Put

$$
 A_j=\sum_{t=1}^j 3^{t-1}2^{-s_t},\qquad A_0=0,
$$

where division by two is taken modulo the power of three in use.
After the $j$th odd predecessor the label is
$2^{s_j}(a-A_j)/3^j$, by successive substitution.
Hence the word is legal precisely on the two classes

$$
\tag{2.1}
 a\equiv A_j\pm3^j2^{-(k+1)}\pmod{3^{j+1}}.
$$

Indeed, divisibility of $a-A_j$ by $3^j$ implies all earlier
divisibilities by reduction. The next digit after each earlier
division is nonzero because the next summand has unit coefficient.
The two choices impose this last condition also at the end.
For $j=0$ they give both unit classes. The factor $2^{-(k+1)}$
makes the plus sign agree with the next summand of (4.1)
when success $j+1$ occurs at time $k+1$.

Each word is therefore legal on a set of measure $3^{-j}$.
Every legal word specifies one leaf and the forward orbit of the
leaf recovers the word. Consequently

$$
\tag{2.2}
 \int w_j^k\,d\eta=\binom kj3^{-j},\qquad
 \int N^{*}_{k}(a)\,d\eta(a)=(4/3)^k.
$$

Set $p=1/4$, $q=1-p$ and $b_{k,j}=\binom kjp^jq^{k-j}$,
extended by zero outside $0\le j\le k$. Normalizing the first
mean by the second gives $b_{k,j}$ exactly.

### 2.2. A probability law on roots and weights

Take independent trials with success probability $p$.
Use their first $k$ outcomes as the inverse word, with a success
standing for an odd predecessor. Choose either sign in
(2.1) with probability $1/2$ and complete the higher
digits independently and uniformly. Conditional on the word, the
root has density $3^j$ on its legal classes and zero elsewhere.
Since $3^jp^jq^{k-j}=q^k$, the density contributed by each
legal word is the same. In particular

$$
\tag{2.3}
 D_{k,j}(a)=q^k w_j^k(a),\qquad
 \sum_j D_{k,j}=W_k,\qquad \int D_{k,j}\,d\eta=b_{k,j}.
$$

Here $D_{k,j}\,d\eta$ is the joint probability of the root and
weight $j$. Conditional on the root, all its leaves are equiprobable.
This construction introduces independent trials before the root is
specified. Conditioning on the root restricts the possible words.

## 3. Reduction to a joint estimate

Consider the sum of errors over the weight classes

$$
 E_k(a)=\sum_{j=0}^k|D_{k,j}(a)-b_{k,j} f(a)|.
$$

We shall identify $f$ in §4 and prove the following
estimate in §6.

**Theorem 3.1 (Joint estimate).**
For the density in Theorem 1.1 and every $0<u<1/25$,

$$
 \int E_k\,d\eta=O(k^{-u}),\qquad
 E_k(a)=O(k^{-u})\quad\text{for almost every }a.
$$

Summing inside the absolute value gives $|W_k-f|\le E_k$.
Section 5 also proves the tree-size estimate directly.
In the opposite direction, conditioning on the root
costs a factor $1/W_k(a)$. Indeed the all-doubling path ensures
$W_k(a)>0$, and

$$
\begin{aligned}
 W_k(a)\sum_j|\mathbb{P}_a(M_k=j)-b_{k,j}|
 &=\sum_j|D_{k,j}(a)-b_{k,j}W_k(a)|\\
 &\le E_k(a)+|W_k(a)-f(a)|\le 2E_k(a).
\end{aligned}
$$

For almost every $a$, eventually $W_k(a)\ge f(a)/2>0$.
This proves Theorem 1.2 from Theorem 3.1.
The resulting error controls every set of weights, even one chosen
separately at each depth. For a single weight of very small probability
the relative error may still be large.

## 4. The limiting distribution on ternary units

Continue the trials of §2.2 indefinitely. Write $S_t$
for the time of success number $t$, and $G_t=S_t-S_{t-1}$
with $S_0=0$. The $G_t$ are independent with
$\mathbb{P}(G_t=g)=pq^{g-1}$, $g=1,2,\ldots$. Let $\mu$ be
the law on $U$ of the series

$$
\tag{4.1}
 Z=\sum_{t\ge1}3^{t-1}2^{-S_t}.
$$

Specifying the first $n$ terms fixes the residue modulo $3^n$.
Thus the sum is well defined and lies in $U$.
This is the tilted Syracuse law with parameter $1/4$ of [7].
The first digit is $1$ if $G_1$ is even and $2$ otherwise.
The even probability is $pq/(1-q^2)=3/7$.

Write $P_i$ for averaging with respect to $\eta$ on cylinders
of precision $i$, with $P_0$ the overall average. Extend this
notation to a measure by dividing the mass of each cylinder by
its $\eta$-measure. Put $\Delta_i=P_{i+1}-P_i$. Digit $i$
is the coefficient of $3^i$, starting with digit zero.

### 4.1. Conditioning on the elapsed time

The series and the finite construction (2.1) agree through
digit $i$ if $S_{i+1}\le k$. To compare the two even when
$k$ varies, separate the possible times of this success.
For $s\ge i+1$ let

$$
 \mu_{i,s}(A)=\mathbb{P}(Z\in A,\ S_{i+1}=s),\qquad
 a_{i,s}=P_i\mu_{i,s},\qquad X_{i,s}=\Delta_i\mu_{i,s}.
$$

Use zero for earlier times. Each $X_{i,s}$ has mean zero on every
precision-$i$ cylinder, called its parent. Define

$$
\tag{4.2}
 e_{i,s}=\int \frac{X_{i,s}^2}{a_{i,s}}\,d\eta,\qquad
 \rho=(\kappa-1)/2.
$$

Use zero for $0/0$ here and below. A zero parent mass forces
all child masses to vanish. For $1<\kappa<3/2$ consider the digit estimate

$$
\tag{4.3}
 \sum_s e_{i,s}\ll (1+i)^{-\kappa}\qquad(i\ge0).
$$

**Lemma 4.1 (Digit estimates).**
Condition (4.3) holds for $\kappa=21/20$ by the linear
entropy bound and for $\kappa=27/25$ by the entropy envelope.

For $i\ge1$ let $v$ be the conditional law of digit $i$
given the lower digits and $S_{i+1}=s$. On the three children
the increment is $a_{i,s}(3v_d-1)$, $0\le d\le2$.
Consequently the sum in (4.3) is the expected value of
$3\sum_d v_d^2-1$. At $i=0$ the time fixes the first digit and
the sum is one. Appendix A proves the required decay.
The crucial point is that the estimate holds with the elapsed
time retained in the conditioning.

**Theorem 4.2 (Transfer of digit decay).**
Assume (4.3) with $1<\kappa<3/2$. Then the conclusions
of Theorems 1.1, 1.2 and 3.1 hold
for every $0<u<\rho$.

We prove this implication in the rest of §4 and
in Sections 5–6, assuming (4.3)
throughout. Taking $\kappa=27/25$ gives the stated theorems.

### 4.2. Existence and positivity of the density

Put $f_i=P_i\mu$. For $n>l\ge1$, the relative entropy of the
distribution at precision $n$ with respect to its extension from
precision $l$ by independent uniform digits satisfies

$$
 \int f_n\log(f_n/f_l)\,d\eta
 \le\sum_{i=l}^{n-1}\sum_s e_{i,s}\ll l^{-2\rho}.
$$

Indeed the chain rule sums the successive conditional relative
entropies. Revealing the time increases their expectations by
convexity. For the revealed law use
$\sum v_d\log(3v_d)\le3\sum v_d^2-1$, by $\log x\le x-1$.
Zero terms contribute zero. By Pinsker's inequality
$\|f_n-f_l\|_1\ll l^{-\rho}$. The limit $f$ in $L^1(\eta)$
is nonnegative and has integral one. Its integral on every cylinder
agrees with $\mu$, so $\mu=f\eta$ and

$$
\tag{4.4}
 \|f-P_l f\|_1\ll l^{-\rho}.
$$

Separating the first trial in (4.1) gives $Z'/2$
after a failure and $(3Z'+1)/2$ after a success, with $Z'$
an independent copy. The corresponding operator on densities is

$$
\tag{4.5}
 Bh(a)=q h(2a)+3p\,{\mathbf{1}}_{a\equiv2,8\bmod9}\,h((2a-1)/3).
$$

The second term is defined as zero off the indicated classes.
Doubling permutes every finite unit group. The map $z\mapsto(3z+1)/2$
sends a cylinder of positive precision bijectively to one a digit
deeper, explaining the factor three. Thus $Bf=f$ almost everywhere.
Since $3p=q$, the tree recursion gives $B^k1=W_k$.

The zero set of $f$ is carried into itself by doubling up to a
null set, hence is invariant modulo null sets. Doubling permutes
the unit classes at each precision in a single cycle. Indeed $2$
has order two modulo three and cubing $1+3^i b$, $3\nmid b$,
increases the valuation of its difference from one by exactly one
for $i\ge1$. Thus the order triples at each lift. An invariant set
has the same conditional proportion in every cylinder of a given
precision. It is independent of every cylinder and hence of itself.
The zero set cannot have full measure, proving $f>0$ almost everywhere.

## 5. Convergence at individual depths

A precision $l$ well below $k/4$ already gives a good comparison.
Use the same trials for (2.1) and (4.1). If there are
at least $l$ successes by time $k$, the first $l$ digits agree.
In particular

$$
\tag{5.1}
 \|P_l(W_k-f)\|_1\le 2\mathbb{P}\{\mathrm{Bin}(k,p)<l\}.
$$

For later digits the times $S_{i+1}$ matter. We first give the
decomposition that also keeps track of the weight.

### 5.1. The last available digit

When $S_{i+1}=s$, replace the term $3^i2^{-s}$ in $Z$
by either sign of that term with equal probabilities. Denote the
resulting increment of the subprobability by $Y_{i,s}$.
The parent averages are unchanged. For $i\ge1$ the replacement
averages two permutations of the three children, one the identity.
For $i=0$ the two signs give equal unit masses. Hence

$$
 \int Y_{i,s}^2/a_{i,s}\,d\eta\le e_{i,s}.
$$

For $0\le i\le k$ one has

$$
\tag{5.2}
 \Delta_i D_{k,j}=
 \sum_{s=1}^k b_{k-s,j-i-1}X_{i,s}
 + p^{-1}{\mathbf{1}}_{j=i}Y_{i,k+1}.
$$

If success $i+1$ occurs by $k$, only the number of successes
after its time remains to be chosen. With exactly $i$ successes
by $k$, impose one additional success at $k+1$ and apply
(2.1). Its probability $p$ must be divided out. With fewer
successes digit $i$ is filled uniformly and contributes zero.
The increments for $i>k$ vanish.

**Figure 3.** At depth six, successes at steps two and five
determine digits zero and one. The two signs at the auxiliary seventh
step select digit two. The seventh step contributes no leaf weight.

### 5.2. Control over a range of depths

For a power of two $K$ and $0\le l<2K$, set

$$
 H_l=\max_{0\le k<2K}\sum_{j=0}^k
       \max_{l\le u\le2K}|(P_u-P_l)D_{k,j}|.
$$

This is a function of the root. The following estimate pays only
logarithmic factors for taking both maxima.

**Lemma 5.1.**
With constants independent of $K,l$,

$$
 \int H_l\,d\eta\ll \log^4(2K)(1+l)^{-\rho}.
$$

The proof in Appendix B groups the success times into
intervals. A block ending at time $t$ can be used at every later
depth $k$ by adding an independent binomial count of length $k-t$.
This is a contraction for the sum of absolute values over weights.
The second ingredient is orthogonality across digit positions.
We keep the parent masses in the denominators of (4.2)
so that no upper bound for $f$ is needed.

*Proof of Theorem 1.1.*
Take $l=\lfloor K/8\rfloor$ for $K\ge8$. Since $P_{2K}D_{k,j}
=D_{k,j}$ for $k<2K$, the sum in (2.3) gives

$$
 \max_{K\le k<2K}|W_k-f|
 \le H_l+|P_l f-f|+\sum_{K\le k<2K}|P_l(W_k-f)|.
$$

The last sum has exponentially small integral by (5.1)
and the binomial tail bound. By Lemma 5.1 and
(4.4) the integral of the maximum is
$O(\log^4(2K)K^{-\rho})$. Fix $0<u<\rho$.
Absorbing the logarithm into $K^{\rho-u}$ proves the assertion
in mean. By Markov's inequality the
probabilities of exceeding $(2K)^{-u}$ are summable over
$K=2^n$. The Borel–Cantelli lemma gives the assertion at every
sufficiently large depth for almost every fixed root.
□

## 6. The distribution of leaf weights

The two distributions in $E_k$ agree in each weight class at precision zero.
At each subsequent digit their increments have mean zero on
the parent. To use this cancellation we keep the differences signed
until we have added them over the digits. We then take absolute
values separately for each odd count.

### 6.1. The cost of a shift

Let $K\le k<2K$, $K$ a power of two, and $0\le t\le K/2$.
Given a prefix of $t$ trials containing $r$ successes, the
weight has law $r+\mathrm{Bin}(k-t,p)$. Its sum distance from
$b_k=(b_{k,j})_j$ is at most

$$
\tag{6.1}
 C K^{-1/2}(|r-tp|+\sqrt t).
$$

Indeed, translating a unimodal probability vector by one costs
twice its largest entry in sum distance, by telescoping on each
side of a mode. For $b_{k-t}$ that entry is $O(K^{-1/2})$
by Stirling's formula at a mode $\lfloor(k-t+1)p\rfloor$.
Compare translation by $r$ with translation by an independent
$R\sim\mathrm{Bin}(t,p)$, using
$\mathbb{E}|R-tp|\le\sqrt{tpq}$.

### 6.2. A common convolution

Take $m=K/16$ for $K\ge16$. Removing digits $i\ge m$
from both distributions costs at most
$\int H_m\,d\eta+\|f-P_m f\|_1$ in the integrated maximum
over the block. This is $O(\log^4(2K)K^{-\rho})$ by
Lemma 5.1 and (4.4).
For each $i<m$ retain the elapsed times

$$
 \mathcal S_i=\{i+1\le s\le K/2:\ |i+1-ps|\le\sqrt s\log K\}.
$$

At depth $K$ the retained difference for digit $i$ and count
$j$ is

$$
\tag{6.2}
 U_{i,j}=\sum_{s\in\mathcal S_i}
 \big(b_{K-s,j-i-1}-b_{K,j}\big)X_{i,s}.
$$

Indeed, by (5.2) the first law has $i+1$ successes at
time $s$ and a binomial remainder. For the second law
$\Delta_i f=\sum_s X_{i,s}$ and the count has law $b_K$
independently of the time.

At depth $k$ both binomial vectors in (6.2) acquire
the same additional $k-K$ trials. Thus the retained difference
summed over the first $m$ digits is

$$
 b_{k-K}*\left(\sum_{i<m} U_{i,\cdot}\right).
$$

Its sum of absolute values is bounded by that of the vector in
parentheses, simultaneously for every $k$ in the block. We only
need one estimate at depth $K$. For example, when $K=64$ and
$k=80$, the same sixteen extra trials apply whether the first
success occurred at tick two or the fourth at tick seventeen.

**Lemma 6.1 (Comparison by digit).**
Under (4.3), for all sufficiently large dyadic $K$,

$$
 \int\sum_j\left|\sum_{i<m}U_{i,j}\right|\,d\eta
 \ll K^{-\rho}\log^3 K .
$$

The discarded times in the first $m$ digits contribute
$O_A(K^{-A})$ to the integrated maximum of the sum distance
for every fixed $A>0$.

Appendix B.3 proves the lemma. The factor that makes
the estimate possible is the shift cost (6.1) at time
$s$, before the different times are combined.

*Proof of Theorem 3.1 and completion of
Theorem 4.2.*
Restoring the discarded terms and the higher digits gives

$$
 \int\max_{K\le k<2K}E_k\,d\eta\ll K^{-\rho}\log^4(2K).
$$

For $0<u<\rho$ this gives the estimate in mean. By Markov's
inequality the probability that the maximum exceeds $(2K)^{-u}$
is $O(K^{u-\rho}\log^4(2K))$, summable over dyadic $K$.
Borel–Cantelli gives the almost-sure bound. The division in
§3 gives the same exponent for total variation.
One full-measure set suffices for all $u$ by taking a countable
sequence increasing to $\rho$.
□
For instance, evaluating the binomial polynomial at $-1$
gives probability $(1+2^{-k})/2+O_a(k^{-u})$ of an even count
at almost every root for each $0<u<1/25$. This event separates
adjacent counts throughout the range. A weak limit for the
rescaled count alone would not give this conclusion.

**The elapsed-time estimate.**
For shortcut time put $h=i+1$ in [6, Lemma 3.1].
The partial sum there agrees with $Z$ modulo $3^{i+1}$ and
the observed total is $S_{i+1}$. For $i\ge1$ the expected
conditional chi-square divergence from the uniform law on three
symbols is exactly the sum in (4.3). At $i=0$ the
two-child energy is one. This gives another route to
$\kappa=27/25$. The Lean implication assumes this digit bound
and uses the simpler cutoff in Appendix B.4.

## 7. Parity patterns at every eligible root

The previous estimates allow a null set of roots. We now use the
uniform growth theorem of [3] to study frequencies on
the paths themselves. The key fact is that a family of paths with
the full exponential growth rate has very little freedom in its
limiting distribution of gaps.

**Figure 4.** The word $101$ occurs twice in the indicated
five steps. The occurrences share an edge. Their frequency in the
interval is $2/3$, since three starting positions are available.

**Lemma 7.1.**
Suppose $k\to\infty$ along a sequence, with a root and a family
of $\exp(k\log(4/3)+o(k))$ distinct paths at each depth.
Suppose also that all paths at each depth have the same weight
$j=j(k)$. Then $j/k\to1/4$. Under uniform choice in the family
the expected frequency of any fixed pattern on the whole path
tends to its Bernoulli value in Theorem 1.3.

The proof in Appendix C uses equality in the entropy
bound for stationary gap sequences. We give the remaining steps here
to distinguish selection of the family from selection of an interval.

*Proof of Theorem 1.3.*
Write $Q=\log(4/3)$. First consider the full path.
If the number of paths with a deviation exceeding $\epsilon$
did not admit a uniform upper bound $C e^{(Q-d)k}$ for some
$d>0$, we could select depths tending to infinity and roots
with at least $\exp((Q-o(1))k)$ such paths. Indeed, take
$C=n$, $d=1/n$ and choose a violating depth for each $n$.
The bound $2^k$ on the number of paths excludes bounded depths. The corresponding
upper rate is $Q$ by [3]. Retain the more frequent
direction of deviation and then the most frequent weight.
This divides the count by at most $2(k+1)$. Pass to a subsequence
with the same direction. The expected frequency differs from its
limit by at least $\epsilon$, contradicting Lemma 7.1.

For an interval of length $n\ge\delta k$, split the path at both
ends of the interval. For any $\zeta>0$ the total number of paths
of length $s$ lies between $C_\zeta^{-1}e^{(Q-\zeta)s}$ and
$C_\zeta e^{(Q+\zeta)s}$, uniformly in the initial root, by
[3]. Apply the upper estimate to the two outer portions
and the deviation estimate to the middle portion at its own root.
After division by the lower estimate at depth $k$, the probability
is at most $C C_\zeta^3 e^{2\zeta k-dn}$.
Choose $2\zeta<d\delta$ and sum over at most $k(k+1)/2$
intervals. A positive exponential saving remains.
□

Reversing the path reverses both the test word and the interval,
preserving the number of occurrences. Since the Bernoulli value
depends only on length and weight, the same result holds in forward
order for the parities of the inputs to $T$.

## 8. Uniform bounds and Conjecture C′

Theorem 1.1 gives $0<\inf_k W_k(a)\le\sup_k W_k(a)<\infty$
for almost every root. The finitely many early terms are positive
by the doubling path. Conjecture C$^{\prime}$
[1, p. 11] asks for constants independent of the root.
The Lean proof of [9] supplies these bounds, so all
three conditions below hold. Our proof of their equivalence is
independent of that result.

Garcia-Labiad [4, Proposition 7.1] proves the
equivalence of the first two conditions below. We include the
density formulation and its proof in the formal development.

**Theorem 8.1.**
The following are equivalent.

1. There exist $0<c\le C<\infty$ such that
$c\le W_k(a)\le C$ at every depth and every eligible integer root.

2. The ratios $\mu(A)/\eta(A)$ over all unit cylinders $A$
are bounded above and bounded away from zero.

3. There exist $0<d\le D<\infty$ such that
$d\le f\le D$ almost everywhere.

*Proof.*
At fixed $k$ every possible value of $W_k$ occurs on a
positive integer representative, so the first bounds hold on $U$.
Passing to the limit gives the third assertion. Integration gives
the second. Conversely, the second bounds pass from $P_l f$
to $f$ by (4.4) along a subsequence.
Finally $B$ in (4.5) is positive and fixes $f$.
Applying $B^k$ to $d\le f\le D$ gives
$d W_k\le f\le D W_k$ almost everywhere, so
$d/D\le W_k\le D/d$ almost everywhere. Each $W_k$ is constant
on cylinders of positive measure, whence these last bounds hold
everywhere.
□

## 9. Correspondence with the formal proof

The Lean supplement uses the inverse limit of finite unit classes
for $U$. At depth $k$ it evaluates the leaf count on the natural
representative of the class modulo $3^{k+1}$. The correspondence
with signed integer roots is given in [3, §9].
In the namespace `Collatz.InverseTree`, the following
declarations give the main statements.

| Declaration | Mathematical content |
| --- | --- |
| `exact_depth` | One density, exponents $1/189$ and $1/191$ |
| `grid_depth_rates` | All positive exponents below $53/10000$ and $53/10106$ |
| `observed_total_rates` | Conditional transfer via Appendix B.4 |
| `joint_counts` | Expression for $E_k$ in terms of $w_j^k$ |
| `odd_count_events` | Error for arbitrary sets of weights |
| `ternary_patterns` | Theorem 1.3 on $U$ |
| `leaf_patterns` | Forward reading at positive integer roots |
| `sharp_equivalences` | The three conditions of Theorem 8.1 |
| `extremes_iff_density` | Equivalent bounds for both extrema |

Lean verifies the statements in the table by a different route.
The full range $0<u<1/25$ in Theorems 1.1,
1.2 and 3.1 is proved on paper.
The sum in `oddDistance` is twice the total variation
distance. The formal proof obtains the unweighted limits separately
before proving the joint estimate. Here we have used the maximal
estimate with weights for both purposes. The formal proof also
uses a finite grid in the digit estimate of Appendix A.
The bound with exponent $27/25$ in [6, Lemma 3.1]
is a hypothesis of `observed_total_rates`. Its proof and the
refinement in Appendix B.3 are outside the formalization.

## 10. Conclusion and further directions

The two limiting procedures in (1.2) give the same answer.
For almost every root the number of leaves is asymptotic to
$f(a)(4/3)^k$. The same density multiplies the binomial
probabilities in the joint
estimate of Theorem 3.1.
After division by the total, it cancels. Comparing the digit
increments before taking absolute values gives the same range
$0<u<1/25$ for all three errors. The logarithmic factors in
the dyadic bounds leave the endpoint open.

At the integer root $1$ we still have the uniform pattern theorem.
For example, outside an exponentially small fraction of the leaves,
the fraction of odd steps on the last half of the path is within
any prescribed positive tolerance of $1/4$ for all sufficiently
large depths. Convergence of $W_k(1)$ remains open here.
Assigning a value to the density at that single point cannot
settle the question.

The Lean statement `conjecture_C_prime_expanded` in
[9] gives the first condition of Theorem 8.1.
We rebuilt that proof and replayed it locally with the Lean kernel.
Combined with [4, Theorem 7.2], it implies the Limit
Function Conjecture. The functions converging uniformly there
are the cylinder averages $P_n f$. The individual tree counts
$W_k$ on the right of (1.2) form a different sequence.
Neither external result is used in our formal proof.

**Author's statement on the use of generative AI.**
This work grew out of a broader investigation of the Collatz
problem. Under my direction, generative AI working through OpenAI
Codex carried out most of the development of the arguments, the
Lean formalization and the drafting of the manuscript. I take
responsibility for the paper and its supplement.

## A. Digit bias at a specified elapsed time

We give the modification of [3, §7 and Appendix C]
needed for Lemma 4.1. The distinction is that the success
time is retained even in the term for the infinite series.
We use Leen's prefix–tail contraction and logarithmic averaging
method [7, §3]. In his notation the refinement information
$I_i$ is computed given the lower digits. Here we also give the
time $S_{i+1}$ to the observer of digit $i$. This can increase
the information, so the bound for $I_i$ alone does not suffice.
The finite entropy bound used below is from [3].

For a three-point probability vector $v$, put

$$
 D(v)=|v_0+\omega v_1+\omega^2v_2|^2
     =\tfrac12(3\sum_d v_d^2-1),\qquad \omega=e^{2\pi\mathrm i/3}.
$$

It is convex, invariant under permutation and multiplicative for
convolution modulo three. Let $d_i$ be the expectation of $D$
for digit $i$ of $Z$ conditional on the lower $i$ digits and
$S_{i+1}$. At digit zero use the two possible unit digits with
zero mass on the third digit. Then $d_0=1$ and for $i\ge1$
the quantity in Lemma 4.1 is $2d_i$.

Write $V_n$ for reduction modulo $3^n$. Let $A_m$ be the sum of the
first $m$ summands in (4.1) and let $u_{m,i}$ be the
expected bias $D$ of digit $m+i$ of $A_m$ conditional on
$S_m,V_{m+i}(A_m)$. We claim

$$
\tag{A.1}
 d_{m+i}\le u_{m,i}d_i\quad(m\ge1,\ i\ge0).
$$

Split $Z=A_m+3^m2^{-S_m}Z'$ with independent tail $Z'$.
Reveal the two times $S_m,S_{m+i+1}-S_m$ separately, and
the lower $m+i$ digits of each summand separately. These data
determine the original observation and the carry. The finer
conditioning can only increase the expected bias. For fixed
$S_m$, the additional observations on the two blocks are
separate. Multiplication by the unit $2^{-S_m}$ permutes lower
residues and permutes the next digit over each residue. The mean
bias of the tail with its own time retained is therefore $d_i$
for every $S_m$. Conditional convolution and averaging prove
(A.1).

### A.1. The available entropy

Use natural logarithms and put

$$
 L=\log3,\quad \beta=4\log2/L-1,\quad
 \gamma=L+4\log(4/3),\quad \alpha=4\log2/3.
$$

The finite estimate of [3, Appendix C.2] is

$$
\tag{A.2}
 \limsup_{m\to\infty}\frac{\alpha}{m}
 \sum_{0\le i<\beta m} u_{m,i}\le(1+\beta)L-\gamma .
$$

For clarity, its inputs are unchanged. The entropy per gap is
$\gamma$. With $S_m$ given, the integer
$2^{S_m}A_m=\sum_{t=1}^m3^{t-1}2^{S_m-S_t}$
determines the gaps. Subtract the last term $3^{m-1}$, take
the power of two dividing the remainder to recover the last gap,
and continue, using $S_m$ for the first gap. For $m=1$ only
the last instruction is needed. The strong law gives
$\max_{t\le m}|S_t-4t|=o(m)$ almost surely. Hence the integer is
at most $\exp(4m\log2+o(m))$, since $3<2^4$.
For every fixed $\epsilon>0$, its first
$\lceil(1+\beta+\epsilon)m\rceil$ ternary digits suffice
except on an event of probability $o(1)$. On the exceptional event at most
$2^{S_m}$ words are possible at fixed $S_m$, so the remaining
entropy is $o(m)$ by Cauchy–Schwarz and $\mathbb{E} S_m^2=O(m^2)$.
The time itself has entropy $O(\log m)$ by comparison with the
geometric law of the same mean. The first $m$ digits carry at
most $mL$ entropy. Each subsequent digit loses at least
$\alpha u_{m,i}$ from $L$ by the three-point entropy inequality
in [3, Appendix C.1]. The chain rule and then
$\epsilon\downarrow0$ give (A.2).

### A.2. The exponent

Set $\kappa=21/20$. By (A.1) the $d_i$ decrease. If one vanishes the
assertion follows. Otherwise suppose $d_N\ge N^{-\kappa}$ for
arbitrarily large $N$. Take $C>2+\beta$ and average in $t$
on $[1,N/C]$ with probability measure $dt/(t\log(N/C))$.
Write $m=\lfloor t\rfloor$. For $0<y<x<\beta$ and all large
$t$,

$$
 \frac{d_{m+\lfloor xm\rfloor}}{d_{\lfloor xm\rfloor}}
 \ge \frac{d_{\lfloor(1+x)t\rfloor}}{d_{\lfloor yt\rfloor}}.
$$

For $F(t)=\log d_{\lfloor t\rfloor}$, the integral of the
logarithm on the right against $dt/t$ is

$$
 \int_{yN/C}^{(1+x)N/C} F(v)\frac{dv}{v}
 -\int_y^{1+x} F(v)\frac{dv}{v}
 \ge -\kappa\log N\log((1+x)/y).
$$

Jensen's inequality gives lower limiting average at least
$(y/(1+x))^\kappa$ along the chosen sequence. The omitted
bounded interval of $t$ has vanishing normalized measure.
Let $y\uparrow x$ and integrate in $x$ from zero to $\beta$.
Fatou's lemma, (A.1) and (A.2) imply

$$
 \alpha\int_0^\beta (x/(1+x))^\kappa\,dx\le(1+\beta)L-\gamma .
$$

Indeed the integral of the step function of ratios is bounded by
$m^{-1}\sum_{i<\beta m}u_{m,i}$.
For $0<v\le1$, the tangent inequality for the exponential gives

$$
 v^\kappa\ge v+(\kappa-1)v\log v\ge v-(\kappa-1)/e .
$$

The second inequality uses the maximum of $-v\log v$ at $1/e$.
The bound extends to zero by continuity. Hence the left side is
at least $\alpha(\beta-\log(1+\beta)-\beta/(20e))>0.526$.
Indeed $1.5237<\beta<1.5238$, $\log(1+\beta)<0.926$,
$\alpha>0.924$ and $1/e<0.368$, by the logarithm bounds in
[3, Appendix C.3] and the series for $e$.
The right side equals $3\log3-4\log2=\log(27/16)<0.524$.
This contradiction proves the first assertion of Lemma 4.1.

### A.3. The observed-total exponent of Garcia-Labiad

We give a second derivation of [6, Lemma 3.1] using
the same averaging argument. Replace the linear price $\alpha v$
by $\Psi(v)=L-\mathcal E(v)$, where $\mathcal E$ is the concave
entropy envelope of [7, Lemma 2.4]. Explicitly,

$$
 \Psi(v)=\begin{cases}
 \alpha v,&0\le v\le1/4,\\
 L+a\log a+2b\log b,&1/4<v\le1,
 \end{cases}\qquad
 a=(1+2\sqrt v)/3,\quad b=(1-\sqrt v)/3.
$$

Use $0\log0=0$. The function $\Psi$ is continuous, increasing
and convex. The conditional entropy of the prefix digit averaged
over its histories is at most $L-\Psi(u_{m,i})$, by the envelope
inequality and Jensen. Thus the proof of (A.2) gives

$$
 \limsup_{m\to\infty}\frac1m\sum_{0\le i<\beta m}\Psi(u_{m,i})
 \le (1+\beta)L-\gamma .
$$

This change affects only the prefix. The observed total in the
tail is still present in (A.1).

Take $\kappa=27/25$ in the preceding contradiction argument.
At each $x$, apply Jensen once more to $\Psi$ of the ratio.
Monotonicity and continuity of $\Psi$ give lower limiting average
at least $\Psi((x/(1+x))^\kappa)$. Fatou's lemma now gives

$$
 \gamma-L\le\int_1^{1+\beta}\mathcal E(((t-1)/t)^\kappa)\,dt .
$$

But $1+\beta<2019/800$, and even with this larger endpoint
the integral is strictly less than $\gamma-L=4\log(4/3)$
by [7, Corollary 4.1]. The supplement checks a margin
greater than $6/10000$ with $4096$ left rectangles. It rounds
$\sqrt v$ down by integer comparisons of fiftieth powers, so the
decreasing envelope is rounded upwards. This proves the claimed
decay with the time retained.

## B. A maximal estimate with the weights retained

We prove Lemma 5.1. Use the integers $0\le k<2K$,
$0\le i<2K$, and extend vectors by zero outside their weight range.
All maxima below are functions of the root. Put

$$
 W_{i,j}^{(t)}=P_iD_{t,j},\quad
 V_{t,j}=\max_{0\le i\le2K}W_{i,j}^{(t)},\qquad
 R=\max_{0\le t<2K}\sum_j V_{t,j}.
$$

The maximum over digit positions is inside the sum. This allows
different weights to have their largest averages at different
precisions.

### B.1. Intervals of success times

For a nonempty interval $J\subset[1,t]$ of integers ending at $t$,
write $T_{i,j}=\sum_{s\in J} b_{t-s,j-i-1}X_{i,s}$.
The partition used in (5.2), before differencing, gives

$$
 W_{i,j}^{(t)}
 \ge\sum_{s\in J} b_{t-s,j-i-1}a_{i,s}
       +p^{-1}{\mathbf{1}}_{j=i}a_{i,t+1}.
$$

The omitted cases have nonnegative mass. By weighted Cauchy–Schwarz,
then summing the binomial probabilities over $j$,

$$
\tag{B.1}
 \sum_j\int |T_{i,j}|^2/W_{i,j}^{(t)}\,d\eta
 \le\sum_{s\in J} e_{i,s}.
$$

For the last term $p^{-1}{\mathbf{1}}_{j=i}Y_{i,t+1}$ alone the bound
is $p^{-1}e_{i,t+1}$, also for $t=0$.

For every interval $I$ of digit positions,

$$
\tag{B.2}
 \int\frac{|\sum_{i\in I}T_{i,j}|^2}{V_{t,j}}\,d\eta
 \le\sum_{i\in I}\int\frac{|T_{i,j}|^2}{W_{i,j}^{(t)}}\,d\eta .
$$

To see this add the increments in increasing order. At step $i$
divide the squared partial sum by
$\varepsilon+\max_{0\le v\le i} W_{v,j}^{(t)}$.
The denominator and the previous partial sum are constant on each
parent. Therefore the cross term integrates to zero. Increasing
the denominator decreases the previous squared term. Iterate,
increase the denominator to $\varepsilon+V_{t,j}$, and let
$\varepsilon\downarrow0$. Vanishing parent masses force the
corresponding increments to vanish. This proves (B.2)
and the same inequality for the last term.

### B.2. Two decompositions into intervals

Fix $l$ as in Lemma 5.1. Define

$$
 U_{J,j}=\max_{l\le u\le2K}\left|\sum_{l\le i<u}T_{i,j}\right|,
 \qquad L_J^2=\sum_j U_{J,j}^2/V_{t,j}.
$$

Partition $[0,2K)$ into aligned blocks
$[v2^h,(v+1)2^h)$ at each scale $h$.
Every interval $[l,u)$ is a union of at most two such blocks
per scale, by taking the maximal blocks it contains.
Squaring the sum costs $O(\log(2K))$ by Cauchy–Schwarz.
Bound the maximum by including the squares for all blocks
contained in $[l,2K)$. At each scale these are disjoint, so
(B.2) and (B.1) give

$$
\tag{B.3}
 \int L_J^2\,d\eta\ll\log^2(2K)\sum_{i\ge l,\ s\in J}e_{i,s}.
$$

Also $\sum_jU_{J,j}\le\sqrt R\,L_J$.
For the last term alone define $L'_t$ by the same construction
with $T_{i,j}$ replaced by $p^{-1}{\mathbf{1}}_{j=i}Y_{i,t+1}$.
Its cost on the right is $p^{-1}\sum_{i\ge l}e_{i,t+1}$.

Now decompose the time prefix $1,\ldots,k$ into blocks aligned
starting at one, at most one per scale. The contribution of $J$
at depth $k\ge t$ is the convolution in $j$ of $T_{i,j}$
with $b_{k-t}$, since independent binomial counts add. This
convolution is positive and preserves sums. Thus after partial
summation over digits and a maximum over $u$, the absolute
values are bounded by the same convolution of $U_{J,j}$.
Consequently

$$
 H_l\le\sqrt R\,Z_l,\qquad
 Z_l=\sum_h\max_{J:\,|J|=2^h} L_J+\max_{t<2K}L'_t,
$$

where the blocks in the maximum are aligned and end before $2K$.
Use zero for an empty maximum. Squaring costs another logarithm.
At each scale bound the squared maximum by the sum of squares
and apply (B.3) to disjoint time blocks. Summation over
scales and (4.3) give

$$
 \int Z_l^2\,d\eta\ll \log^4(2K)\sum_{i\ge l,s}e_{i,s}
 \ll\log^4(2K)(1+l)^{-2\rho}.
$$

Finally $P_0D_{k,j}=b_{k,j}$, so
$R\le1+H_0\le1+\sqrt R\,Z_0$ and $R\le2+Z_0^2$.
Cauchy–Schwarz applied to $\sqrt R\,Z_l$ proves
Lemma 5.1. In particular the estimate does not require
the uniform upper bound in Conjecture C$^{\prime}$.

### B.3. Comparing the weights one digit at a time

*Proof of Lemma 6.1.*
Use the cutoff and elapsed times of §6.2.
Uniformly in $i$, $\mathbb{P}(S_{i+1}\notin \mathcal S_i)\ll_A K^{-A}$
for every $A>0$. Indeed, fewer than $m$ successes by $K/2$
has exponentially small probability. At each earlier time the
success count is binomial, so Hoeffding's inequality and a union
bound give the other assertion. On $\mathcal S_i$ we have
$s\ll i+1+\log^2 K$, by absorbing half of $ps$ in
$ps\le i+1+\sqrt s\log K$.

Write $c_{i,s,j}=b_{K-s,j-i-1}-b_{K,j}$.
For the discarded terms, each of $\|X_{i,s}\|_1$ and
$\|Y_{i,s}\|_1$ is at most $2\mathbb{P}(S_{i+1}=s)$.
The auxiliary success at $k+1$ is always discarded and costs
at most the additional factor $p^{-1}$. Thus even summing over
all $i,k$ gives $O_A(K^{2-A})$ in integrated sum distance.
Since $A$ is arbitrary this proves the discarded-time bound.
It remains to estimate
$\int\sum_j|\sum_{i<m}U_{i,j}|\,d\eta$ at the single depth $K$.

Use the parent denominators

$$
 B_{i,j}=P_iD_{K,j}+b_{K,j}P_i f,\qquad
 B_j^*=\max_{i<m}B_{i,j}.
$$

They dominate $\sum_{s\in \mathcal S_i}|c_{i,s,j}|a_{i,s}$ by the two
positive decompositions before differencing.
Weighted Cauchy–Schwarz and the proof of (B.2) give

$$
 \sum_j\int\frac{|\sum_{i<m}U_{i,j}|^2}{B_j^*}\,d\eta
 \le\sum_{i<m}\sum_{s\in \mathcal S_i} e_{i,s}\sum_j|c_{i,s,j}|.
$$

Indeed the proof needs only parent measurability of $B_{i,j}$
and zero parent mean of $U_{i,j}$. A vanishing denominator
forces a vanishing numerator at that digit.

By (6.1) with $t=s$ and $r=i+1$, the last sum over
$j$ is $O(K^{-1/2}\sqrt s\log K)$. The right side is at most

$$
 C K^{-1/2}\log K
 \sum_{i<m}(1+i)^{-\kappa}(\sqrt{1+i}+\log K)
 \ll K^{1-\kappa}\log^2 K ,
$$

where the last inequality uses $1<\kappa<3/2$.
Finally $\sum_j B_j^*\le R+\max_{i<m}P_i f$.
The second term is at most
$R+\sum_{i<m}|P_i(f-W_K)|$, whose additional sum has exponentially
small integral by (5.1). Hence
$\int\sum_j B_j^*\,d\eta\ll\log^4(2K)$ by the bound on $R$
above. Cauchy–Schwarz now gives $O(K^{-\rho}\log^3 K)$
for the retained part. This proves the lemma.
□

### B.4. A single cutoff for the initial trials

There is a shorter argument at the cost of replacing $\rho$
by $\rho/\kappa$. This is the rate used by the Lean transfer.
For a large power of two $K$, put $l=\lfloor K^{1/\kappa}\rfloor$
and $t=8l$. Eventually $t\le K/2$. Take $K\le k<2K$.
Let $r$ count successes in the first $t$ trials. Keep the prefixes with $|r-tp|\le\sqrt t\log(2K)$.
For large $K$ they have $r\ge l$, so each fixes the first
$l$ digits both in the finite construction and in $Z$.
On each cylinder the two contributions from such a prefix
therefore have the same total mass. Their weight distributions
differ by at most (6.1). The sum of the retained prefix
densities at that precision is at most $P_l f$.
The discarded prefixes have probability $O(K^{-A})$ for any
fixed $A>0$, by the exponential bound for sums of independent
bounded variables. For each depth the discarded mass on each
side integrates to this probability. Even summing over the $K$
depths gives, with $A=4$,

$$
 \int\max_{K\le k<2K}\sum_j|P_lD_{k,j}-b_{k,j}P_lf|\,d\eta
 \ll \sqrt{l/K}\log(2K)+K^{-3}.
$$

It remains to remove $P_l$ from both terms. The cost in the
integral of the maximum is at most
$\int H_l\,d\eta+\|P_l f-f\|_1$.
Thus

$$
 \int\max_{K\le k<2K}E_k\,d\eta
 \ll \log^4(2K)\big(l^{-\rho}+\sqrt{l/K}\big)
 \ll \log^4(2K)K^{-\rho/\kappa}.
$$

The two powers agree by the choice of $l$.
The dyadic argument in §6 now gives every exponent
below $\rho/\kappa$ for the joint estimate and almost-sure
total variation. At $\kappa=1.0106$ the threshold is
$53/10106$, and at $\kappa=27/25$ it is $1/27$.

## C. Equality in the counting bound

This appendix proves Lemma 7.1. The stationary entropy
theorem of [3, Theorem 5.1] is the main input.
We specify its observation and the equality case needed here.

### C.1. Stationary gap laws

Let $\nu$ be a shift-invariant law of a doubly infinite sequence
of positive integer gaps with finite mean $u$. Write $H$ for
Shannon entropy using natural logarithms and $\mathsf h$ for the limit
of the entropy of $n$ successive gaps divided by $n$. Let $R_n$
be the conditional entropy of these gaps given the first $n$
digits of the series (4.1) formed from them. Those digits
are determined by these $n$ gaps. Put $c=\inf_n R_n/n$.
Indeed $R_{n+m}\le R_n+R_m$, since after the first $n$ gaps
are revealed one can remove their contribution and recover the
first $m$ digits for the remaining gaps. Thus $R_n/n\to c$.

For an extreme stationary law, meaning one admitting no nontrivial
mixture into distinct stationary laws, the cited theorem gives
$c=\max(0,\mathsf h-\log3)$. Write $Q=\log(4/3)$ as in §7.
Comparison of the one-gap distribution with
$r_g=e^{-Qg}/3=pq^{g-1}$ gives

$$
 \mathsf h\le H(G_1)\le \log3+Qu .
$$

The second inequality is nonnegativity of relative entropy, with
equality only for the distribution $r$. Equality in the first
requires independence, since the conditional entropies given
successively longer pasts decrease to $\mathsf h$. Hence for extreme
laws $c-Qu\le0$, with equality possible only for independent gaps
of law $r$. The alternative $c=0$ gives a strict inequality.

The same bound and uniqueness hold without extremality. We recall
the compactness argument of [3, Appendix A].
Under a common mean bound, stationary laws are sequentially compact
for convergence of finite word probabilities, and every $R_n$
is continuous. Indeed tightness on finite blocks follows by Markov's
inequality, and the entropy of a tail of mass $v$ in one coordinate
with mean bounded by $M$ costs at most
$-v\log v+v(1+\log(M/v))$, by comparison of its conditional law
with a geometric law. This tends to zero uniformly as the cutoff
increases. Apply the chain rule to truncate a fixed block and use
the finite range of the digit observation.

The mean is lower semicontinuous, so $c-Qu$ is upper
semicontinuous under such a bound. Since $c\le1+\log u$,
maximization may be restricted to bounded means. The objective
is affine, because revealing a binary mixture label changes each
$R_n$ by at most $\log2$. Thus the maximizers form a compact
face. Successively maximizing finite word probabilities over this
face selects a single extreme law after all words have been used.
The maximum is consequently nonpositive. If it is zero, one can
first maximize or minimize any one cylinder probability and repeat
the selection. Both extremes must have the independent law above.
Therefore every maximizing law in this case has that law.

### C.2. Passage from a family to a stationary law

Let $M$ be the size of the family in Lemma 7.1.
Pass to any subsequence with $j/k\to x$. Since $M\le\binom kj$
and $k^{-1}\log M\to Q>0$, the binary entropy bound gives
$0<x<1$. Choose a path uniformly, repeat its $j$ complete
gaps periodically and choose a uniform origin among those gaps.
The resulting stationary law $\nu_k$ has mean at most $k/j$.
The final run of doublings is recovered from the gaps and $k$.

For each fixed $n\le j$ the cyclic window estimate is

$$
 j R_n(\nu_k)\ge n\log M-n(n-1)\log3 .
$$

Indeed assign to each position its entropy conditional on earlier
gaps in the original order. These entropies sum to $\log M$.
In a window wholly inside the word, the original root and preceding
gaps determine the observed digits. Conditioning also on the
position and preceding gaps leaves the sum of the assigned
entropies in the window. For a window crossing the join, its
unconditional entropy at fixed position is at least the sum of the
assigned entropies, by reading the selected positions in original
order. Revealing the digits costs at most $n\log3$. There are
$n-1$ such windows and each position occurs $n$ times.

Take a convergent subsequence. Its limit has $u\le1/x$ and
$R_n/n\ge Q/x$ for every fixed $n$. Thus
$0\ge c-Qu\ge Q(1/x-u)\ge0$. Equality forces the independent
geometric law, of mean four, and $x=1/4$. This identifies all
subsequential limits.

### C.3. From gaps to overlapping patterns

For a word containing $h\ge1$ ones, write its runs of zeros as
$z_0,\ldots,z_h$, including the possibly empty end runs.
Anchor an occurrence at its first one. The gap ending there must
exceed $z_0$, the next $h-1$ gaps must equal $z_i+1$
for $1\le i<h$, and the following gap must exceed $z_h$.
These tests involve only a fixed finite block with entries truncated
at $r+1$. At most $h$ anchors near the end can be affected by
cyclic continuation in place of the actual final run. Under the
limiting gap law the probability of the tests is
$p^{h-1}q^{r-h}$. Multiplication by $j/(k-r+1)\to p$
gives the claimed expected frequency. The word of all zeros follows
by subtracting all the other frequencies of length $r$ from one.
This completes the proof of Lemma 7.1.

## References

[1] David Applegate and Jeffrey C. Lagarias.
[*Density bounds for the $3x+1$ problem I. Tree-search method*](https://websites.umich.edu/lagarias/doc/applegateI.pdf).
*Mathematics of Computation* **64** (1995), 411–426.
Citations refer to the authors' manuscript of 15 December 1993.

[2] David Applegate and Jeffrey C. Lagarias.
[*On the distribution of $3x+1$ trees*](https://websites.umich.edu/lagarias/doc/3x%2B1trees.pdf).
*Experimental Mathematics* **4** (1995), 193–209.
Citations refer to the authors' manuscript of 21 July 1995.

[3] Boleslav Bobčík.
*Uniform growth of pruned $3x+1$ trees*. 2026.
[All versions](https://doi.org/10.5281/zenodo.25601108) · [Version 1.1.1](https://doi.org/10.5281/zenodo.25610570) · [Lean sources](https://github.com/bbobcik/math/tree/conjecture-c-v1.1.1/collatz/formal)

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

[7] David Leen.
*Tilted $3$-adic Syracuse laws: absolute continuity,
dimension and the limits of $L^2$*. 2026.
[All versions](https://doi.org/10.5281/zenodo.23268831) · [Version 1](https://doi.org/10.5281/zenodo.23268832)

[8] `u/cassian_mahler`.
[*Buffered primitive-spectrum contraction, tilted 3-adic
Syracuse laws, and unconditional Collatz tree growth*](https://rstation.ai/problems/collatz/papers/422).
rStation, paper 422, version 1, 21 December 2026.

[9] `singletaps`.
[*Collatz inverse trees: Applegate–Lagarias Conjecture
C′ in Lean 4*](https://github.com/singletaps/collatz-inverse-tree-growth/tree/v2.0.0). Version 2.0.0, 20 December 2026,
`cprime/CPrimeStatement.lean`.

## Terminology and notation

| Symbol | Meaning | Reference |
| --- | --- | --- |
| $T,N^{*}_{k}(a)$ | Shortcut map and pruned leaf count at depth $k$ | §1 |
| $W_k(a)$ | Leaf count divided by its mean | §1 |
| $U,\eta$ | Ternary units and uniform probability | §1.1 |
| $f$ | Limiting density relative to $\eta$ | §1.1 |
| $M_k,\mathbb{P}_a$ | Weight of a uniform leaf and its sampling law | §1.3 |
| $w_j^k(a)$ | Number of leaves of weight $j$ | §2 |
| $A_j$ | Sum determined by the first $j$ odd positions | §2.1 |
| $p,q,b_{k,j}$ | Success and failure probabilities and binomial mass | §2.1 |
| $D_{k,j}$ | Joint density of root and weight | §2.2 |
| $E_k$ | Sum of absolute errors over weights | §3 |
| $G_t,S_t$ | Gap and time of the $t$th success | §4 |
| $Z,\mu$ | Random ternary series and its law | §4 |
| $P_i,\Delta_i$ | Cylinder average and next increment | §4 |
| $a_{i,s},X_{i,s},e_{i,s}$ | Parent density, increment and weighted square integral at time $s$ | §4.1 |
| $\kappa,\rho$ | Digit decay exponent and transferred rate $(\kappa-1)/2$ | §4.1 |
| $B$ | Transfer operator on densities | §4.2 |
| $Y_{i,s}$ | Increment with randomized final sign | §5.1 |
| $H_l$ | Maximum over depths and digit prefixes | §5.2 |
| $\mathcal S_i,U_{i,j}$ | Retained times and signed comparison increment | §6.2 |
| $\alpha,\beta,\gamma,L$ | Entropy price, digit range, source entropy and $\log3$ | §A.1 |
| $D(v),d_i$ | Digit bias and its conditional average | §A |
| $R_n,c$ | Residual entropy and its rate per gap | §C |
