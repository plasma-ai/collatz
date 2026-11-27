---
name: theory/g1_tower/L3364_complete_endpoint_optimizer/_proof
desc: "Complete nonroot endpoint one-norm optimization by Gauss reduction and coordinate kinks, with an actual-source fixed-window counterexample."
tags: []
sources: []
created: 2026-10-27T18:11:24Z
updated: 2026-10-27T18:11:24Z
---

# theory/g1_tower/L3364_complete_endpoint_optimizer/_proof

***

## Endpoint coordinates and the excluded root

Define the invertible rational map

    x=(s_b u-v)/(s_b-s_a), y=(v-s_a u)/(s_b-s_a).

Then u=x+y, v=s_a x+s_b y, and D=|x|+|y|. Use these coordinates
for the Euclidean inner product. Gamma_e has basis (1,-rho),(0,2^e).
Its real image has dimension two, so the nonzero functional Yu+v
cannot vanish on both basis vectors.

The interpretation of D as the exact unconstrained full-source lift
cost is supplied separately by
[[theory/g1_tower/L3360_direct_source_congruence/_index|L3360's endpoint replacement]].
The algorithm proved here only needs the displayed two-dimensional norm.

## Why only one coefficient is unbounded

Gauss reduction gives U=||b1||_2^2<=V=||b2||_2^2 and
|<b1,b2>|<=U/2. At least one basis vector is outside the bank root,
and its one-norm is at most sqrt(2V). Orthogonal projection off b1
bounds any i*b1+j*b2 below by

    ||i*b1+j*b2||_2 >= |j| sqrt(V-<b1,b2>^2/U).

For |j|>=2 this is at least sqrt(3V), strictly larger than the
available one-norm bound. Such a vector cannot minimize D. For j=0,
either every vector lies on the excluded root, or +/-b1 is optimal
on that line. Sign symmetry reduces the remaining case to j=1.

Write b1=(x1,y1), b2=(x2,y2) in endpoint coordinates. The remaining
cost is the coercive convex piecewise linear function

    F(i)=|i*x1+x2|+|i*y1+y2|.

Its real minimizers form a point or a closed interval whose endpoints
are among the existing kinks -x2/x1 and -y2/y1; zero denominators
simply supply no kink. Its integer minimum occurs at a floor or
ceiling of a minimizing endpoint, or inside the intervening flat
interval. The root condition excludes either no integer or one
integer i: if its coefficient on b1 is zero, its value on b2 is
nonzero by independence. Including the adjacent integers at every
kink therefore retains a minimum after exclusion, including when
an endpoint is an integer or the minimizing interval is flat.
This proves completeness in every degenerate coordinate case.

## Exact actual-source witness

At degree six in the shortcut orbit of seed 27, the complete source
has S_0=0 and S_6=4/9, with Y=28 and rho_16=28. The algorithm gives
w=(2304,1024) and D=2304. The source price is 256/9, hence the paid
value is 65536. The complete endpoint gcd is 256: the primitive
image is (9,4), its effective precision is eight and its actual
value is 9*28+4=256. Thus the true minimum margin is exactly zero.

This value also follows without the search: an actual nonroot value
in Gamma_16 is a nonzero multiple of 65536, while
|28u+v|<=(256/9)D. The displayed vector attains that lower bound.
The finite radius-four Euclidean-center search specified in the
statement returns 593152/9, strictly larger. This is a counterexample
to that search rule, not a defect in L3360's distinct complete
value-coset optimizer. Its extremality statement is unchanged.

## Controls and verification

The proof is rational lattice geometry and is independent of a and
eta. Signed-three and five sources use their own endpoints and bank.
Only the lower bound in the actual-source example uses one integer
bank compatible with every required bit. Neither the geometry nor
the finite search proves such compatibility or an H1 contradiction.

The executable author checks compare all 1,134 declared small cases
against complete bounded-coordinate enumeration and twenty actual
source cases through e=596 against L3360's exact value-coset routine.
The written reduction proves the infinite algorithmic statement;
the finite checks alone do not. No independent verification is held.
