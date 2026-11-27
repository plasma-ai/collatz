---
name: theory/models_computation/L9582_native_nine_eighths_pump/_proof
desc: "An explicit E_9 native ancestry family has floor (8^k+1)/2, with no uniform occurrence on all formal nonperiodic codes."
tags: []
sources: []
created: 2026-10-28T22:56:33Z
updated: 2026-10-28T22:56:33Z
---

# theory/models_computation/L9582_native_nine_eighths_pump/_proof

***

Write A_0(Y)=(9Y+5)/8 and A_1(Y)=(9Y+7)/8. These are exactly the
native affine maps of 110 and 101. Put

    S=0001111111110011,
    V=111111111101110001111011100011110111011100001100.

Direct integer affine composition gives

    T_V(Y+4)=T_S(Y).

Both words have length 48 and 32 odd inputs. The retained evidence
recomputes their offsets from their literal symbols; it does not
trust an affine label or a search summary.

The identities

    A_0^m(Y)=(9/8)^m(Y+5)-5,
    T_(1^n)(Z)=(3/2)^n(Z+1)-1

give, for Z=Y+5-8^k,

    T_(0^(3k)1^(6k))(Z)=(9/8)^(3k)(Y+5)-1
                              =A_0^(3k)(Y)+4.

Composing with V proves the stated all-k identity. Substituting
Y=2g-5 gives F(g)=2g-8^k. Each input cylinder has modulus 8^(3k+16).
On that whole cylinder the endpoint is integral and F(g) is
integral. The native affine identity forces every intermediate
parity by induction modulo 2, so this is a literal native path.
Nonpositive integers cannot
reach a positive endpoint under the shortcut map. Hence F(g)>=1
whenever that endpoint is positive, proving the floor.

At k=1 the input is 0000001111111110011 and its least positive
source is 42138758098452480 modulo 8^19. The predecessor 2g-8 has
floor 9/2. Thus the floor 3 observed for every input word through
length 14 is not an all-scale bound. The next floors are
65/2,513/2,4097/2,32769/2 and 262145/2.

## Occurrence price and limits

Every h_k with k>=1 contains 000. For t_n equal to the parity of
the binary digit sum of n, t_(2n) and t_(2n+1) are complementary;
any triple contains such a pair, so the Thue-Morse code contains
neither 000 nor 111. It is not eventually periodic. An eventual
period p would give t_(2^m-p)=t_(2^m)=1 for every sufficiently
large m. But

    t_(2^m-p)=(m-popcount(p-1)) mod 2,

which alternates. Therefore this family has infinite uniform
occurrence cost on all formal nonperiodic codes. No actual positive
integer with that avoiding code is supplied.

The native construction does not improve the direct source bill
for these particular words: the initial 3k zero macros already
force 8^(3k) to divide the positive g. Its value is an exact escape
from the native inverse plateau and an example of the unbounded
odd-budget excursion required for growing floors. In backward
three-step blocks it reaches signed exponent s=-2k and repays it.
It is not the characteristic mechanical factor family, and cannot
be used for the full target without an actual-source occurrence or
coverage theorem. The 3x-1 and 5x+1 control cycles remain intact;
no control orbit is asserted to satisfy this special input grammar.
