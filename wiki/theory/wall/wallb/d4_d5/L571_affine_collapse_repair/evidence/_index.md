---
name: theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence
desc: |
  Machine evidence for L571: the affine identity and label transport
  at members ~2^180 for all six (q, c) and odd M in {3, 5, 7, 9, 15},
  pointwise joint reconstruction, the scaling lemma exhaustively,
  every layer price by definition-scan over complete periods, the
  parameter-versus-member regression on the compound K = 1 family, the
  36 exclusion cells and the five-family census, twin transport, the
  six distinct per-(q, c) bijections and anchors, exact CRT shares,
  and finite AP-tail instances.
tags: []
sources: []
created: 2026-07-27T14:10:38Z
updated: 2026-10-07T22:08:35Z
---

# theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence

[[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/_index|..]]

[[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/main.py|main.py]]: ...

[[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/verify/_index|verify/]]: Verification records for L571: refutation_review/ holds the
refutation-charge review of 2026-10-07 (refuted as stated on two
sentences, (v) proof defective; grade PASS, no tier). Also the keeper
legs of the 2026-07-30 verification, refutation-failed on the
statement before 2026-10-07 (backward word solution, a Farkas leg, a
shared-primitive predicate census), its report page and the
preserved four-claim original (assets/).

***

`main.py` (exact integer and `Fraction` arithmetic, deterministic, no
floats and no sampling, exit 0 = green; `--quick` ~0.1 s, full ~0.4 s)
checks, in order:

1. **The affine identity and label transport** (statement (i)):
   `n_i 2^(A_i) = q^i n_0 + C_i` as an integer identity, and
   `n_i mod M = (q^i n_0 + C_i) inv_M(2^(A_i))`, at starts including
   `2^180 + 1`, `2^180 + 3`, `3^40 + 2` and `2^61 - 1`, for all six
   `(q, c)` in `{3, 5, 9} x {+-1}` and every odd `M` in
   `{3, 5, 7, 9, 15}`, to depth 14.
2. **Pointwise joint reconstruction:** over a full odd residue window,
   two starts sharing `(n_0 mod M, exact word)` share their whole
   joint sequence `((n_i mod M), (a_i mod 2))` — the finite-depth set
   equality of statement (i) in its checkable form.
3. **The scaling lemma** (statement (ii), and the pivot of the whole
   repair): for every `s <= 6`, every `k <= 4` and every residue `a`,
   `2^k {y == a mod 2^s}` is exactly `{x == 2^k a mod 2^(k+s)}`, of
   density `2^-(k+s)` — enumerated, both directions.
4. **Every layer price by definition-scan over complete periods:**
   CLIMB and DESC layer classes and union densities; JUMP_X1 unions;
   JUMP_X layers and unions at several `(K, t)`. No formula is assumed
   — each density is counted from the defining valuation condition.
5. **The parameter-versus-member regression on the compound family.**
   For `1 <= t <= 13` the *parameter* set `{z : v_2(3z+1) = t+1}` is
   asserted to be one class mod `2^(t+2)` of density `2^-(t+2)`, the
   *member* set `{2z : v_2(3z+1) = t+1}` to be one class mod `2^(t+3)`
   of density `2^-(t+3)`, the member class to be the doubled parameter
   class, and the member density to differ from the parameter density.
   The union legs assert `{x == -2 inv(3) mod 2^(T+2)}` at density
   `2^-(T+2)` and assert that it is *not* `2^-(T+1)`. This is the
   standing guard on the defect that felled the predecessor's import:
   any future edit that prices the members at the parameter's modulus
   turns this check red.
6. **The exclusion totals on all 36 `(K, m)` cells**, at `T = t_min`
   and `T = t_min + 7`: the four-family cost `2^(1-T) + 2^(1-(K+T))`,
   its closed form `d_total(K, m) = 2^-(K+m+6) (2 + 2^(1-K))`, and
   strict positivity of every finite deep tail.
7. **The `K = 1` five-family census** on a common period: all five
   families enumerated from their definitions, pairwise disjointness
   asserted, the four-family total and the corrected five-family total
   `3 * 2^-T + 2^-(T+2)` (`13/512` at `T = 7`) counted.
8. **Twin transport** (statement (iv)): negation carries the compound
   family onto its mirror `{2z : v_2(3z - 1) = t + 1}` with the
   residues negated; the twin parameter class equals both the negated
   primary class and the closed form `inv(3)(2^(t+1) + 1)`; all
   moduli, densities and union densities are unchanged.
9. **The family-uniform sheet** (statement (iv)): the word-to-class
   map on `x mod 2^s` is a bijection onto `{0,1}^s` for each of the
   six `(q, c)` separately through `s = 13`, the six maps are pairwise
   distinct (anchors pairwise distinct for `s >= 4`; every pair of
   maps differs by depth 4), and the all-ones class is
   `x == -c inv(q - 2) mod 2^s` by exhaustive scan.
10. **Exact CRT shares** (statement (iii)): each of the five layer
    types, written `base + step * w` with `step` a 2-power, meets every
    residue class mod `M` exactly once for `M` in `{3, 5, 7, 9, 15}`.
11. **Finite AP-tail instances** (statement (iii)): exact counts on
    shifted windows meet the `1/M` density band `|count - span/M| <= 1`
    and are strictly positive — the counting facts behind AP-tail
    positivity, in the only form a finite run can carry.

**What the run cannot establish.** The arbitrary-`E` quantifier of
statement (iii) is a structural implication, proved in `_proof.md` by
contraposition and not machine-checkable; L167's Farkas closure is
cited at tier 0 (author-recorded) and is not re-derived here; and no leg
here bears on a `q = 5, 9` decrease kill, which the statement does not
claim. The refutation-charge review of 2026-10-07 (finding F6, under
`verify/refutation_review/`) found that three legs cannot fail:
`ledger_totals_ok` (check 6) compares two forms of one closed expression,
the second test in `joint_reconstruction_ok` (check 2) compares a word with
itself, and `ap_tail_instances_ok` (check 11) cannot fail at its
parameters. The program's docstring item 5 claims disjointness on all 36
`(K, m)` cells, but disjointness is enumerated only at `K = 1`, `T = 7`
(check 7); Lemma 6 proves it in general. The repair is open.
