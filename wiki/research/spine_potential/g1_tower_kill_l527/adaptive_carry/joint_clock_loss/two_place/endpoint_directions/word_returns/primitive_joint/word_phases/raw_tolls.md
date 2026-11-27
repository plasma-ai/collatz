---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/raw_tolls
desc: "Exact complete-word toll extrema, the raw toll-one restriction, and a genuine deep normalized toll-13 control."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/raw_tolls

***

Use the raw complete-word convention of [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/_index|the loss sketch]].
The inequalities below have elementary author proofs. The full-orbit
examples are finite exact computations, with their entire tails to 1
replayed by [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/evidence/_index|the evidence]].

## Raw toll restrictions

For a complete stretch word w of length G starting and ending with an even
letter, retain

    A(w)=sum_(even positions t) 2^t 3^(number of later odd letters).

This is the actual coefficient of the y=x+1 affine map; no shallow letter
is removed. Its running numerator starts at zero. At position t, an odd
letter replaces A by 3A and an even letter replaces A by A+2^t.

Every such word satisfies the elementary bounds:

    A>=2^G-1,
    A<=3^(G-2)+2^(G-1) for G>=2; A=1 for G=1.       (T)

For the lower bound, after the first even letter A=1. If A>=2^t-1,
an even update gives at least 2^(t+1)-1, and an odd update does too for
t>=1. For the upper bound, at every internal position t>=1 one has
2A>=2^t, so the odd update maximizes A. Use odd letters in all internal
positions and the prescribed final even letter. This proves (T), including
the ties at t=1.

Consequences and scope:

* A raw stretch of toll 13 would have G<=3. The only possibilities are
  A=1,3,7 (at G=3 the words 000 and 010 both give 7). Thus the repeated
  generalized bank-one edge 256=243+13 is NOT a raw actual stretch.
  This statement does not exclude a normalized toll 13 after grouping or
  extracting ternary content; such a claim would need a different test.
* A=1 forces G=1. The whole raw toll-one face therefore has
  D_i=d_i, K_i=d_(i+1)+1 and D_(i+1)=K_i-1. It is smaller than the family
  of arbitrary smooth positive sums in L1457.
* Testing L1457's exact greedy decompositions at N=16,32,64,128,256 gives
  respectively 5,7,12,23,37 terms. None is a raw A_i=1 staircase under
  all possible source choices: valuation multiplicities or the decreasing
  ternary phases/shared clocks fail. This tests those displayed
  decompositions only. It does not classify their regroupings, arbitrary
  smooth raw tolls, or every L1457 construction.
* The same test retains the fourfold 1-cycle row
  256=81+27+36+48+64 and seed seven's 28=27+1. The restriction is not an
  exclusion of all integer roots.

The arbitrary-stretch census through G=14 agrees exactly with both extrema
in (T) and checks injectivity of w -> (o(w),A(w)). That injectivity also has
a proof: equal o and A give equal ordinary affine coefficients
c=A-2^G+3^o, hence the same unique parity residue modulo 2^G and the same
word. Thus coefficient-one membership is a real restriction. It supplies
no dimension-uniform loss estimate by itself.

## Ternary normalization and an actual deep toll-13 word

An exact refinement of the raw toll test retains the number o of odd
letters and e=G-o of even letters. For G>=2, with first and last letters
even,

    3^o+2^G-2^(o+1) <= A
      <= (2^(e-1)-1)3^o+2^(G-1).                   (OE)

For G=1, A=1. To prove (OE), swap an internal adjacent 01 to 10.
Before the common remaining suffix, the numerator decreases by 2^t at
the swap position t; the suffix multiplies this difference by a power of
three. Therefore all the internal odd letters first minimize A, and all
the internal even letters first maximize A. The displayed endpoints are
the resulting geometric sums. `word_phase.py` checks both attained
extrema for every o and every word through G=18, 131,072 words in total.

One proposed valuation bound carries the all-even estimate
v3(2^G-1)<=1+log_3 G over to complete words. That bound is false. The word

    w=0000010000, G=10, o=1, A=2^10+2^5-3=1053=3^4*13

has v3(A)=4 and 3^(4-1)>10. This only refutes that displayed estimate,
not every possible logarithmic estimate with an unspecified constant.

More significantly, this word gives an ordinary positive normalized
toll-13 edge between genuine consecutive pd anchors. A small example is

    x0=7922527, d=5, d_next=7, G=10,
    2^17*17=3^2*247579+13.

The initial ternary phase is zero and the terminal phase is four; the
raw identity has D=6 and terminal bank 1377. The entire orbit reaches 1
in 85 shortcut steps, which certifies the global pd classification.

This is not merely a shallow control. At initial and final ternary phase
four and depth 64, the SAME complete word gives

    M=14948539274305868105809,
    m_next=8151933616765861270599146659375,
    2^74*m_next=3^65*M+13.

The ordinary seed is 22335902139782216563378883392638147429924863.
Its whole orbit reaches 1 in 1119 steps. Both anchors are globally pd,
their exit is non-pd, and every pd depth in the complete window is at
least 35. Raw banks are 81 times the displayed banks and the raw toll
is 1053. Thus all shallow steps and the ternary normalization are visible.

Consequently the extension "raw toll 13 is impossible, hence normalized
toll 13 is impossible on deep pd words" is false. The raw
exclusion above was correctly scoped and remains true. Neither
example realizes the generalized bank-one edge 256=243+13: its clocks,
depths and banks are different. Word coupling must remain in a normalized
argument; testing the normalized toll value alone loses it.

## Limit of a local ceiling repair

The stronger fixed-odd-count bounds still allow the leading exponent
(3/5)log2 3. [[theory/g1_tower/L12058_sharp_complete_word_toll_ceiling/_index|L12058]]
constructs a compatible sharp family, and L12057 gives its finite
prefixes globally pd positive convergent completions. Any improvement
toward the target must therefore retain the arithmetic location of the
original source, or another global restriction beyond these local words.
