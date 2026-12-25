---
name: theory/g0_cycles/L15008_pair_seed_exponent_gap_floor
desc: |
  Take a positive rational odd-return cycle of primitive period
  15 and reduced denominator 186793 or 2428309. Weight two phases
  by powers of two. Their sum loses the prime 186793 only at an
  exponent gap of at least 1550, and this is attained. Their
  difference needs a gap of at least 3109. There is no conclusion
  for ordinary integer cycles.
tags: []
sources: []
id: L15008
statement: |
  Let U(x)=(3x+1)/2^v_2(3x+1) on positive rationals with odd
  denominator, p=186793 and q0=13p=2^24-3^15=2428309. A source is
  a cycle of U of primitive period 15 whose common reduced
  denominator divides q0 and is divisible by p. Let x_i (i mod 15)
  be its phases in order and e_i=v_2(3x_i+1). Let S be the largest
  sum of four cyclically consecutive e_i and R the least sum of
  seven. For i!=j and any integers u,v form the sum seed
  oddpart(2^u x_i+2^v x_j) and the difference seed
  oddpart(|2^u x_i-2^v x_j|), and call |u-v| the gap. A seed keeps
  p if p divides its reduced denominator. No seed height is bounded.
  (a) Every sum seed of gap below 1563-S and every difference seed
  of gap below 3102+R keeps p. Some sum seed of gap 1563-S and some
  difference seed of gap 3102+R do not. Always 7<=S<=13 and
  7<=R<=11, so the least gaps lie in [1550,1556] and [3109,3113],
  and all four end values occur.
  (b) From a source take a sum seed of gap below 1550 or a
  difference seed of gap below 3109 and follow its U-orbit. If the
  orbit enters a cycle of primitive period at most 15, repeat from
  that cycle. Every cycle of primitive period at most 15 so reached
  is a source, so no period below 15 is reached.
  (c) A sum seed of gap 1550 fails to keep p exactly when it is
  oddpart(2^1550 x_11+x_0) with the phases numbered so that
  (e_0,...,e_14)=(1^11,a,b,c,d), a+b+c+d=13. All 220 such words are
  sources. The orbit of this seed enters 1 for 24 of them, 1/13 for
  103, a cycle of primitive period 5 for 40, and for 53 the cycle
  of primitive period 15 with maximum 1853/13.
  (d) On the source (1^12,2,3,7), phases numbered from the start of
  the word, both sum seeds of gap 1550 that lose p enter that last
  cycle, oddpart(2^1551 x_13+x_2) enters a cycle of primitive
  period 5 with maximum 761/13, and oddpart(2^1553 x_14+x_3)
  enters 1/13. The claim concerns these rational sources only.
  [map: odd Syracuse U on positive rationals]
status: proved
tier: 0
depends_on:
  - L2392
created: 2026-12-24T08:49:58Z
updated: 2026-12-24T11:12:54Z
---

# theory/g0_cycles/L15008_pair_seed_exponent_gap_floor

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15008_pair_seed_exponent_gap_floor/_proof|_proof]]: Read the cancelling exponent gap from the arc between the
two phases. Arcs of four and eleven letters give the floor for
sums, arcs of seven and eight letters the floor for differences.

[[theory/g0_cycles/L15008_pair_seed_exponent_gap_floor/evidence/_index|evidence/]]: Recompute the certificate modulo 186793, both arc tables,
all 220 orbits at gap 1550 and both floors on every source.

***

**On the rational period-15 control, a dyadic pair seed loses the
prime 186793 only through a large exponent gap. The least gap is
read from the exponent word, and no height bound is needed.**

## Statement

Let $U(x)=(3x+1)/2^{v_2(3x+1)}$ on positive rationals with odd
denominator. Put $p=186793$ and $q_0=13p=2^{24}-3^{15}=2428309$.
A **source** is a cycle of $U$ of primitive period 15 whose common
reduced denominator divides $q_0$ and is divisible by $p$. Its
phases in order are $x_i$, $i$ mod 15, and $e_i=v_2(3x_i+1)$. Let
$S$ be the largest sum of four cyclically consecutive $e_i$ and $R$
the least sum of seven.

For $i\ne j$ and any integers $u,v$ form the sum seed
$\mathrm{oddpart}(2^ux_i+2^vx_j)$ and the difference seed
$\mathrm{oddpart}(|2^ux_i-2^vx_j|)$, where oddpart removes all
factors two. Call $|u-v|$ the gap. A seed keeps $p$ if $p$ divides
its reduced denominator, and loses $p$ otherwise. No bound on the
height of a seed is assumed.

- **(a)** Every sum seed of gap below $1563-S$ and every difference
  seed of gap below $3102+R$ keeps $p$. Some sum seed of gap
  $1563-S$ and some difference seed of gap $3102+R$ lose it. Always
  $7\le S\le13$ and $7\le R\le11$. So the least gap that loses $p$
  lies in $[1550,1556]$ for sums and in $[3109,3113]$ for
  differences, and all four end values occur.
- **(b)** From a source take a sum seed of gap below 1550 or a
  difference seed of gap below 3109 and follow its $U$-orbit. If
  the orbit enters a cycle of primitive period at most 15, repeat
  from that cycle. Every cycle of primitive period at most 15 so
  reached is a source, so no period below 15 is reached.
- **(c)** A sum seed of gap 1550 loses $p$ exactly when it is
  $\mathrm{oddpart}(2^{1550}x_{11}+x_0)$ with the phases numbered so
  that $(e_0,\ldots,e_{14})=(1^{11},a,b,c,d)$ and $a+b+c+d=13$. All
  220 such words are sources. The orbit of this seed enters the
  fixed point $1$ for 24 of them, the fixed point $1/13$ for 103, a
  cycle of primitive period 5 for 40, and for 53 the cycle of
  primitive period 15 with maximum $1853/13$.
- **(d)** On the source $(1^{12},2,3,7)$, with phases numbered from
  the start of the word, both sum seeds of gap 1550 that lose $p$
  enter that last cycle. The seed
  $\mathrm{oddpart}(2^{1551}x_{13}+x_2)$ enters a cycle of primitive
  period 5 with maximum $761/13$, and
  $\mathrm{oddpart}(2^{1553}x_{14}+x_3)$ enters $1/13$.

## What it says

The obstruction has two separate parts. The
[[theory/g0_cycles/L2392_dyadic_pair_conductor_obstruction/_index|bounded difference obstruction L2392]]
and the
[[theory/g0_cycles/L2828_positive_pair_conductor_obstruction/_index|bounded sum obstruction L2828]]
bound the seed by the current maximum. In their proofs that bound has
one use: it forces the gap below 33 and below 32. The arithmetic
modulo $p$ already gives the same conclusion for every gap below 3109
and below 1550. A sum seed $z$ of gap $h>0$ satisfies $z>2^h/q_0$, so
for sums the height cap of L2828, which is below $2^{32}/q_0$, can be
raised to $2^{1550}/q_0$.

The other side is the
[[theory/g0_cycles/L11645_large_exponent_pair_escape/_index|two large-exponent escapes of L11645]].
Its word $(1,2,1,2,1,2,2,1,1,2,2,2,1,1,3)$ has $S=7$ and $R=10$.
Its two exponents 1556 and 3112 are therefore the least gaps at which
a sum and a difference lose $p$ on that source, and 1556 is the
largest value that the least sum gap takes on any source.

The cycles entered in (c) include every short one available. In
units of $1/13$ the period-five cycles entered by the 40 words have
maxima 557, 653, 665, 761, 797, 905 and 1121, for 1, 2, 3, 12, 3, 10
and 9 words. By the
[[theory/g0_cycles/L2815_prime_lower_cycle_batch_cost/_index|classification of lower-period cycles in L2815]]
these seven and the fixed points $1/13$ and $1$ are all the positive
cycles of period below 15 whose denominator divides $q_0$. Each of
them is reached from some source at gap exactly 1550.

Section 6 of the [proof](_proof.md) counts all 54476 sources by their
two least gaps. The value 1550 occurs for 165 of them.

## What it does not give

It gives nothing toward the exclusion of nontrivial integer cycles,
L526. An ordinary cycle has denominator one, so there is no prime to
keep or lose. Every source here is a nonintegral rational cycle of
period 15.

Losing $p$ is necessary for a lower period and not sufficient. In
53 of the 220 cases of (c) the period stays 15, among them both cases
on the source of L2828 and L2392. No clause says that every source
has a pair seed that reaches a lower period. No rule is given that
predicts which cycle a seed enters.

Part (b) does not bound the period of the cycle that an orbit enters,
and does not say that an orbit enters a cycle. A cycle of period
above 15 ends the chain. The numbers 1550 and 3109 belong to this
prime and to the counts $(15,24)$. Seeds from three or more phases,
and weights other than powers of two, are not covered.

## What was on file and what is new

On file are the congruence for a cancelling pair, with minimum 3109
for differences in the proof of L2392 and minimum 1550 for sums in
the proof of L2828. Both cards state their conclusions for seeds
below the current maximum. The
[[theory/g0_cycles/L2804_half_mean_conductor/_index|half-mean conductor L2804]]
already covers gap 0 without a height bound: its proof shows that
every half mean $(x_i+x_j)/2+r$ with integer $r$ keeps $p$ on every
source, by the same certificate, and lists the residue 1563 of
$6228k+23349$ at $k=4$. The
[[research/g0_cycles/primitive_parity_bridge/phase_gap_closure|phase-gap closure page]]
restates that cancelling $p$ needs a relative dyadic exponent of at
least 3109. The
[[research/g0_cycles/nonaffine_words/source_coupling/pair_selection|source-selection page]]
says that the seeds of L11645 lie outside those height hypotheses,
and records that the sum pair $(3,7)$ on the word of L11645 cancels
$p$ at exponent 1556 and enters the period-15 cycle with maximum
$1853/13$. The
[[research/g0_cycles/nonaffine_words/source_admission/fold_tests|fold tests]]
count 90 signed pairs on the word of L11645 with least cancelling
exponent at most 10000, and follow their orbits.

Other seed rules on file already lower the period of the source of
L2828. The
[[research/g0_cycles/nonaffine_words/signed_carry_transducer/return_constructions|mixed-power test]]
takes the seeds $\mathrm{oddpart}(|3^sx_i\pm2^rx_j|)$ with
$0\le s\le15$ and $0\le r\le24$ below the source maximum. By the same
logarithm congruence with the extra factor $3^s$, it finds 76
representations that lose $p$. All of them have $s\ge1$ and the minus
sign, and all reach 1. It does not treat pure dyadic weights at large
exponents. Weighted means with weights $c/3^h$ can also lose $p$. The
[[theory/g0_cycles/L2807_relaxed_return_cap/_index|weighted seed of L2807]]
reaches the period-15 cycle with maximum $1853/13$ and a second step
reaches period 5, and the
[[research/g0_cycles/nonaffine_words/literal_returns/word_inverse/weighted_controls|weighted controls]]
reach all seven period-five cycles in one step.

New to the corpus are the statement with the gap in place of the
height, which extends the gap-0 case of L2804 to every gap below
$1563-S$, the exact least gap $1563-S$ and $3102+R$ of each source
with their ranges, the list of all seeds that lose $p$ at gap 1550
with the cycles they enter, and the period decreases by dyadic pair
seeds from the source of L2828, at gaps 1551 and 1553.

**The search behind "new".** On 2026-12-24 the ledger, the theory,
research and library pages were searched for 1550, 1551, 1553, 1556,
1563, 3102, 3109, 3112, 3113, 6228, 23349, 186793, 346127429 and
142149473, and for the phrases pair seed, dyadic pair, exponent gap,
dyadic exponent, relative dyadic exponent, least cancelling,
cancelling exponent, cancels p, half mean and height-free. The proof
of L2804 and the pages that cite L2392, L2828, L2804 and L11645 were
read at those citations. No literature search was made.

## Standing

Proved at tier 0. The card's author derived the argument from the
cited claim and wrote the program. No review under `docs/verification.md`
is filed. The proof is by hand except for exact finite computations:
the arithmetic certificate modulo $p$, the nonvanishing of $N(w)$
modulo $p$ for the 220 words of (c) and for the two words of
Section 3 of the proof, the orbits in (c) and (d), and the counts.
Here $N(w)$ is the numerator (5) of the proof.

**Dependency roles.**
[[theory/g0_cycles/L2392_dyadic_pair_conductor_obstruction/_index|L2392 supplies the period floor]]:
its proof shows that a positive rational cycle whose denominator
divides $q_0$ and keeps $p$ has period at least 15, with exponent sum
24 at period 15. It also supplies the discrete logarithm
$3\equiv2^{6228}$ modulo $p$ and the order 46698 of 2. The arc
congruence behind (a) and (c) uses the exponent sum and the
logarithm, and (b) uses the period floor. L2392 stands at tier 0
without a review, so the whole result rests on an unreviewed claim.
The evidence recomputes the arithmetic of that certificate. L2828,
L2804, L2807, L11645 and L2815 are compared above and are not used.

## How to verify

Read the [proof](_proof.md). Check the arc congruence and its
orientation, the two columns of residues in Section 3, and the
complement step that turns eleven letters into four. The
[evidence](evidence/_index.md) page lists what the program
recomputes. From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15008_pair_seed_exponent_gap_floor/evidence/main.py
~~~

## Roadmap

The stated result is complete at author standing. Not decided here is
whether every one of the 54476 sources has a sum seed that reaches a
period below 15. Each source has fifteen sum seeds of gap 1550 to
1559 that lose $p$, so a finite computation can test this first. It
would still concern the rational control and not L526.
