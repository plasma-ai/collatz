---
name: theory/models_computation/L8429_paired_word_cycle_surgery/_proof
desc: "Carry identities, source congruences and convex phase bounds give a smaller closed ordinary cycle without changing the offset."
tags: []
sources: []
created: 2026-10-28T06:12:00Z
updated: 2026-10-28T06:12:00Z
---

# theory/models_computation/L8429_paired_word_cycle_surgery/_proof

***

For a binary word P of length l and odd count h, write its affine
map at offset q as

    T_P(u)=(3^h*u+q*C_P)/2^l.

The bits specify the even and odd branch maps in order. Ordinary
admissibility will be proved from the original cycle, not assumed for
independently selected residue lifts. Use the words and hypotheses in
the [statement](_index.md), and write their unit carries as c,d,e.

## Carry identities at every token boundary

At a token boundary the three prefixes have equal length and odd count.
Their carries c_i,d_i,e_i satisfy

    s*c_i+d_i=(s+1)*e_i,
    c_i<=d_i<=s^2*c_i.                              (1)

Initially all are zero. If the common prefix length is l, put B_i=2^l.
A common zero leaves all carries unchanged. A common one replaces them
by 3*c_i+B_i, 3*d_i+B_i, 3*e_i+B_i. A move replaces them by

    3*c_i+B_i,  3*d_i+s^2*B_i,  3*e_i+s*B_i.

Each rule preserves (1). A move makes d_i>c_i, and subsequent tokens
preserve that strict inequality. Thus the final carries have d>c>0.

## The source pays the integer guard and cyclic boundary

Let y,z be the actual two core entrances in the source cycle. Closure
of W means

    B*z=A*y+q*c,
    s^2*B*y=A*z+q*d.                               (2)

Set n=s+1, so n is 3 or 9. From (1), c and d are congruent modulo n;
also s^2 is congruent to one. Subtracting (2) modulo n gives

    (A+B)*(z-y)=0 modulo n.

At least one move ensures k>=1. Since 3 divides A and B is a power of
two, gcd(A+B,n)=1. Therefore z and y are congruent modulo n, and

    x=(s*y+z)/(s+1)                                (3)

is an ordinary positive integer from this same source. By (1), (2),
and affineness,

    T_S(x)=(s*T_Q(y)+T_R(z))/(s+1)
          =(s*z+s^2*y)/(s+1)=s*x.

The prescribed word V=S0^j therefore fixes x at the unchanged q.

An integer fixed point of a nonempty prescribed binary word at odd q
has that physical parity word. Indeed its endpoint equation modulo
two determines its first bit: the full slope numerator is odd, and
the carry modulo two is the prescribed first bit. The corresponding
first branch is consequently an integer step. Repeat with the
remaining endpoint equation, whose final endpoint is still integer.
This proves every intermediate parity and integrality. Positivity
follows because q>0 and each prescribed branch preserves positivity.
In particular the last j physical halvings return s*x to x.

## Every output height is below a source height

The two cores have multiplier A/B>1 and positive translations.
Equation (2) gives

    y<z<s^2*y.

At any token boundary, put a=T_(Q prefix)(y) and b=T_(R prefix)(z).
Equal prefix multipliers and (1) imply

    a<b<s^2*a,
    T_(S prefix)(x)=(s*a+b)/(s+1).                  (4)

For the upper bound, b-s^2*a is a positive multiple of z-s^2*y,
plus q*(d_i-s^2*c_i)/B_i, so it is negative. The lower bound follows
from z-y>0 and d_i-c_i>=0. Common-token output rows are thus strictly
between two actual source rows.

For a move token, the two source odd-step peaks are

    P=(3*a+q)/2,
    R=(3*b+s^2*q)/(2*s^2).

By b<s^2*a, P>R. If X=(s*a+b)/(s+1), the output's odd-step peak is

    (3*X+s*q)/(2*s)=(P+s*R)/(s+1)<P.              (5)

The output zeros before its odd step decrease X, which was already
below the source row b; its zeros after the odd step decrease the
peak in (5). Thus every row of every move is strictly below an actual
source row. The endpoint s*x lies strictly between z and s^2*y by
(2)-(3), and the final zeros decrease it. This includes the last join.
The finite whole output maximum is therefore strictly smaller than the
whole source maximum, even though the output minimum may be larger.

## Negative reference and full affine identity

The source-dependent initial chart is

    H(u)=(s*u+T_Q(u))/(s+1)
        =((s*B+A)*u+q*c)/((s+1)*B)
        =v+((s*B+A)/((s+1)*B))*(u-v),
    v=-q*c/(A-B)<0.

Its slope exceeds one. The second actual source core pays its higher
starting value. The full words, including all trailing zeros, satisfy

    T_(VV) composed with H = H composed with T_W.  (6)

Both full multipliers are A^2/(s^2*B^2). Equality of constant terms is

    (s*B+A)*(A*c+B*d)+c*s^2*B^2
      =A^2*c+(s+1)*B*(A+s*B)*e,

which follows by substituting (s+1)*e=s*c+d. The different native
words and unequal local clocks are explicit; (6) alone was not used
to infer the unpaid integer or height obligations.

## Literal unit nonterminality

In a nonterminal ordinary positive unit cycle, every odd input exceeds
one. Each odd step therefore has ratio (3x+1)/(2x)<2, while an even
step has ratio one half. If its complete word has N letters and K
ones, then

    1=product of step ratios < 2^(2K-N).

Thus 2K-N>0. W has twice the length and twice the odd count of V,
so V has positive excess as well. Every terminal repeat has excess
zero. Consequently an ordinary unit nonterminal source gives a
nonterminal output. This step is not claimed for other offsets or
rational inputs.

## Controls and scope

For j=2, the identical argument leaves a possible denominator five;
an explicit negative-core source realizes it. Multiplier five can
leave denominator three. Carry averaging without the token grammar
can instead give an integral output with a larger peak. These exact
controls are retained in the
[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/source_selection/cycle_averaging|cyclic averaging analysis]].
Native negative-offset and multiplier-five cycles remain controls,
and the rational unit cycles are not ordinary inputs. No denominator
clearing is counted as original unit integrality.

The result supplies a smaller cycle only when the source has W's
form. No universal occurrence or source selection follows. The
[[theory/models_computation/L8430_paired_word_winding_obstruction/_index|period obstruction]]
excludes whole families from this particular serial grammar.
