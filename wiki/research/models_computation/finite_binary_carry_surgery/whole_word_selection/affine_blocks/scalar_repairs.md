---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/affine_blocks/scalar_repairs
title: "Scalar block replacements and their prime resonance"
desc: "A complete-source 29/23 edit pays its native and height costs conditionally; additive and longer-run first tests identify the arithmetic repaired by dyadic affine maps."
created: 2026-10-28T12:40:00Z
updated: 2026-10-28T12:40:00Z
---

# Scalar block replacements and their prime resonance

## A whole-source scalar edit

Partition a positive native 3x+s source into odd-gap triples
(1,2,ell), ell>=1. A block from anchor X has next anchor

    X_next=(27X+23s)/2^(ell+3).

Replace each triple by (2,1,ell). The new numerator is 29 and the
anchor map is Y=29X/23. This equality intertwines every block and
closes around the complete source. The target is native exactly when
23 divides one source anchor, hence every anchor. The full source
equation has D X=s*23H for an integer H, so gcd(D,23)=1 is a
sufficient condition. It is not necessary and is not always available.

For N the maximum block anchor, provided N>=s/3, direct composition
gives the complete maxima

    M_source=(9N+5s)/4,
    M_target=(783N+667s)/368,
    M_source-M_target=9(5N-23s)/368.

The source maximum formula follows by comparing (9X+5s)/4 with
(27X+23s)/16 in each block; at the largest anchor the former wins.
The other phases are smaller. The target comparison gives the second
formula in the same way. A unit source anchor has X=11 modulo 16,
so X>=11 and the decrease is strict. With native output, the unchanged
source type pays unit nonterminality. Repeating the target pays the
full repeated numerator and denominator, without increasing least period.

The tails ell=(1,3) give source 1101110100 and target 1011101100
at offset D=295. Their starts are 989 and 1247 and maxima are
5078 and 4988. At ell=2, offset 5 and source anchor 23, the two
words describe the same cycle of maximum 58; this is exactly the
height equality N=23s/5.

## Exact resonance and a bounded additive repair

The source with ell=(1,3,2,2,2,2,2,2,2,2,2) has

    (p,k)=(55,33), D=30469736452408445,
    s=1324771150104715, X=5971937730721897,
    minimum=5530997337060377>3s,
    complete maximum=28615471697585534.

Here D is divisible by 23 and X is not. The scalar target has start
173186194190935013/23 and maximum 641595691099003732/23. It
contracts rationally but fails native integrality. This is an offset
counterexample to removing the prime guard, not a unit counterexample.

An additive attempt writes Y=(29X+c)/23. For target gaps
(a,b,L-a-b), a>=2, its numerator is B=9+3*2^a+2^(a+b), and
the exact unit recurrence for the carry is

    c_next=(27c+23(B-29))/2^L.

The carry must be even and c=-29X modulo 23. In the tested radius
|c|<=22 the phase caps hold for X>=19; ordinary source grammar
excludes X=11 in a nonterminal unit cycle, so X>=27 there. Indeed
the odd phases from 11 have gaps (1,2,3) and next anchor 5, whose
next gap is 4 and cannot begin another such triple. For Y>0 all
target peaks with a>=2,b>=1 are at most (27Y+29)/16. Its difference
from the source peak (9X+5)/4 is

    (45X-27c-207)/368,

which is positive for X>=19 and |c|<=22. This proves the local
cap used by that bounded repair, including the intermediate phases.
But a block of length L=4 only allows the triple (2,1,1), giving
c_next=27c/16. A run of t such blocks with even carries requires
2^(4t+1) to divide the initial carry. Thus no fixed finite radius
covers arbitrarily long nonzero runs.

Ordinary unit prefixes realize these local words: starts 27,91,5211
give respectively one, two, three copies of 1101 and odd endpoints
47,263,25049. None of these starts is divisible by 23. This refutes
the bounded local repair, not a theorem about closed hypothetical
unit cycles. The finite first tests retain radii 22,44,92 and block
lengths 4 through 9; their scope is exactly that state graph.

## Longer runs and the dyadic escape

For R=1101,

    S_(R^n)=23(27^n-16^n)/11.

For n=1,2 there is no tested scalar replacement with numerator
divisible by 23 and the stated strict local phase caps. At n=3,
U=R^3 has numerator 32591=23*1417, and two replacements are

    111110101011, numerator 26243=23*1141;
    111011011011, numerator 31211=23*1357.

All their phase caps hold for positive X,s after scalar substitution.
The latter map is Y=1357X/1417. It repairs the 23 resonance when
gcd(D,1417)=1, but introduces the factors 13 and 109 instead.
The finite tests at n=4,5 have 21 and 144 candidates under the same
criterion; these counts supply no unit theorem.

The dyadic affine map in
[[theory/models_computation/L9595_native_affine_block_descent/_index|L9595]]
uses the ordinary source prefix directly and removes both guards on
its stated language. Its native witnesses include D divisible by
23 and 13 with an anchor divisible by neither. The successful repair
therefore addresses the failed arithmetic step; it leaves source
coverage as a different, explicit open input.
