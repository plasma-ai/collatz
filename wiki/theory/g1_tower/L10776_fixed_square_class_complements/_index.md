---
name: theory/g1_tower/L10776_fixed_square_class_complements
desc: |
  Fixed square classes of the inverse numerator permit only finitely
  many total three-exponents in a one-run equal-clock complement.
tags: []
sources: []
id: L10776
statement: |
  Fix a positive odd squarefree integer c and s in {-1,1}. Let d>=256 and h,u,E>=1, Q=3^d>A=2^h, H=2^E, Y=Q^u and k=du. Suppose U=(h repeated u-1 times,h+E) and a length-u partner V of the same total hu+E and floor h form one positive odd integer cycle 2^K_i m_(i+1)=Q m_i+s, with positive transformed banks (Q-A)m_i+s. Set z=((Q-A)m+s)/A^u at the beginning of U. Among such cycles satisfying Yz=c a^2 for a positive integer a, only finitely many k occur. The same holds for any fixed finite set of c. No effective cutoff uniform over changing c, or exclusion for unrestricted seed words, is asserted.
status: proved
tier: 0
depends_on: [L10773, L328]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T01:32:53Z
---

# theory/g1_tower/L10776_fixed_square_class_complements

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10776_fixed_square_class_complements/_proof|_proof]]: Signed root-height bounds and a fixed-field Subspace specialization,
with degree-normalized local products and every exceptional line resolved.

***

## Statement and scope

Fix a positive odd squarefree integer $c$ and a sign $s$. Consider the
one-run equal-clock complements of L10773 at $Q=3^d>A=2^h$ and
$d\ge256$, with positive transformed banks. Write $Y=Q^u$, $k=du$,
and $z=((Q-A)m+s)/A^u$ at the start of the one-run seed.
If $Yz=ca^2$ for a positive integer $a$, only finitely many $k$ occur.
The same conclusion holds for a fixed finite set of $c$.

New prime factors in $a$ and $z$, growing period, changing floor and growing
partner drop count are allowed. The conclusion does not give a bound uniform
in changing square classes. It is a restriction on a sufficient construction,
not a refutation of L10771 or of the unrestricted generalized-cycle supplier.

**Dependency roles.**
[[theory/g1_tower/L10773_equal_clock_small_inverse/_index|L10773 supplies
the exact numerator bound, integer cofactor and large-depth valuation]];
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the
signed clock separation]]. The external input is the classical number-field
Subspace Theorem as stated in
[[../library/levin_2019_gcd_vojta_blowups/_index|Levin (2019), Theorem 2.6]].
The proof specifies its field, places, forms, normalization and exceptional
subspaces; no varying-field theorem is imported.

**Standing.** Proved, tier 0, by the author argument in
[_proof.md](_proof.md), with the stated published premises. No independent
review, Lean warrant or effective exceptional-height computation is claimed.

**How to verify.** Read the full fixed-field specialization and exception
argument, then run from the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/main.py
~~~

The finite tests check exact arithmetic interfaces and controls; they do not
verify the Subspace Theorem or replace the infinite argument.

## Roadmap

The stated fixed-class finiteness has no remaining gap. The
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/norm_repairs|changing-kernel
selection problem]] remains open together with the complete partner decoder.
