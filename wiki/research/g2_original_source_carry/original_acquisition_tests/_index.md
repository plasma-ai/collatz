---
name: research/g2_original_source_carry/original_acquisition_tests
title: Completed deposits and guarded original acquisition
desc: Exact first tests of a block-expansion repair and original-price inverse acquisition, with their remaining coverage and continuation gaps.
created: 2026-10-28T06:13:24Z
updated: 2026-10-28T08:51:40Z
---

# Completed deposits and guarded original acquisition

[[research/g2_original_source_carry/_index|..]]

[[research/g2_original_source_carry/original_acquisition_tests/evidence/_index|evidence/]]: Exact replay of guarded block products, original-source inverse constructions, and the specified finite ternary guard census.

***

The target is an originally paid positive source with both divergence and
cofinal bounded full D at every hypothetical J9-minimum in DIV intersect H2.
A true common future is also a valid contradiction to that minimum; it must
not be excluded merely because the minimum forbids a cheaper joining source.
The unrestricted supplier remains L528-equivalent and open.

[[research/g2_original_source_carry/paid_excursion_filters|The paid-filter sketch supplies the original-price and arbitrary-H2 interfaces]].
[[theory/g2_divergence/L4676_completed_carry_excess/_index|Completed carry expresses the same-source normalized excess as a difference of deposits]],
using its stated reciprocal-bound premise. For a fixed positive source m
and divergent n, write

    L_z(t)=z+1+sum_(s<t,T^s(z) even)1/P_z(s),
    b_t/P_m(t)=L_m(t)-a0 L_n(t).

Finiteness of Lambda(m)=lim L_m(t) is equivalent to divergence at that
premise's standing. Changing the bookkeeping slope a0 changes neither the
source nor its price. Existence of a slope giving negative completed excess
therefore restates source divergence without selecting such a source. H2
still needs its own argument. There is no least element of the dense group
2^Z 3^Z strictly above a given positive threshold; a certificate may give
any sufficient multiplier or use a specified discrete family.

## Exact first-block words

Put I=110 and W_r=I^r0 for r>=6. At a cut write

    y=a(x+5)+q,  q=b-4a-1,  a=alpha/2^k,

with alpha of odd numerator and odd denominator. The following five states
are the actual F and mixed-head comparisons of L4687 and L4690:

| Source | k | a | q |
| --- | --- | --- | --- |
| F | 8 | 43/6912 | -1/27 |
| m13 | 4 | 13/144 | 0 |
| m631 | 10 | 631/6718464 | 979/729 |
| m835 | 10 | 835/6718464 | 652/729 |
| m15 | 4 | 5/229582512 | 361214/1594323 |

Suppose the actual input follows W_r and then at least I^6. Write
x+5=2^(3r)u and K=3r-k. The first K output bits equal those of q.
If their odd count is o and q_K=T^K(q), the input endpoint x' satisfies
2(x'+5)=3^(2r)u+5. The output after K steps is therefore

    2 alpha 3^(o-2r)(x'+5)+q_K-5 alpha 3^(o-2r).

The first term is divisible by 2^(k+1), since x'+5 is divisible by
2^18 and k<=10. The last k+1 output bits are consequently the first
k+1 bits of q_K-5 alpha 3^(o-2r). Odd denominators and the actual odd
count remain in this formula. There is no missing parity split under the
complete guard. A nine-bit I^3 future guard would be insufficient for
k=10; the finite check uses all eighteen bits and positive integer replay.

If v_r is the resulting output word and o_r its odd count, its exact gain
and pre-step completed deposit are

    G_r=3^(o_r)/2^(3r+1),
    A_r=sum_(s<3r+1,v_r[s]=0)2^s/3^(O(s)).

The evidence checks r=6,7,8,9,12,20,40,80 for each state. Every sampled
gain is below one; the r=6 odd counts are 8,3,10,10,9 respectively.

## Why fixed block expansion fails

The reference identities are exact rational computations:

| q | Prefix to cycle | Cycle and starting state |
| --- | --- | --- |
| -1/27 | 100101 | 10 at 1 |
| 0 | empty | 0 at 0 |
| 979/729 | 11010011011100 | 01 at 2 |
| 652/729 | 0011011100001 | 10 at 1 |
| 361214/1594323 | 0100011101011001101111100100 | 01 at 2 |

For a nonzero reference let h be its prefix length and o its prefix odd
count. For K>=h the full output block has at most

    o+ceil((3r-k-h)/2)+k+1

odd steps. Hence G_r tends to zero exponentially as r tends to infinity.
For q=0 the first K bits are zero, so o_r<=k+1 gives the same conclusion.
Each nonzero reference cycle multiplies the homogeneous product by 3/4;
its positive even deposits thus grow geometrically in the normalization
P_m=1 at the cut. For q=0 the first K steps alone deposit 2^K-1.
There is no uniform state-only upper deposit bound over these first blocks.

Fixed grouping does not repair uniform expansion. For any fixed number M
of blocks, take the first length r to infinity and all remaining M-1
lengths equal to six. Each of their 19 steps has multiplier at most 3/2,
so the total gain is bounded above by

    G_r (3/2)^(19(M-1)),

which tends to zero. The evidence also checks the literal products for
two, four and eight W6 blocks at each initial state.

This calculation refutes the proposed uniformly expanding per-block or
fixed-group certificate. It does not refute source divergence or a uniform
Lambda(m)/Lambda(n) bound. The original x grows with r, with
x+5>=2^(3r), and could absorb the large deposit in a size-dependent bound.
Such a bound must retain the original size and accumulated multipliers
across every state. [[theory/g2_divergence/L4696_first_passage_source_charge/_index|First-passage grouping supplies a margin but still needs an original-dependent completion rate]]. Invoking a
nonrepetition bound for the source before proving its divergence would
leave the source-selection gap unchanged.

## Guarded inverse acquisition and its finite coverage

[[theory/g2_divergence/L4693_guarded_original_graph_acquisition/_index|The guarded twenty-eight-step word supplies an originally paid graph source]]:
for P=11110110111011011110, an original beginning P I^6 and equal to
64 modulo81 admits m=(631n+35)/324, with depth six and
J9(m)<J9(n)/128. Its graph continuation is conditional on the complete
stated excursion language. It does not follow from arbitrary H2.

The finite inverse construction in the paid-filter sketch retains an
affine target ac+b over n=N+M c. It removes the fixed factors of three
from a by legal mixed inverse steps and then adds an odd chain on the guard

    c=-(b+1)*a^(-1) modulo3^h,
    R*(2/3^9)^h<1,
    R=max(a/M,(b+1)/(N+1))^9 * 2^(8(d(n)-min(v2(a),v2(b+1)))).

This proves payment throughout a nonempty subcylinder. It does not place a
prescribed original c in that subcylinder.

For the finite census use Q=P W8 W8, the Q I^8 cylinder
n=N+2^94 c, and N=4782099759566137678256777327. At the P cut enumerate
every legal inverse word whose forward word starts with 1, with exactly the
fixed coefficient's ternary valuation in odd inverses and total length at
most 32. Stop immediately after the final required odd inverse; extra
doublings after the coefficient becomes a unit are excluded. Follow each
word with the least h certified by the displayed R. Exclude guards forcing
n=2 modulo3. There is no beam or floating ranking in this enumeration.

| Graph | Fixed odd inverses | Retained guards | Disjoint noncontained guards | Measure |
| --- | --- | --- | --- | --- |
| 13/16 | 15 | 7 | 6 | 8/59049 |
| 15/16 | 16 | 1 | 1 | 1/6561 |
| 631/1024 | 15 | 186 | 128 | 2146/59049 |
| 835/1024 | 15 | 99 | 71 | 305/59049 |

The union has 200 disjoint noncontained guards and measure 2456/59049,
less than the admissible original measure 2/3. Contained cylinders are
removed; three sibling cylinders are not merged. This is the exact measure
of this finite union, not an exclusion or existence result for ordinary
infinite inputs. Longer words, further mixed steps after the fixed content
is removed, other states, and the full minimum hypotheses lie outside it.

The evidence also preserves sixteen constructions using four graphs and
four fixed inverse policies; these include three-divisible original guards.
Sixty-eight earlier-cut constructions use those graphs and seventeen
one-deviation policies, then retain the same source through the two known
W8 graph words. The interrupted-chain greedy first test retains sixteen
graph/phase choices, seven original lifts, inverse even lengths 0..12,
at most 200 uniform stages and at most 100 pointwise stages. It finds no
paid source in that scope. Neither its failure nor the finite census is a
nontermination theorem for arbitrary inverse words.

[[theory/g2_divergence/L4694_word_determined_original_acquisition/_index|The eight-odd-letter inverse pays every prescribed c on the full P I^6 entrance without a ternary guard]].
It stops before removing the entire fixed coefficient's ternary content,
so it is outside the census just specified. The census remains exact for
its family; it is not an obstruction to original acquisition at P/Q.
At other late cuts or arbitrary inputs, a finite legal inverse still
must pay the unchanged original and cover its actual guard. That broader
acquisition question and the arbitrary-H2 continuation and complete
output-depth supplier remain open.

## Integrality, controls and standing

The F fixture is a 1160-bit three-divisible positive original with full
input D=12. The four mixed-head fixtures share a 647-bit three-divisible
positive original with full input D=6. Each fixed paid source is retained
through its head and eight W6 blocks. Their construction words and exact
integer reconstruction are in the evidence; they are finite completions,
not divergent minima. The Mersenne full-D obstruction remains L4691.

The signed native cycles at 1,5,17 and quinary cycles at 1,13,17 are
replayed with Z=(p-2)x+sigma and
2Z'=p^epsilon Z+sigma(1-epsilon). The signed even deposit reverses sign;
the quinary multiplier and coordinate differ. Literal ternary identities
and the bound 27<32 cannot be transferred unchanged to five. No control is
purportedly excluded. Rational reference cycles only certify finite bits
of the guarded actual originals.

These are author-recorded calculations and finite experiments, not an
independent review or a resolution of L528. The entry point in
`evidence/main.py` reconstructs every stated finite test without private
paths or cached success outputs. The source-selection, whole-future H2,
adjacent-completion joining, coupled original charge, and all-pairs relative
growth gaps retain their separate open standings.
