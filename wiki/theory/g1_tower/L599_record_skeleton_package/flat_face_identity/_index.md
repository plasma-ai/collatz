---
name: theory/g1_tower/L599_record_skeleton_package/flat_face_identity
desc: |
  The flat face is priced: a hop with zero score drop (the maximal
  clearance face Q = 5d) pays from the mantissa bank — per hop
  (2m)^15 > 2^(d+25g), so no Mersenne-type anchor hops flat; per run
  the source bank is exponential in the landing depth. Elementary +
  effective (THEOREM U + 3^5 < 2^8 + L579(vi)'s telescope). Surviving
  complement named: the drop rail, which the Archimedean clock funds
  for free. Bounds nothing about L527.
tags: []
sources: []
created: 2026-07-29T20:45:00Z
updated: 2026-12-05T03:44:34Z
---

# theory/g1_tower/L599_record_skeleton_package/flat_face_identity

[[theory/g1_tower/L599_record_skeleton_package/_index|..]]

[[theory/g1_tower/L599_record_skeleton_package/flat_face_identity/evidence/_index|evidence/]]: Machine evidence for the flat-face bank price: the score/bank
identity, the per-hop 15th-power price, the Mersenne flat-hop
exclusion corollary, and a run-summed form of the per-hop price —
347,947 anchor hops over 20,000 odd seeds plus eight fixed extras,
exact integers, four mutation controls.

***

**Standing: see the claim card,
[[theory/g1_tower/L599_record_skeleton_package/_index|L599]]. This package is a
priced face, with the surviving complement named.**

Row citations here read the repaired rows; the consumed fragments —
L577(C)'s inclusive recursion and L577(D), L579(vi)'s exact telescope —
sit on rows of different standing: L579 reads tier 1 in the ledger on its
own filed record, and L577 reads tier 0, the independent grade of its
review being void.

## The identity (tier 0, elementary; two standing rows composed)

For consecutive anchors, with score drop `D_i = B_{ρ_i} − B_{ρ_{i+1}}`,
bank increment `β_i = log₂ m_{i+1} − log₂ m_i`, THEOREM U's telescope
factor `ε_i = log₂(1 + (2^{g_i}−1)/(3^{d_i}m_i)) > 0`, and
`c = 5 − 3·log₂3 > 0`:

```
D_i = 3β_i + c·d_i + 5g_i − 3ε_i        and        D_i = 5d_i + 2g_i − 3d_{i+1}.
```

The left is [[theory/g1_tower/L579_bounded_recycling_exclusion/_index|L579]](vi)'s
per-hop telescope with `d_{i+1}` eliminated; the right is the definition
of `B`. **The two are the same statement** — substituting THEOREM U
([[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]]) gives
`3(β_i − ε_i) = 3(log₂3·d_i − d_{i+1} − g_i)`, a function of the integers
alone. Reading: a hop's score drop is paid by the Archimedean clock toll
`c·d_i`, the even-gap toll `5g_i`, and the **bank** `3β_i` — the only
signed term, so a hop can finance a small score drop by draining the
bank.

## The price (tier 0, exact integer certificates)

Call a hop **flat** when `D_i = 0`, i.e. `3d_{i+1} = 5d_i + 2g_i` — the
maximal-clearance face (`Q_i = 5d_i` when both endpoints are pd,
saturating [[theory/g1_tower/L578_clearance_financing_cap/_index|L578]](a)).

- **(a) Per hop.** Every flat hop satisfies `(2m)^15 > 2^{d + 25g}`,
  hence `log₂ m > (d + 25g)/15 − 1`. Proof: `3 | d+g`, so
  `d' + g = 5(d+g)/3`; THEOREM U with `m' ≥ 1` gives
  `3^d m > 2^{d'+g−1}`; then `3^5 < 2^8`. **Corollary: no flat hop has
  `m = 1`** — an anchor with `x + 1` a power of two can never hop flat
  (`2^15 > 2^{d+25g}` is impossible for `g ≥ 1`; separately confirmed by
  exhaustive enumeration of all `(d, g)`, `d ≤ 199`, `g ≤ 59`,
  `3 | d+g`).
- **(b) Per run.** For a maximal run of `L` flat hops with depths
  `d_0, …, d_L = D` and source bank `m_0`:
  `log₂ m_0 ≥ (c/3)Σd_i + (5/3)Σg_i − Σε_i` (equality only if the run
  lands at bank `m_L = 1`), and strictly
  `log₂ m_0 > (c/5)·D − log₂(L+1)`, hence
  `D < 25·(log₂ m_0 + log₂(L+1))`. (`Σε_i < log₂(L+1)` is L579(vi)'s
  bracket, valid on any orbit with pairwise-distinct values — divergent
  orbits by [[theory/wall/foundations/L29_divergence_dichotomy/_index|L29]](i).)
  **Flat staircases to depth `D` need a source bank exponential in `D`.**
- **(c) Above-critical hops drain, always.** `m' < m` on every hop with
  `3^d < 2^{d'+g−1}`, i.e. whenever `5(d'+g−1) ≥ 8d` (`⟺ d + 25g ≥ 15`
  on the flat face) — certificate `3^5 < 2^8`.

## Why it matters: H1's two payment rails

`Q_i = 5d_i − D_i`, so the tower horn's clearance demand can be financed
two ways:

- the **drop rail** (`D_i` large): **free** — the Archimedean cap forces
  the summed drop over anchors `a < b` above `c·(ρ_b − ρ_a) − 3·log₂ m_a`,
  a linear rate, on every divergent orbit anyway
  ([[research/spine_potential/g1_tower_kill_l527/leads/record_drop_is_free/_index|record_drop_is_free]],
  whose wall is a theorem), and the per-hop closure on
  [[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|the
  rank-1 door]]'s repaired clause 1 shows no per-hop currency change can
  charge it;
- the **bank rail** (`D_i ≈ 0`, near-flat): **priced** by (a)/(b).

**Surviving complement, named exactly:** the drop rail — stretches whose
score drops stay bounded away from zero. Any rate law must charge that
rail, and must do so non-locally (≥ 2 coupled windows) or with the
height admitted. The door's repaired clause 1 carries the
per-window/stretch closure this two-rail reading feeds; the
divergent-side self-termination of the near-critical family (L579(iv)
applied to the witness mechanism) lives there as the door's sharpened
exit-price question. This package prices the FLAT corner only — the two
pages together are the complete two-rail account.

## Evidence

`evidence/main.py`, exact integers only, mutation-controlled:

```
COUNTS {'hops': 347947, 'flat_hops': 18868, 'flat_runs': 18863,
        'bank1_anchors': 6517, 'bank1_flat_candidates': 0}
FLAT_RUN_LENGTHS {1: 18861, 3: 1, 4: 1}
LONGEST_RUNS (length, source_bank_bits, depth_at_end) [(4,55,23), (3,29,13), ...]
FAILURES {}
MUTATION_HITS {'M1': 347947, 'M2': 347947, 'M3': 659, 'M4': 110934}
RESULT GREEN
```

20,000 odd seeds plus eight fixed extras (27, 703, 26623, 908577341,
`2^20−1`, `2^31−1`, `2^61−1`, and the 56-bit LOCK-ratchet witness
`46856990301342269`). All seven identity/price checks hold on every hop.
M3 (`+15` on the exponent) fails on 659 flat hops, so (a) is near-tight;
M4 shows `m' < m` is false on 110,934 non-flat hops, so (c) is not
vacuous. **Of 18,863 maximal flat runs, 18,861 have length 1** — the
only longer ones are the two engineered parity-cylinder lifts, whose
source banks (29 and 55 bits) sit inside the (b) frontier.

## Scope, stated loud

Nothing here bounds `Q_r`, proves L527, or opens a door. (a)/(b) price
ONE face and name their complement. The identity is an identity: summing
it returns the value identity and nothing more.
