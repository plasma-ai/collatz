---
name: theory/spine_potential/L1545_guarded_two_depth_descent/_proof
desc: Complete author argument with exact integer guards and stated scope.
tags: []
sources: []
created: 2026-10-26T16:17:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/spine_potential/L1545_guarded_two_depth_descent/_proof

***

## A two-depth operation at the original source


Fix D>=3 and write

    m=D-2, q=3^m-2^m, Q=q/gcd(q,5),
    a=32-5*3^m/q=27-5*2^m/q.

Then 17<=a<27, the reduced denominator of a is Q, and gcd(Q,6)=1.
Suppose ONE positive divergent integer n has its entire parity sequence
partitioned into literal blocks 1^d_j 0, with every d_j in {2,D}.
Assume in addition n=-5 modulo Q. This hypothesis is automatic for D=3,4,
since Q=1 there. The conclusion is a positive divergent integer z<n,
whose odd runs have length at most D+2 and whose normalized completion is

    L(z)/L(n)=a/32<1.                                  (1)

This conclusion supplies a smaller H2 source. It does not assert that the
output remains in the input grammar or that such an infinite input exists.

Let x_j be the input anchor after j complete blocks. For j>=1, x_j=4
modulo9: the last even step of a run of at least two odds gives

    x_j=[3^d*(x_(j-1)+1)-2^d]/2^(d+1).

Also x_j=3 modulo4 because the next block begins with at least two odds.
Thus x_j=31 modulo36 and v_j=(x_j+5)/36 is an ordinary integer. For j>=1,

    2^(d+1)*v_(j+1)=3^d*v_j+c_d,
    c_d=2^(d-2)-3^(d-2).                               (2)

The first anchor satisfies the separate, stronger-for-this-purpose identity

    2^(d_0+3)*v_1=3^(d_0-2)*(n+1)+2^d_0.              (3)

Modulo Q, the two transitions in (2) are both multiplication by9/8:
c_2=0, c_D=-q, and 3^m=2^m modulo Q. Equation (3) gives
v_1=(n+5)/32 modulo Q for either first depth. Therefore Q divides every
v_j. The quantities

    y_j=a*v_j-5                                         (4)

are integers. This is the actual-source integrality step; arbitrary
2-adic tapes or separate finite realizers would not supply these integers.

For a word with d odd symbols and one even symbol at position k, counted
from zero, the affine deposit is

    C_(d,k)=3^d+2^k*3^(d-k)-2^(d+1).

Substituting (2) into (4) shows that a depth2 input block becomes the
literal output110, with deposit5, and a depthD input block becomes
the literal output0 1^D, with deposit2*(3^D-2^D). The two affine identities
have integer endpoints. For any fixed binary word, its affine divisibility
condition is its unique parity residue modulo2^length, so the endpoints
ensure every prescribed intermediate parity. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) These are actual Collatz
steps, not just a formal relation between anchors.

There is an essential original-prefix credit. Put r=d_0-2 and define

    z=[2^r*(y_1+1)-3^r]/3^r.                            (5)

Equation (3) gives v_1=1/8 modulo3^r. Since
a-32=-5*3^m/q and r is either0 or m, y_1+1=a*v_1-4
is divisible by3^r in the localization with denominators coprime to3.
It is an integer, hence divisible by3^r as an integer. Thus z is integral,
z+1 is divisible by2^r, and its first r steps are odd and end at y_1.
The initial depth is paid by legal predecessors, not discarded.

Since the input diverges and a>0, y_j tends to infinity. All intervening
output words have bounded length, so the full output orbit diverges too.
The nonpositive integers are forward invariant under T. Consequently
every earlier y_j and z is positive. Direct substitution into (5) gives

    z=[a*n+(a-32)*(1+4*(2/3)^r)]/32.                    (6)

Both a-32 and the correction in (6) are negative, proving z<n. After
the initial odd prefix, the output uses110 and0 1^D. Its longest possible
odd run has length D+2, across a depthD/depth2 boundary. Thus its divergent
orbit belongs to H2 under the corpus split.

At corresponding anchors, the input has three more elapsed steps and
two more odd steps than the output. Their homogeneous coefficients are
therefore in ratio9/8. The affine slope at anchors is a/36, so (1) follows
from the finite positive completions supplied by [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000's finite reciprocal bound]]. In reduced form
the numerator of a is greater than1 and coprime to6: before cancellation
it is 3^(D+1)-2^(D+3), and its gcd with q is gcd(5,q).
Thus a/32 is not in 2^Z*3^Z. Equation (1) and the common-future identity
in [[theory/spine_potential/L1550_integer_filter_completion_descent/_index|L1550's common-future identity]] show that the two divergent orbits never coalesce,
even asynchronously.

The first two cases have particularly simple original-source formulas:

| Input depths | First depth2 | First depthD | Completion factor |
| --- | --- | --- | --- |
| {2,3} | (17n-75)/32 | (17n-55)/32 | 17/32 |
| {2,4} | (23n-45)/32 | (23n-25)/32 | 23/32 |

For D=5 the source guard is n=-5 modulo19 and the factor is473/608.
For D=6 the guard is n=-5 modulo13 and the factor is335/416.

## What the operation supplies, and what it does not

A least positive divergent H2 integer cannot have any covered whole
profile, since (6) constructs a smaller such integer. The same holds
for an H2 integer minimizing L, since (1) lowers L. Such a minimum exists
if H2 is nonempty: L(n)>=n and one candidate bounds the finite set of
possible minimizers. This is a conditional consumer, not a proof that H2
is nonempty or empty.

If the grammar starts only at a later time t, the original-source factor
is A_t(n)*a/32. No arbitrary entry clock has been paid. Moreover, the
nonzero residue classes modulo Q are invariant under the unit9/8.
An uncovered source cannot enter the covered zero residue merely by
waiting inside the grammar. A finite depth5 witness makes the failed
integrality step explicit: source6071929883 has literal prefix
(110111110)^4; its first anchor is6830921119, v_1=189747809, and
a*v_1-5=89750713562/19 is not an integer. This is a finite counterexample
to automatic integrality, not a divergent counterexample.

The constant affine iteration repair also fails exactly. On the image
alphabet U_2=110, U_D=0 1^D, suppose f(y)=alpha*y+beta, alpha>0,
has an output word of the same length and odd count for each letter.
Let its deposits be K_2 in {5,7,10} and K_D<=2*(3^D-2^D).
The depth2 identity gives beta=5alpha-K_2. The depthD identity then gives

    p*alpha=(3^D-2^(D+1))*K_2-K_D,
    p=3^(D+1)-2^(D+3)>0.

The right side is at least
5*(3^D-2^(D+1))-2*(3^D-2^D)=p. Hence alpha>=1.
No constant affine contraction can be iterated uniformly on this full
image alphabet while retaining each letter's counts. Variable clocks,
arbitrary future-dependent selection and nonlinear operations are not
excluded by this argument.


## Controls

The original-source operation uses the positive additive carry. For 3x-1,
negation changes the depth-2 formulas to (17n+75)/32 and (23n+45)/32;
both fix the positive cycle source 5. That bounded cycle has zero normalized
completion, unlike the positive completion of a divergent source. For 5x+1
the literal 110 map is (25x+7)/8, and f(x)=(17x-95)/36 fails to commute
with it: f composed with the map minus the reverse composition is 247/48.
The general theorem therefore does not transfer to either control as a
cycle-excluding or convergence claim. The no-amplification conclusion is
only a restriction on its stated affine image class.
