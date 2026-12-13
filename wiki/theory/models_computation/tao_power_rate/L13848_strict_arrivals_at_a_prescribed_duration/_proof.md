---
name: theory/models_computation/tao_power_rate/L13848_strict_arrivals_at_a_prescribed_duration/_proof
desc: |
  Read more trits than the number of inverse
  gaps. This gives a biased law equivalent to
  Haar measure on units. Transfer the large
  lists to all terminals and adjust both ends
  for strictness and duration.
tags: []
sources: []
created: 2026-12-13T17:30:43Z
updated: 2026-12-13T17:30:43Z
---

# theory/models_computation/tao_power_rate/L13848_strict_arrivals_at_a_prescribed_duration/_proof

[[theory/models_computation/tao_power_rate/L13848_strict_arrivals_at_a_prescribed_duration/_index|..]]

***

Use the notation of the statement.

## 1. A count and an inverse formula

In inverse order use positive gaps $a_i$, cumulative
durations $h_i$ and offsets
$$
       B_j=\sum_{i=1}^j 3^{i-1}2^{-h_i},\qquad
       x_j=2^{h_j}3^{-j}(y-B_j).
$$
Admission through $j$ gaps is exactly the trit test
$y\equiv B_j\bmod 3^j$. Indeed the first trit makes
$(2^{a_1}y-1)/3$ integral, hence positive and odd.
Cancel and continue. Thus $x_j$ is the actual source
through these gaps. Its unit test uses one more trit.
Increasing the final inverse gap by two takes $x_j$
to $4x_j+1$, a unit if $3\mid x_j$.

Ignoring strictness and the unit test on the source,
each composition of $h$ into $n$ positive parts occurs
at one unit class modulo $3^n$. Different words
at a given target have different sources by the
forward map. The mean count on unit classes is
$\binom{h-1}{n-1}/(2\cdot3^{n-1})$. Stirling's formula
gives the upper bound in (1).

## 2. Entropy at extra trits

Fix $s_*<t<s$ and let the gaps be independent with
probabilities $p(1-p)^{a-1}$ for $a\ge1$, $p=1/t$.
The series $B_\infty$ converges in $\mathbb Z_3$.
We show its law is equivalent to Haar measure on units.

Choose $\delta>0$ with
$(1+\delta)\theta p<H_2(p)$. Condition on
$h_m=u=tm+O(m^{2/3})$, using absolute deviation at
most $m^{2/3}$. The reversed gap list gives a uniform
parity word of duration $u$ with $m$ ones and first
bit one. Indeed each composition has the same mass.
Its relative entropy from product bias $p$ is $o(u)$
by Stirling. Realize it on
$X=3^d V$ with $d=\lfloor\delta m\rfloor$ and
$0\le V<2^u$. The choice is unique since changing a
start by $2^i$ preserves its first $i$ bits of parity
and toggles the next by the odd multiplier in the
affine formula.

Write $Y=T^u X=3^m2^{-u}X+B_m$. Thus
$Y<3\cdot3^{m+d}$ by $B_m\le(3/2)^m-1$, and
$Y\equiv B_m\bmod3^{m+d}$. Apply
[[theory/models_computation/tao_power_rate/L13840_binary_windows_of_a_shortcut_endpoint/_index|L13840 (1)]] with progression step $3^d$, multiplier
one and a single window starting at zero of length
$3u$, which covers this range for large $m$.
The height there is $p u\theta+\theta d$ and the
entropy allowance is $u H_2(p)$. Thus the reading
has entropy $\theta(m+d)+o(m)$. Reduction to $m+d$
trits loses at most $\log 3$ bits. The estimate is
uniform over the indicated totals by subsequences.
Other totals have probability $o(1)$ by the finite
variance of the gaps. We conclude that
$$
         H(B_m\bmod 3^{m+d}\mid h_m)
                   =\theta(m+d)-o(m).                         \tag{4}
$$

## 3. From entropy to equivalence of measures

Number trits from one. Write $I_j(m)$ for the mean
of $3\sum_b(p_b-1/3)^2$ where $p_b$ is the conditional
law of trit $j$ of $B_m$ given the lower trits and
$h_m$. By the chain rule and Pinsker's inequality
the sum of $I_j(m)$ for $j\le m+d$ is $o(m)$.
Write $F_j=I_j(j)$. Revealing the first gap gives
$F_{j+1}\le F_j$ since the remaining trits undergo
a permutation on each prefix. For $m<j$ one also has
$$
                     F_j\le I_j(m)F_{j-m}/2 .                 \tag{5}
$$
Indeed split $B_j=B_m+3^m2^{-h_m}B'_{j-m}$ with
independent pieces. Give the two totals and both
sets of lower trits through positions $j-1$ and
$j-m-1$, respectively. This refines the original
conditioning and fixes the carry. The two next
trits are independent given the separate information
and add modulo three up to unit multiplication
and translation. The statistic is twice the squared
modulus of the first nonconstant Fourier coefficient
on three points. These moduli multiply and convexity
allows the extra information to be forgotten.

Choose an integer $L$ with $\delta L>2$. Put $m=Lv$
and average (5) over $(L+1)v<j\le(L+2)v$. Monotonicity
and (4) give
$F_{(L+2)v}\le o(1)F_v$. Hence $F_j=O_A(j^{-A})$
for each fixed $A>0$, by iterating with integer parts
once the factor is below $(L+3)^{-A}$.

The laws with the first $j$ trits from $B_\infty$
and the rest uniform differ in total variation from
their predecessors by $O(\sqrt{F_j})$, by forgetting
the total and applying Cauchy–Schwarz. These differences
are summable. Thus the law has a Haar density. Its
positive set $E$, modulo null sets, satisfies
$$
                 E=\bigcup_{a\ge1}2^{-a}(1+3E)
$$
by the first gap recursion. In particular $E/2\subset E$
and equality holds modulo null sets by Haar preservation.
Two generates the unit group at each trit depth, since
$v_3(4^{3^i}-1)=i+1$ by successive cubing. The indicator
of $E$ has the same mean on every unit cylinder at
each given depth, so it is constant almost everywhere
on units by convergence of conditional expectations.
The constant is one since the law is a probability.

## 4. Many choices at most terminals

Put $e=g(t)-\theta>0$ and take $0<\epsilon<e/4$.
For large $r$ all but a fraction tending to zero of
the unit classes modulo $3^{r+1}$ have at least
$$
                K=\lfloor2^{(e-\epsilon)r}\rfloor
$$
unit-source words of $r$ gaps and duration within
$\epsilon r$ of $tr$. Indeed project a failing class
to its first $r$ trits. At any such projection there
are at most $2K$ unrestricted words of duration within
$\epsilon' r$ of $tr$, for sufficiently small fixed
$\epsilon'>0$ and large $r$. To see this choose one
failing lift. Each word works there and the adjustment
in Section 1 is at most two-to-one.

If the failing fraction stayed positive on a subsequence,
the projected classes would have Haar mass bounded
below. By equivalence their mass under $B_\infty$
would be bounded below as well. But the first $r$
gaps have duration within $\epsilon' r$ of $tr$
outside vanishing probability. Each such word has
probability at most $2^{-r(g(t)-O_t(\epsilon'))}$.
Multiplying by $2K3^r$ contradicts the lower bound
for sufficiently small $\epsilon'$. The conclusion
holds also given either first unit trit.

## 5. Transfer to every terminal

At each successful class retain $K$ indicated words.
At every class add two words reaching the respective
unit trits, each with duration at most $6r$. Indeed
at one inverse gap either next unit trit is possible
using the first six powers of two modulo nine. Score
a retained word zero and every other permitted word
$-Pr$ with $P=4/\epsilon$. A word in both lists is
retained and counted only once. The alphabet is finite.

Choose $r$ large so the failing fraction conditional on
either unit trit is at most $\eta$ with
$\eta(P+e+1)<\epsilon$. At a uniform terminal use a
uniform retained word on success and one available
connector on failure. The unused digits stay uniform
by the permutation in
[[theory/models_computation/tao_power_rate/L13847_entropy_weights_on_inverse_words/_proof|L13847 Section 1]]. Thus the expected score plus
conditional entropy per block is at least
$(1-\eta)\log K-\eta Pr$. By
[[theory/models_computation/tao_power_rate/L13847_entropy_weights_on_inverse_words/_index|L13847 (1)]] at weight one the sum of two to the
power of the total score through $m$ blocks, at
**each** unit, is at least
$$
             2^{m((1-\eta)\log K-\eta Pr-o(1))}
$$
as $m\to\infty$ with $r$ fixed. The contribution from
more than $\epsilon m$ penalties is at most
$(K+2)^m 2^{-4mr}$. Since each weight is at most one,
at least $2^{mr(e-3\epsilon)}$ paths remain for large
$r$ and then large $m$. Each has total duration
$tmr+O_t(\epsilon mr)$. At every partial length
$j\le mr$ the duration is at least
$tj-O_t(\epsilon mr+r)$ by discarding penalized blocks
and an incomplete block.

## 6. Exact duration and strict arrival

Take a first inverse gap $(s-t)n/3+O(1)$ reaching a
unit. Continue with $m=\lfloor(n-3)/r\rfloor$ blocks
as in Section 5. Use a further $n-3-mr<r$ gaps to units
at cost at most six each. The remaining two gaps must
sum to some $D\gg_{s,t} n$, for sufficiently small
$\epsilon$ depending on $s,t$. From the current unit
$z$ use gaps $D-i,i$ with $1\le i\le18$ satisfying
$$
                2^i\equiv 2^D z-12\bmod27 .
$$
This is possible by the order of two modulo 27.
The source $(2^D z-2^i-3)/9$ is integral and one
modulo three. Reduction modulo three first gives
integrality of the intermediate site. Both are
positive and odd.

We have $(127/128)s_*>\theta$. Indeed $3^{80}<2^{127}$
and $8^8<5^5 3^8$ give $\theta<127/80$ and $g(8/5)<\theta$.
By the first gap and the partial duration bounds, taking
$\epsilon$ sufficiently small and $n$ large gives
$$
             (127/128)h_j-\theta j\gg_{s,t} n
                              \qquad(1\le j\le n).
$$
This includes the bounded number of remaining gaps
since $r$ is fixed. Hence $B_j$ is exponentially small.
The site $x_j$ in Section 1 exceeds $2^{h_j/128}y$
at every odd inverse step. The intervening even sites
meet the strict inequality by halving. All these paths
have the exact requested length and duration. Taking
$\epsilon$ down to zero and then $t$ up to $s$ proves
the lower bound in (1).

## 7. The two duration bounds

Equation (1) gives the upper bound of (2), including
strict arrivals. For $1<u<s_*$ there are only
$\binom{\lfloor un\rfloor}{n}=2^{g(u)n+o(n)}$ words
of duration at most $un$ by summing compositions.
Even without the final unit test these cannot cover
the $2\cdot3^{n-1}$ unit classes modulo $3^n$.
This proves (2).

For (3) choose a shortest word of length $n$ into one
with source $x$ allowed to be any positive odd integer.
Every prefix from $x$ is shortest at its own endpoint
since a shorter competitor could continue on the
unchanged suffix. Thus $L(x)>n$. Section 1 and (2)
give $\log x\le(s_*-\theta)n+o(n)$. Applying the
hypothesized bound to this visitor and letting $n$
increase proves (3).
