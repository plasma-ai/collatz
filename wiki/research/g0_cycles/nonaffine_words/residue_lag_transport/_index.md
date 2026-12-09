---
name: research/g0_cycles/nonaffine_words/residue_lag_transport
desc: "Source-conditioned lag interpolation, modular carry lifting and signed period descent with open ordinary coverage."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-12-09T06:46:49Z
---

# research/g0_cycles/nonaffine_words/residue_lag_transport

[[research/g0_cycles/nonaffine_words/_index|..]]

[[research/g0_cycles/nonaffine_words/residue_lag_transport/evidence/_index|evidence/]]: Exact reusable certificates and replay for residue-conditioned lag and carry constructions.

[[research/g0_cycles/nonaffine_words/residue_lag_transport/finite_controls|finite_controls]]: Complete lag and native-cell replay domains, forcing controls and the boundary of the evidence.

[[research/g0_cycles/nonaffine_words/residue_lag_transport/image_lifting|image_lifting]]: Residue matching before carry selection, higher-prime-power lifts, and signed proper-period controls.

[[research/g0_cycles/nonaffine_words/residue_lag_transport/resonance|resonance]]: Adjacent residue resonance, its nonadjacent repair, and the exact three-tap limitation.

[[research/g0_cycles/nonaffine_words/residue_lag_transport/supplier_limits|supplier_limits]]: Exact limits of supplier classifications, product identities, finite spacing tests and the ordinary period window.

***

The target is [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
No solution is claimed. The construction uses the actual integer source
phases to choose a lag or a modular phase matching, then preserves whole
literal fixed-point equations. All newly filed closed claims have
author-recorded tier-0 standing.

## Notation and original rank

For an exponent word w=(e_0,...,e_(K-1)), put A=sum e, S_0=0,
S_(j+1)-S_j=e_j, S_(j+K)=S_j+A, and

\[
 D=2^A-3^K,\qquad C(w)=\sum_{j=0}^{K-1}3^{K-1-j}2^{S_j}.
\]

The fixed point at forcing d is d C(w)/D. Its reduced unit-forcing
conductor is q=abs(D)/gcd(D,C(w)). For odd d of the proper sign,
q|d is equivalent to whole odd integer admission, including all rotated
phases. Native forcing is d=q when D>0; ordinary forcing is d=1.
A native integer orbit is not thereby an ordinary orbit. The rank is
original primitive odd period first, odd maximum second.

## End-to-end sketch

1. **Held.** Choose a least nontrivial positive ordinary source by that
   well-founded rank (K,M). All its odd phases exceed 1; multiplication
   of its literal equations gives log2(3)<A/K<2 and D|C(w).
   The [[research/g0_cycles/nonaffine_words/residue_lag_transport/supplier_limits|finite ordinary floor]]
   also gives K>=1636 by exact integer comparisons, but the construction
   does not assume this bound supplies a word grammar.
2. **Held partition.** Split on whether the original primitive word has
   an actual equal-count half. At such a cut K=2t,A=2R,w=uv with both
   half clocks R, set D_h=2^R-3^t and E=2^R+3^t. Then
   C(w)=3^t C(u)+2^R C(v), gcd(D_h,E)=1, and ordinary admission is
   exactly both D_h|C(u)+C(v) and E|C(u)-C(v), with full powers.
   Even-even totals alone supply no such cut.
3. **Conditional construction.**
   [[theory/g0_cycles/L11649_two_clock_lag_interpolation/_index|L11649]]
   gives a literal strictly convex target from two lag-clock levels and a
   source-only phase-difference divisibility condition. Its inverse and
   integer criterion are explicit. Changing the lag can repair adjacent
   residue resonance; the [[research/g0_cycles/nonaffine_words/residue_lag_transport/resonance|clustered control]]
   shows that not every native source has an admitted lag.
4. **Conditional repair.** Choose a positive target word and a permutation
   of its prefix labels. For the source prefix matrix M, let L be the
   denominator scale of M^(-1) and N=gcd(L,abs(D)).
   [[theory/g0_cycles/L11650_carry_lap_image_criterion/_index|L11650]]
   constructs every needed whole-lap exponent after a modular image
   witness b in im(M mod N). On an ordinarily admitted source N=D,
   so this is a full-conductor obligation. Nonsingularity is an explicit
   hypothesis, not inferred from word primitivity.
5. **Conditional rank.** If the target has a proper actual primitive
   period, [[theory/g0_cycles/L11651_signed_convolution_period_descent/_index|L11651]]
   removes the need for nonnegative coefficients. Literal signed rows
   still preserve the full conductor, unit forcing and positivity.
   If the period stays K, an exact maximum guard remains necessary.
   A repeated presentation by itself pays nothing.
6. **[GAP8, open.]** At every least ordinary source with an actual equal
   half, use both source cancellations to select a useful lag or target
   and phase-image witness. No such uniform selection is proved. The
   carry-lap exponents are constructive after the witness, but its
   existence is not an assumption.
7. **[GAP5, open.]** Supply a useful transform at every no-half source,
   including coprime original counts. The complete native no-half cell
   of [[theory/g0_cycles/L11653_native_residue_descent_cell/_index|L11653]]
   is a first test, not ordinary coverage. If gcd(K,A)=1, a same-count
   target cannot have proper period; it still needs a maximum guard or
   a changed-count operation.
8. **Held consumer.** Any supplied nontrivial positive ordinary target
   of lower original rank contradicts leastness. A<2K excludes the
   all-2 trivial target in same-count transport. Closing both coverage
   gaps proves L526; neither gap is discharged by native tests.

The joint least-source supplier is equivalent to L526 in the vacuous
sense that L526 makes its domain empty and the supplier would contradict
any least source. It has no independently confirmed strictly weaker status.

## Failure scope and next mathematical obligation

[[theory/g0_cycles/L11652_universal_guarded_convolution/_index|L11652]]
refutes a universal **word** supplier for the two L2788 guards. It does
not refute an ordinary-only supplier. Likewise a necessary target
admission equation does not prove that all nondyadic or dynamical
constructions are circular. The
[[research/g0_cycles/nonaffine_words/residue_lag_transport/supplier_limits|supplier limits]]
record the exact counterexamples to those stronger classifications.

The next obligation is to derive the target and phase-image witness from
the entire ordinary source, choosing the rank mechanism at the same time.
The [[research/g0_cycles/nonaffine_words/residue_lag_transport/image_lifting|residue-first construction]]
has repaired both a clustered lag failure and an additional-prime failure
in exact tests. It gives a concrete constructor to attack. It does not
justify a finite-bank coverage assertion or replace the source-derived
phase-and-exponent selection problem for dyadic pair seeds.

The [[research/g0_cycles/nonaffine_words/source_admission/_index|source-admission sketch]]
retains the separate product-graph and pair-return suppliers. Earlier
failed inverse substitutions and denominator-7/3/139 projections remain
controls; [[research/g0_cycles/primitive_parity_bridge/phase_gap_closure|the phase-gap record]]
states their scope. No control is promoted to an ordinary countercycle.
