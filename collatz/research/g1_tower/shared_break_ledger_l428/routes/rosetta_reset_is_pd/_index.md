---
name: research/g1_tower/shared_break_ledger_l428/routes/rosetta_reset_is_pd
desc: |
  Open route (lead): the reset/pd dictionary on L577's anchor
  stream. At positive clearance, L577(C)'s RESET branch attains
  exactly at hops into pd anchors — the G2' reset chain and the G1
  induced pd skeleton are one renewal process, three meters are one
  account at three index sets, and the spacing law collapses the H2
  enemy's schedule freedom to one axis. Posed sub-problem: mint the
  biconditional, join, and spacing law with a fresh-context pass.
tags: []
sources: []
status: open
created: 2026-07-29T20:10:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g1_tower/shared_break_ledger_l428/routes/rosetta_reset_is_pd

[[research/g1_tower/shared_break_ledger_l428/routes/_index|..]]

[[research/g1_tower/shared_break_ledger_l428/routes/rosetta_reset_is_pd/evidence/_index|evidence/]]: Exact-integer probes for the reset/pd dictionary: the biconditional
(probe.py), the L305/L241 index-conversion join (join_probe.py), the
spacing law and exchange bracket (spacing_probe.py), the written
two-line proof and join derivation (proof_and_join_audit.md), and
the bounded runner (RERUN.sh; a fresh run ends PASS).

***

**Status: open (lead; tier-0 throughout — nothing here is a claim of
record).**

**The dictionary.** On a positive shortcut-T orbit with anchors, depths,
gaps, and clearances per [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]] (tier read live): for consecutive
anchors `r < r'` with `Q_r > 0`,

```
Q_r = 3d' − 2g   ⟺   r' is pd.
```

Argument shape (two lines on L577(B)): transporting all anchor scores to
the current exit, `3d' − 2g` is the next-anchor term and `Q_{r'} − 2(d'+g)`
the later-anchor term; positionality says the former dominates exactly when
`r'` is pd. `Q_r > 0` removes the zero-floor ambiguity — the unguarded
extension through `Q_r = 0` is false (witness in evidence). Branch ties are
valid attainments.

**Why it matters to this ledger.** The RESET events of the carry/reset
dichotomy are exactly the hops into pd anchors: one sawtooth (clearance up
exactly 2 per elapsed step through non-pd anchors, reset at pd anchors to
the next demand). The G1 horn says the sawtooth's reset values escape; the
G2' horn's enemy returns them below a fixed bar cofinally — the two open
kills are two quantifier regimes of ONE renewal process, and the two
shells' reset vocabularies merge without translation loss (the toll
clauses on [[research/spine_potential/g2_prime_top_density_kill_l528/leads/reset_toll_ceiling/_index|reset_toll_ceiling]], on the H2-supplied subsequence, are
statements about genuine reset events).

**The join (one account, three index sets).** For consecutive pd anchors
`r, r'` with `Q = Q_r > 0`: put `a_0 = ⌈Q/5⌉` and `s = e(r) − a_0`; then
`s` is the last pd time in the current block, `(s, r')` are consecutive pd
times, L305's strict-interior gap is `h = g + a_0 − 1`, and the accounts
convert exactly:

```
3d' = 2h + D3(x_{s+1}) = 2g + Q ,      2(r' − s) − 3(d' − a_0) = 5a_0 − Q ∈ {0,1,2,3,4}.
```

Scope: the join requires the current block to contain a pd time. The three
meters (first-attainer financing identity on
[[research/spine_potential/g1_tower_kill_l527/routes/record_financing_map/_index|record_financing_map]], the pd-time reset law on
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/reset_chain_transience/_index|reset_chain_transience]], L305's stretch meter) are one index-converted
identity — never three independent funding inputs; any seam argument
consuming two of them at once double-counts.

**The spacing law (rider).** On positive-clearance consecutive pd anchors,
exactly: `ρ' − ρ = δ + (3δ' − Q)/2`; on the bounded-seed subsequence
(`Q ≤ 5V`) the exchange bracket `(3δ' − 5V)/2 ≤ Δ ≤ (3/2)δ'` makes
excursion height, waiting time, and next-record depth one variable up to
`5V/3` — schedule rigidity only (every value consequence points the
divergent enemy's way); its kill-use is that any excursion-coupling
inequality may take the schedule axis as ONE variable, leaving only
funding/mantissa free.

**What its landing yields.** Discharges record_financing_map entry 6's
last-argmax-is-pd and pd-reset-propagation items as corollaries of
L577(B); converts the reset-toll H2 subsequence into genuine reset events;
hands the excursion-coupling gap a one-variable target.

**Posed sub-problem.** Mint the biconditional + join + spacing law as one
claim on this ledger (the two-line proof and the index conversion are
written in `evidence/proof_and_join_audit.md`), with evidence meeting the
evidence contract (mutation controls exist and fire) and one independent
fresh-context pass.

**Evidence (exact integers; runner `evidence/RERUN.sh`).** Biconditional:
42,352/42,352 positive-clearance hops over 5,003 seeds; controls fire
(carry-branch non-pd witness at seed 27 anchors 26→30; zero-floor failure
at seed 259; coefficient mutation `3d' ↦ 2d'` fails). Join: 33,096
pd-reset pairs green; strict-interior-gap mutations fire. Spacing:
36,672/36,672; bracket at minimal `V ≤ 3` on 36,643 pairs; `Q > 0`
load-bearing (only 1,631/21,663 accidental agreements at zero floor; seed-3
witness); coefficient and bracket-tightening mutations fire on seed-7
witnesses.

**Lens.** Transfer identity: L577(B)/(C) verbatim. Sign-site: every object
is built on `v_2(x+1)` — the run law's depth face; as pure bookkeeping the
dictionary excludes nothing (twin-symmetric and recorded as such): its kill
use is only through the funding/mantissa injections where the +1 enters.
Ghost: vacuous as an exclusion; its consumers dock at the carry channel
through THEOREM U.
