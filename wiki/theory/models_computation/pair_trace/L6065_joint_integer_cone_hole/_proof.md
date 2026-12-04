---
name: theory/models_computation/pair_trace/L6065_joint_integer_cone_hole/_proof
desc: "An exact full-conductor cut excludes the smallest-content integer fiber and rounding repairs existence."
tags: []
sources: []
created: 2026-10-28T06:00:00Z
updated: 2026-10-28T06:00:00Z
---

# theory/models_computation/pair_trace/L6065_joint_integer_cone_hole/_proof

***

Use the conventions in the claim. The shortcut map sends even x to x/2
and odd x to (3x+1)/2. All coefficient rows below belong to the same
positive integer 27. Put z=2/3 and

    C_(ell,i)=c_(20+ell-i),  1<=ell<=11, 0<=i<=20,
    E_i=2^(i+a_(21-i)) y_(21-i),
    V_i=2^i 3^(20-i),
    D(q)=q_0-sum_(i=1)^20 |q_i|z^i,

where y_j=T^(a_j)(27). The original carry identity gives
E(q)=U0(q)+81V0(q); all entries are integers. The greatest odd-time
coefficient used in C is c_31, at time 43, before the first descent.

## The full image and the rational cone

Let K=ker(C) intersect Z^21. The exact column image of K under (E,V,q_0)
has basis

    [ 2^41  0  0 ]
    [    0  2  1 ].                                  (1)
    [    0  0  1 ]

The retained certificate contains a saturated basis B of K and an
integral preimage of every displayed column. Saturation is checked by
CB=0, full kernel dimension and unit Smith invariants. Multiplying
(E,V,q_0)B by the inverse of (1) gives an integer matrix. These two
inclusions establish equality of the full integer image.

Write (u,v)=(21596477719,3126931225). Directly u+81v=2^38 and
gcd(u,v)=1. Thus an integer form with raw pair (g u,g v) can exist only
when 8 divides g, and every such raw pair is algebraically attainable.
The leading coefficient must have the same parity as g v.

The exact minimum weighted tail in the rational fiber

    Cq=0, q_0=1, E(q)=2^38, V(q)=v

is

    rho=2744029456825192/2791997280903537 < 1.          (2)

A rational optimizer and a matching feasible dual are retained. Scaling
this vector by 8 gives the claimed strict rational realization at
(E,V,q_0)=(2^41,8v,8). By (1) that same triple has an integral preimage.
The issue is whether an integral preimage lies inside strict dominance.

## Reducing every possible leading coefficient to eight

The whole-cone dual from L6062, also checked directly here, gives

    E(q)<=B q_0 whenever Cq=0 and D(q)>=0,
    B=41039727301862791053312/133919906677.            (3)

Since 7B<2^41, a strictly dominant integral form with E=2^41
must have q_0>=8.

Fix E=2^41 and V=8v but allow q_0 to vary. A feasible weighted-tail
dual gives

    tail(q)-q_0 >= alpha q_0 + beta,
    alpha=417833148883456/568593419055471 > 0,
    beta=-72738785118047128/11940461800164891.         (4)

Its zero is

    -beta/alpha=9092348139755891/1096812015819072<9.

Consequently strict dominance requires q_0<9. Together with (3),
the only integral possibility is q_0=8. The full image's parity
restriction is retained, although these two bounds already suffice.

## The complete-conductor exclusion

Let A be the matrix consisting of C, E and V on the twenty tail
coefficients, and use the rational dual for (2). Write
g_i=(A^T y)_i and w_i=z^i. Every point in the q_0=8 fixed-pair fiber
satisfies

    tail(q)-y^T rhs
      =sum_i ((w_i-g_i)q_i^+ +(w_i+g_i)q_i^-).        (5)

The thirteen columns with |g_i|=w_i form an invertible basis. The
remaining indices are 1,2,3,6,7,10,14, with strictly positive prices
in both signs. Solving for the basic coordinates shows that integrality
of q_8 requires

    9348152 q_1 +12759728 q_2 +2544472 q_3
    +2523000 q_6 +3886488 q_7 +18015240 q_10 +q_14
       =6017640 modulo 19217688.                    (6)

This is a necessary condition derived from the complete equations;
none of its 2 or 3 factors is removed. Multiply the prices in (5) by
2791997280903537. The prices of increasing or decreasing one free
coefficient by one are:

| Index | Positive price | Negative price |
| --- | --- | --- |
| 1 | 3308398125437056 | 414264915767660 |
| 2 | 2339042138005504 | 142733222797640 |
| 3 | 1559964574050176 | 94552333151920 |
| 6 | 80749753699008 | 409477478064576 |
| 7 | 82170414628416 | 244647739880640 |
| 10 | 59066321072352 | 37768687671072 |
| 14 | 399308014424 | 18728594947240 |

Strict dominance would require their total price to be less than

    383742592626760,                                 (7)

which is the scaled value of 8(1-rho). Omitting the possible positive
prices on the basic coordinates only weakens this necessary condition.

Consider the finite residue graph modulo 19217688. A positive or
negative unit change of a free coefficient adds its signed coefficient
from (6), with the respective positive cost in the table. Every vector
of free integers satisfying strict dominance would yield a path from
zero to 6017640 costing less than (7): write each integer as a sum of
unit changes of its own sign. All prefix costs are below the total.

The exact finite check finds and closes all 58065 residues reachable
below (7); 6017640 is absent. It verifies the following certificate
property, independently of any optimization solver: for every retained
residue with label b and every edge of price c with b+c below (7),
the endpoint is retained with label at most b+c. The label of zero is
zero. Induction along a putative cheap path forces every visited
residue, and hence the target, into the retained set, a contradiction.
The entry point regenerates the labels and checks every closure
inequality using integers. Thus no integral dominant form realizes
the content-eight raw pair, for any leading coefficient.

This exclusion does not contradict L6062. Its width-11 form at q_0=8
has primitive pair (21512688565,3127965659), whereas the pair held
fixed here is (u,v).

## A larger-content repair

The following integral vector has Cq=0, q_0=2856,
(U0,V0)=2856(u,v), and strict dominance:

    (2856,6,7,-12,1698,-992,0,-30,5079,11122,-30,
     -7356,-17200,-52440,-344,-204592,-17616,95936,
     466576,-978656,74400).

Its weighted tail is 1094716710272/387420489, less than 2856.
Direct polynomial evaluation and a full gcd give numerical content
2856 and the primitive pair (u,v). The [integer-fiber rounding lemma](transport.md)
constructs this witness from the same rational fiber and an exact
lattice radius. It is not an optimal-content assertion.

The feasible contents are a nonempty subset of 8Z_{>0}; content 8 is
excluded and content 2856 is attained. Their minimum therefore lies
in [16,2856], as claimed.

## Scope and controls

The result excludes one evaluated pair at one scale in one actual
finite window. It does not refute eventual fixed-width positivity,
an adaptive growing-width construction, or a different pair at the
same window. The [transport lemmas](transport.md) explicitly repair
integer feasibility and arbitrary exact primitive precision at a cost
which is not bounded uniformly in degree and width.

On the 3x-1 cycle from 5 and the 5x+1 cycle from 13, the analogous
error row lies in the cancelled row span at these dimensions. Their
augmented image has rank one and error image zero, so the full-image
precision construction does not transfer to these controls. No
polynomial coefficient vector is asserted to be an incoming positive
integer head; that still needs the entire source conductor and positivity.
