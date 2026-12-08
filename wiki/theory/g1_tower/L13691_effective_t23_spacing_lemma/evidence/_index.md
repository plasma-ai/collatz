---
name: theory/g1_tower/L13691_effective_t23_spacing_lemma/evidence
desc: |
  Verification suite for L13691 checking exact block-law congruences in Z_(3),
  positivity sum x_{2,i} < 1/7 for e >= 2t + 2, uniform height and v_3(g) <= (t-1)e
  invariants, exact Fraction Schmidt products Lambda(u) and Lambda(x) with wild m,
  hyperplane branching identities, and concrete parameter recursion for c in {1, 2, 5}.
tags: []
sources: []
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T06:51:05Z
---

# theory/g1_tower/L13691_effective_t23_spacing_lemma/evidence

[[theory/g1_tower/L13691_effective_t23_spacing_lemma/_index|..]]

[[theory/g1_tower/L13691_effective_t23_spacing_lemma/evidence/main.py|main.py]]: Executable verification suite for `L13691`.

***

Run from the repository root:

    uv run --no-sync python -O \
        wiki/theory/g1_tower/L13691_effective_t23_spacing_lemma/evidence/main.py

Exit status 0 means every check passed. Both default and `--quick` runs complete in under 2 seconds.

**What is checked.**

1. **Block-law congruence derivation:** Verifies exact `Fraction` congruences `(X_j / C - sum x_{j,i}) = 0 (mod 3^(t*e))` and the cleared integer congruence `z_0 + sum z_j = 0 (mod 3^(t*e))` across `e in {8, 10, 12}` and `t = 4`.
2. **Clause (a) positivity & height invariants:** Verifies `sum x_{2,i} < 1/7 < 1` for all `t in [3, 11]` and `e >= 2t + 2`, parameter guards (`(t+1)*alpha - c > 4.5`, `L >= t`), pure `{2, 3}`-unit gcd `g` with `v_3(g) <= (t - 1)*e`, and `log_2 H <= M(c, t)*e` across random wild-`m` instances with prime factors `5..19`.
3. **Clauses (b)–(c) exact Schmidt products & branching:** Verifies exact `Fraction` equality `Lambda(u) = |W'|_3 / H(u)^s` and `Lambda(x) = m |m|_2 |S_cong|_3 / H(x)^r` (zero `rad(m)` dependence), Condition (1) margins, exact algebraic elimination/substitution identities for Branch (b1) and Branch (b2), concrete parameters for `c in {1, 2, 5}`, and small-`c` vacuity.

**What the run cannot show.** The provisional statements-only import `L13653` has an unreleased proof and is assumed as a premise.
