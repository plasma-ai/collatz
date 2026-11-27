---
name: theory/g0_cycles/L2461_two_interior_cycle_exclusion/_proof
desc: "Complete author argument with its exact hypotheses, dependencies and controls."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2461_two_interior_cycle_exclusion/_proof

***

The argument is author-recorded, using L2459 and L2921 at their stated standing. No positive ordinary shortcut cycle has
one primitive period cyclically parsed as

    (A^p B^q)^j (A^r B^s)^ell,
    A=110, B=11100, p,q,r,s,j,ell >= 1.              (P1)

The two pairs may differ, and all six parameters are unbounded. With
the held one-pair case, this extends the previously excluded repeated
pair followed by one B tail: C^j B^s, j>=2, reparses as
C^(j-1)(A^p B^(q+s)). It does not cover an unbounded sequence of different
pairs, internally oscillating base blocks, or an arbitrary old suffix.

### From one ordinary cycle to two segment entries

Use the literal integer coordinate U=(x+5)/4:

    A(U)=9U/8, B(U)=(27U+11)/32.

Both macro words start with two odd shortcut bits, which force
x=3 mod4. Thus these are integer coordinates of one ordinary source.
Direct composition in x gives (9x+5)/8 and (27x+19)/32,
respectively, and verifies both displayed rows.

Every boundary in a mixed positive closed source has U>11/5. Each
simple pair C=A^p B^q first increases and then decreases, so its
internal minimum is at an endpoint. Writing C(U)=(MU+c)/D gives

    M=3^(2p+3q), D=2^(3p+5q),
    0<c=(11/5)8^p(32^q-27^q)<(11/5)D,
    Z(U)=(M-D)U+c, Z(C(U))=(M/D)Z(U).

The C-boundary iterates are monotone (or constant). Thus the minimum
of C^j occurs at one of its two ends. The same holds for the second
segment. Rotate (P1) so its first segment starts at the smaller of
the two joint entries U0,U1. This is the actual minimum of the
literal shortcut cycle, m=4U0-5. This rotation just exchanges the
two segments if necessary; it does not split one into extra pieces.

L2921 and ordinary integrality give U0>=10 and, with L0=log2 U0,

    L0 < 18433+6 log2 K.                         (P2)

Here K=j(2p+3q)+ell(2r+3s) is the odd count of this one source
period. Source repetition is not used to manufacture a rank saving.

### Audit of the load-bearing segment estimate

The exact integer endpoints give D^j|Z. A zero Z would supply an
ordinary one-pair cycle, already excluded by L2459.

For j>=2 and M<D, Z>0 is impossible: then
D^j<=Z<c<(11/5)D<D^2. Therefore Z<0 and

    D^j<=|Z|<DU, (j-1)log2 D<log2 U, C^j(U)<U.

For j>=2 and M>D, U>11/5 gives Z<MU. Put
gamma=log_D M<log_8 9<9/8. Then

    (j-gamma)log2 D<log2 U.

Using log2 3>3/2 and log2 D>=8 gives

    j(2p+3q)<(12/7)log2 U,
    (M/D)^j<U^(2/7), j<(2/7)log2 U.

The affine sum is bounded by

    C^j(U)<(M/D)^j(U+(11/5)j)<2U^(9/7).

For j=1, the original two run pins give
8^p|U and 27^q|(5C(U)-11), with positive divisible integers.
Consequently C(U)<U^(log_8 9) and

    2p+3q<(4/3)log2 U+log_3 5
          <(12/7)log2 U+2.

Combining these cases recovers the repaired estimate, now audited
before using it as an infinite-range input:

    j(2p+3q)<(12/7)log2 U+2,
    log2 C^j(U)<1+(9/7)log2 U.                 (P3)

Summing the count bound over exactly two segments and bounding the
other entry by (P3) gives

    K < (192/49)L0+40/7 < 4L0+6.               (P4)

Equations (P2)-(P4) force K<131072. At K=131072 the right side of
K<4(18433+6log2 K)+6 is 74146, and the difference between left
and right is strictly increasing thereafter (ln2>1/2 suffices).

### Complete count separation and finite remainder

Let R=pj+r ell and S=qj+s ell. Then K=2R+3S and A=3R+5S.
In particular S<=43690. For each such S the checker finds the last
R with

    3^(2R+3S)<2^(3R+5S)

by integer multiplication. It checks the adjacent reverse inequality
after increasing R by one, and verifies

    1-3^(2R+3S)/2^(3R+5S) >= 2^-32.           (P5)

The defect decreases with R, so the last positive cell is the worst
one and this verifies every positive cell in the range, without a
floating-point acceptance test. The maximum binary exponent actually
needed in the range is 24; the proof retains the weaker 32.

The positive source product identity is

    Lambda=A ln2-K ln3
      =sum_over_B ln(1+11/(27U_at_B))
      <11S/(27U0).

Since 1-exp(-Lambda)<Lambda, (P5) gives

    U0<(11/27)S*2^32<2^48.

Equation (P4) now gives K<9496/49<194. The finite driver deliberately
covers the larger K<=197 range. It enumerates every six-tuple in
(P1) in that range, including both slope signs, coincident interiors,
single repetitions, repeated presentations, and all cyclic orders.

For each pair-power segment it obtains (M_j,D_j,c_j) in U and its
original-x numerator independently from the literal shortcut bits.
For the two segments, denoted (M,D,c) and (N,E,d), the candidate is

    U=(Nc+Dd)/(DE-MN),
    x=[4(Nc+Dd)-5(DE-MN)]/(DE-MN).

An ordinary source would require these to be integers. Every positive
conductor presentation fails both integer tests.

The [complete checker](evidence/_index.md) reports 3,599,043 presentations, of which 1,785,504
have positive conductor. Of those, 1,007,448 have at least one genuinely
repeated segment and 204,506 have both segments repeated. There are
zero integral U and zero integral x. All segment carries are checked
against the original literal rows; 178 additional full rational
replays check the endpoint minimum argument. The exact finite domain is part of the reduction, not a sample of unbounded parameters.

The infinite part is the source-dependent pin/height reduction;
the finite census alone makes no unbounded assertion.

## Failures of unrestricted height and minimum inferences

The asserted height inequality with gamma=log_D M,

    U' <= U^gamma (2M)^(gamma-1),

is **false**, already for C=AB, j=1, M=243,D=256,c=88 and the
ordinary path U=184 -> 207 -> 175. In original shortcut coordinates
the full literal path is

    731,1097,1646,823,1235,1853,2780,1390,695.

This is an exact failure, not a floating-point comparison:
243^128<256^127 gives gamma<127/128, while
175^128*486>184^127 puts 175 above the claimed right side.
The missing sign case is M<D.

The assertion that *any* repeated block places the cycle minimum at a
segment endpoint is also unsupported by monotonicity of its boundary
values. C=BA has the ordinary open segment U=47 -> 40 -> 45, with an
interior minimum. Its rational closed point has U=99/13 at the segment
boundary and 88/13 inside. These refute the local structural inference,
not the unproved existence of an ordinary countercycle. For
C=A^p B^q, however, every internal minimum is an endpoint, and the
iterates of C are monotone; that restricted minimum argument is valid.

## More segments and the precise remaining height gap

For tau simple-pair powers, every internal minimum is still at a
segment endpoint. Start at the global minimum and set rho=9/7 and
G_tau=sum_(i<tau)rho^i. Summing (P3) gives

    K<(12/7)G_tau log2 U_min+6G_tau-4tau.

This is finite at each fixed tau, but its coefficient grows with tau.
It supplies neither a uniform polynomial maximum bound nor arbitrary
cyclic coverage. The 576 ordinary path checks in the evidence verify
the repaired inequalities and both pins over their declared domain;
the argument above supplies the unbounded parameter statement.

## Controls

Ordinary integrality supplies U and the nonzero integer displacement
pins. Positive forcing 11 and the L2921 plus-map sector are specific
inputs. Under 3x-1 the analogous A-fixed cycle through 5 has
U=(x-5)/4=0, outside the positive height argument. Multiplier five
changes both affine rows and the centering. The native cycles through
5 and 17 for 3x-1, and 13 and 17 for 5x+1, are replayed. The H19
nested returns, normalized alias, and arbitrary finite ordinary
continuations of L2918 are not excluded or folded away here.
