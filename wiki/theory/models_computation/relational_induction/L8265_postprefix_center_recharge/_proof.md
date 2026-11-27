---
name: theory/models_computation/relational_induction/L8265_postprefix_center_recharge/_proof
desc: "A power-of-nine congruence places an unbounded recharge precisely after the original top-bit split."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/models_computation/relational_induction/L8265_postprefix_center_recharge/_proof

***

## Native repetitions

For a nonempty O/E word W of length L and odd count k, write
f_W(x)=(Ax+C)/D, with A=3^k and D=2^L, and put
J_W(x)=(A-D)x+C. The word is native at an integer x exactly when
D divides Ax+C, equivalently J_W(x). To see sufficiency, reduce the
numerator modulo two to force the first letter's parity, apply that
letter, and induct on the remaining word. This checks every guard.
Also J_W(f_W(x))=(A/D)J_W(x). When J_W(x) is nonzero, exactly
floor(v2(abs(J_W(x)))/L) consecutive copies are native.

For W0=OOE and W1=OEO the affine maps and displacements are

    f0(x)=(9x+5)/8, J0(x)=x+5,
    f1(x)=(9x+7)/8, J1(x)=x+7.

This is the same local displacement mechanism used in
[[theory/models_computation/source_elimination/L5294_expanding_paired_return_recharge/_index|the paired-return recharge obstruction]].
The construction below additionally keeps the actual original top-bit head.

## Existence of the guard

Fix r>=1 and K=3r+6. Require

    567*9^q+17 = 2^(K-1) mod 2^K.

The target for 9^q is 1 modulo eight. The identity
v2(9^(2^j)-1)=j+3 follows by factoring successive squares: each new
factor 9^(2^j)+1 has valuation one. Hence 9 has order 2^(K-3)
modulo 2^K and generates all the 2^(K-3) residues that are 1 modulo
eight. The congruence therefore has a solution; add its period if
necessary to ensure q>=3. It gives exactly

    v2(567*9^q+17)=3r+5.

This selects a finite ordinary q for each finite r. No infinite 2-adic
source is substituted for an integer orbit.

## The original pair and the split

Set n=14*8^q-5 and h=6*8^q-5. For q>=3,
2^(3q+3)<=n<2^(3q+4), so the true bit index is b=3q+3 and
h=n-2^b. The first W0 run has maximal length q because
v2(n+5)=3q+1. It ends at x0=14*9^q-5.

The identity

    567*9^q+17=81*(7*9^q+1)-64

and the left side's valuation at least eight imply
v2(7*9^q+1)=6. Thus v2(x0+7)=7 and the following W1 run
has maximal length two. The source and head share all b letters:
their original difference is 2^b, so its image remains even before
clock b and forces the same next parity. Computing that prefix gives

    p=T^b(n)=(63*9^q-19)/4,
    y=T^b(h)=(27*9^q-19)/4,
    p-y=9^(q+1).

The second W1 starts at this very split and ends at

    z=(567*9^q-143)/32,   z+5=(567*9^q+17)/32.

Now p+5=(63*9^q+1)/4 and p+7=9*(7*9^q+1)/4. Their
valuations are 1 and 4. The valuations at z+5,z+7 are 3r and 1,
so exactly r further W0 copies are native. This establishes all the
claimed maximal copy counts and the full source word.

## Unchanged physical price

For positive x, every point of a native W0 is at least x. Its block
endpoint increases strictly. Each native W1 also increases its endpoint;
its only potentially smaller intermediate value is (3x+1)/4.
Before the first W1,

    x0=(9/8)^q*(n+5)-5 > (4n-1)/3,

because q>=3 and (9/8)^3>4/3. Hence (3x0+1)/4>n. The
second W1 starts at a larger block endpoint, so it too stays above n.
All the later W0 copies stay above their own input. Every displayed
source point is therefore at least n, and n belongs to H.

## Certified finite counterexample

For r=2 the congruence admits q=385. The exact input
n=14*8^385-5 has 1159 bits and original head h=6*8^385-5.
The [replayable evidence](evidence/_index.md) constructs h's finite
native certificate, verifies each letter independently, and obtains
first arrival at 2 at clock 7121. Every head point through 1, including
both members of its eventual cycle, is compared against the entire
source prefix W0^385 W1^2 W0^2. There is no intersection. This
is a finite exact computational part of the author-recorded proof.

Consequently both p and z are unpaid even for the target
[1,n) union Orb(h). The sum of their two center valuations changes
from 5 to 7 and their maximum from 4 to 6. This refutes nonincrease
of either scalar rank on this class of states. The universal family
has sums 5 and 3r+1, but no all-r head certificate or absence of head
merger is asserted. A rank using more of the original certificate is
outside this counterexample's scope.
