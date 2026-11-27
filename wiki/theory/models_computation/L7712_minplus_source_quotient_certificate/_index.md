---
name: theory/models_computation/L7712_minplus_source_quotient_certificate
title: "A finite min-plus source and quotient descent certificate"
desc: "Whole-cone min-plus inequalities and uniform lexicographic payment give a sufficient all-input certificate with exact integer guards."
tags: []
sources: []
id: L7712
statement: "Let finitely many coordinates F_h be natural min-plus series on canonical ternary words, defined by nonnegative integer seeds and digit matrices with possible infinite entries, at least one finite seed entry per leading digit, a finite outgoing transition from every state for each digit, and finite nonnegative final rows o_h. For q=(leading digit l,residue r modulo 6), suppose integer-or-infinity matrices C_h,q satisfy the actual source/quotient seed inequalities for every two-digit integer, M_h,e C_h,q <= C_h,q' M_h,d entrywise for every appended digit d, where e=floor((3(r mod 2)+d)/2) and q'=(l,3r+d mod 6), and the boundary conditions below. At each q with r not divisible by 3, require one common payment index k such that o_h E_h,q C_h,q <= o_h for h<k and o_k E_k,q C_k,q <= o_k-1, where E is identity for even r and M_2 for odd r. If the short edge 2->1 also strictly decreases the tuple with F(1)=0, then F strictly decreases on every halted ternary unit edge and every positive integer reaches one under the shortcut Collatz map."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T15:49:09Z
updated: 2026-10-28T00:48:33Z
---

# A finite min-plus source and quotient descent certificate

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7712_minplus_source_quotient_certificate/_proof|_proof]]: Canonical quotient tracking, monotone min-plus propagation, uniform boundary payment and the exact nonunit lift prove sufficiency.

[[theory/models_computation/L7712_minplus_source_quotient_certificate/evidence/_index|evidence/]]: A complete exact halving certificate and whole-cone checks for the finite-union example.

***

Every multiplication in the statement is min-plus multiplication; vector
and matrix inequalities are entrywise. A finite outgoing transition means
that each matrix column contains a finite entry. The source vector after
the canonical word of \(n\) is \(v_h(n)\). The seed obligations are

\[
v_h(\lfloor n/2\rfloor)\leq C_{h,q(n)}v_h(n)
\quad(3\leq n<9).
\]

The [proof](_proof.md) derives the all-input implication and the exact lift
from units \(3\nmid n\) to all positive integers. The statement is
conditional: no paying ternary matrices and cover satisfying all these
conditions have been constructed. It is not a proof of Collatz.

**Standing and verification.** Author-recorded sufficient theorem, tier 0.
The [evidence](evidence/_index.md) supplies a complete certificate for the
halving control and checks the finite-union example in the proof. These
validate the certificate mechanism without supplying its missing Collatz
instance.

## Roadmap

[[research/models_computation/automatic_order_compatibility/minplus_construction/_index|The construction problem]]
asks for matrices and a compatible finite cover. Several source/quotient
cones per control state are permitted by the proved extension, provided
each whole source cone has a verified target cone and each final cone has
one uniform payment index. Existence remains open.

[[theory/models_computation/L7723_missing_boundary_minplus_certificate/_index|The missing-boundary extension]]
permits absent final paths when total natural output is proved separately.
It preserves the exact seed, whole-cone and uniform-payment obligations;
it does not assert that the active sparse template satisfies this card's
finite-final-price hypothesis.
