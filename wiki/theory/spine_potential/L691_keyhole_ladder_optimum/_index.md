---
name: theory/spine_potential/L691_keyhole_ladder_optimum
desc: |
  L691: the exact optimum of the keyhole translation group. The seeds 0 and
  1 share the zero residue family at every admissible rung (the universal
  adjacent collision, kernel-backed), so no ladder makes the reading
  injective on Z_2; the floor is attained — on the explicit tight ladder L*
  the residue family has exactly one non-singleton fiber, the unavoidable
  pair {0,1}, hence is faithful on Z_2 minus {0} and on the whole Collatz
  domain. No kill, no sign spend.
tags: []
sources: []
id: L691
statement: |
  Vocabulary as in L690 (admissible rungs `(A, K)`, `K >= 1`, conductor
  `D = |2^A - 3^K|` odd with `1 < D < 2^A`; `Xhat(nu) = [D(nu mod 2^A)]_{2^A}`,
  `r(nu) = Xhat(nu) mod D`). (i) UNIVERSAL ADJACENT COLLISION: at every
  admissible rung `r(0) = r(1) = 0`; hence no admissible ladder makes
  `nu -> (r_j(nu))_j` injective on `Z_2`, and the fiber floor
  `min_j ceil(2^{A_j}/D_j) >= 2` always. (ii) TIGHTNESS IS DENSE: for every
  `A >= 3` there is `K >= 1` with `2^{A-1} < D < 2^A` (`Q = 1`), so tight
  rungs exist at every height. (iii) SINGLE-RUNG TRANSLATE CRITERION: at an
  admissible rung, `r(nu + 1) = r(nu)` if and only if
  `Xhat(nu) < 2^A - D`. (iv) THE EXACT OPTIMUM: on the ladder
  `L* = (3,1), (4,3), (5,1), (6,1), ...` ((A,1) for every A >= 5, with (4,3)
  in place of (4,1)) — every rung admissible and tight, (LC) automatic —
  two seeds share the whole residue family with `nu != nu'` if and only if
  `{nu, nu'} = {0, 1}`. The residue family on `L*` is a faithful coordinate
  on `Z_2 \ {0}`, in particular on `Z_{>=1}`, and its single defect is the
  collision (i) proves unavoidable. [map: keyhole coordinate; no orbit
  content]
status: proved
tier: 0
depends_on: [L690]
created: 2026-07-31T16:55:23Z
updated: 2026-10-07T20:08:41Z
---

# theory/spine_potential/L691_keyhole_ladder_optimum

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L691_keyhole_ladder_optimum/evidence/_index|evidence/]]: Dispatcher running the Question-3 certificates of the rigidity lead: the
sharp optimum on L* at exhaustive moduli, the closed-form fiber prediction
for the anchor-free ladder, and the impossibility census.

***

**Dependency roles.** The vocabulary is as in
[[theory/spine_potential/L690_keyhole_ladder_rigidity/_index|L690]],
whose derivation package records the elementary
largest-`K` selection for clause (ii).

## Significance

The sharpest form of the keyhole coordinate's faithfulness question, closed
both ways: injectivity is impossible (the `{0,1}` pair survives every
ladder), and the optimum — every other fiber a singleton — is attained by an
explicit ladder carrying one tight rung per height. Fixes exactly how much
information the reading family can carry.

## Proof

Clauses (i) and (iii) are proved at their kernel form:
`Collatz.KeyholeRigidity.res_zero_eq_res_one` (i) and
`Collatz.KeyholeRigidity.res_succ_iff` (iii) in
`lean/Collatz/SpinePotential/L690_KeyholeLadderRigidity/KeyholeRigidityCore.lean`
(stated over `N`, no 2-adic machinery; (ii) is the elementary
largest-`K` selection recorded in L690's derivation package). Clause (iv) is
that package's Question 3 (iv) (candidate proof: at a tight `(A,1)` rung collided
seeds are adjacent with `[-3 nu]_{2^A} in {0,1,2}`; reduction mod 16 leaves
`{0, 5, 10}`; the `(4,3)` anchor numerators `{0, 7, 14}` against threshold 5
kill the last two; the converse is (i)); the content survived the rigidity
package's one independent fresh-context adversarial cycle, graded on the
commissioning chain's grading record (the optimum's component was
refuted-as-stated on its evidence-coverage prose only, the mathematics
surviving, and repaired by the author) — verification report and grading
record at
[[theory/spine_potential/L690_keyhole_ladder_rigidity/derivation/evidence/verify/_index|L690's shared derivation verification package]].

## Scope and sign-site

Pure coordinate mathematics; no orbit is read and the `+1` is spent nowhere.
The optimum says the coordinate is faithful — it does not say any orbit
statement transfers; consumers spend the sign at their own transfer identity.

## How to verify

```sh
python3 evidence/main.py
```

The dispatcher runs L690's shared derivation `question3_sharp.py` (the L* optimum
and the anchor-free closed form, exhaustive at its stated moduli, with spine
containment printed row by row) and `question3_impossibility.py`. The kernel
clauses build with the corpus: `lake build` and `lake exe audit --check`
from `lean/`.

## Current standing

Proved, tier 0 — author-recorded. Clause content survived one independent
verification cycle (the rigidity package's report, graded on the
commissioning chain's record); this card/statement pairing has not itself
been audited.
Kernel backing covers (i) and (iii) exactly; (ii) and (iv) are prose-side.

## Roadmap

- [x] Exact statement; kernel backing for (i) and (iii); exhaustive
  certificates for (iv).
- [ ] Fresh-context adversarial audit of this card's statement pairing.
- [ ] Kernelize (iv) (the L* optimum) against this row.

**Next:**

1. An independent reviewer adversarially audits the card-to-derivation
   correspondence.
2. Extend the kernel core to the L* optimum: the mod-16 reduction and the
   anchor-kill are finite case analysis over `N`.
