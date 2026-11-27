---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/fractional_carry
desc: "Long unequal-count joins, guarded composition, source valuation, and exact losing branches isolate an unbounded fractional-carry choice problem."
tags: []
sources: []
created: 2026-10-26T14:00:00Z
updated: 2026-10-26T17:20:19Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/fractional_carry

This is an author-recorded attempt at the actual-source supplier in
[fresh-side clocks](fresh_side_clocks.md). Unequal lengths and odd
counts are unrestricted. Exact long-head joins exist, and the
[[theory/models_computation/pair_trace/L6011_guarded_join_composition/_index|guarded composition theorem L6011]]
specifies how they combine. A universal source-conditioned construction
remains open. The finite examples below have complete source-pool
certificates in [[theory/models_computation/pair_trace/L6011_guarded_join_composition/evidence/_index|L6011's exact evidence]].

The [source-order construction](source_order.md) develops the actual
carry comparison beyond these long fixtures. Its noncontracting
transport proves that a maximizing gain on an NE backbone already
has an NE source. Carry exclusions and binary progression
certificates restrict larger sources, while both the unrestricted
comparison and the first-gain existence step remain open.

## Target, guard, and consumer

Write \(x_s=T^s(n)\), \(A_s=3^{O_s}/2^s\), and
\(L_s=x_s/A_s\). On a hypothesized divergent positive orbit,
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 supplies finite completion and reciprocal-clock control]].
Minimum-completion normalization then requires
\(\kappa(x_s)=A_s\) at every time, with
[[theory/models_computation/pair_trace/L6008_inverse_clock_calculus/_index|L6008 supplying attained maxima]].
A competitor with relative clock \(\Theta>1\) contradicts that
minimality. The subcritical upper budget of
[[theory/models_computation/pair_trace/L6009_subcritical_fresh_side_budget/_index|L6009]]
is not such a competitor.

For a competitor word \(v\) of length \(M\), count \(P\), and
carry \(C_v\), retain

\[
 3^P\mid2^M x_N-C_v,\quad
 y=\frac{2^M x_N-C_v}{3^P}>0,\quad
 \Theta=\frac{3^P/2^M}{A_N},\quad
 \Theta y=L_N-\frac{C_v}{2^M A_N}\leq L.               \tag{G}
\]

For an incoming head \(a\) of length \(h\), count \(Q\), and
carry \(C_a\), the full additional guard is

\[
 3^{P+Q}\mid2^{h+M}x-3^P C_a-2^h C_v.                 \tag{H}
\]

It is not enough that the local word alone is integral. If \(2^h>L\),
a distinct improving positive source must change one of the first
\(h\) source bits. The construction must choose actual integers,
not new ternary lifts at successive endpoints.

## Suffix trimming and its exact remainder

If \(P\leq O_t\), choose a backbone suffix \(u\) with count
\(P\), length \(\ell\), and start time \(r=t-\ell\). The
guard and clock become

\[
 C_v2^{-M}\equiv C_u2^{-\ell}\pmod{3^P},\qquad
 \Theta=\frac{2^{\ell-M}}{A_r}.                        \tag{2}
\]

Length alone does not imply the count hypothesis:
\(143\xrightarrow{111100}182\) and
\(47\xrightarrow{111101}182\) have equal length six and counts
four and five; the first word has noncontracting homogeneous clock
at every prefix. Trimming the first extra odd step changes the
competitor to \(71\), which reaches 182 in five steps with four
odds and gain two.

Generally let \(P=O_t+k\), \(M=t+g\), and let \(h\) be the
length through the first \(k\) candidate odd inputs. If \(h>g\),
the remaining actual suffix has count \(O_t\) and length less than
\(t\), so trimming gives a strict gain. The unremoved strict-gain
case is precisely

\[
 k\leq h\leq g<k\log_2 3.                             \tag{3}
\]

No uniform bound on \(k,h,g\) is inferred.

## Long-head first gains

At \(81\to122\), the backbone clock is \(3/2\), and
\(\kappa(81)=1\) because a multiple of three has only doubling
ancestors. Equation (G) restricts every improving source to
\(1\leq y<244/3\), hence \(y\leq81\). Every orbit in this
finite pool reaches the trivial cycle, which does not contain 122.
Their complete first visits give exactly these improvements:

| Source | Length | Odd count |
| --- | --- | --- |
| 27 | 55 | 36 |
| 31 | 52 | 34 |
| 41 | 54 | 35 |
| 47 | 51 | 33 |
| 54 | 56 | 36 |
| 55 | 56 | 36 |
| 62 | 53 | 34 |
| 63 | 53 | 34 |
| 71 | 50 | 32 |
| 73 | 58 | 37 |

Thus all inverse lengths are covered. Every improvement needs at
least 31 extra odds and 49 extra steps. The least-count word is

~~~text
71 --11101011011101111010011101101111110011110001010100--> 122.
~~~

Its gain is \(3^{31}/2^{49}>1\). The head through the first 31
odds has length 46 and ends at 650. Its remaining word 0100 has
relative gain \(1/8\), and 650 exceeds the physical source cap.
Trimming loses the gain in exactly the case (3).

For every \(j\geq0\), the same word gives the guarded family

\[
 n=81+2\cdot3^{31}j,\quad y=71+2^{50}j,\quad
 x=122+3^{32}j.
\]

All these \(n\) are multiples of three, so their first strict
improvement occurs at time one. This is a family, not an all-start
cover; source 81 itself already contracts homogeneously at time two.

A second fixture has a long initial odd run and is not divisible by
three. Complete sources \(1,\ldots,511\) certify
\(\kappa(511)=1\). At \(511\to767\), equation (G) restricts
all improving sources to \(y<1534/3\). The unique improvement is

~~~text
447 --11111101110010111100100--> 767.
~~~

Its length is 23, count 15, and gain \(3^{14}/2^{22}>1\).
The whole family is

\[
 n=511+2\cdot3^{14}j,\quad y=447+2^{23}j,\quad
 x=767+3^{15}j,\qquad j\geq0.
\]

The first family cannot sit after an incoming odd step, since its
source is divisible by three. That restriction does not apply to the
second family. Neither furnishes universal coverage.

## Guarded mixing and periodic repetition

The 81 family followed by inverse source maps
\((2u-1)/3,(2u-1)/3,(8u-5)/9\) gives
\(81\to71\to47\to31\to27\) at parameter zero. The competing
word is 11011 followed by the 71 word, with length 55, count 36,
and gain \(3^{35}/2^{54}\). At general parameter \(j\), the
three additional guards require respectively \(3\mid j\),
\(9\mid j\), and \(81\mid j\). Only then is the final source
\(27+2^{55}(j/81)\). At \(j=1\), the first added odd
predecessor is nonintegral. The extra gain cannot be assigned to the
whole original family.

L6011 bounds repetition of a fixed map \(f(z)=(qz+d)/p\) at
bounded final source. For the 81-to-71 pair,

\[
 p=3^{31},\quad q=2^{49},\quad d=-1744135090966035,\quad
 z_*=-\frac{348827018193207}{10944688572527}.
\]

For the 511-to-447 pair,

\[
 p=3^{14},\quad q=2^{22},\quad d=-5302201,\quad
 z_*=-\frac{5302201}{588665}.
\]

The lower bound \(y\geq q^r/b+z_*\) at two repetitions already
exceeds \(2\cdot10^{16}\) and \(29000000\), respectively.
These are exact integer comparisons. Periodic repetition cannot
stay inside the displayed physical caps.

The numerator-one exception matters. For the 39-symbol witness,

~~~text
1065252552699 --110110110110110110110110101010110110101--> 1641776823974
  33289142271 --1111111111111111111101011000100100--> 1641776823974
~~~

both counts are 25, the lengths are 39 and 34, and the gain is 32.
The source map is \((z-27)/32\), but the competing word is not a
prefix of the source word. L6011 therefore forbids two consecutive
applications of this *same* literal pair. Iterating the affine formula
alone is not a guarded construction. Changing the words or composing
different nonperiodic blocks remains possible.

## The valuation obstruction to finite source libraries

Let \(h=v_2(n+1)\), \(k=v_3(n)\), and \(i\leq h\). The
initial \(i\) steps are odd and end at
\(x_i=a_0n+c_0\), with \(a_0=(3/2)^i\), \(c_0=a_0-1\).
Follow any fully guarded inverse path with at most \(k+i\) odd
inverse steps, maintaining its actual state as \(z=an+c\).
After \(d\) inverse odds, \(v_3(an)=k+i-d\geq0\); hence
\(an\) and \(c\) have only powers of two in their denominators.
The inverse updates are

\[
 (a,c)\mapsto(2a,2c),\qquad
 (a,c)\mapsto(2a/3,(2c-1)/3).                          \tag{4}
\]

For the first \(j\leq i\) inverse steps,
\(c\geq(3/2)^{i-j}-1\geq0\). Each step removes a factor of
two from any denominator, so after \(i\) steps \(c\) is integral.
Thereafter a permitted odd update with \(c\geq0\) must have
\(c\equiv2\pmod3\), and preserves nonnegativity. Also
\(D=a-c-1\) starts at zero and updates as
\(D\mapsto2D+1\) or \(D\mapsto2D/3\). Thus
\(a\geq c+1\geq1\), \(z\geq n\), and the relative clock
is at most one, regardless of inverse length.

For any fixed \(H,K\), choose a positive CRT lift
\(n\equiv-1\pmod{2^H}\), \(n\equiv0\pmod{3^K}\).
Through every \(t\leq H\), this defeats every competitor with
\(P\leq t+K\), with no length bound. Examples for
\((H,K)=(3,2),(5,4),(8,6),(12,8)\) are
\(63,1215,110079,9441279\). Their physical heights escape;
they are not one fixed bounded source surviving forever. This is the
native shortcut form of the bounded valuation obstruction, also
recorded as L5053 in interpretive context; its proof is included here
and no unbounded conclusion is imported.

A finite source-level list of literal strict-gain or smaller-source
pairs cannot cover every positive start: choose \(H\) beyond its
source-word lengths and \(K\) beyond its competing counts. The
CRT lift defeats every initial rule. Composition cannot supply a
missing first application. Later adaptive applications with the
incoming clock retained are outside this obstruction.

The formal ternary points \(\xi_i=(3/2)^i-1\) similarly satisfy
\(K(\xi_i)=(3/2)^i\). Here is an all-length argument. A putative
larger clock has length \(M\geq i\); its integral source, obtained
from the full guard, is less than one and hence nonpositive. After
\(M-i\) forward steps it is still a nonpositive integer. Any final
\(i\) affine branches at an input at most zero attain at most
\((3/2)^i-1\), with equality only from zero and all odd branches.
Reaching zero through the earlier integer path forces that earlier
path to consist of zero states and even branches. Its multiplier is
at most one, contradicting the larger clock. The all-odd word attains
equality. This formal source is zero ternarily and minus one in the
binary parity coordinate; it is not a positive integer.

## Fractional carry and cost repayment

To beat the valuation obstruction at an all-odd prefix \(i\), a
path needs more than \(k+i\) inverse odds. At the first such step,
\(an\) and \(c\) acquire cancelling nonintegral ternary parts.
The full guard then uses the actual unit \(n/3^k\). The invariant
\(D\geq0\) persists, so \(a<1\) requires \(c<0\).
Neither entry into the fractional phase nor negative carry suffices.

At a first odd backbone step, the side predecessor is \(3n+1\)
with constant term one. The inverse carry cycle \(1\to2\to1\)
multiplies \(a\) by \(4/3\) and consumes a source factor three.
After \(k+1\) such cycles the state is \(B+1\), where
\(B=4^{k+1}(n/3^k)\). The available odd inverse run has length
\(r=v_3(B+2)\), and yields

\[
 y=\frac{2^r(B+2)}{3^r}-1,\qquad
 a=\frac{2^{2(k+1)+r}}{3^{k+r}}.
\]

For 81 this gives \(1025\to303\), \(r=3\),
\(a=8192/2187>1\). For 511 it gives \(2045\to1363\),
\(r=1\), \(a=8/3>1\). Both legal continuations lose.

More generally, allow any integer-carry head, then one final odd run.
At most \(k+1\) odds occur before the fractional run on these
first-edge fixtures. The complete gain certificates require total
counts at least 32 and 15, so the final run must have length at least
27 and 14. A positive integer source after \(r\) consecutive odd
inverses is at least \(2^r-1\), which exceeds the respective
physical caps. Thus this entire one-final-run repair fails, across
all head lengths. Further fractional alternation is necessary.

## Exact tests of multiple runs

An inverse search can budget the number of times it doubles when
an odd inverse is eligible. Forced doublings cost no skip. A multiple
of three can only double thereafter, and repeated states with the
same skip count and no better clock are dominated. Exhausting this
search gives:

| Source | Completely exhausted budgets without gain | First successful budget | Source found |
| --- | --- | --- | --- |
| 81 | 0, 1, 2, 3 | 4 | 71 |
| 511 | 0, 1, 2 | 3 | 447 |

No search cutoff fires. These are finite policy results, not a
universal bound on skipped opportunities.

Avoiding multiples of three does not suffice. From 122, the reverse
word 001010101 reaches 769 at relative inverse coefficient
\(a=256/27\). Completing all sources through 769 proves
\(\kappa(769)=81/32\), attained by source 303 with length five
and count four. Every continuation of this entire branch therefore
has relative gain at most \(2187/8192<1\). A successful path must
skip the legal odd inverse \(1154\to769\).

Likewise, from 767 the reverse prefix 0011 reaches 1363 at
\(a=8/3\). Completing all sources through 1363 proves
\(\kappa(1363)=27/16\), attained by 807 with length four and
count three. Every continuation has relative gain at most
\(81/128<1\). The successful path must skip \(2045\to1363\).
Both rejected states are nonzero modulo three.

The successful words have these affine milestones:

| Source | First fractional carry | First negative carry | First coefficient below one |
| --- | --- | --- | --- |
| 81 | Reverse step 13, count 6: \(z=1367,a=4096/243,c=5/3\) | Step 20, count 11: \(z=719,a=524288/59049,c=-137/729\) | Step 50, count 32: \(z=71\) |
| 511 | Reverse step 6, count 2: \(z=5453,a=32/3,c=7/3\) | Step 9, count 5: \(z=1615,a=256/81,c=-1/81\) | Step 23, count 15: \(z=447\) |

Negative carry alone cannot certify viability. The legal reverse
continuation 1101101111 from the displayed 719 state reaches 111,
with \(a=2^{29}/3^{18}>1\) and \(c<0\). Every further inverse
step doubles, so no strict gain is possible from that negative-carry
state. This refutes the universal negative-carry sufficiency claim;
it does not claim that the earlier state 719 has no successful branch.

The natural credit \(r=-c/a\) is preserved by doubling and increases
by \(1/(2a)\) under an odd inverse. Positivity gives only
\(r\leq n-1/a\). This upper budget does not select a branch or
force enough credit to make \(a<1\).

## Other local identities and their limits

If \(t_i\) is the input time of the \(i\)-th odd step, then
for \(j\leq O_s\),

\[
 x_s\equiv\sum_{i=O_s-j+1}^{O_s}3^{O_s-i}2^{t_i-s}
          \pmod{3^j}.
\]

Earlier terms vanish. Consequently a side \(3x_s+1\) needs the
backbone residue to one less ternary digit, whereas \((x_s-1)/3\)
needs one more. This is a guard identity, not extra randomness.

At \(z\equiv7\pmod9\), L6008's branching identity reduces to

\[
 \kappa(z)=\max\left(1,\frac{\kappa(16z)}{16},
                   \frac3{16}\kappa((16z-1)/3)\right).
\]

The discarded intermediate child \((4z-1)/3\) is a multiple of
three and has clock one. The surviving deeper branch cannot be
discarded as well.

For \(x=c2^k-1\), positive odd \(c\), \(k\geq1\), and
\(3^kc\equiv3\pmod4\), the words \(1^k01\) from \(x\)
and \(1^{k+1}00\) from \(2x+1\) meet at
\((3^{k+1}c-1)/4\). Their counts are both \(k+1\), and their
lengths are \(k+2,k+3\). Direct affine substitution and parity
give the identity, including \(x=1\) as a fixed-time equality.
On a nonrepeating backbone its side contribution only yields
\(\beta\geq1/(2A_r)\); the run gain cancels. Reciprocal-clock
summability already permits this scale, so it supplies no contradiction
to L6009.

## Remaining implication and controls

**[GAP FRACTIONAL CONTINUATION]** On a fixed positive minimum-completion
backbone, use bounded physical height and the actual source unit to
force a fully guarded, possibly nonperiodic inverse continuation whose
total clock exceeds the incoming clock. This implication is unknown,
not refuted. Given the existing normalization, it has no-divergence
strength; it is not a new strictly weaker keystone. The cycle part
of the whole conjecture remains a separate obligation.

A next direct construction must use higher source digits to choose
fractional-carry branches and pay the cost of skipped odd opportunities.
Its first tests are the entire losing branches 769 and 1363 alongside
the successful sources 71 and 447. It must also allow source 27's
visits to 31, 47, and 251, with first gain at time 59,
\(23=T(15)\), and \(\Theta=2^{58}/3^{36}\). Completed sources
through 29 and \(L_t<30\) certify no gain before that time. The
39-symbol join above remains valid. Expanding periodic zero-saving
words escape bounded physical source height and do not refute this
fixed-source question.

The [original transport screens](fresh_side_clocks.md) retain the
115/57 survivor counts and the \(N=16\) removal deficit; no
probability model or changed annular weight replaces them. The
\(3x-1\) cycle \(5,7,10\) gives stopped quadratic rate
\(1/36\); the \(5x+1\) cycles through 13 and 1 give lower rate
\(1/9800\). The former is the positive fixed-point exception in
L6011; the latter still lacks the rare-head premise used by L6009.
Neither control is excluded by the results here.

Periodic repetition, finite initial libraries, one-final-run repayment,
and negative-carry sufficiency fail at their stated scopes. Arbitrary
nonperiodic words and a new first-entry lower estimate remain possible.
The useful retained object is an unbounded choice problem with exact
source guards and whole-branch counterexamples, not an all-word census
or a proof of JOIN.
