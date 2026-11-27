---
name: research/models_computation/recursive_source_guards/_relative_languages
desc: "Equal-odd cuts give finite bounded-excess relative languages, literal paying families and a coupled Haar bound with no original-source exhaustion consequence."
tags: []
sources: []
created: 2026-10-27T02:25:00Z
updated: 2026-10-27T02:25:00Z
---

# research/models_computation/recursive_source_guards/_relative_languages

***

The supplier in the [whole coverage sketch](_index.md) may change its
forward meeting, inverse clock and ternary allowance. The following
factorization makes one part of that search finite without assuming a
bound on the forward clock. The global fixed-original coverage link
remains open. All results here have author standing only.

## Equal-odd cut

Let S consist of prefixes (O^a1 E)...(O^ab E)O^c with every ai>=2.
Fix one actual positive odd source n and its literal S-prefix w with q
odd letters. A literal certificate m<n with affine slope delta<1 must
use more than q odd letters on the companion side, by
[[theory/models_computation/source_elimination/L5484_separated_even_reserve/_index|the separated-even inverse comparison]].
Cut its inverse word immediately after the q-th odd inverse. The proof
of that comparison gives either R=n or

    R=2^h n+c,       h>=1,       c positive odd,       c<5*2^h.

If the remaining inverse tail has e odd letters and r total letters,
then delta=2^(h+r)/3^e. Since r>=e, contraction forces
h<e log2(3/2). Thus at excess e<=E only finitely many relative forms
and finitely many inverse tails are possible, irrespective of the
original forward clock. If H is the greatest integer strictly below
E log2(3/2), there are at most 1+5(2^H-1) forms including R=n.
The inverse tail still reads the same original ternary coordinate, and
a positive affine intercept keeps its actual finite threshold.

At compared odd values X=2^h Z+c define N=3c+1-2^h. For source
odd gap g in {1,2}, if a=v2(N)<h+g and N>0, the literal successor is

    h'=h+g-a,       c'=N/2^a.

The companion's odd gap is forced to be a. If N=0, the next source O
and companion O E^h merge. Let phase p=0 force the next source gap 1,
and p=1 allow either 1 or 2. Set p'=1 for g=1, and p'=0 for g=2.
The S source begins at p=0.

For a state that can reach an equal-odd S-merger, the inverse proof gives
c<5*2^h in phase 0 and c<7*2^h in phase 1. Nonpositive h with a
nonzero carry and negative carries cannot be such ancestors. The two
critical rays are also rejected:

    (h,5*2^h-1,0) -> (h,7*2^h-1,1)
                  -> (h+1,5*2^(h+1)-1,0).

The other outgoing edge of the middle state violates the carry bound.
This ray has no finite terminal. These rejections apply to S-merger
ancestors, not to arbitrary paths after an EOE or EE exit.

## Closed finite languages

At E<=8 one has h<=4. The complete graph from all 75 nontrivial
initial roots has 158 states, maximum height six and no capped leaves.
Exactly six roots reach a terminal. Reading their winning subgraph gives
the following earliest merger prefixes:

| Relative | Source prefix |
| --- | --- |
| 4n+1 | O |
| 16n+5 | O |
| 2n+1 | O^a E O, a>=2 |
| 8n+5 | O^a E O, a>=2 |
| 16n+17 | OOE O^a E O, a>=2 |
| 16n+23 | OOE OOOE O^a E O, a>=2 |

These are complete languages for these six roots within S, not six
unguarded arithmetic classes. A shared continuation after an earlier
merger adds no new root. The trivial R=n is treated separately.

The retained certificate also starts all roots of height at most eight.
It has 5009 states, maximum height fifteen and 273 accepted roots.
The [evidence](evidence/_index.md) checks every edge, all initial roots,
forward closure of the losing set, and exact reverse reachability of
the winning set. No graph cap counts as a losing state. Finiteness for
every initial H remains unproved; these two finite certificates are not
an induction on H.

## Literal payment beyond the original reserve

For c=17 and c=23 the two last relative families have respective
companion words

    OEOEOEE O^a EE,
    OOOEOEOEOEE O^a EE.

Each has the same odd count as its source and four additional letters.
Seven odd inverses from 16n+c are legal exactly on these guards:

| c | Original ternary guard | Smaller companion |
| --- | --- | --- |
| 17 | n=819 mod2187 | (2048n+117)/2187 |
| 23 | n=1092 mod2187 | (2048n+885)/2187 |

The thresholds are 117/139 and 885/139 respectively, automatically
satisfied by the positive classes. Both classes have 3|n, so the
original rank is n+1 and a smaller odd companion pays canonical rank.
CRT with the actual binary words gives complete infinite guarded
families. Eight inverses instead give n=819 mod6561 with companion
(4096n-1953)/6561, and n=3279 mod6561 with companion
(4096n-417)/6561. Their nonpositive intercepts remove the positive
threshold, but they are narrower ternary subfamilies.

The first paying witnesses for the seven-inverse families include
n=193275,m=180991, clocks 7/18, first forward rank decrease 11; and
n=12399195,m=11611135, clocks 11/22, first forward rank decrease 19.
The n=82011,m=76799 witness has clocks 13/24 and first forward rank
decrease 30. Its alternative companion 51199 is in the same canonical
fiber; the smaller excess is a calibration, not new source coverage.

[[theory/models_computation/source_elimination/L5487_fixed_excess_return/_index|The relative 128n+219 supplies an unbounded number of S blocks at fixed excess twelve]].
Its OOOE/OOEO return cancels the block parameter before the terminal.
Thus there is no universal requirement that inverse excess grow with
that parameter. The family's original ternary class is
n=116251 mod531441. Enumerating all contracting tails with excess at
most twelve across the complete height-eight graph leaves exactly this
one relative on that class. Its actual complement n=19248127 begins
with ten O letters and leaves the relative's winning S-language. This
rules out the bounded-excess selector on that complement, not selectors
with larger excess or a later EOE/EE meeting.

## Coupled probability bound and its precise limit

Let b be Haar distributed in Z_3. For a fixed inverse word of length r
and k odd inverses, legality has probability 3^(-k). For 1<lambda<2,
put r_lambda=2^(-lambda)(1+3^(lambda-1))<1. Summing the nonnegative
multiplier weights over all words gives

    E #{legal words with 3^k/2^r >= G}
        <= G^(-lambda)/(1-r_lambda).

This first-moment calculation needs no independence between words.
The inequality r_lambda<1 follows from strict concavity of
x^(lambda-1) at 1 and 3. It bounds slopes, not every path to a small
integer without an additional carry estimate.

A fixed forward word w with q odd letters sends Haar b to
(3^q b+s_w)/2^t, which is Haar on one coset modulo 3^q. A subsequent
fixed inverse word with k>q odd letters therefore has original-variable
legality probability either zero or 3^(-(k-q)); with k<=q it is zero
or one. For w=OOE, its reverse EOO is always legal. Treating this
endpoint as fresh Haar would incorrectly assign probability 1/9.

The relative cut repairs that marginal-law problem: for every fixed
R=2^h b+c, R is Haar because 2^h is a ternary unit. There are at
most 5*2^(h-1) eligible c at height h. Summing the first moment over
all forms with h>H gives the valid bound

    5/[2(1-r_lambda)] *
    2^((1-lambda)(H+1))/(1-2^(1-lambda)).

This even counts binary-inadmissible roots, so it is uniform in the S
word. It implies a finite number of legal contracting tails over all
these potential roots for almost every ternary b. It does not imply
positive uncovered measure: one tail may suffice for coverage. Nor does
positive uncovered measure at a finite E imply a positive limiting
measure. The events v3(b)=e, e>=0, have summable probabilities, cover
every nonzero b once, and leave positive uncovered measure at every
finite stage. They refute that probabilistic inference.

Most importantly, original-source atoms are not Haar mass. No conclusion
here excludes unresolved transitions for one specified positive integer.
A return to a fixed bounded interval infinitely often would force an
eventually periodic orbit, by finiteness of that interval. Subgeometric
unbounded behavior is not such a return. An infinite S path would grow
at least as (3^(2/3)/2)^t n; this consequence does not exclude an
integer realizing the path. The next live construction is the
[same-companion guard recursion](_guard_closure.md), with its exact
fractional exit retained.
