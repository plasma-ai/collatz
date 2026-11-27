---
name: research/g0_cycles/nonaffine_words/phase_certificates/boundary
desc: "The centered residue dynamics closes for every word; its positive integral forcing lift is the original ordinary problem."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# research/g0_cycles/nonaffine_words/phase_certificates/boundary

***

The [[theory/g0_cycles/L11684_balanced_unit_phase_boundary/_index|balanced unit theorem]] constructs odd Q_i in [-D,D) and retains a fully paid bound. The
actual phase residues obey

    Q_(i+1)=odd_rep(3*2^(-a_i)*Q_i mod D).

Around any word, 3^K*2^(-A)=1 modulo D. Every starting residue
therefore closes, independently of ordinary admission. The zero
residue is represented by -D and is fixed at every step. A quotient
recurrence that omits the forcing lift has forgotten the condition
that must distinguish the source.

Write C_i=D k_i+Q_i. Both numerator and centered representative
are odd, so k_i is even. The exact lifted row is

    2^a_i k_(i+1)=3k_i+1+(3Q_i-2^a_i Q_(i+1))/D.

At Q_i=-D this becomes 2^a_i k_(i+1)=3k_i+2^a_i-2. Put
h_i=k_i/2. The critical lift is

    2^a_i h_(i+1)=3h_i+2^(a_i-1)-1.

A positive ordinary source gives h_i=(x_i+1)/2. Conversely, any
closed integral solution with h_i>=1 gives x_i=2h_i-1 positive odd
integers satisfying the original row, with exact valuations. Excluding
nonconstant positive integral lifts is therefore a restatement of
L526, not a weaker keystone. The nonnegative forcing term is specific
structure, but no inequality here excludes its nonconstant solutions.

## What exact forcing rows can produce

Each row vector 3e_i-2^a_i e_(i+1) evaluates against C as -D.
Any Z[1/6] combination of these rows evaluates in D Z[1/6]. If it
is nonzero, clearing only unit denominators and stripping units leaves
a nonzero multiple of D, of absolute value at least D. This limits
this row span; it says nothing against arbitrary phase combinations.

At exponent one, 3X_i-2X_(i+1)=-d has coefficient sum one and is
the negative fixed anchor of 3x+d. At exponent two,
4X_(i+1)-3X_i=d is the positive fixed anchor. The small-weight word
has 6475 and 9126 such rows. At literal forcing one these anchors
are -1 and 1, neither an admissible nonconstant positive descent
target. Boundary hits must not be counted as strict exclusion or
nontrivial rank decrease.

The remaining strictness could still follow from an additional
ordinary-source feature. The sharp equality is not a theorem that
contradiction arguments or all S-adic methods are unavailable.
