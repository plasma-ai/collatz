---
name: spine_potential/L527_g1_tower_kill/leads/tape_bit_dictionary/evidence
desc: |
  Independent re-derivation of the dictionary and block form:
  exhaustive word sweep with residue uniqueness proved by search,
  orbit sweep, 144-case local-A brute force, naive-law refutation,
  and two mutation controls, at a bounded default with the full-run
  counts pinned.
tags: []
sources: []
created: 2026-07-30T05:55:00Z
updated: 2026-07-30T05:55:00Z
---

# spine_potential/L527_g1_tower_kill/leads/tape_bit_dictionary/evidence

[[spine_potential/L527_g1_tower_kill/leads/tape_bit_dictionary/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/tape_bit_dictionary/evidence/indep_dictionary.py|indep_dictionary.py]]: The independent checker: R_N by exhaustive residue search
(uniqueness proved by the same search), y_N as the genuine integer
iterate, η_N read off — only then are (D) and (B) tested, on words
and on real orbits, with the local-A brute force and mutation
controls.

[[spine_potential/L527_g1_tower_kill/leads/tape_bit_dictionary/evidence/main.py|main.py]]: Bounded-default driver (word lengths ≤ 8, 300-seed orbit sweep);
exits non-zero on any failure.

***

`main.py` (`python3 main.py`, about two minutes) runs
`indep_dictionary.py 8 300`. Nothing in the checker reuses the design
pass's construction: `R_N` is found by exhaustive search over residues
mod `2^N` and its uniqueness is proved by the same search; `y_N` is the
genuine integer iterate of `R_N`; `η_N` is read off as
`(R_{N+1} − R_N)/2^N`; only then are (D) and (B) tested. On real orbits
`R_N = n mod 2^N` is verified to realize the prefix by replaying its
genuine orbit, and the full decomposition
`T^N(n) = y_N + 3^{O_N}·(n − R_N)/2^N` is checked at every step.

Executed counts, pinned per mode:

- **Bounded default** (`8 300`): 511 words, 4,097 residue-uniqueness
  confirmations, 3,586 word-sweep (D) checks, 522 word-sweep (B)
  checks; local-A characterisation 144; orbit sweep 300 seeds / 9,500
  letters / 9,500 (D) / 2,022 (B); naive-law refutations 696; mutation
  controls fire 4,692 and 1,859 times. Prints `"result": "PASS"`.
- **Full run** (`python3 indep_dictionary.py`, defaults `12 3000`,
  about two minutes): 8,191 words of length `≤ 12`, 98,305
  residue-uniqueness confirmations, 90,114 word-sweep (D) checks,
  16,398 word-sweep (B) checks; local-A 144; orbit sweep 3,000 seeds /
  143,849 letters / 143,849 (D) / 32,367 (B); naive-law refutations
  4,448; controls fire 89,555 and 36,866 times.
- **Superset re-run of record**: the same checker at word lengths
  `≤ 13` (16,383 words), a strict superset — PASS, with every
  length-independent counter identical to the full run's.

The naive-law refutation is the load-bearing control: the corrupted
dictionary `η_N = ω_N` (dropping the read-prefix parity) is refuted by
thousands of explicit witnesses, so the XOR in (D) is not decoration.
