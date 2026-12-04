---
name: research/record_depth_duality/annular_cycles/correction_memory
desc: |
  Finite phase memory gives boundedness; signed correction defects retain the original-source obstruction to a native lifetime estimate.
tags: []
sources: []
created: 2026-10-28T04:10:00Z
updated: 2026-10-28T06:07:33Z
---

# research/record_depth_duality/annular_cycles/correction_memory

***

The native maps and their phase are supplied by
[[theory/models_computation/L7972_native_a_return_maps/_index|L7972]].
The [[research/record_depth_duality/annular_cycles/digit_graphs|balanced-digit and two-endpoint graph construction]]
gives the exact source interface: forward and inverse residues share the
same ordered correction history and integer parameter, so they cannot
be multiplied as independent sieves.
[[theory/models_computation/L7974_finite_phase_memory_boundedness/_index|L7974 proves boundedness under one fixed finite phase correction rule]].
[[theory/models_computation/L7975_finite_quotient_shadow_obstruction/_index|L7975 separates arbitrary finite quotient-shadow failures from an infinite integer path]].
Neither result assigns such a rule to an unrestricted original source.
This page records the attempted extension and its exact missing estimate.

The finite-memory proof writes

    g(theta)=4S/t+h(T theta)-h(theta),
    v_n=z_n/t_n-h(theta_n),
    v_(n+1)-v_n=4S/t_n.

Here g=c/(p t), t is the true phase in[1,4/3), S is the sum of the finitely
many circle jumps of g, and K=t h is bounded and piecewise constant.
For the five-state policy, S=2511/262144. Its successive K values are
26865/8192,29513/8192,31561/8192,7867/2048,8955/2048 at phase cuts
1,256/243,65536/59049,32/27,8192/6561,4/3. All numbers are reconstructed
by the exact rational cell checker. The code paths below are relative to
the shared [[research/record_depth_duality/evidence/_index|evidence owner]].

## A bound for the explicit policy

The five-state policy has an explicit bound indexed by expanding
continued-fraction denominators q of beta=log(9/8)/log(4/3). If q>=32 and

    3^(q-20) > 2 z_0+2q+6,

then no positive path in that policy survives2q+8 edges. Indeed the
phase-comparison lemma in L7974 gives a matching run of at least
floor((q-2)/2) letters. Four letters synchronize the policy and at most
two more reach a VU boundary, leaving at least floor((q-2)/2)-6 equal
corrections. Their entering integer difference is divisible by the
corresponding power of3, while the native linear envelope bounds its
absolute value by2z_0+2q+6. It must vanish. The equal A/B state at these
two boundaries gives equal positive Y=z-h_state-3. Their phases lie in
[256/243,32/27), so an expanding convergent with q>=32 increases the phase
without wrapping. Y/t would decrease, contradicting the policy's positive
return drift. This is a convergent-indexed bound, not an O(log z_0)
bound without further control on the convergents. The exact q127 check
has263 phase cylinders, minimum raw agreement63 and at least58 equal
corrections after synchronization.

## Finite memory is an additional hypothesis


The native residue guards do NOT imply that corrections are determined
by any one uniform finite phase window. For every proposed past length m,
take a true phase word with two occurrences of the same length-(m+1)
factor. Set all correction digits to0 except that the later occurrence's
last correction is1. Both0 and1 are in both native digit alphabets. If
the composed affine word is z_N=(P z_0+C)/Q, choose

    z_0 == -C P^(-1)  (mod Q),

then add Q to choose a positive representative. Composition/invertibility
modulo powers of3 implies each intermediate quotient is integral. Its
specified correction is one of the unique native allowed digits, so it is
the actual native edge. Direct iteration verifies positivity and guards.
The same past and current symbol now has corrections0 and1 at two times
on this ONE finite positive integer path. This construction works for
arbitrary m, because the rotation has only m+2 factors of length m+1.

First tests in `util/phase_coboundary.py` use the anchored phase32/27 and
m=1,2,4,8,16, with word lengths9,12,18,30,54. For m=4, the one entering
integer575801809652161511433 has the repeated factor UVUVU at correction
indices4 and9, with digits0 and1 respectively. This is an explicit source
family, not an enlarged census. It refutes a UNIFORM finite-memory claim
from the native guards alone. It does not refute source-dependent finite
memory for an infinite path, nor does it refute RET's logarithmic bound.

**Exact remaining link.** To apply L7974 to RET, one must control the
memory or exceptional corrections of an actual source. A finite prefix
can always acquire a longer phase lookup table; that tautology supplies
neither one fixed infinite rule nor a uniform time bound. The finite-memory
theorem gives no price for switching rules, for corrections outside a rule,
or for ternary carry states with unbounded history. Those inputs are open,
not supplied by the five-state policy or its residue graph. General
wide-word coverage and the original D/FAST split remain separate gaps.

## Signed defects beyond finite phase memory

For a chosen
finite-memory reference rule, let e_n=(eta_actual-eta_reference)/p_n.
The exact replacement for the finite-memory identity is

    v_(n+1)-v_n = (4S+e_n)/t_n.

Thus discrepancy signs and positions matter; their count alone does not
bound this drift. To preserve integrality, compare two actual integer
segments of one source whose DRIVER words agree. Write Delta_i for the
difference of their values and d_i for the difference of their native
corrections. If the prefix multiplier is2^A_i/3^E_i, then

    3^E_L Delta_L = 2^A_L Delta_0 + sum_(i<L) d_i 2^(A_L-A_(i+1)) 3^E_i.   (DEF)

This is the ordered defect polynomial; removing its order or resetting
Delta_0 loses the original-source information. Let j be its first nonzero
correction discrepancy. Different allowed native digits are distinct
modulo the step denominator Q_j=3^e_j. Therefore

    nu_3(d_j)<e_j,
    nu_3(Delta_0)=E_j+nu_3(d_j)<E_(j+1).           (FIRST)

To prove this, every later term in(DEF) is divisible by3^E_(j+1), whereas
the first nonzero term has exactly the displayed smaller valuation. The
terminal term is divisible by3^E_L. Powers of2 are units modulo3. If
there is no discrepancy, the old divisibility3^E_L | Delta_0 is recovered.
These are exact identities, not independent-density statements.

There is a modest necessary disagreement count, with its essential
coalescence exception. Assume the two compared segments are distinct at
their start and |Delta_i|<=M throughout L edges. Native U and V are
strictly increasing on their domains: for a positive input gap, the output
numerator difference is at least8-4>0 for U and32-28>0 for V. Thus no
Delta_i is zero. Put
V=floor(log_3 M). A zero-discrepancy edge spends e_i>=2 units of the
valuation nu_3(Delta_i); a nonzero-discrepancy edge can restore at most V
units. If K edges have a correction discrepancy, partitioning into the
K+1 zero-discrepancy stretches gives

    2(L-K) <= (K+1)V,
    K >= (2L-V)/(V+2).                            (COUNT)

The estimate allows large refunds at each discrepancy; it does not charge
each defect a positive signed amount in the finite-memory identity. For matched phase blocks on
one positive path through time2q+O(1), the linear envelope permits
M=O(z_0+q). Thus a long noncoalescing comparison needs order q/log(z_0+q)
disagreements, but no theorem bounds their availability. If the two
entering values coincide, their common native segment coincides as well
and(COUNT) does not apply. The genuine true-phase path

    9 --U--> 8 --V--> 10 --U--> 9 --U--> 8 --V--> 10 --U--> 9

has equal three-step segments starting three places apart; it explicitly
keeps this exception. No exclusion of all local cycles is inferred.

`util/phase_defects.py` checks6786 native edge pairs covering the mod81
source-pair patterns with positive gaps1..81, verifies(FIRST) and(DEF) on
40 explicit single-defect families in one40-letter anchored phase word,
checks(COUNT) on those families, and retains the coalescing control above.
The families use whole positive integer paths and all native guards. They
are algebraic source families, not a larger endpoint census.

**Failure point after this repair.** Signed defects can refund ternary
divisibility, and repeated values can coalesce during a common phase
block. Neither(FIRST) nor(COUNT) prices the signed refunds across nested
returns or eliminates that coalescence branch. This is the exact missing
cumulative estimate. It is not refuted by the finite-memory counterexamples,
but it is not proved here. The repair retains all the data it would need
and has been first-tested; the logarithmic native lifetime remains open.
