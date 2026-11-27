---
name: theory/spine_potential/paid_excursion/L11385_survivor_stopping_map_ladder
title: "L11385: Survivor ladders in the stopping map"
desc: "At the survivor coefficient limit, future primitive boundaries are the first surviving states after finite stopping-map iterations."
tags: []
sources: []
id: L11385
statement: |
  Assume the survivor conclusion of L8999. Let m be a positive
  shortcut-three original with sigma(m)=infinity, and let s_j be
  the consecutive future-tail coefficient-minimum states, starting
  with s_0=m. Each s_j is an odd survivor, the segment to s_(j+1)
  is primitive, and
  s_(j+1)=S^k(U(s_j)),
  where U(s)=(3s+1)/2, S(w)=T^sigma(w)(w) is defined only when
  sigma(w) is finite, and k is the first nonnegative iteration
  index at which this process reaches a state with infinite sigma.
  Such k is finite at every stage. Excluding these ladders is
  not proved by the representation.
status: proved
tier: 0
depends_on: [L8999]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T03:17:18Z
---

# L11385: Survivor ladders in the stopping map

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L11385_survivor_stopping_map_ladder/_proof|_proof]]: At the survivor coefficient limit, future primitive boundaries are the first surviving states after finite stopping-map iterations.

***

This is an author-recorded conditional or elementary result, tier 0. No independent verification or proof of L529 is claimed.

Read [the complete argument](_proof.md).

**Dependency roles.** [[theory/spine_potential/paid_excursion/L8999_survivor_future_tail_bound/_index|L8999 supplies lambda tending to infinity on a positive survivor, conditional on its own premises]].

## Verification

The [[research/spine_potential/paid_excursion/paid_ancestry/asymptotic/new_lows/evidence/_index|exact evidence]] tests the
native identities, required finite originals, boundary cases and controls.
From the repository root run

    uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/paid_ancestry/asymptotic/new_lows/evidence/main.py

Finite tests do not verify an ineffective estimate or an infinite quantifier.

## Roadmap

The stated implication has no open proof obligation at author standing; its premises retain their qualifications. The
[[research/spine_potential/paid_excursion/paid_ancestry/asymptotic/new_lows/_index|native-interface sketch]] identifies
what this result supplies and the remaining original-source bound.
