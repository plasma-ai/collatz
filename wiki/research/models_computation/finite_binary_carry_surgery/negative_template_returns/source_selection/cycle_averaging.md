---
name: research/models_computation/finite_binary_carry_surgery/negative_template_returns/source_selection/cycle_averaging
desc: "Complete negative-core clock balancing, its mixed-word repairs and failures, and a tested overlapping-phase continuation."
tags: []
sources: []
created: 2026-10-28T06:12:00Z
updated: 2026-10-28T08:23:24Z
---

# research/models_computation/finite_binary_carry_surgery/negative_template_returns/source_selection/cycle_averaging

***

Use T_q(x)=x/2 or (3x+q)/2 at the actual physical parity, with q
positive and odd. Rational controls have odd denominators and use the
same parity convention. They remain rational at unit offset; their
scaled integer representatives have a different offset.

## One core and all halving schedules

Let Q have affine map F(u)=(A*u+c)/B, where B<A<2B and c>0 includes
the original offset. Its reference v=-c/(A-B) is negative. The
balanced word Q0 has fixed point x=c/(2B-A), with F(x)=2x.

Regrouping its two traversals as QQ00 gives the positive fixed point

    y=x*(A+B)/(A+2B)<x.

For ordinary x, gcd(A+B,A+2B)=1 shows that y is integral exactly when
A+2B divides x. Even if that guard holds, F(y)>x; the second Q copy
starts above the original Q copy. Every prefix map is increasing,
so the whole maximum is larger. The terminal Q=1, x=1 gives the
rational output 5/7. At q=5, Q=1110, x=19, the output starts at
817/59 and its maximum 6536/59 exceeds the original maximum 76.

Allowing arbitrary halving schedules cannot fix this direction.
For r>=2 and nonnegative b_i summing to r, the word

    Q0^b_1 Q0^b_2 ... Q0^b_r

has a positive fixed cycle. Let z_i be its actual or formal positive
core entrances. Closure gives

    F(z_i)=2^b_i*z_(i+1),
    product_i F(z_i)/z_i=2^r.                      (1)

The function F(z)/z=A/B+c/(B*z) is strictly decreasing and equals two
at x. If all z_i<=x with one strict inequality, (1) fails. If all
z_i=x, every b_i=1. Hence every nonconstant schedule has some z_i>x.
Its Q copy has larger corresponding rows than the balanced source,
so its whole maximum is strictly larger. The same reasoning gives
some z_i<x. A smaller minimum does not pay a whole-maximum bound.
This is an all-winding obstruction for this balanced one-core source,
not a ban on changing the core or source phase.

## Reverse repair: the source pays an average

Suppose instead an ordinary positive source actually closes as QQ00.
Write y for its starting row and z=F(y); then F(z)=4y. For multiplier
three, the equations B*z=A*y+c and 4B*y=A*z+c imply y=z modulo three.
Thus x=(2y+z)/3 is an ordinary positive integer. The actual rows y,z
both follow Q and therefore share its source residue modulo B.
Division by three preserves that residue, so x follows Q as well.
Affineness gives F(x)=2x, and the final physical even step closes Q0.

Because F is expanding, y<x<z. Every output phase is strictly below
the corresponding phase of the second source copy, whose maximum
is the full source maximum. The negative chart is explicit:

    H(u)=(2u+F(u))/3,
    H(u)=v+((A+2B)/(3B))*(u-v),  v=-c/(A-B).

The full affine identity T_((Q0)^2) composed with H equals H composed
with T_(QQ00). Two output traversals preserve the source type. At
unit offset a nonterminal ordinary source has positive excess 2K-N,
so the output cannot be terminal. There is no denominator clearing
or transient terminal decoder in this construction.

At unchanged q=295, Q=1110, the source at 817 with maximum 6536 maps
to the output at 1121 with maximum 4484. For multiplier five, q=13,
Q=10, the ordinary source starts at 3 but the output at 13/3; the
base-three guard is substantive. The source class QQ00 is already
excluded for unit cycles by
[[theory/models_computation/L8426_negative_rational_template_descent/_index|two-winding local descent]].
This construction gives an explicit cyclic consumer, not new coverage.

## Mixed cores and the exact residual divisor

Let Q,R have equal A=3^k and B=2^p but unit carries c,d. For source
QR00 and proposed output Q0R0, put D=4B^2-A^2>0. Their carries are
A*c+B*d and A*c+2B*d, so their offset-q fixed points differ by q*B*d/D.
Given ordinary source closure, output integrality is equivalent to

    D divides q*d.                                 (2)

The source itself supplies only D dividing q*(A*c+B*d).
At q=59, Q=1101, R=1110, one has A=27, B=16, c=23 and d=19.
The source starts at its minimum 185 and has maximum 1480. The full
proposed output starts at 1229/5 and has maximum 4916/5, below 1480,
but is not ordinary: D=295 does not divide 59*19. All heights and
the rational cyclic join pass; the original-source divisor fails.
Multiplying the output by five would change the offset.

## Structured mixed-word repair

[[theory/models_computation/L8429_paired_word_cycle_surgery/_index|Paired-word surgery]]
replaces unrestricted cores by an explicit simultaneous grammar.
For j in {1,3}, s=2^j, build Q,R,S with common bits and moves

    (10^(2j), 0^(2j)1, 0^j10^j).

The carries satisfy s*c+d=(s+1)*e at every token boundary. The
original source W=QR0^(2j), with B<A<sB, pays

    x=(s*y+z)/(s+1) in Z,
    T_S(x)=s*x.

The denominator is 3 or 9 and is coprime to A+B. Convex identities
between actual source phases pay every output cap, including the
unequal-clock peaks and final join. The resulting cycle S0^j is
ordinary, has the same offset and a strictly smaller whole maximum.
Twice its type equals W's type; literal unit nonterminality follows.

For j=1 and common prefix U=111110, take Q=U100, R=U001, S=U010.
Then A=729, B=512 and (c,d,e)=(697,889,761). At unchanged q=517135,
the ordinary source starts at 963281, its other core entrance is
2075537 and its maximum is 19170968. The output starts at 1334033
and has maximum 13540172. Its minimum rises while its whole maximum
falls. The source's complete word is its minimum's first coefficient
crossing. It is an offset control, not a manufactured unit cycle.

### Longer clock failure

For general j the same congruence only proves that the denominator
of x divides gcd(A+B,2^j+1); exactly it is

    (s+1)/gcd(s+1,s*y+z).

At j=2, U=111111, Q=U10000, R=U00001, S=U00100,

    A=2187, B=2048, (c,d,e)=(2059,3019,2251),
    q=12465179, y=2137189, z=14814373.

The source is ordinary and closes with maximum 298265968. The
formal output starts at 23363129/5 and has smaller maximum
913725644/5, but retains denominator five. This occurs inside the
negative-core range. The successful j=3 case instead has s+1=9,
so its guard proof removes every factor of the mean's denominator.

For multiplier five, j=1 and U=101, the offset-253 source starts at
3851, has other entrance 7731 and maximum 30924. Here
(A,B,c,d,e)=(125,64,53,77,61). Its formal output starts at 15433/3
and has maximum 61732/3. The same guard proof is unavailable; the
native 5x+1 cycles remain separate controls.

### Carry representability does not pay height

For arbitrary same-type Q,R, a word S with carry e=(2c+d)/3 still
pays j=1 integrality from an ordinary QR00 source and closes S0.
It need not lower the whole maximum. At q=517135,

    Q=111011100, c=817;
    R=111100101, d=1033;
    S=111110001, e=889;
    y=1124489, z=2426273, x=1558417.

The ordinary source maximum is 14383868; the ordinary closed output
maximum is 15244088. This is a height failure after the divisor has
been paid. It lies outside the paired grammar: its first differing
Q/R bit has the opposite orientation from a move. The token-level
phase inequalities are essential, not consequences of carry averaging.

## Occurrence obstruction and an overlapping-phase first test

[[theory/models_computation/L8430_paired_word_winding_obstruction/_index|The exact bit-period obstruction]]
excludes every even winding count from the consecutive-core grammar,
and therefore every winding of a source with odd primitive period.
The offset-five cycle through 19, of period five, is a literal case.
It refutes a word-only supplier. A unit-specific supplier remains
open, as does coverage of all other source periods.

Overlapping source phases avoid the serial layout hypothesis. The
following first test uses two actual phases of the same source:

    q=5,
    source: 19,31,49,76,38, with word 11100;
    output: 23,37,58,29,46, with word 11010.

The first three output rows are (2*source_i+source_(i+1))/3 for
i=0,1,2. The last odd peak is (source_3+2*source_1)/3=46.
The full ordinary output closes and its maximum 58 is below 76.
The two phase words Q=11100 and R=11001 obey paired tokens 1,1,move,
but they are overlapping period tracks, not consecutive cores in W.
Thus the serial winding obstruction does not apply.

There is an explicit negative-reference chart

    H(u)=(7u+q)/6=-q+(7/6)*(u+q),

which intertwines source block 1 with output block 1, and source
block 100 with output block 010. Both identities follow directly
from the word carries: for either pair, A and B agree and

    7*C_source+B=A+6*C_output.

The first test uses the same identities for the full closed words.
The boundary control q=5, source word 100 at 1, maps to word 010
at 2 in the same cycle, with equal maximum 4. At a 100 block
starting at u, the proposed output odd peak is (7u+5q)/8, whereas
the source odd peak is (3u+q)/2. Strict peak payment requires 5u>q.
This exhibits a possible literal-unit input, not a universal guard
or coverage theorem. Unit normalization of the 19 example remains
the rational source 19/5.

The [[research/models_computation/finite_binary_carry_surgery/negative_template_returns/source_selection/overlapping_means/_index|overlapping-source mean construction]]
provides complete conditional languages and tests their first exits.
Its closure law pays the original-source denominator; two-track and
ternary peak identities pay every height under their stated hypotheses.
Its exact remaining link is source-conditioned weight and word selection,
including compatible cyclic boundaries. A nine-phase repair passes its
first full offset-source test, but the ordinary unit cycle target
remains open.
