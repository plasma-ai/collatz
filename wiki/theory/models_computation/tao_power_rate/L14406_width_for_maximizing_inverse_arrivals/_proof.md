---
name: theory/models_computation/tao_power_rate/L14406_width_for_maximizing_inverse_arrivals/_proof
desc: |
  Compare the final half of a winning word with independent
  bits. Bound changes of cumulative counts to extend this
  comparison to near winners. Use first crossings to test
  lists, and groups of competing paths to force a strict
  loss under global sorting.
tags: []
sources: []
created: 2026-12-23T03:00:12Z
updated: 2026-12-23T03:03:07Z
---

# theory/models_computation/tao_power_rate/L14406_width_for_maximizing_inverse_arrivals/_proof

***

For [[theory/models_computation/tao_power_rate/L14406_width_for_maximizing_inverse_arrivals/_index|L14406]]
we use the classes and normalizer of L14106 and the rank
bound of L14397. Only the uniform comparison in the final
section uses L14178. All words are written in forward order
unless a reverse reading is specified. Constants in the
estimates are absolute unless indicated otherwise.

## 1. Pairs and suffixes

Let $J_i$ count ones before position $i$, starting at zero.
For a word $w$ of length $l$ and count $j$ put
$$
 A(w)=\sum_{i<l}w_i2^i3^{j-J_{i+1}},\qquad Z(w)=A(w)/3^j.
$$
The source reaching $y$ is $(2^l y-A(w))/3^j$. By
[[theory/models_computation/tao_power_rate/L14106_finite_classes_at_the_critical_count/_proof|L14106, proof §1]],
the word is legal at precisely the positive terminals in
one class modulo $3^j$. Words with the same length, count
and terminal class form a class of words. They give distinct
integer sources at any common terminal. Appending a common
suffix preserves all source differences and injects the
class into the extended class.

Write $P$ for independent bits with probability $3/4$ of a
one. Give each legal pair $(w,y)$ of length $n$ with
$1\le y\le3^n$ mass $9^{J_n}/12^n$. The $3^{n-J_n}$
possible terminals give word marginal $P(w)=3^{J_n}/4^n$.
Keeping one chosen winner per terminal has total mass
$$
 z_n=12^{-n}\sum_{y=1}^{3^n}9^{h_n(y)}.
$$
Conditioning on this event gives precisely the weighted
terminal law, denoted by $\Pr_9$. At $v=9$ the bias in
L14106, proof §3 (5), is $3/4>\log_3 2$. Combining that
identity with stabilization gives, for $m=\lfloor n/2\rfloor$,
$$
       \inf_n z_n>0,\qquad z_m/z_n=1+O(e^{-c\ln^2 n}).          \tag{4}
$$

Let $N=n-m$. For any set $\mathcal A$ of length-$N$ words
we have
$$
 \Pr_9(\text{some winner ends in }\mathcal A)
                     \le (z_m/z_n)P(\mathcal A).                 \tag{5}
$$
Indeed for a suffix $u$ of count $s$, its source $z$ runs
in steps $2^N$ for $3^{n-s}$ terms over the compatible $y$.
Thus it runs through $3^{N-s}$ complete periods modulo $3^m$.
The function $h_m$ is periodic with this modulus by legality.
Summing the best weight $9^{s+h_m(z)}$ for this suffix over
its terminals and dividing by $12^n$ gives
$$
          12^{-n}9^s3^{N-s}12^m z_m=z_m P(u).
$$
Every terminal in (5) contributes its full weight at least
once. Counting several maximizing suffixes is harmless.

For the upper bound on losses let $R_l$ be the largest
rank of a word over compatible terminals, counting every
arrival of that length with at least its count. By
[[theory/models_computation/tao_power_rate/L14397_class_size_and_rank_on_all_terminal_lifts/_index|L14397, (1)]],
$P(R_l>B)\ll1/V(B)$ at every length. A union over suffixes
of a sample word costs $O(n/V(B))$. If even one winner
has such a suffix, the full terminal weight is charged to
a bad pair before division by $z_n$. By (4) the exceptional
probability is $O(F)$.

Outside this exception all winners survive global sorting
under every tie choice. Induct on depth, since once generated
a suffix has at most $B$ paths including itself at or above
its count even in the entire untrimmed row. For lists take
the lexicographically first $B$ legal words at each depth and
count, keeping all if fewer. Legality at count $j$ needs only
$j$ terminal trits. The same rank condition keeps all winners.

## 2. A common suffix for near winners

First work under $P$. Let $D_n$ be the event that some
partner in the class of the word differs in cumulative
count $J_i$ at least $n/16$ times among $0\le i<n$. We show
$$
       P(D_n)\ll e^{-bn},\qquad b=1/32768.                      \tag{6}
$$

Set $\eta=1/1024$, $\gamma=1/12288$, $U=e^{\gamma n}$.
By [[theory/models_computation/tao_power_rate/L14397_class_size_and_rank_on_all_terminal_lifts/_proof|L14397, proof §2]],
$P(Z(w)>u)\ll1/u$ and the same bound holds for the class
size at $u\ge1$. A class containing any offset above $U$
therefore costs $O(U^{-1/2})$. Discard sizes above $\sqrt U$
and use conditional uniformity in each remaining class,
where at least a fraction $1/\sqrt U$ of its members would
have such an offset. Outside this exception every source
difference in the class has absolute value at most $U$.

Fix an integer source difference. The positions where the
two bits disagree are predictable from past reference bits.
Indeed these determine the reference source modulo $2^i$
at position $i$. Choose representatives large enough for
both sources to be positive. Changing the lift by $2^i$
toggles both next parities, since the change in each current
site is three raised to that path's own odd count at the cut.
We may therefore generate reference
bits from two independent tapes of bias $3/4$, using one
only at disagreements. If there are $l$ disagreements and
equal total counts, exactly half the first $l$ bits from
this tape are ones. Without conditioning on $l$, a union
over $l\ge\eta n$ and over the possible source differences
costs
$$
       O\left(U\sum_{l\ge\eta n}(\sqrt3/2)^l\right).
$$
Both exponents $\gamma/2$ and $\eta\ln(2/\sqrt3)-\gamma$
exceed $b$, since $\ln(4/3)>1/4$.

For $l<\eta n$ record the positions of disagreements, their
orientations and the counts on the $l+1$ intervening common
runs, including the two ends. For lengths $s_i$ of these
runs the number of choices of counts is at most
$\prod_i(s_i+1)\le\binom{n+1}{l+1}$. Choose one point from
each of disjoint sets of sizes $s_i+1$ totaling $n+1$.

Process a fixed record backwards. On a common run of length
$s$ with $j$ ones and unequal preceding counts, orient the
two paths so the second count exceeds the first by $k>0$.
At either end of this run let $c=x'-3^k x$ for the two
sites in this order. The already read suffix determines
$c_{\rm end}$, since from the end of the run the first
path has $k$ more ones left than the second and the final
terminals coincide. In the two inverse affine formulas the
terminal terms cancel. Hence
$$
  2^s c_{\rm end}=3^j c_{\rm start}+(1-3^k)A(\text{run})
$$
fixes the numerator modulo $3^j$ by integrality, since
$1-3^k$ is prime to three. The
numerator lies between zero and $2^{s-j}(3^j-2^j)$,
by placing the ones as far right as possible. At fixed
count it distinguishes words, since it determines the
source modulo $2^s$. At most $2^{s-j}$ words fit, also
for $j=0$. Their total product mass is at most
$2^{s-j}3^j/4^s\le(3/4)^s$ regardless of the later bits.

These runs cover at least $n/16-l$ positions for $D_n$.
Charge the other bits at most one in total probability at
each remaining choice. The bound is
$$
 \sum_{l<\eta n}\binom nl 2^l\binom{n+1}{l+1}(3/4)^{n/16-l}.
$$
Using $\binom uv\le(eu/v)^v$, its exponential decay rate
is at least
$$
 (1/16-\eta)\ln(4/3)-2\eta\ln(e/\eta)-\eta\ln2>b.
$$
Indeed $\ln(4/3)>2/7$ by the first term of the series for
$\ln((1+t)/(1-t))$ at $t=1/7$, and $\ln2<7/10$ by the
exponential series. This proves (6).

Set $L=\lfloor n/65536\rfloor$. The probability that the bits
after the first $L$ admit **any** completion belonging to
$D_n$ is at most $4^L P(D_n)$, exponentially small since
$\ln4<2$. Each completion has conditional mass at least
$4^{-L}$. Also the first $L$ bits contain at least $\delta n$
ones outside an exponentially small exception by the binomial
tail bound.

For each integer $i\in[n/8,n/4]$, compare the classes of
the substrings $[i,m)$ and $[i,n)$. By L14106 the sizes
agree at all these cuts except with probability
$O(e^{-c\ln^2 n})$, by a union bound since $m-i\gg n$.
On agreement, appending the actual suffix $[m,n)$ accounts
for the whole longer class by the injection in §1.

Now consider any compatible terminal and a rival with $d$
fewer ones, $0\le d\le\delta n$. For $d>0$ erase the prefix
of the reference through its $d$th one and replace it with
zeros. At the cut $t\le L$ the new source $2^t T^t x$
reaches the same site as the original $x$. For $d=0$ leave
the reference alone. This gives equal total counts. If the
rival differs on $[m,n)$, its cumulative count cannot agree
with the new reference at any of the indicated cuts $i$.
Otherwise the rival suffix from $i$ belongs to the longer
class just exhausted, since both suffixes reach the same
terminal with equal counts. Thus more than $n/16$ counts
differ and the new reference is in $D_n$, excluded for every
completion. This proves the common suffix property on taking
one chosen winner per terminal, at bounded cost by (4).

Consequently, if membership in a set $\mathcal A$ of final
$N$ bits is necessary for retention, then
$$
 \Pr_9(\text{some survivor has deficit at most }\delta n)
          \le P(\mathcal A)+O(e^{-c\ln^2 n}).                    \tag{7}
$$
Indeed outside the exception, a winner has that suffix too.
Apply (5) and (4). The coefficient one is essential when
the success probability approaches one.

## 3. Trials read from the terminal

Read an independent stream backwards, starting with the
last bit of a word. On fresh bits in a trial, with $j$
ones in $l$ bits put $X_l=2^l/3^j$. Stop at $X_l\le a_0$,
at $X_l\ge M$ or at $\lceil C_0\ln M\rceil$, whichever
comes first. Here $a_0\in(0,1)$ is sufficiently small and
$M$ exceeds an absolute constant. Call an upper crossing
central if
$$
 |l-\ln M/\mu|\le C_1\sqrt{\ln M},\qquad
               \mu=\ln2-\tfrac12\ln3>0.
$$
For suitable fixed $C_0,C_1$ central crossings have fair
probability bounded below by an absolute positive constant.

Indeed under fair bits the increments of $\ln X_l$ are
bounded with positive mean $\mu$. Small $s>0$ gives
$\mathbb E X_l^{-s}=\rho^l$ for $\rho<1$, so the probability
of ever reaching the lower barrier is at most
$a_0^s\sum_{l\ge1}\rho^l$. Choose this below $1/8$.
Take $C_0>2/\mu$. Up to the cap the centered walk
$\ln X_l-l\mu$ has maximum absolute value at most
$C_2\sqrt{\ln M}$ except with probability at most $1/8$
for large $C_2$. Its final second moment is $O(\ln M)$
and dominates the second moment stopped at the first
violation by independence and centering. With these
exceptions removed the upper crossing occurs by the cap
and is central for large $C_1$. At that first crossing
$$
                         M\le X_l<2M.
$$
There is at most one count $j$ for each $l$ since changing
the count by one gives a factor three. On each stopped
string the ratio of $P$ to fair probability is $1/X_l$,
at least $1/(2M)$ for these disjoint crossing events.

Under $P$ the drift is $\ln2-(3/4)\ln3<0$. The length $\tau$ of a
trial has a uniform exponential tail, since $\tau\ge l$
requires $X_{l-1}>a_0$ and $\mathbb E_P X_{l-1}^s$
decays exponentially for small positive $s$. Thus among
fresh successive trials on an infinite stream, the total
length of the first $\lfloor c_0 H\rfloor$ exceeds $H/2$
with probability $O(e^{-cH})$ for small absolute $c_0>0$.
This follows by taking the product of their uniformly
bounded exponential moments. All trials start afresh in
the calculation of $X_l$. Tests on a search row always
use its actual depth from the terminal.

## 4. Necessity for lists by count

Fix all coins of the policy. Given a previously read suffix
$v$ with $i$ ones, let $w$ be a new block of length $l$
and count $j$ immediately before it. A necessary test is
that $wv$ belongs to the list at this depth and count $i+j$
on some lift of the class for $v$. There are at most
$3^{j+r}$ refinements of this class modulo $3^{i+j+r}$.
Thus at most $W3^j$ blocks of this length and count pass.
This overcounts even if different tests need incompatible
lifts. It depends only on the bits already read and $w$.

Use §3 with $M=A V(W)$ for a large absolute $A$. At a
central crossing the total fair mass passing this test
over all central dates is at most
$$
        \sum_l W3^j2^{-l}\ll W\sqrt{\ln M}/M.
$$
It is uniformly small for large $A$ since
$\ln M\ll\ln A+\ln(2W)$. Therefore under $P$, conditional
only on the past, the chance of a failed test is at least
$c/M$. For this calculation declare artificial failure if
a test overruns the $N$ available bits, so even a central
crossing beyond the remaining horizon fails.

Test the first $\lfloor c_0N\rfloor$ trials. Allow overflow
as an exception in the necessary event $\mathcal A$.
Conditional iteration and the separate length bound give
$$
 P(\mathcal A)\le (1-c/M)^{\lfloor c_0N\rfloor}
                     +O(e^{-c'N})
              \le e^{-c''n/V(W)}+O(e^{-c'N})
$$
for all large $n$. Neither an actual terminal nor fitting
the trials was conditioned on. Applying (7) and averaging
the coins proves (1). At $r=0$, subtracting this bound
from one gives a lower bound of order $F$ on failure for
$B\le n^a$ with $a$ fixed. Indeed the additive error is
smaller than every inverse power of $n$. Section 1 supplies
the matching upper bound.

## 5. A forced loss under global sorting

The lists bound cannot be applied to tie choices that know
the entire terminal. We construct a test on the last $N$
bits that rules out survival under **all** such choices.

Write $V=V(B)$ in this section. Take a small positive
$\lambda<1$, initially arbitrary, and suppose $B$ is
sufficiently large depending on $\lambda$. Use §3 with
$$
              M=\lambda V,\qquad K=\lfloor c_1\lambda B\rfloor
$$
for a small absolute $c_1>0$. In particular assume
$K\ge c_1\lambda B/2\ge1$. Choose $k$ with $2^kK>B$
and $L$ a multiple of six at least $1+6k$. Both can be
chosen depending only on $\lambda$, with
$L=O(1+\ln(1/\lambda))$. Consider the continuation
$0^L11$ in **reverse** reading order.

### Groups at a crossing

Fix the old suffix $v$ with $i$ ones. A central crossing
string is protected if at every one of its new rows the
whole suffix from that depth to the original terminal,
including $v$, has $R_l\le B$ at its full length $l$.
The rank tests use every compatible terminal. If $v$ is
retained at a given terminal, every protected string
legal there is generated and retained at every one of
its steps, by the rank induction of §1.

At fixed trial length and count $j$, group central strings
by the terminal residue required for the old suffix, then
the crossing string, then the prescribed continuation,
all read backwards. This is a residue modulo $3^{i+j+2}$
over the old class modulo $3^i$. Thus there are at most
$3^{j+2}$ groups. This grouping uses a proposed continuation
before reading any more bits.

Count a central crossing as an opportunity unless the
string is protected and its group contains fewer than $K$
protected strings. The excluded fair mass is at most
$$
            \sum_l K3^{j+2}2^{-l}
                   \ll K\sqrt{\ln M}/M\ll c_1,
$$
where $l$ now counts just the trial bits. By §3, after any
past the probability of an opportunity under $P$ is at least
$c_2/M$ for absolute $c_2>0$ if $c_1$ is chosen small enough.
Call the opportunity usable when its string is protected.
Every unusable opportunity thus contains a row of rank
above $B$. This last event will be estimated at deterministic
depths, without conditioning on the crossing.

### Why the continuation forces loss

If the sampled suffix survives a usable crossing and has
the prescribed continuation, at least $K$ protected strings
including the reference are legal on the actual terminal.
They all had to survive the crossing. At each resulting node $u$
the two odd moves after $L$ doublings require
$$
                   4\cdot 2^L u-5\equiv0\pmod9 .
$$
Since $6\mid L$, this says $u\equiv8\bmod9$. Each node
therefore has an immediate odd inverse $(2u-1)/3$ prime
to three. While the reference doubles, that inverse leads
strictly in count.

From any unit, meaning any positive integer prime to three,
there are two distinct six-step paths ending at units with
one odd move each. Among the first six sites of the
doubling path every invertible residue modulo nine occurs
once. Take the odd inverse at either $2$ or $8$ modulo nine
and complete by doublings. After the immediate odd inverse
use $k$ of these blocks. All descendants stay strictly
ahead while the reference doubles. Whenever the reference
survives, every generated path strictly ahead of it must
also survive. Distinct paths give distinct sites at a
given depth by forward determinism. This forces at least
$2^kK>B$ retained paths, impossible. Thus the continuation
rules out every tie choice. Its fresh probability is
$p_\lambda=4^{-L}(3/4)^2>0$.

### One usable crossing

Set $H=\min(N,\lfloor M\rfloor)$. Run the first
$\lfloor c_0 H\rfloor$ trials on the infinite stream with
no reserved continuation bits. The chance of at least one
opportunity is at least
$$
       1-(1-c_2/M)^{\lfloor c_0 H\rfloor}\ge c_3 H/M
$$
for large $H$, with $c_3$ absolute since $H/M\le1$.
For $H\ge2(L+2)$ the chance these trials overflow
$H-L-2$ is $O(e^{-cH})$. The probability of any rank
above $B$ in the first $H$ absolute rows is $O(H/V)$
by L14397 and a union bound. Each such row uses a fixed
number of independent bits in reverse order. Consequently
the event that the first usable crossing occurs by
$H-L-2$ has probability at least
$$
                  c_3 H/M-O(H/V)-O(e^{-cH}).                    \tag{8}
$$
First fix $\lambda$ small enough to absorb the middle cost,
since $H/V=\lambda H/M$. Then take a large enough lower
cutoff on $B$. If $H=\lfloor M\rfloor$ the last cost is
now negligible compared with $H/M$. If $H=N$ it is
negligible for $B\le n^a$ at all large $n$.

The first usable crossing by the deadline is determined
before reading its continuation. Multiply its probability
by $p_\lambda$, without requiring that later trials fit.
This gives an obstruction depending only on the last $N$
bits with probability $\gg H/M\gg F$.

For all $B$ below the fixed cutoff $B_0$ choose $2^k>B_0$.
Use the reverse pattern $0^{4+6k}1$ of fixed positive
probability. It forces the node where the pattern starts
to be a unit, since no doubling of a multiple of three
has an odd inverse. Among its first four doubling sites
there is a residue $2$ or $8$ modulo nine. Indeed these
residues are at distances two and four in the cycle
$1,2,4,8,7,5$. A rival follows the reference up to this
site, takes the odd inverse and completes four steps by
doubling. It leads strictly from that inverse on. The same
$k$ blocks force more than $B$ strictly better paths.

Apply (7) to the complement of the obstruction. The additive
error is $o(F)$ for polynomially bounded $B$. This proves
the required lower bound in (2). The upper bound follows
from §1, as does the mean estimate using
$$
   \delta n\Pr_9(\Delta>\delta n)
              \le\mathbb E_9\Delta\le n\Pr_9(\Delta>0).
$$
In particular $\mathbb E_9\Delta\ll n^2/V(B)$ at every
width by §1. If $V(B)/n^2$ fails to diverge, a subsequence
has $V(B)=O(n^2)$ and thus polynomial width. On it (2)
bounds the mean away from zero.

### Subcritical widths

For completeness suppose $V=o(n)$. Fix $\lambda$ small
and use the same groups. For $B$ below the corresponding
fixed cutoff, test disjoint copies of the bounded pattern
above. The chance of missing every copy tends to zero.

For larger $B$, reserve $L+2$ fresh bits after **every**
trial before restarting. Take
$J=\lfloor c_0 N/(L+2)\rfloor$ trials, decreasing $c_0$
if needed. By §3 the probability they fail to fit, including
reservations, is $O(e^{-cN})$. With probability tending to
one at least $c_2J/(2M)$ opportunities occur. Indeed if
$I$ indicates an opportunity, its conditional expectation
is at least $c_2/M$, so the conditional expectation of
$e^{-I}$ is at most $1-(1-e^{-1})c_2/M$. Iterate and
use $J/M\to\infty$ for fixed $\lambda$.

On fitting, unusable opportunities consume distinct bad
rows. The unconditional expected number of bad rows
among the first $N$ is $O(N/V)$. The chance of fitting
and losing $c_2J/(4M)$ or more opportunities this way
is $O(\lambda(L+2))$ by Markov's inequality, with absolute
implied constant. The probability that the first
$\lfloor c_2J/(4M)\rfloor$ usable crossings exist and
all their continuations miss is at most
$(1-p_\lambda)^{\lfloor c_2J/(4M)\rfloor}$ by successive
conditioning at the crossings. This tends to zero without
conditioning on how many are usable later. Thus the upper
limit of the probability of avoiding the obstruction is
$O(\lambda(1+\ln(1/\lambda)))$. Send $\lambda$ to zero
and apply (7).

This proves the small-width assertion for global sorting.
For lists it follows from (1). If $V(B)/n$ fails to tend
to infinity, some subsequence has $V(B)=O(n)$, hence
polynomial width and $F$ bounded below. The failure bounds
on that subsequence prove necessity in both models. For
sufficiency use §1. Since $V(n/\sqrt{\ln n})\sim n$ and
$V$ is increasing, the condition is equivalently
$B\sqrt{\ln n}/n\to\infty$.

## 6. Uniform terminals prime to three

The two laws differ already on the unrestricted maximum.
Under $\Pr_9$ the event $h_n<7n/10$ has exponentially
small probability by conditioning on the chosen winner
in §1 and using the binomial lower tail. Among uniform
terminals prime to three the event $h_n\ge7n/10$ has
probability at most $(3/2)2^n3^{-7n/10}$ by a union over
all words and the terminal congruence. This decays
exponentially since $2^{10}<3^7$.

For (3) put $\alpha\in(1/2,1)$ equal to the root of
$$
 -\alpha\ln\alpha-(1-\alpha)\ln(1-\alpha)=\alpha\ln3,
 \qquad v=3\alpha/(1-\alpha)>1.
$$
Use independent bits of bias $\alpha$ solely to count
words. Each length-$l$ word of count $j$ then has mass
$3^{-j}v^{j-\alpha l}$ by this equation. Take
$l=\lceil K(1+\ln W)^2\rceil$ with $K$ a large absolute
constant. By Stirling's formula the band
$$
                \alpha l-2\sqrt l\le j\le\alpha l-\sqrt l
$$
has mass at least an absolute $b_0>0$ for all large $l$.
Indeed each of its order $\sqrt l$ counts has mass
$\gg l^{-1/2}$ since the binomial exponent differs from
its maximum by a bounded amount there.

As in §4, fix the coins and expose successive blocks from
the end. At most $W3^j$ fresh blocks of count $j$ can
pass a list test on any lift of the old class. The mass
passing in this band is at most
$$
                    Wv^{-\sqrt l}/(1-v^{-1})\le b_0/2
$$
by choosing $K$ sufficiently large. Each complete block
therefore rejects with conditional probability at least
$b_0/2$ before seeing any terminal.

Set $Z=n/(1+\ln W)^2$ and $j_0=\lfloor\alpha n-c_4 Z\rfloor$
for a small absolute $c_4\le\alpha/4$. Test only complete
blocks in the last $j_0$ letters. Any passing arrival
with count at least $j_0$ yields one of count $j_0$ legal
at the same terminal, by replacing the prefix through
the last excess one by zeros as in §2. The remaining
suffix contains $j_0$ ones, so the last $j_0$ letters are
unchanged. The padded word need only pass the indicated
tests on some lifts.

Count each such padded word once. It covers at most
$(3/2)3^{-j_0}$ of the uniform terminals prime to three.
Comparing this with its product mass gives probability
at most
$$
 \frac32 v^{\alpha n-j_0}(1-b_0/2)^{\lfloor j_0/l\rfloor}
                \ll \exp((c_4\ln v-c_5)Z)
                \ll e^{-c_4 Z}
$$
for $c_4$ small enough, since $c_5>0$ can be chosen
independently of $c_4$. The floors cost bounded factors.

By [[theory/models_computation/tao_power_rate/L14178_optimal_fraction_of_odd_inverse_moves/_index|L14178, common length assertion]],
for each fixed small $\epsilon>0$ and all sufficiently
large $n$, every such terminal admits an inverse path
with at least $(\alpha-\epsilon)n$ odd moves. The moves
there form a subset of the legal moves here. Choose the
absolute $c$ in (3) so small that
$(\sqrt\epsilon+c)^2\le c_4/3$ for sufficiently small
$\epsilon$. Then $W\le e^{c/\sqrt\epsilon}$ ensures
$c_4Z\ge3\epsilon n$. Any survivor within $\epsilon n$
of the maximum must reach count $j_0$. The preceding
bound proves (3) after averaging over coins. The common
length assertion was used at a fixed distance from
$\alpha$, with no rate as that distance shrinks.
