---
name: spine_potential/L527_g1_tower_kill/leads/j_coset_clock_wall/evidence
desc: |
  The full-battery exact checker behind the page's displays: FORM-2
  coset dictionary, J-drop, clock identity (pd-run length = J),
  discounted telescopes, residue transport, and the strict
  conductor-room ratio, on 84,791 positive-demand anchor hops (5,542
  seeds and skeletons) with carry/floor/telescope mutations firing,
  plus the exhaustive cylinder-bijection check through word length 14
  and the conductor-room extract.
tags: []
sources: []
created: 2026-07-30T15:40:00Z
updated: 2026-07-30T15:40:00Z
---

# spine_potential/L527_g1_tower_kill/leads/j_coset_clock_wall/evidence

[[spine_potential/L527_g1_tower_kill/leads/j_coset_clock_wall/_index|..]]

***

All scripts are standard-library python3 with exact integer/`Fraction`
arithmetic and explicit command-line bounds.

- `util/full_battery.py` — the batch checker. Run of record:
  `python3 util/full_battery.py` at bounds seeds [1, 5000), skeletons
  N = 20..200, 600,000-step orbit cap, 48-anchor tail, word length up
  to 14, 180-second self-bound, JSON to `output/full_battery.json` —
  84,791 positive-demand hops, zero
  failures on FORM-2, J-drop, and the clock identity; 18,403 exact
  discounted telescopes; carry mutation fired 84,791 times, floor/ceil
  75,201, dropped-2τ on all telescopes; all 32,766 words of length ≤ 14
  mapped bijectively to residues reproducing their parity prefixes.
- `util/extract_r4_r5.py` — the conductor-room gate over the battery
  JSON (`output/r4_r5.json`): general-g residue transport, THEOREM U,
  and the strict exact ratio
  `1/2 < (3^d/2^{d'+1})/(2^{g−1}m'/m) < 1` on all hops; one-way
  least-representative face 24,274 occurrences; g = 1 factor-two face
  41,407; no one-bit falsifier.
- `util/probe_coset_dictionary.py` — the independent first-pass checker
  (seeds [1, 5000) plus skeletons N = 20..60): FORM-2 dictionary (C1),
  J-drop pairs (C2), discounted telescopes (C3), pd-run-length = J
  (C4), residue transport with the least-representative face (C5) —
  42,839 hops exact, all mutation controls firing.
