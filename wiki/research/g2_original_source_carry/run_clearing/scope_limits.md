---
name: research/g2_original_source_carry/run_clearing/scope_limits
title: "Limits of finite atlas and minimum reductions"
desc: "Exact countermodels, bounded-word transport and finite searches distinguish ordinary source acquisition from periodic, formal and restricted rational conclusions."
tags: []
sources: []
created: 2026-10-29T01:00:00Z
updated: 2026-10-29T01:00:00Z
---

# Limits of finite atlas and minimum reductions

***

## Minimality is stronger than avoidance

Let S=DIV intersect H2 and B(n)={m:J9(m)<J9(n)}. The minimum says
B(n) intersect S is empty. It excludes both cheaper joining futures and
cheaper disjoint members of S. Avoidance alone is not equivalent to it.
For a logical countermodel, use U(x)=2x on positive integers with the same
d,J9,D definitions: n=3,m=1 have J9(m)=2<4=J9(n), disjoint divergent
orbits and cofinal D=0. This refutes that general logical inference, not L528.

The original forward floor eventually becomes automatic on a divergent
input because J9(x)>=x+1. The minimum still constrains outcomes of every
original bank member and excludes any cheaper integral ancestor of a late
input value. A common-future construction remains admissible under
[[theory/g2_divergence/L4912_bounded_edit_common_future/_index|L4912's precise edit obstruction]].

## Exact finite affine identities and a continuity failure

For actual transport a=a0 Q/P, b=Q(C'-a0 C). Finite positive affine states
transfer divergence by their size bounds. If both completions are finite
and both gains tend to infinity, the bounded b relation gives
C'_infinity=a0 C_infinity and b=a tail_input-tail_source. Closed atlas
cycles also map their genuine periodic input poles to output poles.
These statements do not acquire an original or justify continuity on all
infinite words.

Continuity does not follow from density of expanding periodic words. For I=110, put r=9/8 and choose M_N with
h_N=2^M_N/r^N in (1/4,1/2]. The periodic words (I^N 0^M_N)^infinity tend
in the prefix topology to I^infinity and all have period gain in [2,4).
Their real tails are

    tau_N = (4 - 5 r^(-N) + h_N)/(1-h_N),
    tau_N - 4 = 5(h_N-r^(-N))/(1-h_N).

The latter stays away from zero, whereas the limiting I tail is 4. Thus real
tail continuity needs a uniform summable-tail hypothesis. The exact pole
identity itself remains valid whenever it is applied to a genuine closed atlas
cycle. This continuity issue is not needed for the actual-source proof.

## Long formal runs and asynchronous edges

An exact finite-state cycle driven by p input ones must emit p ones; a zero
cycle emits the same number of zeros. Unique factorization of its gain proves
this, and the respective affine maps fix 0 and 1 in z coordinates. The stated
non-time-shift transition is real:

    H(z)=(3z+1)/4, K(z)=27z/16,
    K F_00 = F_1001 H.

The statement that growing-gain H2 tapes cannot consist entirely of
increasingly long alternating runs is false. Concatenate, for j=3,4,...,

    W_j = (1^(4j) 0^j)^7 1^(4j) 0^(8(j+1)).

Every odd and every even run length tends to infinity. The stage gain is
3^(32j)/2^(47j+8)>2^(3j-8)>=2. Interior minima do not fall below the
minimum at the surrounding stage ends, so P_t -> infinity. At the start of
the final zero run of stage j, the next odd run has length 4(j+1) after
8(j+1) steps, giving score -4(j+1). First-odd-run scores at subsequent
stages decrease, since their increment is 12-2(47k+8)<0; internal runs occur
later with the same length. Thus the ENTIRE future D at each chosen zero cut
is zero. No ordinary integer realization is claimed. This defeats the
combinatorial justification for ignoring long-run continuations; it does not
construct a divergent Collatz orbit.

## Finite bounded-word atlases

Consider a finite positive affine atlas with bounded input and output words
on each edge. Expand each edge into single input/output letters or one-sided letters, with no doubly empty edge.
There are finitely many intermediate affine maps; let their number be N.
The relation a/a_0=3^(O'-O)2^(t-s), together with unique factorization, makes
s-t take finitely many values. Let |s-t|<=K.

Consider an output run of ones along this expanded path. If a state repeats,
its total output is 1^h. Comparing gains forces the input to be exactly 1^h;
h>0 because a nonempty path cannot consume nothing on both tracks. Comparing
constant terms then forces that state's z-offset b to be zero.

Before the first b=0 state and after the last b=0 state, at most N edges
can occur without repetition. Between two b=0 states, the input cannot
contain a zero: the composed input deposit would be strictly positive,
whereas the output-all-ones map sends zero to zero. Thus an output run of
length d contains a common input run of length at least d-2N-2K, after at
most N initial path edges. If no b=0 state occurs, d<=N instead.

At a path vertex (t_i,s_i), apply this to a future output run starting at
source clock r>=s_i. Its associated input run starts at some
u<=r+K+N and u>=t_i. Consequently

    D_source(s_i) <= D_input(t_i) + 10K + 8N.

The constants are deliberately loose. The reverse finite affine list gives
the converse. All input clocks are represented in the expanded path and the
clock discrepancy is bounded, so cofinal bounded D transfers. The finite
positive affine size bounds also transfer divergence. This is a bounded-word
extension of L4553, not a new source supplier.

A finite list only at the ends of unbounded words does not supply N or K
for its interiors. Nor do bounded count discrepancies alone bound b: the
formal counterexample L4934 lies outside this finite-affine hypothesis.
The arbitrary-H2 source acquisition remains the hard finite-atlas input.

The synchronous result used for comparison is
[[theory/g2_divergence/L4553_finite_affine_h2_transport/_index|L4553's finite affine H2 transport]].
The argument here extends it to a finite number of bounded intermediate
states, not to uncontrolled interiors of unbounded word edges.

## Exact finite atlas scope

`evidence/util/two_state_atlas.py` enumerates all two-context states
i in {0,1}, next state j,
with output length 3+v_j-v_i and count 2+u_j-u_i in 0..7, all positive
scales and no a<1 restriction. There are fifteen possible integer potential
differences and thirty-nine positive exact models. The initial I-state maps
are only

    z, 9z/8+1/2, 3z/2, 27z/16+3/4, 9z/4,
    5z/2+6, 45z/16+29/4, 15z/4+9, 45z/8+27/2.

The separate direct acquisition census includes original 1^D transients,
0<=D<=16, four-block binary cylinders and z=1,2 mod3. Its 648 priced
cylinders all start with J, already excluded at a global minimum. This is
only that specified cylinder/ternary scope, not all higher-precision guards.
The useful I-start descent in L4936 comes from shifting to the later deep cut.

`evidence/util/context_atlas.py` permits context slots 00,01,10,11, at most THREE
distinct affine maps, all positive slopes, and every output word of length
zero through seven. It asks only a_00<1. The exact rational linear/disjunctive
system is unsatisfiable (about seven seconds). This checks changing slopes
and counts, rather than assuming them common. It is a bounded two-block
context test, not a classification of arbitrary automata, unbounded
lookahead, longer output edges, or arbitrary ternary acquisitions/preludes.
It is not an obstruction to all state-dependent original-source transport.

## Ordinary signed-digit normal form

For I=110,J=101, put y=x+6. At a block cut,

    y_next=(9y-s)/8,    s=1 if y=1 mod8, s=-1 if y=-1 mod8.

The next y is s modulo 9 and the predecessor is (8y_next+s)/9. A whole
ordinary path must satisfy the corresponding signed 2-adic series as an
ordinary positive integer, not merely as a 2-adic integer:

    y_0=sum_(j>=0) s_j 8^j/9^(j+1) in the 2-adic embedding.

For the real expansion write

    y_k=xi(9/8)^k+tau_k,
    tau_k=(1/9) sum_(j>=0) s_(k+j)(8/9)^j,  |tau_k|<=1.

Then eta=xi/8 has fractional parts in [0,2/9] union [7/9,1), because
(s_k-tau_k)/8=(s_k-tau_(k+1))/9. This is a wrapping set, not one ordinary
interval. Flatto--Lagarias--Pollington's Theorem 1.4 supplies the ordinary
spread lower bound 1/9 and does not exclude it. The comparison source is
[[../library/flatto_lagarias_pollington_1995_fractional_parts/_index|the published fractional-part paper]],
read at Theorem 1.4; no theorem from it is a premise of the source construction.
No equivalence with Mahler's recognized open problem is proved.

## Standing

The displayed arguments and finite search scopes are author-recorded.
The scope checks are rerunnable in the shared evidence. No unbounded
classification or ordinary divergent orbit is inferred from a formal tape.
