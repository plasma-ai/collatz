---
name: theory/models_computation/tao_power_rate/L13847_entropy_weights_on_inverse_words/_proof
desc: |
  Vary the weight of entropy. A positive right
  slope supplies many choices on an initial
  segment. They translate the remaining trits
  and increase entropy on finite cyclic groups.
tags: []
sources: []
created: 2026-12-13T17:28:48Z
updated: 2026-12-13T17:28:48Z
---

# theory/models_computation/tao_power_rate/L13847_entropy_weights_on_inverse_words/_proof

[[theory/models_computation/tao_power_rate/L13847_entropy_weights_on_inverse_words/_index|..]]

***

Use the notation of the statement and binary logarithms.
Write $q=3^r$, $\theta=\log q$. Let $C$ bound the total
duration of a block and $F$ bound the absolute scores.
Use trits from low to high. After the first unit trit
group them in digits of base $q$.

## 1. The two functions of the weight

For an inverse word of $k$ gaps and partial durations
$h_i$ the source is
$$
 2^{h_k}3^{-k}(y-B_k),\qquad
 B_k=\sum_{i=1}^k 3^{i-1}2^{-h_i}\le(3/2)^k-1.               \tag{2}
$$
A change in $y$ by $3q^j u$ preserves all choices and
scores through $j$ blocks. It changes the site there by
$3\cdot2^{h_{rj}}u$. This proves the dependence on
the indicated trits. It also permutes each next segment
of free digits as $u$ runs through their values.

Set $L_0=0$, $G_n(a)=\min_y L_n(y,a)$ and
$U_n(a)=E_y L_n(y,a)$. Concatenating laws, choosing
the continuation according to the actual site reached,
adds the expected scores and the conditional entropies.
In particular $G_n$ is superadditive pointwise. Write
$$
   G(a)=\lim_n G_n(a)/n=\sup_{n\ge1}G_n(a)/n,\qquad
   U(a)=\limsup_n U_n(a)/n .
$$
All normalized scores are nondecreasing and Lipschitz
in $a$ with constant the log of the alphabet size.
Also $G(a)\ge a-F$ by choosing between two permitted
blocks with equal probabilities at every step.

Fix $a$ with $G=G(a)<U(a)$, suppressing $a$ from the
notation unless needed. We show the upper right
derivative of $G$ is zero at every such point.

## 2. Uniform digits improve the score

There are $\epsilon,c>0$ such that for all sufficiently
large $b$, even fixing either first unit trit, uniform
remaining digits give
$$
           \Pr\{L_b<(G+\epsilon)b\}\le 2^{-cb}.               \tag{3}
$$
Choose a fixed $k$ with
$(U_k-F)/(k+1)>G+3\epsilon$. Fix once and for all
a unit trit maximizing the conditional mean of $L_k$.
First take a block reaching this fixed trit, choosing
the block using only the current trit and the first
free digit. Next use an optimizing law
through $k$ blocks using only the digits needed.
Repeat, filling any final remainder arbitrarily.
Given all revealed digits and choices, the free digits
are still uniform by (2). The successive $L_k$ values
have one common independent law with mean at least
$U_k$. Their sum less $F$ per connecting block and
$kF$ for the remainder has exponentially small
probability of falling below $(G+2\epsilon)b$, by
the bounded independent sum inequality.

At each fixed terminal the conditional mean of this
lower estimate is at most $L_b$ by the entropy chain
rule. The estimate is bounded below by $-F(b+k)$.
Thus every terminal in (3) has conditional probability
bounded below of falling below $(G+2\epsilon)b$.
This proves (3), decreasing $c$ as needed.

## 3. Entropy in a family with small scores

Set
$$
 d=\inf_{e>0}\limsup_N N^{-1}\log
            |\{v\bmod 3q^N:3\nmid v,\ L_N(v)\le (G+e)N\}|.
$$
By a diagonal choice take $N\to\infty$ and $V$ uniform
on such sets with $H(V)=dN+o(N)$ and
$L_N(V)\le GN+o(N)$ uniformly. Every family with that
score bound has log size at most $dN+o(N)$ by first
using any fixed $e>0$.

Write $P_i$ for the initial trit and first $i$ digits of
$V$. At each realized $P_i$ let $D_i(P_i)$ be $\theta b$
minus the conditional entropy of the next $b$ digits.
For some $\eta>0$,
$$
 \lim_{b\to\infty}\limsup_N\frac1N
       \sum_{i=0}^{N-b}\Pr\{D_i(P_i)<\eta b\}=0 .             \tag{4}
$$
Indeed for any offset $0\le t<b$ use successive
optimizing laws for a first piece of $t$ blocks,
pieces of $b$ blocks and the remainder. Each uses
only the digits required. Given $P_i$ and all choices
to a boundary $i$, the next $b$ free digits at that
site are a permutation of the next $b$ original digits.
Past choices used only $P_i$ and independent randomness.

Take $\eta=c/4$. If $D_i<\eta b$, the conditional
probability of the bad event in (3) is at most
$(1+\eta b)/(cb)<1/2$ for large $b$. Indeed relative
entropy from uniform bounds below the binary relative
entropy on this event, which is at least its probability
times $cb$ minus one. Thus the mean gain over $G_b$ is
at least $\epsilon b/2$ there since $G_b\le Gb$.
All other gains are nonnegative. The sum of expected
piece values is at most $GN+o(N)$, with end terms
bounded in absolute value by $O_a(b)$. Adding over
offsets bounds the upper limit in (4) at fixed $b$
by $2(G-G_b/b)/\epsilon$. This proves (4).

## 4. Choices at a slightly larger weight

Suppose $G(a+h)\ge G(a)+\lambda h$ for a fixed
$\lambda>0$ and arbitrarily small $h>0$. Choose
$j=\lfloor\alpha N\rfloor$, $Q=N-j$ with fixed
$0<\alpha<1$ so small that
$(C-r)\alpha<\theta(1-\alpha)$. Write $P=P_j$ and
$V=P+3q^j U$ using least representatives. On the support,
$$
         G_j\le L_j(P)\le L_N(V)-G_Q=Gj+o(N).
$$
Hence $H(P)\le dj+o(N)$, so $H(U\mid P)\ge dQ-o(N)$.

Take $h=h_N$ among the indicated increments, tending
to zero sufficiently slowly that at all these prefixes
$$
         L_j(P,a+h)-L_j(P,a)\ge \lambda hj/2 .
$$
This is possible by the uniform bound just proved and
$G_j(a+h)/j\to G(a+h)$ for every fixed increment.
At $P$ draw the optimizing law at $a+h$ independently
of $U$ given $P$. Comparing its value at the two weights
shows its entropy is at least $\lambda j/2$. Its value
at $a$ is at least $Gj-o(N)$ by the upper bound on entropy.

Use this word at the actual terminal and call the site
then reached $Y$ modulo $3q^Q$. Continue optimally at
$a$. By the chain rule $E L_Q(Y)\le GQ+o(N)$.
Since $L_Q\ge G_Q=GQ-o(N)$, Markov's inequality on
the excess gives $L_Q(Y)\le GQ+o(N)$ outside probability
$o(1)$, choosing the tolerance to decrease slowly.
Thus $H(Y)\le dQ+o(N)$ by the definition of $d$ and
the alphabet bound on the exceptional set.

Realize the chosen prefix at the odd lift $P+3q^j e_P$
with $e_P\in\{0,1\}$. Let $Z$ be its source, $z_0$
its low trit and $l$ the duration. Give $R=(P,z_0,l)$.
Write $[\,\cdot\,]_m$ for least residues. Then
$$
 A=[2^l U]_{q^Q},\qquad W=[(Z-z_0)/3-2^l e_P]_{q^Q},
 \qquad Y=z_0+3[A+W]_{q^Q}.
$$
The two summands are independent given $R$, and
$H(A\mid R)=H(U\mid P)$. At given $R$, $W$ recovers
$Z$ since the sources lie in an interval of length at
most $2^{l-rj}<q^Q$ by (2). The ordinary forward path
recovers the chosen word. Giving $z_0,l$ costs
$O(\log N)$ bits. For some fixed $\kappa>0$ we have
$$
 H(W\mid R)\ge\kappa Q,\qquad
 H([A+W]_{q^Q}\mid R)-H(A\mid R)\le o(N).                     \tag{5}
$$

## 5. Addition on a fixed group

For independent $X,Z$ modulo $q^{2b}$ write subscripts
zero and one for their lower and upper $b$ digits.
The entropy gain $H(X+Z)-H(X)$ is nonnegative and
is at least some $c_b>0$ when
$$
 H(X_1\mid X_0)\le\theta b-\eta b/2,\qquad
 H(Z_0)\ge\kappa b/2 .
$$
Indeed zero gain makes all translates of the first law
by the support of the second identical, by strict
concavity. Two support points differ modulo $q^b$.
Since $q$ is a power of three, their difference
generates a subgroup containing all multiples of $q^b$.
Invariance would make the upper half conditionally
uniform. Compactness gives the positive minimum.

Apply this to the next $2b$ digits of $A,W$ given
$R$ and the first $t$ digits of both. The carry is
known. At a uniform $0\le t\le Q-2b$ the conditional
entropy of the first $b$ digits in the $W$ segment,
averaged over histories and positions, is at least
$\kappa b-o(1)$ for fixed $b$ by the chain rule.
Each interior single digit occurs $b$ times, with
total boundary loss $O(b^2)$. Thus the second test
holds with probability at least $\kappa/(3\theta)$
for large $N$.

For $A$ the upper-half deficit given the lower half
is the conditional average of $D_{j+t+b}$ at the
present history. Multiplication by $2^l$ permutes
each prefix, and the extra data from the chosen word
are independent of $U$ given $P$. Failure of the
first test therefore requires conditional probability
at least half of $D_{j+t+b}<\eta b$. By (4), since
$Q/N$ has positive limit, both tests hold together
with probability at least $\kappa/(6\theta)$ for
large fixed $b$ followed by large $N$.

Partition the digits into pieces of length $2b$
with two possibly incomplete ends. In the chain rule
for the sum, conditioning on both pasts only lowers
each term. For $A$ the past of $W$ costs nothing.
Thus the gains add as lower bounds, including the
nonnegative end gains. Average over all $2b$ offsets.
The gain in (5) is at least
$$
                 \frac{Q-2b+1}{2b}\frac{\kappa c_b}{6\theta}.
$$
This contradicts (5), since $b$ is fixed.

## 6. Equality at every weight

We have shown that the upper right derivative of
$G$ vanishes wherever $G<U$. If $G(a_0)<U(a_0)$,
then while $a\ge a_0$ and $G(a)<U(a_0)$ we have
$G(a)<U(a)$ by monotonicity. Lipschitz continuity
and the zero derivative almost everywhere make $G$
constant on this interval. It cannot then reach
$U(a_0)$ by continuity, contrary to $G(a)\ge a-F$.
Thus $G=U$. Since $G_n\le U_n$ the limsup in the
definition of $U$ is a limit. This proves (1).
