---
name: theory/g0_cycles/L2805_weighted_inverse_range/_proof
desc: "Affine residue orbits, a literal binary prefix and dense positive inverse contractions prove the unrestricted range."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2805_weighted_inverse_range/_proof

***

Let m be 3 or 5, let d be a positive odd
integer or -1, and let x<y be distinct positive odd integers. Put

    delta=y-x=2^u*m^v*gamma,   gcd(gamma,2m)=1,
    g=gcd(abs(d),gamma),      H=<2,m> in (Z/gZ)^*.

For g=1 the residue condition below is vacuous. Given a positive odd
integer Y, there is a reduced weight c/m^h, 0<c<m^h, such that

    s=((m^h-c)*x+c*y)/m^h

has a finite, entirely positive literal odd trajectory to Y if and only if

    Y mod g belongs to H*(x mod g).

Here H acts on all residues, including nonunits; H*x is an orbit, not a
claim that x is invertible. The seed is strictly between x and y and is
2-adically odd. Every subsequent edge has the original forcing d.
There is no bound asserted on the transient length or its maximum.

In particular, for ordinary unit forcing d=1, every positive odd integer
Y is reachable from every pair of distinct positive odd integers by such
a seed. For a supplied periodic Y, this gives its entire integer cycle as
the actual eventual tail. The source need not itself be periodic.

## Necessity and the finite residue graph

Every weighted seed satisfies s=x modulo g, because g divides y-x and is
prime to m. An odd edge modulo g is multiplication by m*2^(-e), since d=0
modulo g. Thus the orbit H*x is invariant, proving necessity.

For sufficiency use the literal inverse odd branches

    R_e(z)=(2^e*z-d)/m,   e>=1.

On Z/gamma Z, R_1 and R_2 are permutations. Their generated finite
semigroup is a group, because an inverse of a finite permutation is a
positive power. Write A(z)=a*z+b, B(z)=2a*z+b, with a=2/m and b=-d/m.
Then

    (A B)(B A)^(-1)(z)=z-ab=z+2d/m^2.

The translations this generates are exactly the multiples of g modulo
gamma. Modulo g the two maps are multiplication by 2/m and 4/m, whose
generated group is H. Consequently the full residue orbit of z is exactly

    {r modulo gamma : r modulo g belongs to H*(z modulo g)}.

This proves the finite residue criterion, including composite gamma and
nonunit starting residues. Equal gcd with g is not a sufficient
replacement for H-orbit membership: modulo 23, with m=3,d=23, the orbit
of 1 is {1,2,3,4,6,8,9,12,13,16,18}, and does not contain 5. Both 1 and
5 are units. Equal gcd therefore does not replace the exact orbit condition.

## The binary congruence and literal prefix

Take the first u shortcut parity bits P of x. The same bits hold for y:
their difference after t such steps is m^(number of odd bits)*(y-x)/2^t,
which remains even until t=u. Write

    a=T^u(x), b=T^u(y), a<b,
    P^(-1)(z)=(2^u*z-d*C_P)/m^k,

where k is the number of odd bits. Both endpoints are positive integers.
The interval (a,b) pulls back to (x,y), and every intermediate prefix
state is positive there. These are actual finite integer prefixes; no
unproved global orbit or density statement is being used.

It is enough to construct a positive inverse image z of Y in (a,b) with
z=a modulo gamma. Then s=P^(-1)(z) satisfies

    s-x in 2^u*gamma*Z[1/m].

Dividing by delta leaves (s-x)/(y-x) in Z[1/m]. Being strictly between
zero and one, it has a reduced denominator m^h and an interior numerator
c. The prefix guarantees its literal starting parity. The m^v part of
delta can be absorbed in the weight denominator; it imposes no additional
congruence. This is why the bounded inverse-cylinder test used the
non-3 part of each difference.

Modulo g, a is in H*x. The residue of R_1(Y) is in H*Y, so the stated
condition and the finite residue theorem give a word W in R_1,R_2 taking
R_1(Y) to the residue a modulo gamma.

## Positivity and the real interval: no unproved mixing input

Let o be the order of 2 modulo gamma, with o=1 for gamma=1. Replace the
initial inverse branch R_1 by R_E, E=1+o*j. Its residue is unchanged.
Applying W to R_E(Y) gives

    z_j=A_0*2^(o*j)+B_0,   A_0>0.

For sufficiently large j, this value and every intermediate value of W
are positive: each is an affine function of 2^(o*j) with positive leading
coefficient. Let L be the period of residue a under R_1. Applying R_1
in blocks of L preserves a modulo gamma. Its real fixed point is

    z_*=-d/(m-2),
    R_1^(L*n)(z_j)=z_*+(2/m)^(L*n)*(z_j-z_*).

The interval (a,b) lies above z_*: for d>0 this is immediate; for d=-1,
all positive integer shortcut states are at least 1, and z_*<=1. If the
last value lies in (a,b), every preceding contraction value is positive.

The ratio

    o*log(2)/(L*log(m/2))

is irrational. A rational ratio would give equality of a positive power
of 2 with a positive power of the odd integer m. Hence the logarithmic
lattice o*j*log(2)-L*n*log(m/2), j,n nonnegative, is dense in the real
line, with j,n arbitrarily large. For completeness, irrational rotation
density follows by pigeonholing finitely many fractional parts to obtain
a nonzero step arbitrarily close to zero; its successive multiples form
an arbitrarily fine circular mesh. Translating an orbit tail preserves
density. Choose j from such an arbitrarily late tail and n to remove the
integer part. This also makes the additive B_0-z_* term after contraction
tend to zero. Choosing a compact subinterval of (a,b) therefore gives
actual j,n whose final value lies strictly inside it.

This proves the required positive finite inverse path. Its finite data
are constructible by enumerating j and locating n with exact rational
inequalities. All R_e inputs and outputs are 2-adically odd, and
m*R_e(z)+d=2^e*z gives the exact valuation e. Prepending P^(-1) completes
the literal path, the weight and sufficiency.

The proof uses integer input prefixes and an integer target. It does not
use D_source|C_source to manufacture the target, and it does not transfer
integer target existence from a rational or symbolic word.

## Full source inverse and actual rank

When x,y are phases of one retained primitive source, let their forward
arc have k odd steps, a binary steps and carry C_u. With q=m^h and weight
c on y,

    y=(m^k*x+d*C_u)/2^a,
    x=(q*2^a*s-c*d*C_u)/((q-c)*2^a+c*m^k).

The inverse word already recovers s from Y. The last equation recovers
x without a free second source coordinate, and the retained whole source
word then recovers every phase and its exact valuation. The denominator
is positive. Arbitrary inverse decorations still need the same source
integrality and literal-row checks; none are admitted automatically.

For m=3,d=1 and each fixed pair x<y, the unrestricted weighted family's
eventual periodic tails are exactly all positive ordinary integer cycles.
One inclusion follows from [[theory/g0_cycles/L2803_multiplier_power_returns/_index|integer clearing]]; the other is the construction above
applied to an anchor of any given cycle. Thus an accepted tail of lower
original rank exists in this family exactly when such an ordinary cycle
exists. This is an exact range result, not a proof of the existence of a
lower cycle and not a theorem forbidding source-dependent synthesis.

In particular, even a hypothetical nontrivial closed ordinary source has
weighted seeds reaching 1. Whole source closure cannot make every
weighted return nontrivial. This does not refute the existential supplier
of at least one nontrivial lower-rank target.


**Current verification.** This is an author-recorded proof of the stated
unrestricted range. The finite paths and residue-graph checks in the
[[research/g0_cycles/nonaffine_words/literal_returns/word_inverse/evidence/_index|evidence contract]]
test the algebra and its controls; no finite sample substitutes for the
arbitrary-modulus and irrational-rotation arguments above. There is no
independent review or Lean warrant. Source-dependent target synthesis remains
open on the linked research sketch.
