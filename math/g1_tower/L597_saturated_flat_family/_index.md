---
name: g1_tower/L597_saturated_flat_family
desc: |
  L597 (the saturated flat family): for every d >= 1 an explicit
  anchor hop of the shortcut map with gap g in {2,3,4}, cofactor law
  saturated (gcd(m, m') = 2^g - 1), score preserved (flat), local
  reset entry 5d unbounded, and m' < m — both factors of any
  cofactor-novelty-shaped payment exactly one. The wall against
  clearance-priced exit bars; a LOCAL family, chaining impossible.
  Map: T.
tags: []
sources: []
id: L597
statement: |
  THE SATURATED FLAT FAMILY — the wall against clearance-priced exit
  bars. For every `d >= 1` choose `g in {2,3,4}` with
  `d + g = 0 (mod 3)`, and put

      d' = (5d + 2g)/3,  A = d' + g = 5(d+g)/3,  s = 2^g - 1,
      b = the odd representative of 2^{-A} mod 3^d,
      a = (2^A b - 1)/3^d,  m = s·a,  m' = s·b.

  Then `(m, d) -> (m', d')` with gap `g` is a genuine anchor hop of the
  shortcut map (verified by replaying the actual orbit: exactly `d` odd
  steps, then exactly `g` halvings, landing on `2^{d'} m' - 1`), and:

  - `gcd(m, m') = s = 2^g - 1` (the cofactor law is SATURATED);
  - `m'·2^{d'+g} = 3^d·m + (2^g - 1)` exactly, with source depth `d`,
    gap `g` and landing depth `d'` all exact;
  - the hop is flat: `5d + 2g - 3d' = 0` — the score `3·v_2(x+1) - 2k`
    is preserved across it;
  - its local reset entry is `3d' - 2g = 5d`, unbounded;
  - `m' < m`, from `2^5 > 3^3`.

  Consequently both factors of any cofactor-novelty-shaped payment are
  exactly one: `(2^g - 1)/gcd(m,m') = 1` and `max(1, m'/m) = 1`.

  WHAT IT WALLS. No bar on exit payments can be extracted from clearance
  size alone, and no counting or equidistribution argument over finitely
  many adaptive cosets can force the novelty factor above 1: for every
  `d` there is a hop whose novelty is identically 1 at local reset entry
  `5d`. The dead class is any exit-price bar derived from the joint
  satisfaction of finitely many adaptive congruences — the "multiply
  conditional coset costs" class. This wall is theorem-backed, not prose
  judgment.

  SCOPE, LOUD. This is a LOCAL anchor-hop family. It asserts neither
  global pd nor divergence, and naive chaining is impossible: `m' < m`
  strictly, so consecutive applications strictly decrease a positive
  integer. [map: T]
status: proved
tier: 0
depends_on: [L379, L428]
created: 2026-07-30T02:32:00Z
updated: 2026-07-30T02:32:00Z
---

# g1_tower/L597_saturated_flat_family

[[g1_tower/_index|..]]

[[g1_tower/L597_saturated_flat_family/_proof|_proof]]: Proof of L597: the construction's verification — integrality and
parity of every slot, the exact THEOREM U identity by
substitution, gap and landing-depth exactness, gcd saturation from
gcd(a, b) = 1, score preservation, the reset-entry identity, and
m' < m from the certificate 2^5 > 3^3.

[[g1_tower/L597_saturated_flat_family/evidence/_index|evidence/]]: Aggregating entry point over the family's two drivers on the
break_ledger_rate door — the attack driver (d to 300, two
mutations fire) and the independent control (d to 400, actual
orbits replayed, score preservation, payment 1 against a
saturated prior-carry lcm) — exit 0 iff both runs end GREEN.

***

**Area frame.** [[g1_tower/_index|The g1_tower chapter frames the exit-price
program this wall shapes]].

## Significance

The wall brick of the rank-1 door's exit question: the family exhibits, at
every source depth `d`, a genuine anchor hop whose cofactor-novelty-shaped
payment is identically one at local reset entry `5d` — so the "multiply
conditional coset costs" class of exit-price bars is dead as a class, by
theorem. The obstruction record leans on it: CGN's death on
[[spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/_index|the
break_ledger_rate door]] cites this family as the algebraic core of its
refutation. The construction consumes
[[g1_tower/L379_break_rewrite_dissolved/_index|L379]] THEOREM U (tier 1,
fenced) and the cofactor law machinery of
[[g1_tower/L428_shared_break_ledger/_index|L428]], plus the certificate
`2^5 > 3^3`; the scope fence is part of the claim — a LOCAL family, no
global pd, no divergence, no chaining.

## How to verify

[_proof.md](_proof.md) verifies the construction property by property —
a few lines each from the displayed slots. `evidence/main.py` is the
aggregating entry point over the family's two drivers, which live with
the door's evidence
(math/spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/evidence/):
`saturated_flat_family.py --d-max 300` (exact integers; two planted
mutations must fire) and the independent control
`independent_flat_family_control.py --d-max 400` (replays the actual
shortcut-T orbit per `d`, verifies score preservation, recomputes the
payment as 1 against a saturated prior-carry lcm). Exit 0 iff both runs
end GREEN with zero failures.

## Current standing

Proved, tier 0 — author-recorded; the proof was walked line by line by a
non-author fresh-context pass within this front's chain — not tier 1, the
pass is same-chain; no outside passes yet. An independent verification
pass is commissioned.

## Roadmap

- [x] Statement, proof, and runnable evidence filed; the door's wall block
  points here.
- [ ] Independent fresh-context verification (commissioned).

**Next:**

1. The commissioned outside verification pass.
