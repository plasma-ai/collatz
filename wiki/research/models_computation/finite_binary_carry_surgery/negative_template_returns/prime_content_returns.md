---
name: research/models_computation/finite_binary_carry_surgery/negative_template_returns/prime_content_returns
desc: "Fixed slope content permits guarded maximum descent and denominator cancellation while a denominator-divisor obstruction still limits universal selection."
tags: []
sources: []
created: 2026-10-28T01:30:00Z
updated: 2026-10-28T01:30:00Z
---

# research/models_computation/finite_binary_carry_surgery/negative_template_returns/prime_content_returns

The target is exclusion of nonterminal positive integer cycles of the shortcut
map T. The constructions below are author-derived conditional results. They
do not supply a return decomposition for every ordinary source. The word and
height conventions are those of [[research/models_computation/finite_binary_carry_surgery/negative_template_returns/chart_calculus|chart calculus]].

## The smooth-slope obstruction has a precise boundary

For x=n/q in lowest terms, gcd(q,6)=1, consider F(x)=(a*x+e)/b, with a,b
coprime positive integers supported on two and three and e an integer. If
b divides a*n+e*q, the output still has reduced denominator exactly q.
Indeed gcd(a*n+e*q,q)=1, and b is coprime to q. An integral constant in this
form is necessary whenever F sends even one integer input to an integer.
The statement does not require the chart's fixed center to be integral.

For a fixed negative integer center v and two positive points n/q and m/q,
a smooth-slope chart between them exists precisely when

    core_6(n-v*q) = core_6(m-v*q),

where core_6 removes every factor of two and three. This tests all signed
exponents at once. No bounds on word length, relative clocks or windings enter
this necessary condition on a closed chain.

This restriction belongs to the slope class. More generally put

    rho = c * 3^r / 2^h,

with c positive and coprime to six. The relative clock equations still read
r'=r+k_out-k_in and h'=h+length_out-length_in. Thus c is constant along
class-identity chains. It is a new choice of slope class, not a free change of
content at an intermediate row. A closed chain still conserves total length
and odd count.

Let rho=a/b be reduced, b supported on two and three, and v integral. At a
rational input of denominator q whose b guard is paid,

    F(x)=v+(a/b)*(x-v)
    has reduced denominator q/gcd(a,q).

The proof is gcd(a*n+(b-a)*v*q,q)=gcd(a,q), followed by division by b,
which is coprime to q. On ordinary inputs q=1, every guarded output remains
an ordinary integer. This is a literal unit-map transformation; it does not
clear a denominator by replacing the map's offset.

## Complete fixed-content maximum returns

[[theory/models_computation/L8422_prime_content_maximum_returns/_index|L8422]]
proves complete ordinary-unit cyclic assembly and strict whole-maximum descent
for two N/P languages. Its proof prints both source/output words, the complete
guards, all prefix comparisons and the incoming-block divisibility argument.

| Center and slope | Source minimum and maximum | Output minimum and maximum |
| --- | --- | --- |
| -136, 53/256 | 120665/551, 181986766/551 | 146489/551, 11674708/551 |
| -91, 1349/1458 | 132977/551, 50155216/551 | 7055/29, 1577104/29 |

These rational calibrations increase the minimum and lower the whole maximum.
The second changes reduced denominator from 551 to 29 under the literal
unit map. It refutes denominator preservation for the enlarged slope class,
while leaving the smooth-slope theorem above intact. It cannot be used as
minimum descent. The output words and all rows are determined by the same
source; the numerator content is never changed freely at a join.

## The remaining denominator-divisor obstruction



With chart denominators supported on two and three, arbitrary numerator
content can only move a reduced rational denominator to a divisor. Closed
identities also preserve the type ratio. Among positive cycles of ratio
41/65 whose denominators divide 551 there is therefore a least whole
maximum. The [[research/models_computation/finite_binary_carry_surgery/negative_template_returns/supplier_controls|complete offset-551 census]] through numerator 165300 shows
that every such cycle has minimum at least 72409/551: a smaller minimum
would be one of the enumerated starts, regardless of its period.

Consequently a denominator-blind, ratio-preserving maximum supplier with
only a normalized threshold at most 72409/551 still fails on that extremal
class. The repaired constructions weaken denominator preservation; they do
not remove the need for an ordinary-unit selection input. This is not a
barrier to every threshold or to every negative-template mechanism.

## Controls and the supplier still missing

For T_s, the transported chart is s*v+rho*(x-s*v). At s=-1 it fixes the
corresponding positive native reference cycle; its negative-phase strict
inequality is lost. Thus the 3x-1 cycles through 5 and 17 are retained.
For multiplier five, N does not fix either chosen center, so T_N F=F T_N
already fails. The cycles through 13 and 17 remain. Terminal repetitions
and the rational cycle 5/7 have zero excess; rational 19/5 retains its
denominator and never supplies an ordinary source.

The new freedom is the fixed prime-to-six slope content, with odd
denominators paid by incoming source blocks when present. It is outside the
denominator-preserving smooth-slope obstruction. It is not a source
selector. Neither language covers arbitrary source words, and no rule
selects a content, compatible returns and height bounds from every complete
ordinary source. An arbitrary rational slope chosen after supplying a target
cycle would merely represent that target. The next hard input must select
these data from the one original source before assuming an output cycle.

[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/cyclic_guards_and_expansion|cyclic guards and expansion]] gives a source-carry selection rule on
another N/P language, the exact scope of cyclic odd-divisor guards, and
an expanding negative-one buffer with two infinite return families. Its
whole-maximum return covers the complete denominator-thirteen word while
raising its minimum. The universal original-source supplier remains open.

All statements here remain author-recorded. No universal cycle exclusion,
independent verification tier, or strictly weaker keystone is asserted.
