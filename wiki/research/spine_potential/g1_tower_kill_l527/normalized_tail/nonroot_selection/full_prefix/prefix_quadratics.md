---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/prefix_quadratics
desc: "A direct original-bank quadratic sketch with complete content, adaptive determinant cost, an exact cycle control and the tending-depth root-distance gap."
tags: []
sources: []
created: 2026-10-28T06:19:35Z
updated: 2026-10-28T08:00:46Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/prefix_quadratics

***

The direct family retains one odd original bank M and complete
primitive prefix forms U=aX+b and V=RU+2^N C. At a good ternary
reset, a=3^sigma and C is positive odd and prime to three. With
k=B+R, no original term is removed in the identity

    (BU+V)^2+D U^2=(kU+2^N C)^2+D U^2.

[[theory/g1_tower/L3895_exact_prefix_quadratic_content/_index|L3895 determines every prime-power content factor and the exact all-carry optimizer]]
when D=2 mod4, D=2 mod3 and gcd(D,C)=1. For U(M)=2^N n,
the value precision is 2N+1 for odd k and 2N-1 for even k, while
strict positivity excludes a real root. The complete coefficient norm
is the maximum of the two quadratics obtained by evaluating at 1 and -1.
These are direct integer-polynomial facts, independent of a reciprocal
or contact representation.

## Exact conditional proof sketch

1. Fix one hypothetical ordinary positive integer H1 orbit and its
   unchanged original odd bank M. Retain every complete prefix and toll.
2. Write K_i=N_(i+1)-N_i and let d_i be the depth at the selected
   reset. Select cofinally many good resets with d_i+K_i<N_(i+1)/2,
   and, if using the adaptive determinant, log C_i=o(N_i).
   These are explicit source-selection inputs to this direct sketch;
   the elementary content theorem does not establish them.
3. The displayed inequality implies N_i-K_i-1>=2d_i. Both binary
   precision branches therefore exceed the next original clock by at
   least 2d_i. Every selected polynomial is positive at the same M.
4. Use L3895's exact optimization over parity, ternary roots and roots
   modulo each divisor of C_i. This removes the unspecified extra
   carry factor. It retains D in the raw ordinary norm.
5. **Open:** prove that the optimized primitive ratio becomes unbounded
   on these H1 cutoffs, with growing depths used quantitatively.
6. Integer evaluation bounds every such ratio by M^2. Step 5 would
   contradict that bound and prove L527. Its H1-restricted universal
   statement is target-equivalent by this implication and vacuity,
   not a strictly weaker keystone.

The usual ternary-only quantity J is the optimizer restricted to the
carry divisor one. The exact all-carry quantity E satisfies J<=E<=C J.
Keeping all divisors is necessary if a subexponential but unbounded C
could affect a proposed unbounded-gain argument.

## Repair and first test

Determinant two cannot collect a carry prime at which -2 is not a square.
Choosing D=3C-1 or 9C-1 according to C modulo four opens the whole C on
k=+-1 modulo C, retains both binary precision values and keeps the two
ternary root branches. Its price D<=9C-1 remains in the coefficient norm.
The complete actual witness M=12899, ordinary seed51595, word
O^2(EOEE)O^3(EOEE)O^4 has C=5, U=9X+5,V=729X+1045 and N=7.
At k=1, replacing D=2 by14 changes the exact primitive ratio from
8192/107027 to8192/21523 at the same precision15. The proof and
executable witness are retained with L3895. This finite improvement
does not estimate the root-class distance cofinally.

## The precise obstruction and remaining input

The actual 1-2 cycle has complete data N=2sigma, U=3^sigma X+
(4^sigma-3^sigma), C=1. It has short good cutoffs and growing excess
source precision, but its complete determinant-two optimum is exactly
one for all sigma>=2. Its depths remain one, so it does not refute
step 5. It does refute a proof that uses only the preceding cutoff
conclusions and discards tending depth.

Allowing k and D to vary does not supply a generic sublinear coefficient
estimate either. On the same cycle, full ternary divisibility demands
(k+1)^2+D=0 modulo 3^sigma. Positivity forces
k^2+D>=(3^sigma-2)/2. Thus a dimension-only o(3^sigma) bound is false.
This does not rule out an estimate using the actual H1 state n_i and
its reduced carry C_i. Those two integers appear in the exact
transported ternary condition

    v3((k n_i+C_i)^2+D n_i^2).

The next live link is to control this condition jointly with the real
norm-minimizing interval, using tending depths or a further actual-H1
consequence absent from the cycle. Neither congruence solvability nor
the complete content formula is such an estimate.

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/gap_and_cluster_tests/quadratics|The actual-state bound prices the carry and determinant jointly, and the complete convex optimizer gives a finite balanced-determinant improvement]].
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/gap_and_cluster_tests/clusters|The cluster calculation retains a binary index-four defect and a mixed construction with bounded gain]].
These results leave the cofinal original-bank norm estimate open.

## Distinct cost interfaces and controls

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/pricing|The contact comparison retains a separate binary multiplier, affine contraction content and full weighted lift]].
Its tested failure does not refute the direct polynomial implication.
[[theory/g1_tower/L3896_saturated_symmetric_powers/_index|The symmetric-power bound]]
applies only inside one complete contact image with unchanged metric.

For a=5^sigma and D=2 there is no five-primary coefficient content,
because -2 is not a square modulo five. Other determinants are not
excluded by this statement. Signed carries obey the local formulas
with |C|; the positive-three source-selection premises do not transfer.
Coefficient content, endpoint content and a reciprocal denominator are
distinct. The old Delta(s)=9(s-7)/4096 and its admissible root remain
unchanged, as do the nonlinear three-phase and normalized affine-tail
families.
