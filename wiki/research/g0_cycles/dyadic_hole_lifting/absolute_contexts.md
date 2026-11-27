---
name: research/g0_cycles/dyadic_hole_lifting/absolute_contexts
desc: "Absolute arithmetic cylinders retain real placement, glue at sufficient depth, and expose the remaining strict exclusion beyond shallow ordered and balanced paths."
tags: []
sources: []
created: 2026-10-26T19:00:00Z
updated: 2026-10-26T19:00:00Z
---

# research/g0_cycles/dyadic_hole_lifting/absolute_contexts

***

The [[research/g0_cycles/dyadic_hole_lifting/_index|whole-target sketch]]
remains open at uniform exclusion for the full integer return graph.
The results here are author-recorded. They retain the absolute source
residue and real interval, not just differences between two readings.
This gives an exact implementation of compatibility, but does not
exclude its integral case.

## Pairwise arithmetic has a precise, limited redundancy

For an exponent word w write 2^E T_w(x)=3^K x+C(w). At two
cyclic readings u m v and u m' v with |m|=|m'| and E(m)=E(m'),
the full conductors are the same D=2^E-3^K, and

\[
 D(x_j-x_i)=2^{E(u)}3^{|v|}(C(m')-C(m)).
\]

This follows by composing the prefix, middle and suffix and cancelling
the common terms. It does not make one integer difference equivalent
to full conductor divisibility. The word (1,1,3) has rational cycle
(19,31,49)/5: its last minus first state is 6, but no state is integral.

If two distinct readings share m past exponents and f future
exponents of sum A, ordinary integrality would force their difference
to be a nonzero multiple of 2^(A+1)3^m. Following the shared future
gives the exact identity

\[
 \frac{|x_i-x_j|}{2^{A+1}3^m}
 =\frac{|x_{i+f}-x_{j+f}|}{2\,3^{m+f}}.
\]

Thus this two-sided pair spacing is the corresponding longer-past
spacing at the shifted pair. The distances must be those of the actual
pair, or of the same transported class. Replacing them by the unrelated
spread of the whole orbit weakens the test. This identity says nothing
against retaining absolute residues and their real intervals.

The five explicit words `seed_0` through `seed_4` in
`evidence/assets/context_words.json` each have K=306,E=485 and a
primitive literal rational cycle with gcd(C,D)=1. The names are only
identifiers; the input contains every exponent and needs no random
generator. For each word the checker examines all 46665 pairs and
their maximal matching past and future contexts. The full two-prime
test also removes every factor of 2 and 3 in the numerator of the
actual rational difference before comparing its absolute value with 1.

| Word | Failing context pairs | Failing full two-prime pairs | Top holes |
| --- | ---: | ---: | ---: |
| seed_0 | 10 | 29 | 6 |
| seed_1 | 21 | 28 | 3 |
| seed_2 | 0 | 0 | 1 |
| seed_3 | 10 | 13 | 1 |
| seed_4 | 8 | 17 | 1 |

The surviving pairwise control still fails the ordinary integer test

\[
 0<x_{236}+x_{255}-x_{142}-x_{178}<1.
\]

It also fails an absolute proper-prefix test. Its only top hole is
at position 91 and H=35. The next 20 exponents are
(1,2,3,4,2,2,1,4,1,1,1,1,2,2,1,2,1,2,2,1), with sum 36.
They require the source residue 128473923595 modulo 137438953472,
which has no representative in [34359738368,68719476736).
The retained comparison word labelled L2171 has its sole top hole
at position 57,H=40. Its next 21 exponents, sum 41, require residue
2411816634039 modulo 4398046511104, outside
[1099511627776,2199023255552). Only this directly reconstructed
prefix obstruction is used here; no broader standing of that
comparison word is presumed.

## Absolute cylinders and complete guards

For a future f of exponent sum A, and a past p of length m and
sum B, the exact integer source conditions are

\[
 x\equiv(2^A-C(f))3^{-|f|}\pmod{2^{A+1}},\qquad
 x\equiv C(p)2^{-B}\pmod{3^m}.
\]

Their intersection is a unique residue modulo 2^(A+1)3^m.
Intersect it with the true source interval and every real guard
pulled back along the same affine prefixes. This is an exact integer
path test even when the context occurs only once.

[[theory/g0_cycles/L2284_guarded_boundary_gluing/_index|L2284]]
proves that the mixed p/f cylinder maps bijectively to the odd
past-pf cylinder, including its absolute residue. Its modulus becomes
2*3^(m+|f|), and its real interval must become T_f(I). The same
statement holds for odd qx+c. The transport eliminates redundant
arithmetic notation, not absolute placement information.

The same claim proves a complete boundary test. At b=2^H, cut at
every old hole and retain its full return word, all intermediate
binades, no-hole guards and the ceiling 4b. Include the endpoint's
next exponent 1. If

\[
 12\,3^m\ge2b+1,
\]

then nonempty integer cylinders at every cut force all chosen paths
to join exactly. Endpoint differences are multiples of 4*3^m,
but both endpoints lie in J=[(4b-1)/3,2b), of width (2b+1)/3.
Uniqueness of the full affine fixed point recovers the given cycle.
This statement applies to every complete return word, however long.
It has no alphabet or ordering hypothesis.

The following finite tests include every outgoing binade and the
extra target exponent. Incoming depth counts odd exponents.

| Candidate | H | Holes | Sufficient depth | First empty depth |
| --- | ---: | ---: | ---: | ---: |
| seed_0 | 29 | 6 | 17 | 0 |
| seed_1 | 28 | 3 | 17 | 0 |
| seed_2 | 35 | 1 | 21 | 0 |
| seed_3 | 28 | 1 | 17 | 0 |
| seed_4 | 34 | 1 | 20 | 0 |
| L2282 sparse | 14 | 105 | 8 | 4 |
| L2282 dense | 14 | 105 | 8 | 4 |
| L2171 comparison | 40 | 1 | 24 | 0 |
| 34-step shadow | 10 | 1 | 5 | 0 |
| (1,12,1^17,1,14,1^20) | 18 | 2 | 10 | 0 |

The two 105-hole inputs are precisely the recipes in
[[theory/g0_cycles/L2282_guarded_rational_return_controls/_index|L2282]].
Every pointwise gate is occupied through depth 3, but the chosen paths
need not join. One sparse choice is 22427→33641→25231, whereas
the next chosen source is 21883. The defect 3348 is 31*(4*3^3).
The dense example has 22619→33929→25447 with the same next source.

## Two other exact gluing forms

For q=3 or 5 and c=+1 or -1, let a positive rational odd cycle
have all states in [1,M], where M is an integer. Choose m with
4q^m>qM+|c|. At every position take its m-step past, its next
single exponent, and an integer representative y_i in [1,M].
Its literal image z_i is positive and odd. Past transport makes
z_i-y_(i+1) divisible by 2q^m. Both values are at most
max(M,(qM+|c|)/2)<2q^m, so they agree. Unique affine closure
again recovers the given rational cycle.

An adaptive 3x+1 form uses each true binade [U_i/2,U_i) and the
least m_i with 3^m_i>U_i. Since x_(i+1)<=2x_i, one has
U_(i+1)<=2U_i and m_(i+1)<=m_i+1. For a representative y_i,
its image satisfies 0<z_i<2x_(i+1)<2U_(i+1). The difference
from y_(i+1) is a multiple of 2*3^m_(i+1)>2U_(i+1), hence
zero. Because 3^m_i>U_i, the only possible representative is
the least ternary residue itself, checked for oddness, its binade
and the prescribed next valuation. Neither version proves an empty
class for a hypothetical nontrivial integer cycle.

Depth cannot simply be held fixed: w=(1,2,1,2,2) has rational
states (319,485,367,557,421)/13. Its depth-one past/one-future
binade classes contain respectively 19,41,19,41,49. These
representatives do not join.

## The proper-prefix and ordered repairs

The input `shadow` is a 34-step word of exponent sum 54. Its
rational fixed point is 2098245288292490609/1337216809815415,
and its whole cycle has just one old hole at H=10. The ordinary
integer 1623 follows the entire word to 1619, below 4096 and
with no intermediate old hole. Thus an empty future-only source
class need not appear before the complete return; the first empty
cyclic future prefix here has length 36. Its entrance residue for
the 34-step word is 1623 modulo 2^55.

This integer path is in the coarse guard union, but not the same
fine binade cell as the rational cycle: at positions 4 and 21 its
states are respectively 257 and 263, while the rational states
lie in [128,256). This explains why the guarded table rejects it
at incoming depth zero. No early-rejection theorem follows.

Ordered source selection is stronger than pointwise occupancy.
Sort the cuts by their rational source, then choose the least
available integer strictly above the preceding choice. Every
other increasing choice is componentwise at least this greedy
one, by induction, so failure certifies no ordered selection.
Both 105-hole controls fail this test already at depth zero.

Nevertheless
[[theory/g0_cycles/L2285_ordered_balanced_return_paths/_index|L2285]]
provides 32927 actual integer returns at H=32 which have five
prescribed incoming odd steps, every incoming and outgoing binade
and hole guard, both strict endpoint orders, and equal source and
target totals. There remain 31361 unequal joins. This tests the
successive repairs using ordinary integer paths, not relaxed affine
edges. It refutes precisely that shallow substitute for closure.
It does not pass all longer-context tests and does not refute a
period-dependent or height-dependent context supplier.

The boundary also has a genuine all-new-odd case. The rational
word (1,2,2), with states (23,37,29)/5 in [4,8), has no old
hole at H=1. A top-hole argument alone cannot cover every rational
word. For the desired integer induction the separate single-binade
exclusion remains necessary at its stated scope.

## A minimum decoder does not supply strict exclusion

Rotate a positive rational qx+1 cycle to its minimum x>=1.
For its full word of K steps write T_w(t)=lambda*t+B,
lambda=q^K/2^E<1. Every nonempty suffix slope is below one:
the suffix takes a state at least x to x with positive intercept.
The composition identity expresses B as 1/q times the sum of
these K slopes, so 0<B<K/q.

If an ordinary odd n in x's binade follows the whole word, its
integer defect d=T_w(n)-n satisfies

\[
 d=(1-\lambda)(x-n),\qquad |d|<B<K/q.
\]

The strict bound uses 0<n<2x. If n also has the prescribed
m-step past residue, then q^m divides d, because 2^E-q^K
is a unit modulo q. Both endpoints are odd, so d is even.
The condition 2q^m>=K/q forces d=0. This is another full-period
decoder with logarithmic extra information, of the kind already
provided by
[[theory/g0_cycles/L895_minimum_parity_decoder/_index|L895]].
It supplies no proper-prefix rejection. Positive forcing is used
in the suffix bound; that proof does not apply unchanged to 3x-1.
The 5x+1 integer cycles pass the decoder.

The stronger demand that the least complete binary parity residue
exceed every nontrivial rational cycle minimum is the open
coefficient-stopping agreement assertion characterized in
[[theory/g0_cycles/L896_minimum_residue_stopping_equivalence/_index|L896]].
It cannot be presumed as a consequence of decoding. The finite
first test checks every odd n from 3 through 199999: at the first
shortcut step whose multiplicative coefficient is below one, its
value is below n. This is a bounded test of that existing open
assertion, with no uniform consequence.

## Exact remaining supplier

At sufficient depth compatibility equals a literal closed integer
orbit. A proof of L526 must still exclude the nontrivial zero-defect
case. Pairwise transport, absolute transport and decoding do not do
this. The order and aggregate-balance substitutes have explicit
counterexamples. None is a barrier theorem against every possible
nonlocal carry or language inequality.

A restricted family has a useful conditional size interface. Suppose
all old suffixes after a top exit consist of exponent-one steps.
If an actual old minimum a and its next hole y have
a+1=2^(r+2)t and y+1=4*3^r*t with integer t>=1, then
3^5<2^8 gives 64(y+1)^5<=(a+1)^8. With X<3(y+1) this
implies X<2(a+1)^(8/5). Combining this with the
[[research/g0_cycles/dyadic_hole_lifting/context_complexity|qualified minimum bound]]
a<174K^(143/10) yields X<2^14 K^23. This conditional
interface does not cover an old suffix with another exponent above
one; that coverage is an additional gap.

For this restricted family, distinct ordinary states require distinct
past contexts once 3^L>2^14 K^23. A uniform context-count bound
N(L)<=A exp(hL), with h<ln(3)/23, would contradict K distinct
contexts for sufficiently large K, leaving an effective finite
remainder to settle. No such bound or remainder is proved. The large
ordered control does not refute this proposal, because it fails
long-context tests.

The next concrete supplier test is therefore a context count at
depth growing with period, using exact full return labels and their
overlaps. First compare its realized contexts with the threshold
L=ceil(log_3(2^14 K^23))+1 on the compact P/R control and
changing-drop word. Then seek a restriction from ordinary closure
that forces sufficiently small complexity; extending it to arbitrary
old suffixes remains essential. Without that uniform restriction,
larger finite censuses do not advance the strict exclusion.

A general Fourier prohibition is likewise unwarranted. For residues
5 and 4 modulo 7, arising from the two rotations of (1,3), the
collision energy is 2. Character orthogonality and Cauchy-Schwarz
bound the number of zero residues by (2+sqrt(60))/7<2. Since
an integral word would make both cyclic readings zero, this bound
already excludes it. A triangle bound need not fall below one when
rotation multiplicity makes the relevant threshold two. This is a
small refutation of that claimed prohibition, not a uniform supplier.

## Evidence and controls

The [[research/g0_cycles/dyadic_hole_lifting/evidence/_index|local entry point]]
reconstructs all listed short inputs, their pair and prefix witnesses,
2433 absolute transports, guarded boundary cells and minimum decoders.
The words are explicit inputs; scripts read no history or private
paths. The large ordered and balanced construction is checked by
L2285's separate entry point from its compact formula.
The 3x-1 cycles through 5 and 17, and 5x+1 through 13 and 17,
survive all applicable transport and gluing checks. The missing strict
step must distinguish q=3,c=1; compatibility alone does not.
