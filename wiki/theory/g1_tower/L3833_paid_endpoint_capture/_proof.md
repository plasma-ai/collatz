---
name: theory/g1_tower/L3833_paid_endpoint_capture/_proof
desc: Solving the exact transfer congruence, paying the endpoint cofactor, and reducing the infinite coefficient optimization to boundary neighbors.
tags: []
sources: []
created: 2026-10-27T12:30:00Z
updated: 2026-10-27T12:30:00Z
---

# theory/g1_tower/L3833_paid_endpoint_capture/_proof

This proves the statement of
[[theory/g1_tower/L3833_paid_endpoint_capture/_index|L3833]].
All outside parts are positive, including for signed inputs. The height
is the largest absolute coordinate after division by the entire gcd;
the outside product includes all three coordinates.

## Congruence and primitive feasibility

Since lambda<b<N, both y+ct and z-y-ct have dyadic valuation lambda
for every integer c. Their minimum q-valuation is nu, because their sum
z has exactly that valuation. Prescribe the first group's relative
valuation h>=1 and the outside gcd G. Its value must be

    Y=2^lambda q^(nu+h)G w,
    w odd, q not dividing w, gcd(w,E)=1.                 (1)

Conversely these conditions give precisely the desired valuations and
outside gcd. The requirement t divides Y-y is exactly

    G q^h w=u0 modulo Q0.                               (2)

Because q is a unit modulo Q0, (2) has integer solutions exactly when
d divides u0. On dividing by d, G/d is a unit modulo Q=Q0/d, giving
the claimed residue class w_h. It is odd since Q is even and u0/d and
G/d are odd.

The primitive restriction is an additional condition. If a prime divides
w_h, Q and E, every representative is divisible by that prime. Otherwise
choose the progression parameter k to avoid the single forbidden residue
for each prime dividing E but not Q, and to avoid divisibility by q.
The Chinese remainder theorem permits these choices simultaneously.
This supplies infinitely many admissible representatives on both sides
of each real boundary. Thus feasibility is exactly gcd(w_h,Q,E)=1,
in addition to d dividing u0. This condition is independent of h.

For example q=3, z=40, y=5, t=10 and G=1 give Q=10, E=5 and
w_h=5 modulo 10 at every h. The raw congruence is solvable, but every
transfer retains the factor five. It cannot have outside gcd one.

Every solution reconstructs the complete signed coefficient

    c=(2^lambda q^(nu+h)G w-y)/t.                        (3)

To treat the second group as the high-phase group, replace y by z-y
and reverse the sign of the resulting coefficient. These are exhaustive
orientations: since q does not divide z/q^nu, at most one group can
have relative q-valuation greater than zero.

## The same primitive norm

Divide all three coordinates by 2^lambda q^nu G. Their exact primitive
relation is

    q^h w+(T-q^h w)-T=0.                                (4)

It is primitive because w is odd, gcd(w,E)=1, and q does not divide T.
Its first outside part is |w|, its second is |T-q^h w|, and the
endpoint outside part is E. The second coordinate is odd and not
divisible by q. Therefore its height/outside-product ratio is exactly

    F_h(w)=max(T,|q^h w|,|T-q^h w|)
           /(E|w||T-q^h w|).                            (5)

No coordinate in (4) is zero. A three-coordinate zero relation with all
coordinates nonzero has no proper zero subsum. This nondegeneracy is
an algebraic fact; no arithmetic approximation theorem is needed here.

## Infinite coefficient optimization at a fixed phase

Set P=q^h. For w<0, (5) equals 1/(E|w|), increasing toward zero.
For w>T/P it equals P/(E(Pw-T)), decreasing away from T/P.
Inside 0<w<T/P it equals T/(Ew(T-Pw)). The denominator is a positive
concave quadratic, so its minimum on the available discrete points of
that interval is at one of the two extreme points. Thus the maximum
over the entire admissible progression lies among the nearest admissible
points on each side of 0 and T/P. An interval containing no admissible
point contributes none.

When E=1, excluding q-multiples skips at most one consecutive point,
because q is a unit modulo Q. For general E there is no claimed fixed
skip bound. Searching outward until the first admissible point on each
side terminates by the feasibility argument. A computational search
with an imposed ceiling must report failure if that ceiling is reached.

## Infinite phase tail and the phase-zero case

If P>=2T, every positive integer w lies beyond T/P and

    F_h(w)=P/(E(Pw-T))<=2/E.

For negative w the bound is 1/E. Consequently the phases beyond any
H with q^(H+1)>=2T contribute at most two.

If neither group has positive relative q-valuation, the primitive
coordinates are a,T-a,-T with a and T-a odd and prime to q, and
gcd(a,E)=1. For 0<a<T the ratio is at most T/(E(T-1)); outside this
interval it is at most 1/E. As T>=2, both bounds are at most two.
Combining these cases with both high-phase orientations proves the
all-coefficient upper bound in the claim.

The proof applies to either sign of t and to any odd prime q. Applications
to shortcut dynamics must separately retain their original integer source,
all coefficient lifts, and the appropriate source chart. The theorem
does not supply those dynamical hypotheses or a packing interpretation.
