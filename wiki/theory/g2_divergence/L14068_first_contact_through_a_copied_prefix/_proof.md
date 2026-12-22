---
name: theory/g2_divergence/L14068_first_contact_through_a_copied_prefix/_proof
desc: |
  Transfer fixed words and exclude witnesses of growing duration
  using input congruences and a relaxed survival estimate.
tags: []
sources: []
created: 2026-12-17T17:52:55Z
updated: 2026-12-17T17:52:55Z
---

# theory/g2_divergence/L14068_first_contact_through_a_copied_prefix/_proof

***

Use the statement's notation and binary logs. Put $h=H_2(\alpha)$
and $\beta=1-\theta/2$.

## One ternary coordinate

For fixed $i$, take $M'$ a positive multiple of $2^i$. Then
$$
 T^i(a+3^B M')=T^i a+3^{J_i(a)+B} M'/2^i.
$$
An inverse word with $q$ odd letters tests one target residue
modulo $3^q$ by successive use of $y\mapsto2y$ and
$y\mapsto(2y-1)/3$. Its legality thus requires a single class
of $M'$ modulo $3^{(q-J_i(a)-B)_+}$ or is impossible.
The resulting source is affine, so being positive and smaller
is eventually constant on that class. Let $U_i$ be the union
of the passing classes in the ternary integers with uniform
probability $\mu$. By finite-list exhaustion in the
[[theory/models_computation/tao_power_rate/L14035_meetings_at_positive_odd_count_differences/_proof|proof of L14035]],
$\mu(U_i)=e_{i,B}(a)$ since multiplication by $2^i$ preserves
the measure. Restricting $M'$ to multiples of $2^{i+1}$ keeps
each class and fixes the next parity. Continuing a meeting by
one step gives $U_i\subseteq U_{i+1}$. Thus $U=\bigcup_i U_i$
has measure $E_B(a)$.

Eventually $a<2^k$, so $0<x<2^n$. By
[[theory/models_computation/tao_power_rate/L14066_input_residues_of_biased_parity_words/_index|L14066]]
the conditioning costs a factor tending to $3^B$.
We may discard $x<2^{n/2}$ at vanishing cost. The free trits
of $M=(x-a)/3^B$ tend to uniform at each fixed precision.
Any fixed finite list of tests therefore transfers at fixed
dates, including intersections with fixed trit classes.
This gives both lower bounds in (1) by exhaustion.

## Allowing a small height loss

For each $0<\delta<1/2$ there are $\gamma,\sigma>0$ such
that at most $2^{(h-\sigma)n}$ integers $2^{n/3}\le w<2^n$
satisfy
$$
 T^l w\ge2^{-\gamma n}w\qquad
          (0\le l\le n+\lfloor\delta n\rfloor)                 \tag{3}
$$
for all large $n$. Otherwise take $\gamma,\sigma\downarrow0$
along violations with $n\to\infty$, and sample uniformly
from the respective sets. Every log size change from $w$
equals the log gain up to $o(1)$ since the total correction
is $O(n2^{-(1/3-\gamma)n})$. Hence $J_n\ge\alpha n-o(n)$.
By parity coding the first $n$ bits have entropy at least
$hn-o(n)$. Their cross entropy against product bias $\alpha$
is $hn+(\mathbb E J_n-\alpha n)\log((1-\alpha)/\alpha)$,
at most $hn+o(n)$. Relative entropy is $o(n)$, implying
$J_n=\alpha n+o_{\Pr}(n)$ by the binomial tail and data
processing to the deviation event. By
[[theory/models_computation/tao_power_rate/L13841_entropy_of_future_parities/_index|L13841 (2)]]
with base zero and step one, the next $\lfloor\delta n\rfloor$
steps have $\delta n/2+o_{\Pr}(n)$ odd departures. The total
log gain is $-\beta\delta n+o_{\Pr}(n)$, impossible.

## Fixed and moving deadlines

Take $r=i$ fixed or $r=k$. Write $V=U_i$ or $V=U$ respectively.
We need only treat $\mu(V)<1$. Then $G_l(a)>1$ for $1\le l\le r$.
Indeed a gain below one makes the lifted endpoint itself a
smaller source eventually on the whole progression, and equality
is impossible. In the moving case this holds at every positive
date. A cycle lap has gain strictly below one by its positive
additive correction, so $a$ then escapes. In both cases
$F_r(a)$ is bounded, in the moving case by the simple-path
estimate of [[theory/g2_divergence/L14065_copied_cuts_before_shorter_arrivals/_proof|L14065]].
We have $T^r x\ge x$.

Given contact at $r$, take the last site $w<x$ on the incoming
path before $T^r x$. Write $t$ for its remaining duration,
$d=t-r$, $b=J_t(w)-J_r(a)$ and $\lambda=2^d3^{-b}$.
Then $w\ge(2x-1)/3$ and the following states are at least $x$.
For $t\le2n$ the product of the odd corrections gives
$$
 1/2\le\lambda=F_t(w)/F_r(x)\le1+O(n/x),
 \qquad F_r(x)=x-a+F_r(a).
$$
If $d\le0$ then $b\le0$ and the denominator of $\lambda$
divides $2^r$. If $d>0$ and $b\le B$ it divides $3^B$.
Thus for $b\le B$ we have $\lambda\le1$ eventually by
$\kappa<1/2$. The increment $\lambda(x-a)$ is then integral
and divisible by $2^t$. Translating back gives
$p=w-\lambda(x-a)$ with $T^t p=T^r a$. This gives $p>0$
because nonpositive integers stay nonpositive. On replacing
$M$ by any positive multiple $M'$ of $2^r$ the source
$p+\lambda3^B M'$ is eventually smaller since $\lambda<1$
or $\lambda=1$ and $p<a$. This would give $\mu(U_r)=1$.

Hence $b>B$ and $d>0$. For $d\le D$ fixed above, $b$ is bounded
and $\lambda<1$ eventually by finiteness. The witnessing word
at that $r$ therefore gives a passing class modulo $3^{b-B}$
containing $M$, by the affine slope. Even as $r$ varies only
finitely many different classes arise. Their union lies in $V$,
so this part costs at most $\mu(V)+o(1)$.

## Growing durations

For $D<d\le\delta_0 n$, cut at time $l$ immediately after
the first $b-B$ odd departures of $w$. With $s=d-l$,
$Q=2^s3^{-B}$, put $p=T^l w-2^sM$. This translation is
divisible by $2^{r+s}$ since $r+s=t-l\ge0$ and $2^r\mid M$.
The remaining odd count is $J_r(a)+B$. Thus
$$
 T^{r+s}p=T^r a,\qquad F_{r+s}(p)=Q F_r(a),\qquad
                   0<p\le Q F_r(a).
$$
Writing $v=\log Q$, we have $v\ge-O(1)$, and the first $l$
visitor bits have log gain $v-\log\lambda$. With
$\chi=-\log(1-\alpha)-h>0$, their number is
$O(2^{hl-\chi v})$ by product probabilities. Each word and
$p$ give one class of $M$ modulo $3^{b-B}$ since the word
fixes $T^l w$ modulo that power and $2$ is a ternary unit.
With the initial trits included, the number of covering
residues for $x$ modulo $3^b$ at this $d,b$ is at most
$$
 O(2^{hd})\sum_{v\ge-O(1)} 2^{-(h+\chi-1)v}=O(2^{hd}).
$$
Here $l=d-v-B\theta$, the sum has unit spacing and $h+\chi>1$.
There are boundedly many $b$ with $\theta b=d+O(1)$.

Use L14066 with set exponent $(1+h)/2$ and $m\ge n/2$.
As in the [[theory/g2_divergence/L14067_unrestricted_visitors_on_least_binary_representatives/_proof|proof of L14067]],
the cost before conditioning on trits is $O(2^{-c d})$ per
$d$ for all sufficiently large $d\le\delta_0 n$ with some
fixed $c>0$ and $0<\delta_0<1/2$. Indeed failure of this
uniform bound for arbitrary sets at that exponent would give
a sequence with $d\to\infty$, $d/n\to0$ and cost $2^{-o(d)}$.
Thus only the onset for our sets need depend on $a,B$ and
the fixed $i$. Sum and let $D$ grow after the limit.

For $d>\delta_0 n$, extend the visit through date $n$ on the
sampled path. From $T^r x$ the remaining copied steps keep
the height at least $2^{-k}x$, then the appended gain stays
at least one. Thus $w$ satisfies (3) with $\delta=\delta_0$
if $\kappa<\gamma$. To count assigned dates for each $w$,
use L13841 at
$$
 T^k x=T^k a+3^{J_k(a)}(x-a)/2^k
$$
before trit conditioning. The quotient is in $[0,2^m)$,
and the $m$ appended bits have relative entropy $O_C(\log m)$
from product bias by the ballot bounds in L14065.
The height parameter is $D_m=m+\theta J_k(a)$, between $m$
and $\theta n$, and $T^k a/(3^{J_k(a)}2^m)=F_k(a)/2^n=o(1)$
since $F_k(a)\le a+2^k$ by the affine formula.
Hence at $\lfloor D_m/\beta\rfloor$ steps after $T^n x$
the log height is $o_{\Pr}(n)$. Retain only samples dropping
below $2^{n/2}$ by that date. From the first assigned endpoint
for $w$ this gives a drop within $O(n)$ steps, excluding all
assignments beyond the drop by the last-smaller-site condition.
Each date fixes $x$ uniquely since its first $r$ bits are fixed.

For the unpinned walk also truncate the final log gain at
$C'\sqrt m$ as in L14067, at cost $O(1/C')$ before trit
conditioning. On either retained law each word has probability
at most $2^{-hm+o(n)}$ by the ballot bounds and product weights.
Thus (3) bounds the remaining cost by
$2^{hk-\sigma n+o(n)}=o(1)$ if $\kappa<\sigma/(2h)$.
Let $C'$ and $D$ tend to infinity. This proves (1).

## The whole record

On any fixed trit class, the finite-list lower bounds for
$A_i$ and $A_k$ are exact limits by summing over the partition
and using (1). In particular the absence atom has its claimed
limit. At a fixed date $i$, testing through any specified word
in the order uses just a finite list. Excluding all earlier
dates costs the intersection with $A_{i-1}$, empty for $i=0$.
For $i>0$ the intersection converges to the corresponding
ternary measure since the specified finite tests are eventually
trit classes and the joint limit at $i-1$ holds on each class.
Differencing gives every finite record atom. These and absence
exhaust the limiting probability, giving total variation
convergence on the countable space. This works along every
admissible sequence of lengths and pins.

## Contacts only after the cut

Use the hypotheses and reductions of L14067, with its letters
$d=t-n$, $K=k+d$, $b=J_t(w)-J_n(x)$ and $\lambda=2^d3^{-b}$.
After discards of arbitrarily small probability only $b>B$
and $0<d\le D$ remain. In particular $\lambda<1$ eventually.
By (2) of that proof cutting after $b-B$ odd departures at
time $l$ gives
$$
 T^l w=p+2^sM,\qquad s=d-l,\qquad
 F_{k+s}(p)/(2^s3^{-B})=F_k(a)+O(1/G_k(a)).
$$
Only finitely many tuples occur, and every recurring one has
$p$ escaping with $F(p)/F(a)=2^s3^{-B}$. Ignore nonrecurring
tuples. Write $p=2^u p_0$ with $p_0$ odd. Then
$F(p_0)/F(a)=2^{s-u}3^{-B}>1$ by minimality and $B>0$.
So $s-u>0$ and one may continue through $u$ actual halvings.
Replace $(p,s,l)$ by $(p_0,s-u,l+u)$.

If this odd $p$ meets $a$, choose a fixed meeting. The identity
$F(T^i y)=G_i(y)F(y)$ and unique factorization force it to be
$$
 T^{r+s}p=T^r a,\qquad J_{r+s}(p)=J_r(a)+B.
$$
For $k\ge r$ write $M=2^r v$. Translating by $2^{r+s}v$
gives $T^{r+s}(p+2^sM)=T^r x$. Thus the same visitor already
gives $A_k$. The finitely many meetings here are independent
of the sampled continuation.

For each remaining $p$ put $Q=2^s3^{-B}$, unique for this $p$.
Reverse the $l$ steps from $p+2^sM$ until the first
$Q2^i3^{-j}<1$ with $j$ odd branches in $i$ steps. Such a
crossing occurs since the final ratio is $\lambda<1$.
Each stopped word costs one class of $M$ modulo $3^j$.
Combining all tuples for this odd source, the distinct stopped
words form a finite prefix-free family. Their limiting cost
is at most
$$
 \sum 3^{-j}\le Q^{-2}\sum 3^j4^{-i}\le Q^{-2}
$$
by the product law with odd probability $3/4$.
Sum over outside odd sources and then remove the discards as
in L14067. The series converges since $F(p)\ge p$. This proves (2).
