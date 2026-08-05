---
name: g1_tower/L614_supply_side_positional_saturation/verification_record
desc: |
  A steward-filed, UNGRADED verdict on this card: refuted-as-stated on
  consequence, 2-adic transport, evidence-gating, and dependency
  surfaces — COROLLARY 1 and COROLLARY 2 make an invalid 2-adic
  finite-prefix-to-integer transfer, the final author gate reads stale
  cached family summaries (three live false-leaf mutations stay PASS),
  and the card consumes L600 and L601 at rows that fail the dependency
  contract. Clauses (a)-(e) survived whole, including the exact
  bank-rise inequalities and arbitrarily-high finite-prefix
  realizations. Steward-filed standing only; no tier move — the row
  stands as the ledger states it. FLAG for the area owner: the
  corollaries are card content (and appear in the generated lemmas.md
  row); any statement repair is the owner's, never this record's.
tags: []
sources: []
created: 2026-08-04T23:27:19Z
updated: 2026-08-04T23:27:19Z
---

# g1_tower/L614_supply_side_positional_saturation/verification_record

**Standing: steward-filed, UNGRADED.** An isolated fresh-context
verify steward filed this verdict at commit
`aca633b3f2da7d2e677e98f97ccf10bf3372f157`; no grading iteration ran
on it, so it stands at steward-filed standing only — never as an
accepted grade. No tier move: the row stands as the ledger states it
(`proved | 0`).

> **FLAG FOR THE AREA OWNER.** The refuted corollaries are displayed
> card content, and they appear in the L614 row of the generated
> `math/lemmas.md` (fix the card, regenerate via `tools ledger` —
> never hand-edit the row). No statement text is edited from this
> record; any repair is the owner's.

**Verdict as filed: refuted-as-stated**, on these surfaces:

1. **Consequence / 2-adic transport.** COROLLARY 1 and COROLLARY 2
   make an invalid 2-adic finite-prefix-to-integer transfer: the
   infinite word `w` supplies DIV*/H1 while a CHANGING family of
   finite-prefix integer realizers `n_{W,M}` supplies bank avoidance;
   no single actual orbit is shown to have both (`A(n_{W,M})` is never
   established, and the card itself records that integrality of
   `nu(w)` is open). Both readings of "instrument" fail.
2. **Evidence gating.** The final author gate reads stale cached
   family summaries: three live false-leaf mutations
   (`raw_parity_word_is_exact`, `variant_base_cert`,
   `wrong_residue_breaks_word`, each set `False` before the gate) all
   keep `RESULT PASS` at exit 0 — so "exits 0 iff every check is true
   and every control fires" is false on all three families.
3. **Dependency contract.** The card consumes L600 (trichotomy) and
   L601 (route-(i)/integrality identification), both at live
   `proved | 0` rows — the dependency contract fails.

**Surviving, as filed: clauses (a)–(e) whole** — both word schedules,
the score/clearance formulas (`Q_i = 3 d_{i+1} − 2`), H1 in TENDING
form, DIV*, the exact bank-rise inequalities (`3^4 = 81 > 64` and
`9^18 = 150094635296999121 > 144115188075855872 = 8^19`), and
arbitrarily-high finite-prefix realizations (independent check: unique
residue 9359 mod 16384 for the `[4,5,6]` class; the least lift above
`10^6` has banks 1008783, 1276741, 2423813). The exact-arithmetic
scope sentence itself survived inspection.

The steward's instruments are adopted unchanged under
`evidence/verify/`: `check.py`, the independent finite-seam
reproduction (descending exhaustive cylinder enumeration, structurally
disjoint from the author's composed source-class primitive; green on
the live tree, including the standing saturation-family leg), and
`audit_author_gating.py`, the stale-cache gating reproducer (exits 0
exactly while the pinned defect reproduces). Rerun from the repository
root:

```sh
python3 math/g1_tower/L614_supply_side_positional_saturation/evidence/verify/check.py
for CASE in score clearance cylinder bank boundary; do
  ! python3 math/g1_tower/L614_supply_side_positional_saturation/evidence/verify/check.py \
    --negative-control "$CASE"
done
```

Each negative control exits nonzero.
