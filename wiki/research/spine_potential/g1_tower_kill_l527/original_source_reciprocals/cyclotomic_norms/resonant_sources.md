---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/resonant_sources
title: Resonant source norms and fixed-window S-unit finiteness
desc: A six-term nondegenerate equation gives uniform resonant-norm decay; bounded numbers of independent S-unit weighted deposits also decay.
tags: []
sources: []
created: 2026-10-30T08:10:47Z
updated: 2026-10-30T08:10:47Z
---

# Resonant source norms and fixed-window S-unit finiteness

These are author deductions, using the cited published S-unit finiteness
theorem where stated. They give upper bounds for specified constructors
on every hypothetical divergent ordinary source and close the proposed
phase-amplification repairs. They do not refute a target-equivalent
whole-H1 supplier assertion, which would be vacuous if L527 holds, or
L527 itself. No independent verification or strictly weaker K is
claimed. The fixed original integer is C=x0+1 throughout.

## Published input

Use Evertse, *On sums of S-units and linear recurrences*, Compositio
Mathematica 53 (1984), Theorem 1, page 227, with c=1 and d=0. In a fixed
number field, for a fixed finite set S of places containing the infinite
places, there are finitely many projective S-unit solutions of a fixed
length homogeneous sum with no proper nonempty vanishing subsum.

The precise statement and its conventions are held at
[[../library/evertse_1984_sums_of_s_units/theorem_1|the exact published S-unit premise and its read scope]]. Its source is
[the published Numdam edition](https://www.numdam.org/item/CM_1984__53_2_225_0/). The source theorem is a
published premise, not re-proved here. The digest explicitly identifies
the print's v in S misprint in the definition; the transcription is left
as printed. No effective height bound or uniformity in the length is used.

## Single-block resonance

[[theory/g1_tower/L13117_resonant_source_sunit_finiteness/_index|L13117 supplies uniform finiteness of the local quotient coprime to six]].
For eta^2+eta+3=0 and z=2^r, its exact six-term relation is

    U-V-zP+zQ+P-Q=0,
    U=3^m y+(z-1)P, V=3^m y+(z-1)Q,
    P=eta'^(2m), Q=eta^(2m).

The complete proper-subsum proof and projective recovery of z,m,y are
in the claim. If Z is the part coprime to six of
Norm(y eta^m+(z-1)eta'^m), the full original primitive norm obeys
g<=log2 C-log2 Z/2. Since Z tends uniformly to infinity as y grows,
every positive unit-phase exponent has negative late gain, including
resonance. No reciprocal summability or H1 assumption is needed for
this single-block conclusion on divergent ordinary sources. The C28
content3^8 and Z59 remain intact; x4,r2,m1 is the terminal degeneracy.

## One unit phase on a complete multi-block window

Replace the one deposit by the entire B=sum of k consecutive even-block
deposits after a complete earlier prefix a. Form the same polynomial
with b replaced by B. For two consecutive even blocks r,s separated by
d odd steps, their common numerator relative to the first cut is

    W=3^d(2^r-1)+2^(r+d)(2^s-1).

So eliminating the rational source coordinate now produces ten rather
than six S-unit terms. More generally k complete deposits give 4k+2
terms. Each deposit expands into its two signed powers of two and
three. Those 2k terms have distinct binary clocks, because distinct
complete even blocks are separated by at least one odd step. Hence no
nonempty subset of the expanded deposit terms sums to zero. Their
total absolute mass is at most 3B, since (2^r+1)/(2^r-1)<=3.

If u=D(C+a), v=DB and P,Q are as before, the eliminated relation is

    alpha*eta'^m-alpha'*eta^m-vP+vQ=0,
    alpha=u eta^m+v eta'^m.

After expanding v this relation is nondegenerate whenever u>6v.
A proper subsum with neither of the first two terms would require two
zero subsets of the expanded deposits. A subsum with exactly one of
them would force 3^m*u+A*t_m=0 with |A|<=3v, so u<6v. Complementation
handles the other case. Real source summability implies u/v tends to
infinity uniformly in the end of a moving late window.

For fixed k, S-unit finiteness therefore applies again. Projective
ratios recover m, every ratio of expanded deposit coefficients, and
u divided by the coefficient of the first negative deposit term; this
last ratio is the original block state y. Bounded Z is impossible at
late states. This repairs the proof for any FIXED window length, but
does not rescue the supplier.

## Independently weighted bounded windows

[[theory/g1_tower/L13118_fixed_window_sunit_norm_decay/_index|L13118 gives uniform decay for every fixed number of bounded independently S-unit weighted deposits]].
It keeps a nonnegative rational old prefix, the entire denominator of
X+a+sum b_j omega_j and the whole coefficient content of its norm.
The full conjugate-source difference has at most4K+2 terms. A minimal
subsum contains both large conjugate values. Published fixed-length
finiteness gives finitely many ratios, while real tail mass tending to
zero makes their ratio tend to one. Nonrationality excludes equality.

The abstract claim explicitly assumes B=sum b_j tends to zero. The
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/summable_sources|complete-source summability argument]]
supplies that hypothesis for late windows on one divergent ordinary
source. This is not an identification of real and two-adic sums.
Norm-one unit powers have complex bound1. Normalized period weights
fit with bound3 after adding primes above5. Rational images remain
affine squares, and no uniformity as K grows follows from the theorem.

## Exact remaining repair and its first test

Allow the number of nontrivially weighted complete deposits to grow,
retaining the whole original prefix and the full norm polynomial. The
fixed-field representation and equation (5) still hold; the minimal
S-unit relation containing alpha and alpha' can now have unbounded
length. The published theorem supplies no common finite set of ratios
across those lengths. Neither real summability nor the binary staircase
in the unweighted deposits bounds that minimal relation length after
independent phase powers have been inserted.

The next quantitative operation is to price that growing minimal
relation against its literal binary clocks and the full ternary/five
clearing exponents, or to construct affordable real (affine) images.
This is an exact failure point, not a prohibition of growing windows,
growing fields, non-S-unit weights, or the full quadratic image fibers.
Complete positive-image integer fibers and full weighted original
modules remain outside (6).

The finite tests in evidence/util/resonant_source.py retain the local identities, every proper
subsum on the declared finite domain, full source values, coefficient
contents and the C28/terminal controls. Additional bounded and growing
window tests are in evidence/util/source_windows.py. They are first tests of these
constructions, not proofs of Evertse's theorem or its growing-length
extension. No whole-H1 gain has been constructed.


The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/rational_circle|varying-prime circle construction]] lies outside the fixed-S hypothesis. The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/simultaneous_digits|simultaneous digit construction]] acts on genuinely growing windows and retains its complete unresolved price.

## Target and controls

The whole-H1 unbounded-gain supplier is equivalent to L527 by the
fixed-integer consumer and a vacuous converse. Its acting tools remain
the complete weighted original classes, positive integral image fibers,
or genuinely growing source relations. This result kills a named
constructor in that sketch; it supplies neither direction of a strict K.

Three enters the denominator support and eta's norm; replacing it by
five does not preserve the formulas. The local finiteness theorem can
hold independently of an orbit map without excluding any orbit. For
the 3x-1 cycles the distinct divergent-state/summable-tail hypotheses
used in (4)/(6) fail; no cycle contradiction is deduced. The x=4
terminal degeneracy is explicitly retained. The source-seven affine
guard 9(M-7)/4096 remains zero at seven and is not replaced by a late
bank coordinate. The polynomial nonvanishing here is its own positive
quadratic norm, not an assumed nonzero determinant or a finite-realizer
compactness argument.

## Verification record

Author-recorded proofs of the local nondegeneracy, projective recovery,
primitive gain bound and bounded-window implication. The published
Evertse theorem is a premise at the linked source read scope. The
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/evidence/_index|executable evidence contract]] states the finite checks and
their limits. No independent whole-statement review or Lean proof is
claimed, and no growing-window or whole-L527 supplier is proved.
