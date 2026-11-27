---
name: theory/g2_divergence/L11547_translated_periodic_core/_proof
desc: Periodic-point denominators, a width bound and two residue contradictions.
tags: []
sources: []
created: '2026-10-29T00:00:00Z'
updated: 2026-10-29T07:12:31Z
---

# theory/g2_divergence/L11547_translated_periodic_core/_proof

***

The three permitted affine blocks are \((9z+4)/8\), \((9z+6)/8\),
\((9z+9)/8\). Every purely periodic point lies in [-9,-4]: the
fixed point of any block composition is a convex combination of the
individual fixed points -4,-6,-9. A point of block period P has reduced
denominator dividing \(8^P-9^P\), hence prime to three.

If e<0, subtracting \(3^e\) from a rational whose denominator is
prime to three produces a denominator divisible by three, impossible for
the second periodic core. If e at least two, the translation exceeds
the interval's width five. Thus e is zero or one.

The valid shifted residues modulo 8 are \(\{4,2,7\}\), corresponding
to 110,101,011. No member of this set remains in it after subtracting
one, so e=0 is impossible. For e=1, every member of A has residue 2
or 7. If R in A has residue 7, then R uses 011 and R-3 uses 110.
Their images under \(F^3\) differ by four. Invariance puts both
\(F^3(R)\) and \(F^3(R-3)+3\) in A, at distance one. No two
rationals with odd denominator and residues in \(\{2,7\}\) can
differ by one. This is a contradiction.

Every point of A and each of its block iterates therefore uses 101.
An iterate of \(z\mapsto(9z+6)/8\) has only the periodic point -6.
Thus A={-6} and its translated core is {-9}, which indeed uses 011.
The proof is author-recorded. It uses the literal plus-ternary residues
and does not transfer the classification to either control map.
