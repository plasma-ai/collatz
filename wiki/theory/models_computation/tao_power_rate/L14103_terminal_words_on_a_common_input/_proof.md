---
name: theory/models_computation/tao_power_rate/L14103_terminal_words_on_a_common_input/_proof
desc: |
  Smooth each row by a short translation. Control low
  frequencies by averaging slopes and high frequencies
  by looking back through the last valuation block.
  Count earlier equal words to bound the distance below.
tags: []
sources: []
created: 2026-12-19T01:12:31Z
updated: 2026-12-19T01:12:31Z
---

# theory/models_computation/tao_power_rate/L14103_terminal_words_on_a_common_input/_proof

[[theory/models_computation/tao_power_rate/L14103_terminal_words_on_a_common_input/_index|..]]

***

Use the [[theory/models_computation/tao_power_rate/L14103_terminal_words_on_a_common_input/_index|statement]]
and binary logs. We use the fair pair bounds in
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744(b1)]]
and the proof of
[[theory/models_computation/tao_power_rate/L14102_affine_correlations_of_one_parity_bit/_proof|L14102]].
All fresh bits can be extended independently past the
required precision. This changes no observed residue.

## 1. Smoothing and the adjusted gap

We treat the mixture under (3) and the consecutive list with
bounded $r$. In either case $P=O(\sqrt B)$. Indeed, for (3)
divide $[0,B]$ into $O(\sqrt B)$ bins of width $\sqrt B$.
The sum there dominates a positive constant times the sum
of squares of the bin masses, so even $P=o(\sqrt B)$.
For the consecutive list the sum without the factor $P$
is $O(\sqrt B/K)$ by summing in the difference, so (3)
holds if $r\to0$.

Fix $0<\eta<1/10$ and put
$$
 s=\lfloor(\log B)/8\rfloor,\quad v=B-s,\quad
 W=\lfloor 2^{\eta s}\rfloor,\quad
 m=\min(l,\lfloor\eta s/100\rfloor).
$$
In the empirical measure, replace each row by the law
obtained on adding a uniform integer in $[0,W)$ at date
$v$, then taking the last $s$ steps. Denote the resulting
measure given $U$ by $\nu'_U$. Each state has fresh fair
bits at date $v$. By the translated merger bound of
L13744(b1), the probability of failing to agree with the
original state after the last $s$ steps is at most
$O(\sqrt{\eta+1/s})$. Agreement suffices at every $l$, so
$$
 \mathbb E\|\nu'_U-\nu_U\|_{\rm TV}\ll\sqrt{\eta+1/s}.       \tag{4}
$$
Here $\nu_U$ also denotes the original measure in the
mixture case. We use (4) only for total variation.

Draw two rows independently from the weights, using
independent shifts even for the same row. Let $X,Y$ be
the paths and $i,j$ their initial exponents. The identity
$$
 1+P\,\mathbb E\|\nu'_U-m_P\|_2^2
   =P\Pr(X_B=Y_B\bmod P)                                  \tag{5}
$$
uses counting measure in the squared norm. To bound its
right side fix the rows and, except where averaged,
the shifts. At date $u$ let $J_u(X)$ count odd departures
strictly before $u$ on the actual path, and put
$$
 D_u=j-i+J_u(Y)-J_u(X),\qquad Y_u=3^{D_u}X_u+I_u .
$$
The first $u$ low bits of $U$ determine $D_u,I_u$.
At $v$ include each shift before the next departure.
The shifts change the intercept but preserve $D_v$.
All denominators are odd. Adding $2^u z$ to the input
adds $3^{i+J_u(X)}z$ to $X_u$, so its remaining bits
are uniform. The increment of $D$ is zero if $I_u$ is
even and a fresh fair sign otherwise.

Write $E_u$ for avoidance of zero by $D$ through $u$.
The one-sided maximal inequality of Azuma gives
$$
 \Pr(E_B^c)\le\exp(-(i-j)^2/(2B))                          \tag{6}
$$
conditional on the initial rows and shifts. The bound
includes the case $i=j$. On $E_u$ at dates through $v$,
use L14102 (10) on the unshifted paths. More precisely,
for a block of length $B^\xi\le L\le B$ ending by $v$,
the conditional probability at entry of ending at any
given gap and avoiding zero through the block is
$$
 O_{\alpha,\xi}((B^\xi/L)^\alpha),\qquad
 0<\alpha<1/2,\quad 0<\xi<1.                              \tag{7}
$$
At entry orient the slope with nonnegative exponent.
The other row then has an integer intercept, since the
two affine formulas have the same binary denominator and
integer values. For $0<|D|\le2B$, the order calculation
in L14102 gives $v_2(3^D-1)\le 2+\log |D|$. Thus the
replacement in its (8) cannot occur on a path avoiding
zero, and the auxiliary terminal atom bounds this
subprobability. For $L$ comparable to $B$ the bound is
$O_\epsilon(B^{-1/2+\epsilon})$ for every fixed
$\epsilon>0$.

## 2. Frequencies through resolution m

Given the indices, shifts and low $B$ bits, let $C_b$
be $2^b$ times the conditional probability that the
terminal rows agree modulo $2^b$. We show
$$
 \mathbb E[1_{E_v}C_m]=\Pr(E_v)+o(1).                     \tag{8}
$$
Condition first only on the rows and the prefix through
date $v$ before the shifts. For each odd $a$ and
$1\le b\le m$, averaging a character over one shift gives
$$
 g(x)=W^{-1}\sum_{h=0}^{W-1}
             \exp(2\pi\mathrm i a T^s(x+h)/2^b).
$$
On the period $Q=2^{s+b}$ it has only odd frequencies,
since adding $Q/2$ negates it. Use Fourier coefficients
normalized by $1/Q$. Their squared sum beyond $Q/\sqrt W$
in centered absolute value is $O(1/W)$, by Parseval and
the geometric sum for the shift average. The conditional
correlation is the uniform average of
$g(x)\overline{g(3^d x+c)}$ with $d=D_v$ and the
pre-shift intercept $c$. As in L14102 section 1, its
modulus is at most
$$
 O(W^{-1/2})+
 \left(\sum_{\substack{|k|\le Q/\sqrt W\\ k\ {\rm odd}}}
                 |\widehat g(3^d k)|^2\right)^{1/2}.
$$
Indeed retain the low frequencies $k$ in the second factor
and use Cauchy. Negative powers use modular inverses.
For each such $k$ the $Q/4$ residues of $d$ give distinct
images. The mean of the sum inside the root over those
residues is $O(W^{-1/2})$, so it exceeds $W^{-1/4}$ on
at most an $O(W^{-1/4})$ fraction.

Use the last $L=Q^2$ steps before the shift. Here $L$
lies between fixed positive powers of $B$ and is $o(B)$.
From any entry history the gap moves by at most $Q\log B$
at the end outside probability $2\exp(-(\log B)^2/2)$.
In this interval there are $O((\log B)QW^{-1/4})$
exceptional levels. By (7) each costs at most
$O_\eta(Q^{-1}W^{1/32})$ on $E_v$, since one may choose
$1-2\alpha,\xi$ sufficiently small after fixing $\eta$.
Hence the expected absolute conditional correlation
restricted to $E_v$ is
$$
 O_\eta(W^{-1/8}+(\log B)W^{-7/32}+\exp(-(\log B)^2/2)).
$$
Sum over fewer than $2^m\ll W^{1/100}$ nonconstant
characters. The constant gives $\Pr(E_v)$, proving (8).

## 3. Higher frequencies

We claim
$$
 \mathbb E[1_{E_B}(C_l-C_m)_+]=o(1).                       \tag{9}
$$
The positive part here is taken on conditional means.
Fix the shifts again. Suppose $m<l$, as otherwise (9)
is immediate. On $E_B$ put $q=v_2(3^{D_B}-1)$. Since
$X_B$ has fresh uniform bits, solving the congruence gives
$C_b=2^H[2^H\mid I_B]$ with $H=\min(b,q)$. Thus $q\le m$
gives no difference. We need only $m<q\le2+\log(2B)$.

Fix a candidate $q$ in this range and set $H=\min(l,q)$.
At date $B-\max(q,s)$ the gap must be within $\max(q,s)$
of a multiple of $2^{q-2}$ by the order of three.
Inside distance $\sqrt B\log B$ of $j-i$ this gives
$O((\log B)^2(1+\sqrt B\,2^{-q}))$ levels. By (7) on
the full prefix and Azuma for the tail, this necessary
event together with avoidance up to that date costs
$$
             O_\epsilon(B^\epsilon(2^{-q}+B^{-1/2}))       \tag{10}
$$
for arbitrarily small fixed $\epsilon>0$.

Now expose through date $B-q$, including the shift if
$q\le s$. The event in (10) is already known. The
conditional probability that the final valuation is $q$
and $2^H\mid I_B$ is at most
$$
                    O((q+1)^4 2^{-H/2}).                  \tag{11}
$$
Here is the calculation extending (12) of L14102.
Write $a,b$ for the two odd counts in the last $q$ steps,
and expand
$$
 2^q X_B=3^a X_{B-q}+P_1+C'_1,\qquad
 2^q Y_B=3^b Y_{B-q}+P_2+C'_2 .
$$
For a parity word with ones at $t_1<\cdots<t_a$ numbered
from zero, its additive numerator is
$P_1=\sum_{j=1}^a 2^{t_j}3^{a-j}$, and similarly for $P_2$.
If the shift $h_i$ is strictly inside the block, its term
is $C'_i=2^{q-s}3^{b_i}h_i$ with $b_i$ the count in the
last $s$ steps of that row. Otherwise $C'_i=0$.
Each marginal word is fair even with fixed shifts, by
the odd slope on each fresh bit. Thus
$\mathbb E(P_i/2^q)=q/4$, since the fair multiplier has
mean one and the mean added term is $1/4$ per step.
Either numerator exceeding $2^{q+H/2}$ costs
$O(q2^{-H/2})$ by Markov.

Enumerate $a,b$ and both suffix counts, at most
$(q+1)^4$ choices, without conditioning on them.
Put $d=D_{B-q}+b-a$. Then
$$
 2^q I_B=3^b I_{B-q}+P_2-P_1+C'_2-C'_1
                         -(3^d-1)(P_1+C'_1).
$$
At valuation $q$, integrality at two fixes $P_2-P_1$
modulo $2^q$. The size bound leaves $O(2^{H/2})$ choices.
For each difference the condition $2^H\mid I_B$ fixes
$P_1+C'_1$ modulo $2^H$, since $(3^d-1)/2^q$ is odd
at two. The first expansion then fixes $X_{B-q}$
modulo $2^H$. Each prescribed residue costs $2^{-H}$
before imposing the counts. This proves (11).

Multiply (10) by (11) and $2^H$, then sum over $q$.
The result is
$$
 O_\epsilon\left((\log B)^5 B^\epsilon
        (2^{-m/2}+B^{-1/2}2^{l/2})\right)=o(1)
$$
since $m=\eta(\log B)/800+O(1)$ here, $P=O(\sqrt B)$
and we can take $0<\epsilon<\eta/1600$. This proves (9).

## 4. From collisions to total variation

By (8), (9) and $E_B\subseteq E_v$,
$$
 \mathbb E C_l\le P\Pr(E_B^c)+\mathbb E[1_{E_v}C_m]+o(1)
             \le 1+P\Pr(E_B^c)+o(1).                       \tag{12}
$$
This charges paths hitting zero only once. Even if $m<l$,
$2^m$ can be comparable to $P$. Under (3) the first term
on the right of the first inequality tends to zero by (6).
By (5) and Cauchy the expected distance of the smoothed
measure tends to zero. Now (4) and $\eta\downarrow0$
give the weighted assertion.

For the consecutive list let $g=|i-j|$. For the original
rows call equality in both adjusted exponent and state
a merger. A merger persists at all subsequent dates.
We use two consequences of L14102 section 5, for initial
intercept zero. If $g/\sqrt B\to x>0$, the probability of
merger by $B-s$ and that of reaching gap at most $B^{1/4}$
in absolute value by then both tend to
$\operatorname{erfc}(x)$. Indeed the second probability
is the reflection estimate there. At the first such visit
by $B-B^{3/4}$, the intercept quantity $G$ in its (13) is
at most $B^5$ outside mass $o(1)$ by the uniform expectation
bound and a union bound. Run $O(\log B)$ steps to make
the conditional mean of $G$ bounded. The gap is still
$O(B^{1/4})$, so (13) gives merger by $B-s$ except on
mass $o(1)$. Late first visits cost $o(1)$ by continuity
of the reflection limit. For $g=o(\sqrt B)$ merger itself
has probability tending to one by (13).

A zero even after the shifts requires the visit just
considered by date $v$, since $s<B^{1/4}$ and the shifts
preserve the gap. Thus for $r\to a\in(0,\infty)$,
$$
 \limsup P\Pr(E_B^c)\le
       2a\int_0^\infty\operatorname{erfc}(x)\,dx
       =2a/\sqrt\pi .
$$
Indeed $g=0$ costs $P/K=o(1)$ and $g>0$ has weight
$2(K-g)/K^2$. The limit for every converging sequence
of scaled positive gaps gives uniformity on compact
subintervals of $(0,\infty)$ by subsequences. Use (6)
for domination of the Riemann sums.

Take an independent uniform symbol $w$, $Z=P\nu'_U(w)$
and $d'=\mathbb E(1-Z)_+$. This is the expected smoothed
distance. We have $\mathbb E Z=1$ and
$\mathbb E(Z-1)^2\le 2a/\sqrt\pi+o(1)$ by (5) and (12).
For $d'>0$ put $u=\Pr(Z\le1)$. Then $d'\le u<1$ and
Cauchy on the two parts gives
$$
 \mathbb E(Z-1)^2\ge (d')^2/u+(d')^2/(1-u).
$$
The minimum for $u\ge d'$ occurs at $\max(1/2,d')$.
It equals $4(d')^2$ up to $d'=1/2$ and $d'/(1-d')$
above that. Inverting gives the upper bound in (2) on
using (4) and sending $\eta$ to zero.

## 5. Earlier copies

Use the original consecutive rows. For $r\to a$ as in (2)
take $\epsilon>0$ and $h=\lfloor(1/a+\epsilon)\sqrt B\rfloor$.
Each row $j\ge h$ merges with row $j-h$ by $B$ with
probability tending to $\operatorname{erfc}(1/a+\epsilon)$.
For pairs separated by at most $h$, uniformly, the chance
that the adjusted gap reaches zero but merger fails by $B$
is $o(1)$. This follows by the same visit and merger bounds
as in section 4, taking subsequences of the scaled gap.
The pair law depends only on separation by the odd change
of uniform input.

If the two extremes merge, each intervening row has met
one of their adjusted exponents by that date. Indeed the
exponents start strictly ordered and differences change by
at most one. Hence the expected number of intervening rows
with a different terminal word, counted only on merger of
the extremes, is $o(h)$. Use the previous unconditional
bound against each extreme separately. Since
$h-K/P\sim\epsilon\sqrt B$, except on probability $o(1)$
a merger supplies at least $\lceil K/P\rceil$ earlier
copies of row $j$'s word.

In a word of multiplicity $n$ the number of occurrences
with that many predecessors is $(n-\lceil K/P\rceil)_+$.
Divide by $K$ and sum over symbols. The result is at most
the total variation distance. Ignoring the first $h=o(K)$
rows, taking expectations and sending $\epsilon$ to zero
gives the lower bound in (2).

Finally, adjacent rows fail to merge by $B$ with
probability $O(1/\sqrt B)$ by L14102 (13) at gap one.
The expected support size is at most $1+O(K/\sqrt B)$.
Testing on that support gives $d\to1$ when $r\to\infty$.
Together with (3) for $r\to0$ and the strict bounds (2),
subsequences now give both equivalences in (1).
