---
name: research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/peak_profiles/source_carries/terminal_fibres/construction
title: "Fixed-entry terminal families and the whole-future guard"
desc: "An exact recurring affine row yields arbitrarily long finite ordinary histories followed by a smaller terminal target; their full P/Q future rejects the decisive branch."
tags: []
sources: []
created: 2026-10-29T14:00:00Z
updated: 2026-12-04T04:12:38Z
---

# Fixed-entry terminal families and the whole-future guard

***

Author derivation and exact executable certificate. No independent tier is
claimed. Every source constructed here is an ordinary positive **finite**
orbit segment. No source cycle is asserted, and L526 remains open.

Use P=12122, Q=1212122, A=PPQ and B=PQ. At a cut after Q,

    x=(93312z+319)/13,
    R_m(z)=(3^(5m+7) z+2^(8m))/2^(8m+11),  m=1,2.

An actual ordinary input has z positive integral, z=10 modulo 13 and
2048z=1 modulo 2187. The fixed target entry is H(z)=16z+27.

Sections 1 and 2 are on [[theory/models_computation/L9724_pumped_terminal_fibres/_proof|the proof page of L9724]], with their numbers: section 1 constructs the terminal ray from the fixed entry, on which the target reaches one at odd step 96 while the source first leaves P/Q at odd step 134. Section 2 repeats an exact affine return of type (75,119) to make the finite source history arbitrarily long.

[the loop certificate](evidence/util/pump.py) verifies the one-loop identities,
complete height charges, residue compatibility and native prefixes for
k=0,1,2,3,7,13,25. The argument above proves all k; the finite sample is
not being used to infer the induction.

## 3. Arbitrary finite source past does not cure the failure

[[theory/models_computation/L9725_terminal_congruence_density/_proof|The proof page of L9725]] holds the first part of this section. For a fixed entry y=2^s z+b and arbitrary finite congruences on z modulo 2^a, 3^h and 13, it constructs arbitrarily large positive z for which y reaches one, through seven explicit terminal values c.

Section 3 on [[theory/models_computation/L9724_pumped_terminal_fibres/_proof|the proof page of L9724]] holds the two paragraphs on a prescribed finite A/B past. They show that such a past can be imposed on the pumped family while keeping c=1 and every height charge.

[the finite-congruence certificate](evidence/util/density.py) tests all 13 residue classes at 13 and five
literal source future/past pairs, with past lengths up to seven R loops.
Only residue 10 is claimed to give the original ordinary source x;
the other twelve cases test the modular arithmetic, not original-source
integrality. The lemma covers exactly the stated moduli, not every
possible auxiliary gate at an arbitrary prime.

## 4. The full future assumption rejects these rays exactly

Section 4 on [[theory/models_computation/L9724_pumped_terminal_fibres/_proof|the proof page of L9724]] holds this argument. For any source that continues indefinitely in P/Q it bounds the decisive target exponent by three, for every k, and shows that none of the three possible terminal endpoints is integral.

The next genuinely missing input is a theorem for **all** states reached
from the fixed entry on one actual closed ordinary source, using its
complete future/period, plus all-depth height control. Density of finite
terminal fibres does not refute that statement: every fibre proved here
eventually leaves P/Q. It also does not rule out a finite rule whose
proof uses the cycle hypothesis globally. No ordinary source class is
newly excluded, no fixed-point sign argument is used as an ordinary-cycle
exclusion, and no Z-number converse is asserted.

## Verification and remaining scope

This is a complete author derivation at tier 0, without independent or
formal verification. The two literal witness files contain exact native
words, not verdict summaries. The [entry point](evidence/main.py)
reconstructs their affine maps, native exponents, modular progressions,
all unhalved productions and counts. Its selected pumping parameters
and finite residue tests supplement the all-parameter arguments above.
The full-future exclusion is the application of
[[theory/models_computation/L9720_finite_source_escape_bound/_index|L9720's forbidden-prefix stability mechanism]]
to these explicit zeros. No sign argument replaces that native prefix.

The terminal-basis lemma is specific to the displayed 3x+1 paths; its
seven numerical tails must be recomputed for a changed map. It gives
finite positive integer sources, so it is compatible with signed and
coefficient-five cycle controls. L9689 is not used, and no converse to
a one-way Z-number bridge is claimed.
