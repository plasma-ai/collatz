---
name: theory/g0_cycles/L2459_nonbinary_landing_exclusion/_proof
desc: "The complete author argument, precise coverage and controls."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2459_nonbinary_landing_exclusion/_proof

***

All assertions below are author-recorded. They use the held L2921
minimum bound; they neither prove L526 nor cover every A/B word.
Here A=110 and B=11100 are literal shortcut bits, not the exponent
alphabet or the unrelated physical/auxiliary D labels.

## Complete coordinates, minimum, and landing equations

Suppose one positive ordinary cycle is cyclically parsed into A and B.
Each boundary starts with two odd bits, hence x=3 mod4. Put

    U=(x+5)/4,  A: U -> 9U/8,
    B: U -> (27U+11)/32.                         (1)

These are integer boundary coordinates of the same source. Their
literal affine equations follow from F_A(x)=(9x+5)/8 and
F_B(x)=(27x+19)/32. Pure A has no positive cycle; pure B has
x=19/5 and is not ordinary. In a mixed positive cycle every U exceeds
b=11/5: below b both maps increase, and (b,infinity) is forward
invariant. Thus A increases and B decreases at every boundary.

Write a full cyclic parsing as A^r_i B^s_i, r_i,s_i>=1. Let U_i be
the valley before A^r_i, and V_i the peak before B^s_i. Then

    V_i=9^r_i U_i/8^r_i,
    32^s_i(5U_(i+1)-11)=27^s_i(5V_i-11),
    8^r_i | U_i,  27^s_i | (5U_(i+1)-11).       (2)

Consequently 8^r_i<=U_i and 27^s_i<5U_(i+1). Positivity of the
second divisible integer is essential. It is supplied by this closed
positive source, not by formal divisibility alone.

The minimum shortcut vertex is a macro valley. Within either block
the initial odd vertices increase, and the subsequent halving vertices
decrease to its endpoint. Every interior vertex is at least the lesser
endpoint. Let U_0 be the least valley and m=4U_0-5 the actual cycle
minimum. The trivial cycle has no such parsing; L2921 gives m>=33
and m<(2^18433/3)K^(17/3), where K is the full source odd count.
In particular U_0 is an integer at least 10, U_0<m, and, with base-two
logarithms L=log2 U_0,

    L<18433+6log2 K.                             (3)

No target cycle or rank comparison is needed for the exclusions below.

## An actual height comparison at a bounded number of valleys

Put gamma=log_8(9). Equation (2) implies

    U_(i+1)<V_i<=U_i^gamma.

For t valleys, G_t=1+gamma+...+gamma^(t-1) therefore gives

    sum_i log2 U_i <= G_t L,
    K < (2/3+1/log2 3) G_t L + (log2 5/log2 3)t.  (4)

The maximum macro coordinate is at most U_0^(gamma^t). The maximum
original shortcut vertex is less than 16 U_0^(gamma^t): the last odd
vertex of A is twice its next boundary, and that of B is four times
its next boundary. This checks every needed interior height, not
only selected valleys. The exponent gamma^t depends on t and is
unbounded; (4) is not a uniform polynomial maximum bound.

## Exclusion with at most two cyclic A runs

For t<=2, use gamma<9/8, certified by 9^8<8^9. At t=2 the product
U_0 U_1 is less than U_0^(17/8). With R=sum r_i, S=sum s_i,
8^R<=U_0 U_1 and 27^S<25U_0 U_1. The one-valley case obeys these
same weaker inequalities. Since27^2>2^9 and 25<2^5,

    2R < (17/12)L,
    3S < 10/3+(17/12)L,
    K=2R+3S < (17/6)L+10/3 < 3L+3.              (5)

The last inequality uses L>2. Combining (3) and (5) gives K<65536.
Indeed, at K=65536, (K-3)/3>18433+6log2 K, and the difference
increases thereafter: its derivative is 1/3-6/(K ln2)>0 since
ln2>1/2 and K>36.

The complete finite separation below is shared by both exclusions:

    1 - 3^(2R+3S)/2^(3R+5S) >= 2^-32           (6)

for every S<=21845 and every R>=1 with positive conductor. At fixed
S the left side decreases with R. The checker proposes the largest
R using a high-precision real logarithm but certifies it with the
exact adjacent integer inequalities

    3^(2R+3S)<2^(3R+5S),
    9*3^(2R+3S)>8*2^(3R+5S).

It then checks (6) by integer multiplication. No floating-point
acceptance or unexamined continued-fraction tail is used. The range
covers S<K/3 when K<65536.

Multiplying (1) over the same closed source gives

    Lambda=(3R+5S)ln2-(2R+3S)ln3
           =sum_over_B ln(1+11/(27U_at_B))
           <11S/(27U_0).

Since 1-exp(-Lambda)<Lambda, (6) yields
U_0<(11/27)S*2^32<2^47. Equation (5) now gives K<144; the
retained census conservatively includes every K<145. It evaluates
all positive count cells and all positive splits R=r+t, S=s+u in

    A^R B^S,   A^r B^s A^t B^u.

There are 828 count cells and 215938 presented words. None has an
integer U. Every numerator is independently recomputed in the
original x coordinate. This completes the exclusion of both whole
cyclic languages at arbitrary run lengths, including the modulo 11
resonance. Repeated presentations are included and cause no rank
issue because the conclusion is a direct source contradiction.

## An unbounded repeated interior and one terminal B run

The preceding result bounds the number of A runs. The following
separate argument excludes

    (A^p B^q)^j B^s,   p,q,j,s>=1,              (7)

with j unbounded. The j=1 case is already a single A/B pair; s=0,
if allowed, has the same primitive cycle as A^p B^q and is also
excluded by that result. For j>=2 put C=A^p B^q and

    k_c=2p+3q, a_c=3p+5q,
    M=3^k_c, D=2^a_c,
    c=(11/5)8^p(32^q-27^q),
    C(U)=(M U+c)/D,
    Z=(M-D)U+c.

The integer c is positive, and C transforms Z to MZ/D. Reading
the actual consecutive j copies of C between integer endpoints
therefore gives

    D^j | Z.                                    (8)

This is an input word already present in one source turn. It does
not repeat a source turn to manufacture a fixed state or rank saving.

The full cycle minimum is at the beginning of C^j, after B^s. If
M>D, C strictly increases; within C the A part increases and the
B part decreases to an endpoint larger than its start. If M<D,
C has fixed point u_c=c/(D-M)>11/5. The fixed point of C^j B^s
is a strict convex combination of u_c and 11/5: writing
a=M/D and b=(27/32)^s, its value is

    [b(1-a^j)u_c+(1-b)(11/5)]/(1-ba^j).

Both weights are positive and sum to the denominator. Thus the C iterates
increase toward u_c and the final B iterates decrease to the start.
The same interior minimum argument applies. This proves the height
identification used in (8); it is not a free choice of boundary.

When M<D, 0<Z<c<(11/5)D<D^j, contradicting (8). This is an
infinite-range exclusion of the contracting case.

When M>D, c<(11/5)D and U>11/5 imply

    D^j<=Z<2 M U.

Use log2 3<8/5 and j>=2. Then

    j(7p+13q)/5 < L+1,
    j(2p+3q) < (10/7)(L+1).

The final B^s landing supplies 27^s<5U, so

    K=j(2p+3q)+3s < (44/21)L+65/21
                         < (9/4)L+4.             (9)

Equations (3) and (9) give K<65536 by the same endpoint/monotonicity
argument. The full macro counts R=pj,S=qj+s satisfy (6); hence
U<2^47 and (9) gives K<102. The complete finite remainder checks
973 expanding presentations. No integer U occurs. The same driver
replays 2062 contracting presentations as controls; those are not
needed for the analytic contracting exclusion. All literal
numerators and minimum-location inequalities are checked exactly.

Thus (7) is a complete unbounded family, with p,q,j,s all variable.
It supplies neither arbitrary varying interior runs nor multiple
exceptional B tails. The factor D^j in (8), together with the proved
location of the global minimum, is the new reusable mechanism.

## Controls and exact unbounded failure point

The residue conditions in (2) and (8) come from one ordinary closed
source. Rational closure does not supply them. The positive 3x-1
cycle5,7,10 has A bits but U=(5+5)/4 is not an integer; the plus
coordinate and positive forcing11 cannot be imported into it. The
minus cycle through 17 is preserved as well. Multiplier five changes
9,27 and the affine constants; its cycles through 13 and 17 are also
recomputed. L2921's positive 3x+1 product sector is another precise
sign/multiplier-dependent input.

There is no local contraction lemma for unrestricted repeated
interiors. For C=A^2B, M=2187,D=2048,h=139,c=704, choose

    U=(-704 * 139^(-1) mod D^j) + n D^j, n>=1.

Then C^j is an ordinary positive open path, with every C boundary
strictly increasing; n makes its start arbitrarily large. The
checker replays j=8 bit by bit. This does not contradict (7), whose
minimum location requires the entire closing B tail. It preserves
the same distinction as L2918 and ordinary forward-cut
controls, without assuming away nested returns or normalized aliases.

For arbitrary A/B cyclic words the best present height comparison is
(4), with the growing G_t. In a source with several distinct repeated
interiors, (8) still holds locally, but its entry may not be the
global minimum; the cumulative height comparison is the missing
input. A repair must control that comparison from common closed
landing data, or provide a complete minimum-lowering fold/parsing.
Treating each local return as a reset is false by the displayed
ordinary open family. No absence of every possible closed-source
repair is claimed.

## Verification record

Author argument using L2921 at its retained standing. The local
evidence/main.py recomputes all 21845 count separations, the complete
two-valley and repeated-window finite remainders, and the native
controls. All acceptance tests survive optimized Python. These
computations do not independently review the infinite reductions
or L2921. No whole-source exclusion is asserted.
