---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13644_class_groups_and_fields/evidence
desc: |
  Structural and constant-instantiation checks for L13644
  (ClassGroupsAndFields.lean): permutation index identity on S_3 and S_4,
  small tower(h, x) values, inner arguments of C_5(d, g) and C_6(g), and
  Malle/redundancy sanity checks.
tags: []
sources: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13644_class_groups_and_fields/evidence

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13644_class_groups_and_fields/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13644_class_groups_and_fields/evidence/main.py|main.py]]: Runnable checks for L13644.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13644_class_groups_and_fields/evidence/main.py
```

Exit status 0 means every check passed. The script reads no external files and
writes no files.

**What is checked.**

1. **Tower recursion base values.** Verifies `tower(0, x) = x`,
   `tower(1, 3) = 8`, `tower(2, 2) = 16`, `tower(3, 1) = 16`.
2. **Permutation index identity.** Exhaustively checks on all elements of $S_3$
   (6 elements) and $S_4$ (24 elements) that
   $\sum_{c \in \operatorname{cycleType}(\pi)} (c - 1) = d - \#\text{orbits}(\pi)$,
   that $\operatorname{index}(\pi) = 0 \iff \pi = \mathrm{id}$, and that
   $a(G) = 1$ for $S_d$ ($d \ge 2$) while $a(A_4) = 2$ (3-cycles and double
   transpositions both have index $2$).
3. **Inner-argument instantiations of $C_5(d, g)$ and $C_6(g)$.** Computes
   exact inner arguments $2^{7(d+4)^4}(g+1)^6$ and $(g+2)^{27}$ at small
   $(d, g)$ and confirms monotonicity and strict positivity.
4. **Malle-at-$a=1$ subsumption check.** Confirms that every nontrivial
   permutation has $\operatorname{index} \ge 1$, so `MalleUpperWith` at $a = 1$
   matches the exact condition of `NearlyLinearWith`.

**What the run cannot show.** `L13644` is a provisional statements-only import
(`theorem statement : Statement := sorry`, proofs unreleased). These finite
checks verify helper identities and constant structure only; they do not prove
the field-counting or $\ell$-torsion conjectures.
