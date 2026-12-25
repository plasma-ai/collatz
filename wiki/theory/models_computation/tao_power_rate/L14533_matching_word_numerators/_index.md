---
name: theory/models_computation/tao_power_rate/L14533_matching_word_numerators
desc: |
  At any fixed nonzero offset the normalized mass of exact
  numerator matches is summable over both word lengths and
  the excess count of ones, uniformly in the offset. Examples
  attain the square root factor and the exponential rates.
  The estimates concern words sampled at bias 3/4.
tags: []
sources: []
id: L14533
statement: |
  Use T(x)=(3^e x+e)/2 with e=x mod 2. For a departure word
  w of length t and count a of ones write 2^t T^t x=3^a x+B.
  For integers t,t',s>=0 and integer b!=0 let N(t,t',s,b)
  sum 3^((a+a')/2) 2^(-t-t') over pairs w,w' of lengths t,t'
  with a'=a+s and B'=3^s B+b. Put tau=t'-t, r=min(t,t'),
  h=r-min(r,v_2(b)), k=abs(tau-s), L=min(t,t'-s),
  alpha=sqrt(3)/2 and W=alpha^s 2^(-k). With absolute C,c>0,
  N<=C alpha^abs(tau) exp(-c k)/sqrt(1+h). For odd b and L>=0,
  N<=C W min(1,exp(C sqrt(k))/sqrt(1+L)). For every integer
  tau, sum_(t'-t=tau) N<=C W exp(C sqrt(k)) at fixed s,b.
  Thus sup_(b!=0) sum_(t,t',s>=0) N is finite. For each
  t,t',s with L>=2 some odd b gives N>=c W/sqrt(1+L).
  For s=0, b=3^j with integer j>=0 and every integer tau,
  sum_(t'-t=tau) N>=2^(-abs(tau))/4. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14389]
created: 2026-12-24T04:45:00Z
updated: 2026-12-24T04:45:00Z
---

# theory/models_computation/tao_power_rate/L14533_matching_word_numerators

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14533_matching_word_numerators/_proof|_proof]]: The real size of the exact difference localizes the count
of ones. Long runs of agreement give the small difference
estimate. A residue modulo a power of three on the last
ones gives the sharp exponential factors.

***

**At any fixed nonzero offset the total weight of exact
matches is bounded even after summing over both lengths and
all nonnegative count differences.**

## Statement

Use $T(x)=(3^e x+e)/2$ with $e=x\bmod 2$. For a chronological
word $w$ of $t$ departure bits write $a$ for its number of
ones and $B$ for its numerator in $2^t T^t x=3^a x+B$.
Use primes for the corresponding data of a second word.
For integers $t,t',s\ge0$ and $b\ne0$ integral set
$$
 N(t,t',s,b)=
 \sum_{\substack{|w|=t,\ |w'|=t'\\a'=a+s,\ B'=3^sB+b}}
             3^{(a+a')/2}2^{-t-t'}.
$$
Allow empty words, of count and numerator zero. Put
$$
 \tau=t'-t,\quad r=\min(t,t'),\quad h=r-\min(r,v_2(b)),
 \quad k=|\tau-s|,\quad L=\min(t,t'-s),\quad
 \alpha=\sqrt3/2,\quad W=\alpha^s2^{-k}.
$$
There are absolute $C,c>0$ with
$$
 N\le C\alpha^{|\tau|}e^{-ck}/\sqrt{1+h}.                   \tag{1}
$$
For odd $b$ and $L\ge0$,
$$
 N\le CW\min(1,e^{C\sqrt k}/\sqrt{1+L}).                    \tag{2}
$$
For every integer $\tau$ and each fixed $s,b$,
$$
 \sum_{\substack{t,t'\ge0\\t'-t=\tau}}N(t,t',s,b)
        \le CW e^{C\sqrt k},\qquad
 \sup_{b\ne0}\sum_{t,t',s\ge0}N(t,t',s,b)<\infty.            \tag{3}
$$

For every $t,t',s$ with $L\ge2$ some odd $b$ gives
$N\ge cW/\sqrt{1+L}$. For $s=0$ and $b=3^j$ with any integer
$j\ge0$ the first sum in (3) is at least $2^{-|\tau|}/4$.

## What it says

Each summand is the geometric mean of the probabilities of
the two words at bias $3/4$. Equivalently the sum with weights
$3^{a'}2^{-t-t'}$ is $3^{s/2}N$. The lower bounds show why
both the count excess and its difference from the length
excess matter. At $\tau=s$ one can attain the two factors
$\alpha^{|\tau|}$ and $1/\sqrt{1+r}$ in (1) together.
At $b=0$ even $N(t,t,0,0)=1$ for every $t$, by the bijection
between words and initial residues.

## What it does not give

The bound leaves a factor $e^{C\sqrt k}$ in (2) and (3).
The lower example in (2) may vary $b$ with the lengths.
A large term need not determine one count. For instance
the pairs $100,001$ and $101,011$ each give $b=3$ and $s=0$
with counts one and two. Appending to both sides a common
suffix of length $l$ with a modal count $i$ at bias $3/4$
gives $b=3^{i+1}$ in both families. Each family has mass at
least $c/\sqrt{1+l}$ by the binomial mode estimate.

The estimates do not force a prescribed pair of integer
orbits to meet.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13820_distinct_word_numerators/_index|L13820]]
counts distinct numerators and studies their multiplicities
at one length.
[[theory/models_computation/tao_power_rate/L14027_overlap_of_shortcut_parity_words/_index|L14027]]
bounds biased overlap for prescribed affine relations of
restricted height outside coincidence of the final affine
maps. [[theory/models_computation/tao_power_rate/L14390_late_integer_mergers/_index|L14390]]
controls new integral differences after division by $3^a$
for pairs of equal length and count in a different bias range.
[[theory/models_computation/tao_power_rate/L14496_word_numerator_multiplicities/_index|L14496]]
bounds the number of words of a single length in a residue
class modulo a number coprime to six.
Here the offset in the exact numerator equation is held fixed
before division and the lengths and counts can differ.

**The search behind "new".** On 2026-12-23 the ledger,
research and theory pages and library cards were searched
for matching numerators, exact offsets, word numerators,
biased parity, unequal lengths, Hellinger affinity,
$3^{-s/2}K$ and $3^sB+b$. An outside search covered
Collatz numerator collisions, parity words and overlaps of
biased measures. This comparison makes no claim of priority.

## Standing

Proved, tier 0. The
[[research/models_computation/tao_power_rate/matching_word_numerators|report on matching numerators]]
identifies the working proof and the readings of sections
4 through 6. The GPT-6 card author read those sections and
derived the localization estimate, the two sums and the
lower bounds. The proof below uses the cost in L14389 (b)
directly to count the long runs. The author read that input
without deriving it here. Separate Opus 5.5 and Fable 5.2
readers independent of the writer and card author examined
the coefficient argument. These readings carry no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14389_biased_affine_overlaps/_index|L14389 (b)]]
at tier 0 bounds the mass of translated pairs with large
cost at bias $3/4$. The proof uses this when the real
difference in (4) is small.

## How to verify

In the [proof](_proof.md), check that fixing the shorter
count and the extra zeros fixes both counts on the common
length. In section 3 check separately the size of the first
nonzero prefix difference and the tail after the agreement.
In section 5 sum over lengths at fixed count before summing
over counts. Check the terms with $r\le v_2(b)$ separately
and use section 6 to test both exponential factors.

## Roadmap

The bounds follow on the stated input.
