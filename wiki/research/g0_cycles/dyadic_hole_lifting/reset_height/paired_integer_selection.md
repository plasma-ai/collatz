---
name: research/g0_cycles/dyadic_hole_lifting/reset_height/paired_integer_selection
desc: "Integer height intervals for coupled rotations, a repaired binary failure, and admission of paired sources to changing-height reconstruction."
tags: []
sources: []
created: 2026-10-27T12:03:02Z
updated: 2026-10-27T13:03:44Z
---

# research/g0_cycles/dyadic_hole_lifting/reset_height/paired_integer_selection

***

L526 remains open. The construction seeks a lower-rank ordinary cycle
from one hypothetical positive ordinary source. The unrestricted
supplier is equivalent to L526 by well-founded descent and vacuity.
The tools here are literal rotations constrained by integer endpoint
intervals, and a multiplicative-order test admitting paired sources
to the half-coordinate construction. Neither tool supplies the
remaining uniform existence assertion. All retained results have
author standing.

## One rank for the literal and half constructions

Use the lexicographic rank (A-K,m) on primitive cycles, where m
counts exponents above one. Its first component is positive.
[[theory/g0_cycles/L2928_least_excess_paired_admission/_index|L2928 proves that both same-count block folds and half-cell targets lower this rank]].
Primitive reduction either lowers A-K already, or leaves the
presented strict block loss intact. This combines L2926 and L2927
with a half target without silently exchanging block and period
minimality. A maximum-only operation is not admitted by this argument.

For a paired source (1^s,k,(2k-1)^r,k), set S=sum s, R=sum r
and n equal to its macro count. Then

    K=S+R+2n, A=S+(2k-1)R+2kn,
    A-K=2(k-1)(R+n), A-kK=(k-1)(R-S).

A least-rank source must retain a factor of q=2^k+3 in the
normalizer fold. For a prime p shared by q and Delta, the exact
relation is 2^((k-1)(R-S))=(-1)^K modulo p. If
v2(ord_p(2))<=v2(k-1), it forces K,A even. Every factor of q
passes for k in {2,3,5,7,9,13,17}. A constant positive absolute
half height would be at most k-1, since a sign change has size 2H
and two source letters differ by at most 2k-2. L1082 excludes these
heights. Height zero would contradict primitive period.

Thus these paired sources are admitted to the nonconstant-height
ordinary S/U domain. An actual half target would lower the same
rank. This admission supplies no half target, and a theorem whose
premise explicitly requires a globally least-period source still
needs a separate premise match. The source-level half-cell consumer
L2111 has no such global leastness premise.

The k=4 guard in L2928 has coprime totals (41,65), minimum above
313 and an uncancelled normalizer nineteen. Its two-primary order
test fails. It prevents extending the admission to all paired k by
word shape or height alone. It is nonordinary and does not refute
an additional integer-specific admission.

## Source height enters the target equations

First retain the subgrammar R_s=(1^s,2,2), s in {0,1,2}.
Allow a positive odd forcing c. The source and selected target
macro words have the same K_s=s+2 and A_s=s+4. At source
boundaries put v_i=(X_i+c)/2; at target boundaries put
r_i=(Z_i+c)/6. A one-block target is (1^j,3,1^(s+1-j)),
where 0<=j<=s+1. Direct composition gives

    2^(s_i+4)v_(i+1)=3^(s_i+2)v_i+7c*2^s_i,
    2^(s_i+4)r_(i+1)=3^(s_i+2)r_i+c*b_(s_i,j_i),
    b_(s,j)=3^(s+1-j)2^j.                         (1)

These are actual integer rows when the corresponding cycles are
ordinary. A hypothetical unit source has c=1 throughout. Clearing
a rational source instead has c equal to its denominator and is
only a control.

The binary dictionary j in {s+1,s} has b/2^s in {2,3}.
Unroll the two cyclic rows at a fixed cut. Their slopes and the
positive return denominator are identical, so r_i/v_i is a
positive weighted average of b/(7*2^s). Consequently every
closed positive binary target obeys

    2v_i/7 <= r_i <= 3v_i/7.                     (2)

All one-block rotations for s<=2 instead give upper bound
27v_i/28. If the only extra choice is j=0 at an s=1 macro,
the upper bound is 9v_i/14. These are necessary bounds obtained
from the actual source heights, not a substituted real source.

The attempted three-register splitting v=r^(1)+r^(2)+r^(3)
does not enlarge the dictionary. The target coefficient sets in
(1) are {2,3}, {4,6,9} and {8,12,18,27}. Their only three-term
sums, up to permutation, equal to the respective source coefficients 7,14,28 are
2+2+3, 4+4+6 and 8+8+12. Thus such a splitting forces each
register back into the binary choices. The larger rotation repair
below cannot be obtained from this same-clock positive splitting.
An ordinary-unit splitting remains unproved; the cleared rational
control refutes a forcing-equivariant version.

## The integer interval operation

After a chosen prefix write

    2^B r_i = 3^L r_0 + c F_i.                   (3)

Its required ordinary integrality is the single exact residue

    r_0 = -c F_i*(3^L)^(-1) modulo 2^B.          (4)

For each phase, intersect the initial integer interval with

    ceil((2^B*l_i-c F_i)/3^L)
        <= r_0 <= floor((2^B*u_i-c F_i)/3^L),    (5)

where [l_i,u_i] is the bound from (2), or its stated enlarged
version. Discard a prefix exactly when its interval contains no
integer in the residue class (4). Concatenation updates F_i by
the second row of (1). At the terminal phase retain only exact
returns r_N=r_0.

This operation is complete for the chosen dictionary and tube:
every closed ordinary target obeys (2), every prefix obeys (3),
and (4)-(5) retain exactly their simultaneous integer candidates.
Integral odd macro endpoints also force every interior value to
be an odd integer: forward transport has only dyadic denominators,
while backward transport from the endpoint has only powers of three.
The intersection removes both, and backward parity gives oddness.
Thus two different literal choices cannot accept the same integer
start at a macro; deterministic odd dynamics fixes its exponents.

For a nontrivial ordinary source in this subgrammar, its minimum x_min
occurs at a macro boundary: ones increase a positive odd value and
twos decrease every value above one. Cutting there, (2) permits at
most (x_min+1)/14+1 initial integer r_0 values. With all rotations the
bound is 19(x_min+1)/56+1. These are genuine finite candidate bounds
using the same source. [[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921 bounds the source minimum]]
and hence makes them polynomial in K, with its explicit large constant.
No lower bound on the number of surviving closed candidates is
proved. A bounded exact search is a consumer, not that lower bound.

## A guarded binary failure and a working larger dictionary

[[theory/g0_cycles/L2929_rational_binary_rotation_supplier/_index|The counterexample refuting L2929 is a primitive positive rational source with K=58,A=92 and minimum above 153]].
Its cancellation is g=2435041=7*541*643. All 131072 binary choices
miss the full source residue; their closest integer lift misses a
multiple of g by six. Its half-conductor gcds are one on D and
2435041 on M. Neither half coordinate has thereby become an
ordinary unit source.

On the actual cleared source, c=99230961571191723127, the complete
integer interval operation has six starts after sixteen macros and
none after the seventeenth. Thus large positive height and actual
integer cleared rows do not force binary survival. This is stronger
than a merely local congruence failure, but it still has c>1.

Adding (3,1,1) only at the final macro leaves one integer start
after the full interval filter, and it closes exactly. The explicit
target has the same reduced denominator, is positive and primitive,
and has seventeen blocks instead of thirty-four. This is a repair
of this witness, not a uniform larger-dictionary theorem. Its input,
all literal rows, the complete binary failure and the interval
calculations are retained in L2929's exact evidence.

## Exact failure points and continuation

The integer-lift attempt leaves the ordinary nonvanishing implication
unproved. Its rational height extension is false, even above 153;
three-register positive splitting forces precisely that failed
dictionary. Enlarging the literal choices repairs the witness and
still keeps the endpoint bounds and fixed rank. The remaining task
is to prove that the actual c=1 source forces at least one candidate
through every prefix and the exact closing seam, or to construct a
half target using its now-admitted ordinary S/U data. Separate
prime-wise counts, real intervals without their residues, and a
successful cleared-forcing test do not supply either implication.

The post-mortem favors the full rotation/interval operation over
the binary or three-register simplification, while retaining the
half-cell construction as a distinct route. Its first larger-dictionary
test succeeds on the explicit binary failure. The admission's first
tests are the full seven-row order table and the coprime nineteen
guard. Both tools retain a precise missing existence theorem. Arbitrary
source grammars, bad normalizer factors and the other half-coordinate
coverage cases are still open. No whole-pillar proof, strictly weaker
keystone, or uniform ordinary exclusion follows.


The [[research/g0_cycles/dyadic_hole_lifting/reset_height/paired_phase_states|phase-state construction]] supplies ordinary
selection on every mixture of R_1,R_2 and on a larger explicit language
containing R_0. Its complete fixed-phase classification explains why a
single macro map cannot cover all three letters with strict block loss.
The 182-state language remains restricted; its exact rejected rational
source and the successful mixed source are retained in L2930.
