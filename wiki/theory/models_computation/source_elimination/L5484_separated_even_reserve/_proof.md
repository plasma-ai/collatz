---
name: theory/models_computation/source_elimination/L5484_separated_even_reserve/_proof
desc: "An affine defect comparison and its small positive carry exceptions prove the all-clock original-reserve barrier."
tags: []
sources: []
created: 2026-10-26T22:55:00Z
updated: 2026-10-26T22:55:00Z
---

# theory/models_computation/source_elimination/L5484_separated_even_reserve/_proof

***

This is an author-recorded proof of
[[theory/models_computation/source_elimination/L5484_separated_even_reserve/_index|L5484]].
Write E and O for the literal even and odd steps of T. Their inverse
operations are E(x)=2x and O(x)=(2x-1)/3; the latter is legal on an
integer exactly when x=2 mod3. All paths compared below are paths of
integers, not formal substitutions with unverified parity.

## The reference inverse path

Fix an actual word w as on the card and put Y=T^t(n). Every nonempty
prefix of w has multiplier 3^q0/2^t0>1: a completed block O^a E has
multiplier 3^a/2^(a+1)>1 for a>=2, and an incomplete odd run increases
the multiplier. Its affine constant is positive. In particular each
actual forward value before the meeting is at least n.

Reverse w starting at Y. This reference inverse path takes O whenever
O is legal. Indeed, each reversed E is immediately followed by O. If
the reversed E starts at V, its endpoint 2V is an odd-step image, hence
2V=2 mod3 and V=1 mod3. O was unavailable at V. Every other reversed
letter is the actual legal odd inverse.

Let g_j be the number of inverse letters since the preceding odd inverse,
including the j-th odd inverse; g_1 also counts any initial even letters.
Then g_j is 1 or 2. No two 2's are consecutive, since this would give
EOE in w. After the final odd inverse the reference value is n, and there
are no trailing even inverses since w begins with O.

Give a reference odd endpoint phase 0 if its last gap was 2, phase 1
if exactly one gap 1 has followed the last 2, and phase 2 if at least
two gap-1 steps have followed it. Before the first gap use phase 2;
any initial sequence of gaps 1 stays in phase 2. A gap 2 is allowed only
from phase 1 or 2 and gives phase 0; a gap 1 gives phase 1 from phase 0,
and otherwise phase 2. The final phase is 1 or 2: if w contains E, its
initial odd run has length at least two; if not, all gaps are 1.

## Exact defect between two inverse paths

Compare any competing inverse path with the reference at their j-th odd
endpoints, for j<=q. Call the values X_j and Z_j, and the clock difference
h_j. Whenever h_j>=0, write exactly

    X_j=2^h_j Z_j+c_j.

At j=0 the values agree, h=c=0. If a is the competing gap and g the
reference gap, the successor identity is

    h'=h+a-g,
    c'=(2^a c+2^h'-1)/3.                              (1)

These equations follow by substituting the two actual inverse operations.
While the paths agree, their first differing gap must be a=g+2s with
s>=1: the legal exponent in (2^a Z-1)/3 has a fixed parity, and g is
its least positive value. This first difference gives

    h'=2s>0,            c'=(4^s-1)/3>0.               (2)

As long as subsequent h's are nonnegative, (1) keeps c positive and
integral. Every odd endpoint X and Z is odd. Thus c is odd when h>0,
and c is even when h=0.

For v=c/2^h, (1) also gives

    v'=(2^g v+1-2^(-h'))/3 < (2^g v+1)/3.            (3)

Starting from v=0, induction using the permitted phase transitions proves

    phase 0: v<7;     phase 1: v<5;     phase 2: v<11/3.          (4)

For a gap 2 use (4*5+1)/3=7; for the first following gap 1 use
(2*7+1)/3=5; for a second use (2*5+1)/3=11/3. Further gaps 1 preserve
the last bound. The smaller phase-2 bound also permits a subsequent gap 2.
These strict bounds apply up to any proposed first return to h=0.

## A diverged path cannot return to clock difference zero

Suppose such a first return occurs. Since a>=1 and g<=2, it must come
from h=1 by g=2,a=1. The preceding phase is 1 or 2, and c is a positive
odd multiple of three: with Z=1 mod3, the competing odd inverse needs
2Z+c=2 mod3. Bounds (4) leave only c=3, or c=9 in phase 1.

The possible predecessor of any state (h,c) through a known last gap g
and competing gap a satisfies

    h_previous=h-a+g,
    c_previous=(3c-2^h+1)/2^a.                       (5)

For h=1,c=3 in phase 1 or 2, the last reference gap is 1 and the
numerator in (5) is 8. The possibilities with previous h>=0 are a=1,
giving h_previous=1,c_previous=4, contrary to oddness, or a=2,
giving a previous nonzero h=0 state, contrary to the first return.

For h=1,c=9 in phase 1, (5) forces a=1, because 3c-2^h+1=26 has
2-adic valuation one. Its predecessor is phase 0 with h=1,c=13.
The preceding gap 2 again forces a=1 and gives h=2,c=19 in phase 1;
phase 2 is excluded by (4). More generally a state in phase 1 with

    h=H>=1,             c=5*2^H-1

has the forced two-step predecessor chain

    phase 1 (H,5*2^H-1)
       <- phase 0 (H,7*2^H-1)
       <- phase 1 (H+1,5*2^(H+1)-1).                (6)

At both steps the numerator in (5) has valuation exactly one. Phase 2
at the second predecessor violates (4). Chain (6) raises H forever and
cannot reach the finite initial state c=0. This excludes the remaining
case. Hence after the first differing gap, h is always strictly positive
through the q-th odd endpoint. Before divergence it is zero with c=0.

In particular, no competing path using at most q odd inverses can reach
a value below n. At its j-th odd endpoint X=2^h Z+c>=Z>=n; any even
inverses before its next odd endpoint only increase its value. A path
with no odd inverse starts at Y>=n and only doubles.

This also proves the restricted inverse optimality statement: every such
path has multiplier at least that of the full reference inverse path.
At matching odd counts its clock is no shorter; the full reference
multiplier is a minimum over its prefixes because every forward prefix
of w expands. Trailing inverse E letters can only increase a multiplier.

## The small carries at the final reference count

At the q-th competing odd endpoint write

    X=2^h n+c.

Either h=c=0, or h>=1 and c is positive odd. The phase is 1 or 2, so
c/2^h<5. We need the finite-exception consequence

    c in {1,3,5} implies 2^h>=c.                     (7)

Only (h,c)=(1,3),(1,5),(2,5) could violate (7). All predecessor
arguments below use (5), the already proved absence of a nonzero h=0
state, and oddness of c for h>0.

The state (1,3) is impossible in every phase. In phase 1 or 2 the proof
above applies. In phase 0 its last gap is 2; the numerator 8 permits
a=1,2,3, giving respectively (h,c)=(2,4),(1,2),(0,1), all impossible
by parity. Thus (2,5) in phase 1 or 2 is also impossible: its numerator
12 gives either the even-c state (2,6), or the excluded state (1,3).

For (1,5) in phase 2, the numerator 14 forces a=1 and predecessor
(1,7) in phase 1 or 2. In either phase that predecessor has last gap 1
and numerator 20; a=1 gives an
even carry, and a=2 gives (0,5), impossible. For (1,5) in phase 1,
the predecessor is (1,7) in phase 0. Its numerator 20 leaves only
a=2, returning to (1,5) in phase 1 or 2. The phase-2 state is already
excluded; repeated phase-1 predecessors form a cycle with no finite
entry from c=0. This proves (7).

## Spending the original integer's ternary reserve

Let d=v3(n). After the q-th odd inverse, follow a competing path for at
most d further odd inverses, with arbitrary even inverses. Keep its value
in the form alpha*n+beta, initially alpha=2^h and beta=c.
Before each permitted extra odd inverse, alpha*n is divisible by three.
Consequently the actual odd guard is exactly beta=2 mod3, and beta follows
the genuine positive integer inverse map. This uses the valuation of this
one unchanged integer n.

If c=0, no extra odd inverse is legal within this allowance, and even
inverses do not decrease the value. Otherwise beta remains a positive
integer. Under inverse E, beta/alpha is unchanged; under inverse O it
strictly decreases. Its initial value is below 5. If alpha ever became
less than one, integrality would therefore give beta in {1,2,3,4}.
The forward orbit of this beta reaches c. The complete forward set of
{1,2,3,4} is {1,2,3,4,5,8}; since c is odd, c is 1,3 or 5.
By (7), initially alpha>=c. But alpha/beta is unchanged by inverse E
and increases under inverse O:

    alpha_new/beta_new=2*alpha/(2*beta-1)>alpha/beta.

It follows that alpha>=beta>=1 throughout, a contradiction. Thus alpha
cannot fall below one. Since beta>=0, every allowed endpoint is at least
n. The inverse clock is unrestricted, proving the statement on the card.

At the next odd inverse after q+d, alpha*n need not be divisible by
three. The beta guard and its integer-orbit argument then fail. No claim
is made beyond that allowance or after the forward word leaves the grammar.

## Why no consecutive evens is insufficient

Put n0=59087773691 and, for any integer z>=0, put

    n=n0+2^36*z,             m=(3n+11)/4.

The literal words

    w=OOEOOEOOEOOEOEOOEOEOOEOOEOOEOOEOOOEO,
    u=OOOOOOOOOOOEOOOEOOEOEOOEEEOEEOOOEE

have lengths 36,34 and odd counts 24,23, respectively, and give
T^36(n)=T^34(m). At z=0 the common value is 242844289994.
Parity lifting proves the whole family: the source increment is 2^36,
the companion increment is 3*2^34, and both endpoint increments are
3^24. Every prefix of w expands and w has no EE, so reverse(w) is
greedy and ends at a minimum multiplier record. Nevertheless the other
inverse has 3/4 its multiplier and one fewer odd step, with 0<m<n.
The word has EOE, exactly the missing hypothesis in the false broader
optimality claim. Its affine carry is +11/4, so it does not have
nonpositive carry; the finite exceptional threshold n>11 is satisfied
throughout the displayed family.

## Controls, mass, and remaining gap

The sign in the literal odd inverse is essential. For 3x-1 it is
(2x+1)/3, with guard x=1 mod3; (1) then has 1-2^h' in place of
2^h'-1, and (2) has negative carry. For 5x+1 the inverse guard is
x=3 mod5, and the least odd gap is not governed by the two parity
classes modulo three. Neither control inherits this proof.

The evidence retains the complete nonabsorbing native cycles through
5 and 17 for 3x-1, and through 13 and 17 for 5x+1. Their positive
original weights have zero signed cycle boundary and are not absorbed.
For any accepted literal merger, its signed occupation difference still
has boundary a(delta_n-delta_m) with the original weight a. The present
barrier performs no reassignment and removes no original-source mass.

An infinite compatible guard branch is not a positive integer orbit.
The theorem neither constructs nor excludes an integer remaining in this
grammar forever. The source-elimination construction must still supply
a legitimate exit or an allowed later merger for every original; this
global arithmetic coverage remains open.
