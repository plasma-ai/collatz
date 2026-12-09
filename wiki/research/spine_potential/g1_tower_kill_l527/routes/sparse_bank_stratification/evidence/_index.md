---
name: research/spine_potential/g1_tower_kill_l527/routes/sparse_bank_stratification/evidence
desc: |
  Exact-integer probes for the sparse-bank stratification: the seed/
  conjugacy dictionary check, v_3-records on sparse banks against the
  linear demand, and the two-base digit split of the hop integer on
  108,227 separated-face census hops with zero failures.
tags: []
sources: []
created: 2026-07-30T04:35:00Z
updated: 2026-12-09T06:58:27Z
---

# research/spine_potential/g1_tower_kill_l527/routes/sparse_bank_stratification/evidence

[[research/spine_potential/g1_tower_kill_l527/routes/sparse_bank_stratification/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/sparse_bank_stratification/evidence/probe.py|probe.py]]: ...

***

`probe.py` (exact integer arithmetic throughout; `python3 probe.py`
exits 0 and prints the report):

- **PROBE 1 — the dictionary.** For seeds `n ∈ {7, 27, 703, 26623}` at
  120 letters: the cylinder identity `2^k·x_k = 3^{O_k}·n + C_k` holds
  at every prefix; the residue stream satisfies `R_N ≡ n (mod 2^120)`;
  the conjugacy series `−Σ_i 2^{a_i}·3^{−(i+1)}` (ones-positions `a_i`
  of the parity word) reproduces `n mod 2^120`; and seed ≡ word mod 2.
  Zero mismatches — the route's tape coordinates are exactly the
  published conjugacy's.
- **PROBE 2 — v_3-records on sparse banks.** Records of
  `v_3(m'·2^A − (2^g − 1))` over `1 ≤ g ≤ 12`, `A ≤ 1500`,
  `m' ∈ {1, 3, 5, 9, 17, 257, 65537}`: maxima 8–9, about `log_3` of the
  17,922 `(g, A)` pairs tried per `m'` and below `2·ln 1500 ≈ 14.6`
  (`probe.py` prints `4·ln A` at the record as a loose `O(log A)`
  comparator), against the demand's needed `d ≈ 0.63·A` (hundreds) —
  the daylight the strata live in. Short-sparse banks only; the tall-sparse corner
  is the route's named ineffective residue.
- **PROBE 3 — the digit split.** On the separated face
  `2^g − 1 < 3^d`: `s_2(B) = s_2(m')` and
  `s_3(B) = s_3(m) + s_3(2^g − 1)` for `B = 3^d·m + (2^g − 1)`, checked
  on the orbit of 27 (printed table) and on all separated-face anchor
  hops of odd seeds `3 ≤ n < 20000` — 108,227 hops, zero failures.

`probe.py` is an archived research probe with no `main.py` or
`# evidence: entry` declaration and is not run by `collatz evidence`.
