---
name: theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/evidence/verify/refutation_review/grade
title: "L647 grade: refutation-charge whole-claim review"
desc: "Grade of the L647 refutation-charge review by a separately spawned fresh-context session (Claude Fable 5.1): contract, independence, the grader's own re-derivation and a third-route check of A1; grade PASS, tier 1 asserted for L647 as of 2026-09-17 while its six premises stand at tier at least 1, with filing conditions."
tags: []
sources: []
created: 2026-09-17T20:45:00Z
updated: 2026-09-17T20:45:00Z
---

# L647 grade: refutation-charge whole-claim review

***

- **Grader:** separately spawned fresh-context session, Claude Fable 5.1.
  Distinct from the author and from the reviewer; given only this grading
  assignment; delegated nothing; sent and received no messages during the
  grading; edited nothing under the frozen worktree or the main checkout
  (`git status --short` empty in the read-only worktree before and after;
  the repository as it stood on 2026-09-17 throughout).
- **Report graded:**
  `collatz/theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/evidence/verify/refutation_review/report.md`
  (reviewer: fresh-context session, Claude Fable 5.1; verdict
  **refutation-failed**). At filing the citation becomes the repository path
  under the claim's `evidence/verify/`.
- **Subject:** L647 as of 2026-09-17, paths
  `collatz/theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/{_index.md,_proof.md,evidence/_index.md,evidence/main.py}`,
  whole `statement:` field (CONVENTIONS, HYPOTHESES BANK, CLAIM with
  mechanisms (a) and (b), SCOPE); premises L10, L115, L325, L379, L577,
  L683 read as `statement:` fields; `collatz/standing.md` rows.
- **Review kind:** refutation-charge whole-claim review. L647 has no Lean
  declaration as of 2026-09-17 (empty `lean` column in `standing.md`), so this
  is not a fidelity audit and tier 2 is not in question.

## Grade

**PASS.** The report meets the full report contract, its independence record
holds, and its verdict of refutation-failed is warranted by what this grader
re-derived and reran (sections 3 and 4 below).

## Tier asserted

**Tier 1.** Under `wiki/verification.md` (Independence and the assignment), a
PASS grade on a refutation-charge whole-claim review whose verdict is
refutation-failed is the tier-1 acceptance. This grade is that acceptance for
L647 as of 2026-09-17. The card records the tier citing this grade and
asserts none of its own. Tier 2 is declined: no kernel proof of L647 exists,
so the clean-checkout Lean gate condition does not arise.

## 1. Contract check

Every required part is present and identifiable; nothing is void.

| Part | Where | Present |
| --- | --- | --- |
| Subject block: reviewer role and independence facts | Subject, first bullet | yes |
| Subject block: frozen commit and repository-relative paths | Subject, bullets 2 and 4 | yes (the state of 2026-09-17, clean read-only checkout, full read set listed, not-read list given) |
| Subject block: exact claim scope and convention | Subject, bullet 3 | yes (whole `statement:` field; map `T`, plus lane, `rep` least positive, `V >= 0` fixed) |
| Subject block: independent reasoning; code location and rerun instructions | Subject, last bullet; appendix | yes (two legs with source reproduced in full; `python3 leg_negative_seed.py`, `python3 leg_boundary_word.py`) |
| (a) Restatement in own words preserving quantifiers, scope, convention | (a) | yes (i.o. versus eventually kept; `V` fixed; plus lane; `rep` convention; mechanisms named as part of the claim; explicit "nothing about `Phi_j -> infinity` is asserted") |
| (b) Item-by-item checklist verdicts | (b) | yes: all 7 canonical failure modes, all 12 named patterns, the Collatz-specific 2-adic item, and the two neighbouring disciplines each carry an explicit verdict or an explicit "not applicable" |
| (c) Weakest steps re-derived, up to three | (c) | yes (A1 by the negative seed; the forced package; step (1)) |
| (d) Strongest attack and why it failed | (d) | yes (A1 wrap, reduced to an impossible arithmetic condition) |
| (e) Dependency standing with ledger reading recorded | (e) | yes (six rows, clause consumed, tier as of 2026-09-17, "used more than stated?" column, frozen and live readings stated to coincide) |
| Attacks exhibited | Attacks run, A1-A10 plus 11 planted controls | yes |
| Numbered findings with severity and load-bearing status | Findings 1-7 | yes |
| Verdict word in full | Verdict | yes ("refutation-failed") |
| Limitations | Limitations | yes |
| Independence section: separation, material read, frozen subject unchanged, exposure, communication | Independence | yes |

The consumed-row list derived from the frozen statement and proof (L10, L115,
L325, L379, L577, L683) matches the card's `depends_on`; L528 and L34 are
mentioned only as non-consumed context. No omitted consumed row, so no
assignment defect to resolve.

## 2. Independence check

- **Separation.** The reviewer states fresh context, no authorship or
  collaboration, no messages, no delegation. Nothing in the report's content
  contradicts this.
- **Read set.** The paths listed are the frozen subject, its evidence, the
  `statement:` fields of the six premises, and the `standing.md` rows. No
  route or research page, no other review or grade, no `lemmas.md`, no Lean,
  no other claim's `evidence/verify/`, no broad search. Nothing in the report
  could only have come from excluded material: the negative-seed proof of A1,
  the margin law `Gamma_j = t - t_N 2^{-rho_j}`, the closed forms on
  `(2,1)^j`, the L683-based finite-bank derivation, the dead-guard analysis
  and the planted controls are the reviewer's own and appear in none of the
  frozen prose.
- **Disclosed exposure, ruled.** The reviewer read the whole L647
  `_index.md`, including the standing prose (which names a prior cycle's
  coarse attack surfaces and quotes its ruling), the significance paragraph
  and the roadmap. Ruling: this does not defeat independence. (i) The claim
  card at the commissioned path is the frozen subject; its standing prose is
  what checklist item "Verifier quotations are claims" requires the reviewer
  to check, and the reviewer did check it (finding 6). (ii) The fact that
  L647 already stood at tier 1 was in allowed material regardless: the
  frontmatter `desc` ("Independently survived; tier 1"), `tier: 1`,
  `status: proved`, and the allowed `standing.md` row. (iii) The prose is
  committed card text, not the author's private plans, motivating narrative
  or sibling verdicts. (iv) The exposure was disclosed immediately in the
  report rather than discovered. The grader weighs it as immaterial.
- **Frozen subject unchanged.** Confirmed by this grader: the repository as
  it stood on 2026-09-17, clean tree, and the read paths
  exist with the content the report describes (the `evidence/` folder holds
  only `_index.md` and `main.py`; there is no `evidence/verify/`).

## 3. Mathematical check (not taken on trust)

**3.1 Re-derived: A1, the storage identity (the step every other step
rides).** Fix a prefix with `j >= 1`. The seeds following the prefix form one
class mod `2^{N_j}` (L10(a'): under `1 -> 10, 0 -> 0` a `T`-word of `N_j`
steps ending in an even step maps to a no-`11` C-word of length `N_j + D_j`
with `D_j` ones ending in `0`, so L10's `t = l - a = N_j`). MASTER
`2^k x_k = 3^{a_k} n + c_k` is a step-by-step algebraic identity valid for any
integer seed with the given parity pattern (odd step:
`2^{k+1} T(x) = 3 (2^k x) + 2^k`; even step: unchanged), and the parity of
`T^i(x)` for `i < N_j` depends only on `x mod 2^{N_j}`, so the negative
member `-t = n_min(j) - 2^{N_j}` follows the prefix. `c_j` is odd
(`c_1 = 3^{d_1} - 2^{d_1}`; each later deposit adds an even number to
`3^d c_j`), so class 0 never occurs, `n_min(j) <= 2^{N_j} - 1` and `t >= 1`.
`T` maps `Z_{<0}` into `Z_{<0}`, so `T^{N_j}(-t) = -t_N`, `t_N >= 1`.
Subtracting MASTER at the two seeds:
`2^{N_j}(X + t_N) = 3^{D_j}(n_min + t) = 3^{D_j} 2^{N_j}`, so
`X := T^{N_j}(n_min) = 3^{D_j} - t_N` with `1 <= X <= 3^{D_j} - 1`, and
`X == c_j 2^{-N_j} (mod 3^{D_j})`. Hence `X = rep`, which is A1 exactly, with
margin `t_N` never zero. The grader's derivation agrees with the report's
section (c) step 1 line by line. This proves A1 unconditionally for every
block-word prefix with `j >= 1`; the frozen proof's "boundary case" deferred
to an excluded page is covered.

**3.2 Re-derived: the converse (B1) and the forced package.** Anchor
factorization: odd step `T(x) + 1 = (3/2)(x+1)`, even step
`T(x) + 1 = (1/2)(x+1)(1 + 1/(x+1))`, so
`x_{r_j} + 1 = (n+1) 2^{rho_j} P_j` exactly with `P_j >= 1`. Past
`2^{N_j} > (n+1) P_inf`: `x_{r_j} + 1 < 3^{D_j}`, so `1 <= x_{r_j} <= 3^{D_j} - 1`
and by MASTER `x_{r_j} = rep`, giving `Phi_j = (n+1) P_j - 2^{-rho_j} < (n+1) P_inf`.
Finite bank on every divergent orbit:
`log P_inf <= sum_{even steps} 1/(x_i + 1) <= sum_{all orbit points} 1/x_i < infinity`
by L683's statement ("in fact the full actual-orbit reciprocal sum
converges"); the reviewer's route through L379's Theorem U factor
`f = 1 + (2^v - 1)/(3^d m) < 1 + 1/x'` reaches the same bound from the same
tier-2 premise. NT and the convergent ledger are hypotheses of the kill set,
and on the forward side follow from the factorization and L325(a) (unbounded
iff odd points tend to infinity, which is the `x_k` of L325's statement).
Forward direction: a realizer `m` of an NT word has
`x_{r_j} + 1 >= (m+1) 2^{rho_j} -> infinity`, so its orbit is unbounded and
its block word is the corner word; the kill set is nonempty. Step (1)
(nondecreasing integer ladder bounded on an infinite index set is eventually
constant, the constant lies in every cylinder by nesting) is elementary and
correctly stated. The grader concurs with the report's finding 4: L325(c)'s
`P_p = prod(1 + 1/(3 x_j))` over odd points is not the even-step bank; the
finite bank rests on L683, and L325 is consumed only through (a).

**3.3 Premise clause mapping spot-checked against the six `statement:`
fields.** L10(a') (one class mod `2^t`, `t = N_j` here); L115(i) (one class
mod `2^k` per word, redundant); L325(a) (unbounded iff odd points tend to
infinity); L379 Theorem U (`f in [1 + 1/(2x'+1), 1 + 1/x')`); L577(D) (the
block stream is Theorem U's stream, `d' >= 1`), L577(C) (one-block
recursion, not needed under the in-statement word reading of `H2_V`); L683
(FLOOR, full-orbit reciprocal sum converges on every divergent orbit). Each
clause the reviewer consumes is present in the cited statement, and nothing
beyond the statements is used.

**3.4 Reruns by this grader.**

- Author gate, verbatim from the frozen repo root:
  `python3 collatz/theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/evidence/main.py`
  exit 0, 0.23 s, five `[PASS]` lines, `PASS: all L647 checks green`; pinned
  counts 28,602 / 4,096 / 206 / 147 and 140 / 17 of 17 and 38 all matched.
- Reviewer legs from `collatz/theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/evidence/verify/refutation_review/legs/` (also reproduced in the report's
  appendix): `leg_boundary_word.py` exit 0 (0.09 s); `leg_negative_seed.py`
  exit 0 (48.5 s on this machine), 1,138,480 words, every prefix with
  `X = 3^D - t_N in [1, 3^D - 1]`.
- Planted controls reproduced on scratch copies of the frozen `main.py`
  (frozen file untouched): P1 (`deposit_shift=1` default) fails
  `E1-positivity`; P7 (symmetric `rep`) fails `E1-a1` with
  "rep -1 n_min 5" on word (1,2), as the report states.
- Grader's third route (appendix below; no modular inversion, no MASTER):
  `n_min` found by scanning seeds and iterating `T`; `X = T^N(n_min)` by
  iteration; `rep` by scanning `r = 1..3^D`; `c_j` by the per-step carry law.
  On 161 words / 370 prefixes (all `(d,g)` words with `1 <= d,g <= 4` of
  length 1, `<= 3` of length 2, `<= 2` of length 3; 52,086 seeds scanned):
  `rep == X`, `1 <= X <= 3^D - 1`, `X == 3^D - t_N` with `t_N = -T^N(n_min - 2^N) >= 1`,
  `Gamma_j < t`, ladder nondecreasing, `Phi` strictly increasing. Exit 0.
- Boundary word by direct iteration: for `j in {1,2,3,5,8}`, `2^{3j} - 5`
  follows `(2,1)^j`, `T^{3j}(2^{3j} - 5) = 3^{2j} - 5`, and
  `Phi_j = 2^{3j} - 5 (8/9)^j` exactly; for `j = 1, 2` a full scan confirms
  `2^{3j} - 5` is the least positive seed following the word. This confirms
  attack A2's closed forms.

**3.5 Findings reviewed.** The grader concurs with all seven findings and
their severities. None refutes the statement or leaves a load-bearing step
unproved once the report's section (c) is filed with the claim. Finding 1
(A1 labelled "tier-0 candidate" with its proof outside the frozen bytes) is
the only load-bearing item; it is discharged by the reviewer's unconditional
proof, which this grader re-derived independently (3.1). Finding 3 (`H2_V`
on orbits defined only through the word form) is accepted as a clarity
defect: the statement's in-statement conventions are self-contained and the
rendering note fixes the word reading, under which the equivalence is
correct; the grader, like the reviewer, did not read the corpus's orbit-level
`H2` and makes no statement about it. Finding 5 confirmed: `standing.md`
records L683 at tier 2 while the statement says "tier 1". Finding 6
confirmed: no `evidence/verify/` existed on 2026-09-17, so the card's present
tier-1 prose (pinned on 2026-07-31) rests on no filed record; this grade
replaces that basis.

## 4. Dependency reading at grading

Read in both the frozen ledger (the read-only worktree of the repository as
it stood on 2026-09-17) and the live ledger (main checkout, at the same
state when this grade was written): L10 proved / 1; L115 proved / 1; L325
proved / 1; L379 proved / 1; L577 proved / 1; L683 proved / 2. The only
`stale` marks in the table are L302 and L303, neither cited. Every
load-bearing premise stands at tier at least 1 with no stale mark. No
dependency is pending.

## 5. Conditions

1. **File the record.** The integrator files the report and this grade under
   `collatz/theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/evidence/verify/`,
   copies the two reviewer legs from the report's appendix unchanged as
   runnable files beside it, and confirms both run green from a clean
   checkout (`leg_negative_seed.py` exit 0, roughly one to two minutes;
   `leg_boundary_word.py` exit 0, under a second). A scratch-only
   implementation does not satisfy the recomputation requirement; the filed
   copies do.
2. **Re-check the six rows at filing.** If the live ledger has moved past
   2026-09-17 by filing time, re-read L10, L115, L325, L379, L577, L683 in
   `collatz/standing.md`; the tier-1 acceptance holds only while every row
   stands at tier at least 1 with no stale mark.
3. **Reconcile the card.** The standing prose must cite this report and grade
   by repository path and by role (reviewer: fresh-context session, Claude
   Fable 5.1; grader: separately spawned fresh-context session, Claude Fable
   5.1), and must no longer rest the tier on the unfiled prose of the
   2026-07-31 pin (keep it, if at all, as history explicitly marked as
   unfiled). The roadmap item claiming tier 1 from the earlier cycle is
   reconciled in the same change.
4. **Reviewed bytes.** Repairs recommended by the findings (moving the
   negative-seed proof of A1 into `_proof.md`; dropping the "tier-0
   candidate" labels; "L683 ... tier 1" to tier 2; stating that `H2_V` on an
   orbit means its block word is `H2_V`; correcting the L325 citation for the
   finite bank) are welcome, but any edit to `_index.md`'s `statement:` or to
   `_proof.md` means the current text is no longer the reviewed text; the
   card's standing line must then say so and name the difference, per
   `wiki/verification.md` (Exact subjects and durable evidence). The
   mathematics warranted by this grade is that of the revision of 2026-09-17.
5. **No names.** The filed report and grade identify reviewer and grader by
   role and model only; the report already complies.

## Appendix: grader's third-route check (source)

Scratch location while grading:
`collatz/theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/evidence/verify/refutation_review/grader/bruteforce_a1.py`
(stdlib only, exit 0 in about 0.1 s). Reproduced so the grade is
self-contained; the integrator may file it beside the reviewer legs.

```python
#!/usr/bin/env python3
"""Grader spot-check of A1 by a third route: pure brute force.

No modular inversion, no MASTER identity. For each prefix of each small
block word: n_min is found by scanning n = 1, 2, ... and simulating T for
N steps until the parity vector matches; X = T^N(n_min) is computed by
iteration; rep is found by scanning r = 1..3^D for 2^N r == c (mod 3^D);
c is computed by the per-step carry law (c <- 3c + 2^k at odd steps).
Checks: A1 (rep == X, i.e. rep*2^N == 3^D n_min + c), 1 <= X <= 3^D - 1,
the margin X == 3^D - t_N with t_N = -T^N(n_min - 2^N), Gamma < t,
n_min nondecreasing and Phi strictly increasing along the word.
"""
import sys
from fractions import Fraction
from itertools import product


def T(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def parities(x, N):
    out = []
    for _ in range(N):
        out.append(x % 2)
        x = T(x)
    return out


def word_parities(word):
    out = []
    for d, g in word:
        out += [1] * d + [0] * g
    return out


def carry(word):
    c = k = 0
    for d, g in word:
        for _ in range(d):
            c = 3 * c + (1 << k)
            k += 1
        k += g
    return c


def check(word):
    nmin_prev = None
    phi_prev = None
    for j in range(1, len(word) + 1):
        pre = word[:j]
        D = sum(d for d, g in pre)
        N = sum(d + g for d, g in pre)
        q, M = 3**D, 1 << N
        target = word_parities(pre)
        c = carry(pre)
        nmin = None
        for n in range(1, M + 1):
            if parities(n, N) == target:
                nmin = n
                break
        if nmin is None:
            return f"no positive seed follows {pre}"
        X = nmin
        for _ in range(N):
            X = T(X)
        rep = None
        for r in range(1, q + 1):
            if (M * r - c) % q == 0:
                rep = r
                break
        if rep != X:
            return f"A1 fails at {pre}: rep {rep} X {X}"
        if not (1 <= X <= q - 1):
            return f"X out of range at {pre}"
        if rep * M != q * nmin + c:
            return f"storage identity fails at {pre}"
        t = M - nmin
        y = -t
        for _ in range(N):
            y = T(y)
        if y >= 0 or X != q + y:
            return f"margin law fails at {pre}: X {X} 3^D {q} T^N(-t) {y}"
        gamma = Fraction(c, q)
        if not gamma < t:
            return f"Gamma >= t at {pre}"
        phi = Fraction(rep * M, q)
        if phi != nmin + gamma:
            return f"Phi decomposition fails at {pre}"
        if nmin_prev is not None and nmin < nmin_prev:
            return f"ladder decreases at {pre}"
        if phi_prev is not None and phi <= phi_prev:
            return f"Phi not strictly increasing at {pre}"
        nmin_prev, phi_prev = nmin, phi
    return None


def main():
    words = 0
    prefixes = 0
    for L, alpha in ((1, 4), (2, 3), (3, 2)):
        for word in product(product(range(1, alpha + 1), range(1, alpha + 1)), repeat=L):
            err = check(word)
            if err:
                print("FAIL", err)
                sys.exit(1)
            words += 1
            prefixes += L
    print(f"PASS grader brute-force A1: {words} words, {prefixes} prefixes, rep == T^N(n_min) in [1, 3^D-1], margin t_N >= 1 everywhere")


if __name__ == "__main__":
    main()
```
