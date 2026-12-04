---
name: research/models_computation/finite_binary_carry_surgery/negative_template_returns/cyclic_guards_and_expansion
desc: "A synchronous pointwise obstruction and exact cyclic divisor law delimit source-carry and expanding-chart maximum returns."
tags: []
sources: []
created: 2026-10-28T01:30:00Z
updated: 2026-10-28T01:30:00Z
---

# research/models_computation/finite_binary_carry_surgery/negative_template_returns/cyclic_guards_and_expansion

The target is L526. These are author-derived conditional constructions and
obstructions. They do not select a complete return decomposition for every
ordinary source. The word convention and closed-type argument are those of
[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/chart_calculus|chart calculus]]. All source and output offsets remain literal +1.

## Synchronous pointwise contraction cannot be the height argument

Let two positive rational cycles have emitted words w,u of the same length p
and odd count k, allowing repeated primitive words. Put D=2^p-3^k>0.
There is a synchronous phase at which the output value is at least the
source value. In particular, strict pointwise decrease at every synchronous
row is impossible, even with arbitrary negative rational centers.

Proof: let d_j be the output odd count minus the source odd count through
position j, and rotate both words at a maximum of d_j. Since d_p=d_0,
every output prefix now has at most the source prefix's odd count. If the
successive one positions are b_r for the output and a_r for the source,
then b_r>=a_r. The carry formula

    C_w = sum_r 3^(k-1-r) * 2^a_r

gives C_u>=C_w. The two positive fixed points at this phase are C_u/D
and C_w/D. For different rotated words at least one comparison is strict.

Consequently a closed synchronous chain with all centers negative and all
slopes between zero and one cannot have a positive source. This explains
the empty positive part of the one-letter native-switch test; it is not a
finite-catalogue inference. Unequal clocks and comparison with a different
actual source row escape this theorem. Whole-maximum decrease is not
pointwise decrease.

## What the cyclic source pays in an odd denominator

Suppose a complete formal return identity maps an integer source fixed
point x to y=(a*x+e)/b, with a,e integers and b>0, and the output has
type (p,k). Its fixed point also has the form C_u/D, D=2^p-3^k.
Thus the reduced denominator of y divides gcd(b,D). In particular,
gcd(b,D)=1 forces y to be an ordinary integer. The fixed point of a
parity word has its prescribed physical parities, so this also pays the
literal output when the complete word identity has been established.

For F=v+(a/b)*(x-v), v integral and gcd(a,b)=1, the denominator is
exactly b/gcd(b,x-v). Therefore b/gcd(b,D) divides x-v automatically;
the prime powers shared by b and D still need their original-source guard.
At a prime with valuations e in b and f in D, closure forces at least
ell^max(e-f,0) to divide x-v. It need not force ell^e.

There is a literal ordinary-source counterexample to omitting the residual
guard. Use x=2, source word 0101 (two terminal traversals), output word
1001, and F=(146x-61)/147, centered at -61. The exact return identity
holds, but F(2)=11/7. Here D=7, and 147/7=21 divides x+61=63 while
147 does not. A fractional output has not become a unit integer cycle.

The coprimality criterion is a guard consumer, not a source selector. If a
slope is chosen only after supplying a desired output word, checking it can
merely re-express that output's integrality. A useful construction must
produce the word and its height inequalities separately.

## Complete repairs with source-paid heights

[[theory/models_computation/L8423_source_carry_maximum_return/_index|L8423]]
uses the source carry of P=011100011 at -37 to select a changed output
word and slope 721/729. The actual two incoming blocks force the whole
odd divisor. It proves maximum descent on its complete N/P language,
repairing a candidate slope 134/135 whose prime-five guard was not paid
for every block count. Its proof states that failed guard at its exact scope.

[[theory/models_computation/L8424_expanding_negative_one_returns/_index|L8424]]
proves maximum descent for F=(5x+1)/4 on a language with two infinite return
families and two additional blocks. Source peaks after actual future odd
steps pay chart expansion. The source word R=111100111111011011010000 is
a rotation of N^4 J. Its rational minimum increases from 131/13 to 227/13,
while its maximum decreases from 2786/13 to 1202/13. Primitive period drops
from 24 to eight; emitted total type stays (24,15).

The minimum-based denominator-thirteen obstruction therefore remains true.
This repair changes the whole-maximum language, not the extremal order.
Neither result selects a decomposition for every ordinary source.

## Exact failures of stronger suppliers



Initial height control is not full height control. For the ordinary input
43, F(43)=54. The source prefix to its first drop is
43,65,98,49,74,37, with maximum 98. The output orbit from 54 reaches
4616. This refutes the proposed bound by the source's first excursion;
it is a finite integer path, not a cycle counterexample.

Immediate terminal recovery also fails: source 3 maps to output 4, which
reaches 1 after two steps while the source is then 8. A later faithful
recovery theorem is still open; it does not follow from the local chart.

An expanding native template cannot be accepted from one calibration.
At -17, F=(25x+153)/16 gives the exact returns

    N=11110111000 -> N;
    P=11111000    -> 01111010.

The single-P rational cycle maps 211/13 to 454/13 and lowers the
maximum from 1688/13 to 1202/13. But NPP has source maximum
3081028888/5077565 and output maximum 1040508272/1015513, which is
larger. More generally, every positive cyclic N/P word containing N has
all boundary values above the P fixed point 211/13: otherwise tracing
a minimum boundary backwards forces equality and only P blocks. P then
decreases boundary values and N increases them. A largest boundary follows
N. Both source blocks have their peaks exactly three divisions before
their endpoints, so the source maximum is eight times this boundary.
The corresponding N-output peak is eight times F of that boundary and
is larger. Thus this entire proposed N/P maximum supplier fails whenever
N occurs. Changing only the output of P cannot repair the offending N
peak. A different chart before N is needed. The negative-one buffer above
has a different peak payment and is outside this obstruction.

For the expanding negative-one chart, all five periodic images on the
131/13 cycle have primitive period eight, not 24. A checker demanding
equal primitive periods would miss the successful J return. At each paid
phase of the seven recorded denominator-551 cycles, however, F(x) is
transient, not periodic. This excludes a closed chain beginning at those
exact F charts at every winding; it says nothing about other contents or
negative phases. The 211/13 cycle also has no periodic image at its paid
F phases. All these computations are controls, not integer sources.

The 3x-1 cycles through 5 and 17 and the 5x+1 cycles through 13 and 17
remain. For multiplier five even T_1 F=F T_1 fails, with constant
discrepancy 1/4. At offset -1 the positive-source multiplier and the
strict height comparisons used here are different. Rational 19/5, 5/7,
terminal repetitions and scaled offsets are never promoted to original
unit integrality.

## Remaining link

The two-block carry rule supplies one content and complete returns on
its N/P language. The expanding buffer supplies a source-derived initial
chart, two infinite return families and the complete R return. Neither
proves that an arbitrary extremal unit source admits a full decomposition
at some phase. Its actual future must pay the return, every intermediate
height, and the last cyclic join. The denominator-divisor control from
[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/prime_content_returns|prime content returns]] still applies to the new smooth-denominator
constructions. No unit-specific global selection theorem or target proof
is claimed.
