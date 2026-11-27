---
name: research/g0_cycles/coupled_height_excursions/macro_transport
desc: "Whole-block transport repairs a local zero-sum barrier, while global forcing controls and conditional unit rigidity isolate the distributed literal-source gap."
tags: []
sources: []
created: 2026-10-26T20:18:01Z
updated: 2026-10-26T20:18:01Z
---

# research/g0_cycles/coupled_height_excursions/macro_transport

***

The target remains the [literal half-cell selector](half_cell_occupancy.md).
The restricted A/B route seeks an exclusion or a decreasing integral
edit on ordinary macro closures. It has separate source-coverage and
primitive-period obligations.

## The exact transport consumer

Put p=3^12,q=2^17,s=3^10,r=2^16,K=111031013 and D=q^m*r^n-p^m*s^n.
In W the maps have offsets K,0; in Y they have offsets 607537,70025.
Forcing d multiplies these offsets. The coordinate relation is
6487Y=288W+70025d. At a cut before the B entering the global minimum,
replace disjoint blocks B^(g_j) A^(k_j) by B^(g_j-l_j) A^(k_j) B^l_j.
Keep l_1=0. With E_k=(p^k-q^k)/(p-q), H_l=(r^l-s^l)/(r-s), the
positive defects add exactly:

    delta_j(l_j)=kappa E_(k_j) H_(l_j) q_(P_j) r^(g_j-l_j) p_(Q_j),
    kappa_W=6487K, kappa_Y=288K.

[[theory/g0_cycles/L2121_whole_block_transport_lattice/_index|L2121 proves the consumer]]:
any nonzero choice with D dividing d*sum_j delta_j has a positive
ordinary closed target and strictly smaller global minimum. Integrality
is derived from the congruence; retaining the first B converts the
starting-value drop into a minimum drop. No primitive-period reduction
or supplier is hidden in this conclusion.

For the four gaps (12,13,14,17), the one-B defects have only the full
nonempty zero subset at forcing D/7. Whole-block moves repair this
particular obstruction: H_3 vanishes modulo seven, and moving three Bs
at any noninitial run gives a strict ordinary descent. Exactly 404 of
2730 protected choices, including zero in the latter count, work in
each coordinate. The same calculation holds for gaps (12,13,14,20).
The older even macro length 60 is not used to assert a one-orbit
orientation exchange; the latter odd length 63 has that property.

## Arbitrary permutations meet a stronger scoped obstruction

[[theory/g0_cycles/L2122_forcing_modified_macro_minimum/_index|L2122 identifies the entire fixed-count minimum]]
at four As, n=59+6j Bs and forcing D/7. The unique minimum up to rotation
is A^2 B A B^2 A B^(n-3), and no ordinary permutation has one or two
cyclic A-runs. At n=59 this follows both from the four admissible
modulo-seven position patterns and from all 37820 gap compositions.
At the minimum all five nonzero protected bounded transports miss the
ordinary lattice.

The two n=59 controls expand to single primitive positive integer
3x+d cycles of totals (1276,2024). Their normalized unit differences
are nonzero ordinary integers, and their unit sums are not all ordinary.
This eliminates positivity, repeated presentation, separate-orbit and
rational-U explanations for the failed forcing-covariant endpoint.
It leaves the full ordinary unit-S premise absent. The full physical
half cell (638,1012) has not been excluded.

Thus the three-B repair is useful but cannot supply an unrestricted
forcing-covariant rearrangement descent. It does not close the question
for literal unit forcing. The obstruction concerns the proposed
one-run/two-run endpoint, not every recursive grammar or shorter target.

## A bounded coordinate discrepancy

At unit forcing ordinary Y implies ordinary W. The converse holds when

    g=gcd(D,6487)=13^[12 divides m]*499^[166 divides m]

is one, in particular for odd m. Start with an ordinary Y closure, hence
also an ordinary W closure. Removing kappa from a sum of transport
defects gives an integer z. Its edit-integrality moduli satisfy

    M_Y=D/gcd(D,K), M_W=D/gcd(D,6487K), M_Y=g*M_W.

A W-zero sum z=M_W*b is a Y-zero sum exactly when g divides b.
This quotient criterion does not assume g coprime to M_W. The factors
13 and 499 both occur in the scaled controls retained with L2121.
They are absent from the four-A modulo-seven controls, so the latter
obstruction is not caused by loss of the W/Y lattice factor.

There is a conditional bridge to
[[theory/g0_cycles/L2118_proper_run_swap_minimum_descent/_index|L2118's proper-subset consumer]].
If the full one-B defect sequence can be partitioned into r>g nonempty
W-zero blocks, normalize each block sum by M_W and reduce it modulo g.
Among the first g+1 prefix sums, two agree. Their difference gives a
nonempty zero union of at most g blocks, hence a proper Y-zero subset.
L2118 then lowers the minimum. The partition supplier is unknown:
a huge number of A-runs does not preclude one W-minimal zero block
containing all defects. The quotient calculation supplies no partition.

## Unit forcing rules out a single adjacent-run move, conditionally

Use [[theory/g0_cycles/L2116_macro_context_rigidity/_index|L2116]]
with its qualified L328 logarithm premise. For a primitive ordinary
macro closure, let v=12m+10n>=20000. Any repeated proper cyclic block
has weight less than v/50. An A-run of length k contains two copies of
A^(k-1), so 12(k-1)<v/50; for a B-run of length l, 10(l-1)<v/50.
Consequently a single adjacent-run window satisfies

    10l+12k < v/25+22 < 49v/50.

Replacing B^l A^k by A^k B^l gives a distinct equal-count word inside
such a window. L2116 forbids an ordinary target at unit forcing in
either coordinate. The same applies to partial adjacent runs. Reduce
any repeated macro presentation to its primitive word before applying
the statement. [[theory/g0_cycles/L2112_seed_macro_minimum_count/_index|L2112's count bound]]
places possible primitive ordinary mixed sources above the threshold.

More generally, two distinct integral fixed-count words cannot share
an aligned proper block of weight at least v/50, unless the matching
rotations are the same word. Cut at that block, remove it, and apply
L2116 to the equal-count complementary windows. A genuinely decreasing
integral edit must therefore change the word throughout the cycle so
that no such long aligned context remains. Multiple distant defects
can still cancel. No impossibility of every global edit follows.

The changed-forcing controls remove most of D from their congruence.
They are outside this unit-source consequence, whose logarithm premise
must remain explicit. The elementary transport and lattice results do
not themselves consume L328.

## Remaining link and the joint-word test

The macro route needs a nonuniform, globally distributed integral edit
using literal unit Y closure, or a different operation on a minimizing
ordinary source. The first test of larger block corrections succeeds
locally; the global rearrangement test fails at its exact general-forcing
scope. Neither establishes an unrepairable unit-source link.

The [joint legal-word kernel](joint_word_kernel/_index.md) is a second
attempt directly at half-cell selection. Its equality/reflection
factorization and negative minors rule out the naive relaxed positivity
argument. Full unit-source positivity and the target-word construction
remain unproved. Reconstructing the source from two coordinates is
not a target-word construction. Neither reconstruction nor the failed
relaxed kernel supplies the missing selector.

All these arguments retain the source-domain limit: completing the
nonconstant selector and the held constant-height consumers would
exclude globally least primitive even-even countercycles. A remaining
least countercycle could have odd gcd, including coprime totals; no
bridge into the half domain is supplied here.
