---
name: research/g0_cycles/dyadic_hole_lifting/actual_transport/failed_repairs
desc: "Exact failures of zero-gap, local projection, fixed-root and one-sided virtual-word shortcuts."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T19:32:59Z
---

# research/g0_cycles/dyadic_hole_lifting/actual_transport/failed_repairs

***

The failures below concern particular strengthenings, not positive integer
cycles. The original-pair alternative is retained in L8603, and the PT
probability estimate is the conditional implication L8606.

## Reduced pair/terminal projection attempts

A crossing pair
against a terminal-only canonical triangle reduces to

    Z=-u(x_a-kappa),
    kappa=a_c-(u'/u) sum_i c_i' a_i in Z[1/6].

The actual normalizers imply D Z is even, so
v2(x_a-kappa)>=s+1 and v3(x_a-kappa)>=t. Since x_a is integral at both
primes and kappa lies in Z[1/6], kappa is an ODD INTEGER. This does not
make it an original state or a fixed point of a bounded local word.

The exact first test `evidence/util/pt_structure.py` reconstructs all 15,615 retained
matches. Their kappa values are exactly {-1,23,35,53}; none is an actual
state of those four sources. There are 912 strict shifted states, but no
close normalized gap. Thus a claim that these matches have no strict shifted
state is false; so is the proposed direct identification of kappa with a
source state on these examples. Neither fact refutes the intended projection
or rarity statement. The terminal realization still controls which of these
strict events could make |Z|<2.

**The kappa=-1 class is paid deterministically.** Its actual pair unit gives
v2(x_a+1)>=s+1>=2, so the next actual exponent from a is 1. Therefore
x_(a+1)-x_a=(x_a+1)/2 is an original pair of exactly the same norm as Z.
A distinct close gap projects to that strict pair. The 15,492 matches with
kappa=-1 all have this projection; all 912 strict shifted states occur in
this class. The 123 positive-shift matches have 41 each at 23,35,53.

**Tested local-form repair.** All initial ordinary pairs and canonical
triangle presentations on the first 32 rows, including equal-height fallback
and pair reductions, were examined for a pure-unit affine multiple of
x_a-kappa. They pay precisely the 15,492 kappa=-1 matches and none of
the 123 positive-shift matches. This refutes only that finite local catalog's
coverage; a pair elsewhere in the source or a probability estimate is still
possible. No strict shifted state in this test lacks the local projection.

**Tested shift-classification repair.** AMP necessarily makes the terminal
triangle slope Lambda'=sum c_i' v_i a 2,3-unit, since its ratio to v_c is
u/u'. There are 1,482 such terminal *presentations* in the retained four
sources. For all terminal c, their potential odd integral shifts contain
29 values, from -1459 to 61. Only four survive actual amplitude matching in
the retained pair comparison. Thus the intended supplier must retain the
actual units, rather than treating all pure-unit terminal slopes as the
same four-shift family. This is not a counterexample to a finite-class
theorem WITH the actual amplitude constraints.

The smallest positive-shift mechanism is completely explicit. In a 3111
terminal block let y=x_292, x_293=(3y+1)/8 and x_296=(81y+179)/64.
The actual primitive canonical form on (292,293,296) is

    -3 y+x_293+2 x_296 = -(3/32)(y-61).

At c=293 the induced shift is 23; its next one-step values are 35 and 53.
The formal final value under 111 is 80, which is even. Thus copying the
entire terminal word to the initial state by declaring the virtual zero
literal is false. This is the exact endpoint obstruction for that repair,
not a failure of the original-member projection statement. The deterministic projection statement remains unproved. L8606 instead
uses bounded active cores and unconditioned probability bounds, under TAIL.



## Literal virtual zeros need not be fixed points

The tempting stronger assertion that a wholly literal virtual canonical
zero must be -1 is FALSE. The word 1311 gives

    -45 -> -67 -> -25 -> -37 -> -55,
    3*x0-x2-2*x4 = -(3/32)*(x0+45).

At x0=-45 this is zero, all five values are odd integers, and its
primitive slope is a unit. The next exponent is 2, outside the nonclosing
alphabet. The height chamber (0,-1,1) for labels (0,2,4) occurs for
homogeneous phase 128/81<theta<16/9. This is an exact local counterexample
to that stronger virtual-root assertion, not a positive BOD cycle or an
actual matched close gap. The prescribed-word probability argument needs only deterministic continuation,
so it survives this counterexample and does not need termination.


## An overlapping-period argument does not determine the slope class

The all-one configuration (n,F,d)=(5,5,3), (n',F',d')=(7,7,5), r=f=20
has both period constraints, equal F-d, coarse size difference below four,
and overlap beyond the Fine-Wilf threshold. Its exact reduced slope classes
are nevertheless 239/7 and 2183/31. Thus periodicity alone does not prove
n=n'. The full class equation and BOD density, used in L8603, are essential.
The word-forcing evidence reconstructs this example.

## Mixed endpoint limitation

Lower barycenters are not automatically odd virtual states: the all-one
lower word of length three yields intercepts 19/4 or 19/6 in the two
relevant height presentations. The complete affine identity, not an
identification of these intercepts with literal upper endpoints, is used
in L8603.

A virtual all-one return based at -1 followed formally by exponent 3 gives
-1/4. Thus forward literalness cannot be inferred from the preceding odd
return alone. This is not a complete admissible mixed H/L amplitude-matching
counterexample. The mixed exclusion is supplied by
[[theory/g0_cycles/L8607_mixed_barycenter_exclusion/_index|L8607's full coefficient-ratio argument]],
which uses ternary integrality only in its exceptional branch and does not
infer forward binary oddness. The failed literal-word extension remains
false and is not a premise of that proof.

## Leading loss and full affine constants

The [[research/g0_cycles/dyadic_hole_lifting/actual_transport/low_residuals|retained LOW witnesses]]
refute three additional strengthenings: every close residual is a
degenerate unit sum; every optimal leading loss has a periodic root or
an original-pair affine projection; and a leading zero group has zero
full affine constant. The exact three nonprojecting BOD gaps retain
fallbacks, two genuine triangles in one case, full-source pair
nonprojection, and separate strict original pairs. They do not refute
an eventual severe-loss estimate on strict-original-free sources.

The [[research/g0_cycles/dyadic_hole_lifting/actual_transport/periodic_certificates|mixed-phase divisor-five witness]]
also refutes a general claim that periodic-root projection has norm
at least one. Binary padding and common-phase norm lattices give
specific repaired sufficient conditions. The remaining general LOW
link is the full affine residual bound in
[[theory/g0_cycles/L8609_conditional_low_affine_bound/_index|L8609's conditional reduction]],
with its external S-unit premise still explicit.
