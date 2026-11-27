---
name: research/g0_cycles/ordinary_cycle_surgery
desc: "A least-minimum cycle sketch through exact dual returns, sparse-edit rigidity and full-divisor signed-height selection."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T06:14:03Z
---

# research/g0_cycles/ordinary_cycle_surgery

[[research/g0_cycles/_index|..]]

[[research/g0_cycles/ordinary_cycle_surgery/dual_returns|dual_returns]]: Complete affine-center slices, the exact dual budget bridge and open integer guards that fail to force closure.

[[research/g0_cycles/ordinary_cycle_surgery/evidence/_index|evidence/]]: Exact source and target witnesses, complete declared center/profile searches, and ordinary and native controls for cycle surgery.

[[research/g0_cycles/ordinary_cycle_surgery/offsets|offsets]]: Actual-source signed offsets permit count changes and phase crossings but still require cyclic integer selection and a nontrivial target.

[[research/g0_cycles/ordinary_cycle_surgery/profiles|profiles]]: Binary forcing, Mersenne first gains, mixed signed windows and the remaining full-modulus variable-tail supplier.

[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/_index|source_profiles/]]: Whole-source rotations and reflected shadows lead to donor selection, distributed-support restrictions and a finite-window affine barrier.

[[research/g0_cycles/ordinary_cycle_surgery/sparse_edits|sparse_edits]]: Full-divisor criteria for sparse exponent edits, changed-count source charges and the ordinary common-arc obstruction.

***

The target is [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526,
the absence of nontrivial positive shortcut cycles]]. All results here
are author-recorded. Exact consumers and finite witnesses do not supply
the missing ordinary-source selection theorem.

## Complete minimum argument

Assume a nontrivial positive ordinary odd cycle exists, and choose one
with least minimum m. Write its primitive exponent word as e, with
K letters, A=sum e_i, B_i=sum_(j<i)e_j, and

    Delta=2^A-3^K,
    W_i=3^(K-1-i)2^B_i,
    rho=sum_i W_i,
    x_0=rho/Delta.

At a minimum cut x_0=m. All rotated numerators satisfy
2^e_i rho_(i+1)=3rho_i+Delta. Thus ordinary closure is exactly
Delta|rho, and it propagates to positive odd integers at every phase.
The [[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|held
ordinary minimum estimate]] also supplies m>=33 and
3/2<A/K<8/5. In particular A<2K. Its minimum bound alone is neither
a maximum bound nor a bound on K.

The following is a complete conditional proof of the target.

1. The assumed ordinary source supplies its full divisor and every
   actual cyclic row.
2. **[GAP 11e-P-tail]** Select a cyclic integer height profile H with
   f_i=e_i+H_(i+1)-H_i>=1 and signed charge
   C_H=sum_i W_i(2^H_i-2^H_0)<0 divisible by Delta.
3. [[theory/g0_cycles/L2940_signed_height_cycle_consumer/_index|L2940]]
   constructs a positive ordinary closed target with the same K,A
   and starting value below m. Since A<2K, it cannot be the trivial
   odd cycle.
4. Its minimum is below m, contradicting the choice of the source.

The unrestricted supplier in step 2 is equivalent to L526: it implies
the contradiction, and L526 makes its premise empty. No strictly weaker
keystone or independent strength ruling is claimed. The proposed tool
on this equivalent form is the actual-source, transition-constrained
signed residue problem in [[research/g0_cycles/ordinary_cycle_surgery/profiles|the profile construction]].
The fixed-pulse variable-tail family is a tested sufficient subfamily,
not a proved cover.

The broader [[research/g0_cycles/ordinary_cycle_surgery/offsets|signed-offset construction]] allows changed totals
or repeated source traversals. It retains the new target determinant,
all-phase integrality and exclusion of the trivial basin. Its selection
gap is separate. The older primitive-rank assembly uses least
lexicographic (A-K,b), where b counts exponents above one; a minimum
decrease is not silently substituted for that rank. Existing literal
languages have their proved rank consumers, but arbitrary language
coverage and the ordinary half-count target remain open.

## What the tests decide

[[research/g0_cycles/ordinary_cycle_surgery/dual_returns|Complete dual-return normalization]] eliminates the free
endpoint as a repair for a failed closure. Correct counts, positivity
and strong ordinary minimum-prefix guards do not force endpoint equality.
The full invariant-set repair is valid but fails on those open controls.

[[research/g0_cycles/ordinary_cycle_surgery/sparse_edits|Sparse surgery]] has exact full-divisor criteria and the
ordinary shared-arc obstruction of
[[theory/g0_cycles/L2939_two_edit_ordinary_cycle_rigidity/_index|L2939]].
At most two edits cannot construct a different large ordinary cycle,
even with changed division totals. The Mersenne first-gain condition
also blocks the maximum-at-minimum height restriction at every height
bound, unless that source branch is excluded separately.

Mixed profiles escape both restrictions. Four distributed edits give
literal first-gain rational targets on S1 and V7, but fail on S2.
A variable tail repairs S2 with fourteen changed positions and its
entire source gcd. These are nonintegral cycles. They establish that
the larger construction is real, while leaving its ordinary coverage
unproved. The [[research/g0_cycles/ordinary_cycle_surgery/evidence/_index|self-contained exact evidence]] retains
the source words, target words, native controls and complete stated
finite tests.

## Failure point and continuation

The ordinary source relation sum W_i=0 modulo Delta does not preserve
the binary coefficients, forced prefix, sign or legal transitions when
used as an arbitrary lattice relation. Moreover Delta>2^K on a
hypothetical source with K>=512, so a fixed binary-tail family cannot
cover every residue. What is needed is its particular source-dependent
residue, with a strict negative charge, or an admitted larger family.
No theorem currently forces that event.

The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/_index|whole-source
rotation and donor argument]] supplies a separate block-rank face whose
nonidentity admitted words save blocks automatically. Complete rational
repairs and a guarded singleton isolate its remaining ordinary existence
gap. Distributed integer support and exact finite-window affine rigidity
restrict the proposed implementation without closing that gap. The minimum
and primitive-block ranks remain separate throughout.

The most direct continuation acts on that specified residue using the
actual source rows. Additional positive windows or altered target periods
must earn their own full-divisor and original-minimum comparison. Merely
increasing a center table, relaxing to real weights or finding a lattice
span does not discharge the gap. Positive 3x-1 cycles through 5 and 17,
5x+1 cycles through 13 and 17, and the negative 3x+1 conjugates remain
controls. The exact algebra is compatible with them; any eventual
exclusion must use the positive ordinary 3x+1 source.
