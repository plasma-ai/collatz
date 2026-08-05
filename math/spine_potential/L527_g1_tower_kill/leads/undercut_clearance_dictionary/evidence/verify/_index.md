---
name: spine_potential/L527_g1_tower_kill/leads/undercut_clearance_dictionary/evidence/verify
desc: |
  A steward-filed, UNGRADED verdict on this lead: refuted-as-stated —
  clause (D)'s advertised tight tuple x_rt = 13, J_t = 1 is impossible
  under its own Q_t > 0 terrain (x = 13 forces D_t = v2(14) = 1,
  h_t >= 1, hence J_t <= 0), and the four advertised pd-chain
  mutation-control tallies are printed but never asserted. The seed-447
  cascade attack was expressly WITHDRAWN. The last-pd dictionary, both
  exact hop ledgers, the divergent-orbit wash, the delta_13 bound with
  the beta-too-strong SIGN TRAP, the saturation equivalence, the
  positive-demand terrain reduction, and pd-chain clauses (i)-(v) all
  survived, with source transcriptions exact. Steward-filed standing
  only; no grading iteration ran.
tags: []
sources: []
created: 2026-08-04T23:27:19Z
updated: 2026-08-04T23:34:06Z
---

# spine_potential/L527_g1_tower_kill/leads/undercut_clearance_dictionary/evidence/verify

[[spine_potential/L527_g1_tower_kill/leads/undercut_clearance_dictionary/evidence/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/undercut_clearance_dictionary/evidence/verify/check.py|check.py]]: The direct pairwise-pd reproduction (integer-only): both exact hop ledgers, the delta_13 terrain, the inadmissible-tight-case certificate at seed 447, and the standing saturation-family leg; negative controls anchor/delta/tight/boundary each exit nonzero.

[[spine_potential/L527_g1_tower_kill/leads/undercut_clearance_dictionary/evidence/verify/mutate_author.py|mutate_author.py]]: The author mutation-matrix reproducer: demonstrates that the four advertised pd-chain mutation-control tallies are printed but never asserted (mut_d -> 0 stays aggregate-green) while genuinely gated results go red.

***

## Steward-filed record (UNGRADED)

**Standing: steward-filed, UNGRADED.** An isolated fresh-context
verify steward filed this verdict at commit
`aca633b3f2da7d2e677e98f97ccf10bf3372f157`; no grading iteration ran
on it, so it stands at steward-filed standing only — never as an
accepted grade.

**Verdict as filed: refuted-as-stated**, on these surfaces:

1. **Clause (D)'s advertised tight tuple `x_{r_t} = 13, J_t = 1` is
   impossible under its own `Q_t > 0` terrain**: `x = 13` forces
   `D_t = v2(14) = 1` and `h_t >= 1`, hence `J_t <= 0` — the
   exact-sharpness sentence fails, while the `delta_13` lower bound
   survives under the inherited-(B) target scope.
2. **The four advertised pd-chain mutation-control tallies are printed
   but never asserted** (`mut_d -> 0` stays aggregate-green).

The seed-447 cascade attack was expressly **WITHDRAWN**: its target
fails (B)'s inherited K-adequacy, and eligible cascades have
`J_t = 0`.

**Surviving, as filed:** (A) the last-pd dictionary; both exact hop
ledgers in (B); the divergent-orbit wash (C) via L683; (D)'s last-pd
and exact y-ledger statements; the `delta_13` bound with the
beta-too-strong SIGN TRAP; the saturation equivalence; the
positive-demand terrain reduction; and pd-chain clauses (i)–(v). All
source transcriptions — L577 prefix/attainment/TENDING, L334(DL-2),
L379 positive hop carry, L683 reciprocal sum — match exactly.

The steward's instruments are adopted unchanged beside this record:
`check.py`, the direct pairwise-pd reproduction (integer-only; green
on the live tree, and it prints the inadmissible-tight-case
certificate for seed 447), and `mutate_author.py`, the author
mutation-matrix reproducer. Rerun from the repository root:

```sh
python3 math/spine_potential/L527_g1_tower_kill/leads/undercut_clearance_dictionary/evidence/verify/check.py
for CASE in anchor delta tight boundary; do
  ! python3 math/spine_potential/L527_g1_tower_kill/leads/undercut_clearance_dictionary/evidence/verify/check.py \
    --negative-control "$CASE"
done
```

Each negative control exits nonzero.
