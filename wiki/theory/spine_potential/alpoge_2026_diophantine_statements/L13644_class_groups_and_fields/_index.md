---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13644_class_groups_and_fields
desc: |
  L13644 (provisional statements-only import of Alpöge
  ClassGroupsAndFields.lean): explicit tower-5/6 bounds for unramified-outside-m
  fields, discriminant multiplicity, nearly-linear field counting, weak Malle
  upper bounds, and l-torsion of ideal class groups. Treated as proved at tier 0
  for conditional research; proofs unreleased.
tags: []
sources:
  - "Levent Alpöge, statements_only.tar.gz (ClassGroupsAndFields.lean), https://alpo.ge/statements_only.tar.gz"
id: L13644
statement: |
  PROVISIONAL STATEMENTS-ONLY IMPORT (Alpöge ClassGroupsAndFields.lean; proof
  unreleased, treated as proved for conditional research). Let tower(0, x) = x
  and tower(h+1, x) = 2^(tower(h, x)), and set
  C_5(d, g) = tower(5, 2^(7*(d+4)^4) * (g+1)^6) and
  C_6(g) = tower(6, (g+2)^27). Let Subfields be the finite extensions K/Q
  inside a fixed algebraic closure Qbar, D_K the absolute discriminant of K/Q,
  and index(K, sigma) = sum_(c in cycleType(pi_K(sigma))) (c - 1) for sigma in
  Gal(Qbar/Q) acting on Hom_Q(K, Qbar). Then (Part A, decoupled d, l, g in N):
  (1) for all d, g, m with m > 0, the set of K in Subfields of degree d
  unramified outside primes dividing m is finite with cardinality <= C_5(d, g)
  * m^(1/(g+1)); (2) for all d, g, D with D > 0, #{K of degree d : |D_K| = D}
  <= C_5(d, g) * D^(1/(g+1)); (3) for all d, g and real X >= 1,
  #{K of degree d : |D_K| <= X} <= C_5(d, g) * X^(1 + 1/(g+1)); (4) for all
  d, a, g with a > 0 and real X >= 1, #{K of degree d : |D_K| <= X and for all
  sigma, index(K, sigma) = 0 or index(K, sigma) >= a} <= C_5(d, g) *
  X^(1/a + 1/(g+1)); (5) for all d, l, g with l > 0 and every number field K of
  degree d, the l-torsion of the ideal class group satisfies
  |Cl(O_K)[l]| <= C_5((d+1)*l, g) * |D_K|^(1/(g+1)). Moreover (Part B,
  single-parameter g), for every g in N, the same five bounds hold with C_6(g)
  in place of C_5 under d <= g in (1)-(4) and 0 < l <= g, [K:Q] <= g in (5).
status: proved
tier: 0
depends_on: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13644_class_groups_and_fields

[[theory/spine_potential/alpoge_2026_diophantine_statements/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13644_class_groups_and_fields/evidence/_index|evidence/]]: Structural and constant-instantiation checks for L13644
(ClassGroupsAndFields.lean): permutation index identity on S_3 and S_4,
small tower(h, x) values, inner arguments of C_5(d, g) and C_6(g), and
Malle/redundancy sanity checks.

***

## Statement and specification

This card imports `ClassGroupsAndFields.Statement` from
`ClassGroupsAndFields.lean` (142 lines) in Levent Alpöge's statements-only
archive `https://alpo.ge/statements_only.tar.gz` (SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). See
[[../library/alpoge_2026_diophantine_statements/class_groups_and_fields|the library result page]]
for the full mathematical statement, declaration headers, and comparison to the
classical conjectures.

It packages explicit tower-5/6 upper bounds (`CountsFiveExponentials ∧ countsSixExponentials`)
for five arithmetic-statistics conjectures: unramified-outside-$m$ field counts,
discriminant multiplicity, nearly-linear degree-$d$ field counts, the weak Malle
upper bound (uniform over all $G \le S_d$ with $a(G) \ge a$), and the
$\ell$-torsion conjecture for ideal class groups.

## Fidelity audit and edge-case notes

- **Audit verdict:** `MINOR QUIRK` (mathematically sound and usable downstream).
- **Quirks recorded verbatim from audit:**
  1. `Subfields` counts subfields inside a fixed $\overline{\mathbb{Q}}$ rather
     than isomorphism classes (stronger by a factor in $[1, d]$, equal to
     $d / |\operatorname{Aut}(K)|$).
  2. `fiveExponentialsConstant d g` is tower-5 in $g$ at fixed $d$, but tower-6
     in $d$ due to the inner $2^{7(d+4)^4}$ factor.
  3. `NearlyLinearWith` is logically implied by `MalleUpperWith` at $a = 1$
     (since every nontrivial permutation has $\operatorname{index} \ge 1$).
  4. `UnramifiedOutsideWith` has $m^{1/(g+1)}$ on the right-hand side while the
     left-hand side depends only on $\operatorname{rad}(m)$; passing
     $m := \operatorname{rad}(m)$ recovers $\operatorname{rad}(m)^{1/(g+1)}$
     immediately.
- **Edge cases verified:** `(1 / (g + 1) : ℝ)` elaborates as genuine real
  division (not `Nat` truncation); `AtMost` requires `S.Finite` explicitly;
  all boundary cases ($d = 0$, $m = 1$, $g = 0$, $a \ge d$) are cleanly guarded.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13644_class_groups_and_fields/evidence/main.py
```

The script checks the permutation-index identity, inner-argument instantiations
of $C_5(d, g)$ and $C_6(g)$, and small boundary/non-vacuity examples; it does
not prove the five imported conjectures.

## Current standing

**Provisional statements-only import (tier 0).** In `statements_only.tar.gz`
(SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`),
`ClassGroupsAndFields.lean` declares `theorem statement : Statement := sorry`;
the proofs are unreleased and have not been locally rebuilt or kernel-verified.
This row is treated as proved solely for conditional Collatz research: any
downstream theorem consuming `L13644` is conditional on it.

## Roadmap

- [x] Stage-1 statement-fidelity audit completed (`MINOR QUIRK`, mathematically sound).
- [x] Library result page, theory import card, and runnable structural checks drafted.
- [ ] If proofs are released, replace the provisional statements-only standing with a kernel-verified import check.
