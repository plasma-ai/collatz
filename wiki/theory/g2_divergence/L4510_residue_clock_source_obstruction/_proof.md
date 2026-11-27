---
name: theory/g2_divergence/L4510_residue_clock_source_obstruction/_proof
title: "Arbitrary residue clocks — argument"
desc: "Cycle totals give a finite offset interval; exact literal predecessor and multiplier equations complete the classification."
tags: []
sources: []
created: 2026-10-26T17:26:00Z
updated: 2026-10-26T17:26:00Z
---

# Arbitrary residue clocks — argument

***

Use the notation of the [statement](_index.md). For a word w, let
C(w)=sum over its one positions i of 2^i times 3 to the number of
later ones. Its affine shortcut formula is (3^A*x+C(w))/2^L.

## Normalized input and original-prefix payment

For a literal positive input with returns 1^d0, d in {2,5}, let x_j be
the anchor after j returns. For j>=1 the previous return gives x_j=4
mod9 and the next return gives x_j=3 mod4. Hence v_j=(x_j+5)/36 is
an ordinary integer, with

\[
 2^{d+1}v_{j+1}=3^d v_j+c_d,
 \qquad c_2=0,\quad c_5=-19.                         \tag{1}
\]

Both maps send v mod19 to 13v mod19. Multiplication by 13 has order
18 on every nonzero residue. After the first depth r, write h=r-2.
The separate first-anchor identity is

\[
 2^{r+3}v_1=3^h(n+1)+2^r,
 \qquad v_1=1/8\pmod {3^h}.                         \tag{2}
\]

If y=a*v_1+b is integral, the stated congruence on p+8B+152 gives
3^h dividing y+1. Thus z=(2/3)^h(y+1)-1 is an integer whose first h
odd steps end at y. Direct substitution gives

\[
 z=\frac a{32}n+\frac a{32}-1
       +(2/3)^h(a/8+b+1).                            \tag{3}
\]

For a=32,b=-5 this is z=n. Formula (3) explains the source factor
a/32; the proof below is a classification of the stated affine rules,
without assuming any infinite positive input exists.

## The all-two cycle determines the offsets

Starting at a state (2,u), eighteen depth-two edges return to the same
state. Multiply their slope equations. The total output multiplier is
(9/8)^18, so unique factorization forces total output length 54 and
weight 36. This remains true with zero-length individual edges.
Since c_2=0, the offsets themselves follow the concatenated affine
output word. Consequently

\[
 b_{(2,u)}=-C/(3^{36}-2^{54}).                        \tag{4}
\]

For length N and weight A, the smallest carry is 3^A-2^A and the
largest is 2^(N-A)(3^A-2^A): move the zero symbols successively to the
end or to the beginning. Every cyclic rotation has the same counts.
Thus every substep of the rational offset cycle, written b=-U/19,
satisfies the exact derived bounds

\[
 22\le U\le5660055.                                 \tag{5}
\]

These are the ceiling and floor of 19 times the two carry extrema
divided by 3^36-2^54. They are not a selected search window.

The rational offset word is literal for the integer numerator map:
integer endpoints of the affine word force its unique parity residue,
since 19 is odd. In terms of U this map is

\[
 U\longmapsto
 \begin{cases}U/2,&U\text{ even},\\(3U-19)/2,&U\text{ odd}.
 \end{cases}                                       \tag{6}
\]

The complete functional graph on (5), retaining cycles whose period
divides 54 and whose odd proportion is 2/3, has exactly one cycle:

```text
95 -> 133 -> 190 -> 95.
```

The shared evidence's `util/residue_clock_cycles.py` computes every
component with a three-color walk, discards exits from (5), and verifies
each retained cycle by both literal replay and its exact carry identity.
An exit cannot hide a relevant cycle because all its rotated points must
satisfy (5). Hence b_(2,u) belongs to {-5,-7,-10}.

A depth-two edge from (5,u) ends at (2,13u). Its offset equation has
c_2=0 and an integral endpoint. Reducing its numerator modulo19 gives
3^A B_(5,u)=0 mod19, so b_(5,u) is integral as well. Since u is
nonzero modulo19, the integrality guard p_s*u+B_s=0 now forces p_s
to be divisible by19. Every slope is therefore an integer in {1,...,32}.

## Complete finite carry graph

Represent a state map by (a,b). The possible preceding-depth-two maps
are the 96 pairs a in {1,...,32}, b in {-5,-7,-10}. For any source
slope a, target slope a', and input depth d, multiplier equality fixes
the output counts uniquely:

\[
 L=d+1+v_2(a)-v_2(a'),\qquad
 A=d+v_3(a')-v_3(a).                                 \tag{7}
\]

Reject if 0<=A<=L fails or if the remaining prime factors do not agree.
For each legal word of those derived counts, its carry must satisfy

\[
 C=2^L(a'c_d/2^{d+1}+b')-3^A b.                     \tag{8}
\]

Use a depth-two outgoing edge to a candidate (a',b') above to generate
every possible preceding-depth-five pair:
b=(2^L b'-C)/3^A must be integral and a+8b+8=0 mod27.
Exactly these eight pairs remain:

```text
(5,-5), (8,-56), (9,-19), (18,-10),
(21,-7), (24,-112), (27,-28), (32,-5).
```

In particular the proof permits offsets outside [-10,-5]. There is no
unstated offset restriction in this reduction.

At a given residue phase u, pair one depth-two map and one depth-five
map. There are 96*8=768 possible vertices. A directed edge from one
such pair to another requires (7)-(8) for all four choices of previous
depth and next depth. Enumerating every legal carry gives exactly one
edge, the self-loop

```text
((32,-5),(32,-5)) -> ((32,-5),(32,-5)).
```

For slopes at most31, the corresponding 93*7=651 vertices have no
edges. `util/residue_clock_graph.py` recomputes these finite facts
without a solver. The edge calculation determines its clocks from (7),
then enumerates all words of exactly those counts. It imposes no word
length cutoff. The unique edge has words110 and110111. Every residue
phase must therefore carry the stated equality map. This proves the
classification and, by (3), its original-source conclusion.

## Scope and controls

Ordinary integrality is essential twice: at the normalized endpoints
of the one actual orbit, and in the residue guards of the abstract
classification. Formal real contraction alone supplies neither.

The zero residue is excluded deliberately. On it the map
a=473/19,b=-5 has depth-two output110 and depth-five output011111.
Its deposits are5 and422, and a-32=-135/19 pays the initial three
odd predecessors. Its source factor473/608 is strictly below one.
The evidence substitutes these identities independently.

The denominator matters. The analogous full cycle test for denominator17,
length6 and weight4 also has the nonintegral cycles with numerators
(65,89,125,179,260,130) and (73,101,143,206,103,146).
Thus the integral-offset reduction is not asserted for every odd modulus.

The signed 3x-1 control is present in (6): the surviving rational
offsets are the negatives of its cycle5,7,10. The theorem preserves
source equality, not a false strict descent on that cycle. For 5x+1
both the normalized recurrence and the ternary carry equations change;
the proof's prime-factor counts and exact cycle graph do not apply.
