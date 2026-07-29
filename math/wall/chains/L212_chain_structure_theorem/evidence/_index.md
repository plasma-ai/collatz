---
name: wall/chains/L212_chain_structure_theorem/evidence
desc: |
  Machine evidence for L212: backward-walk soundness of all 422
  in-cap chains, the peel determination, the tower-realization set
  equality (12390 words; r = 4 strip to E <= 24 in full mode), the
  residue collapse at k <= 6 / j <= 2, the anchor identity with all
  14 bar-attaining +1 chains anchored, and the class census with
  the 55 pinned r <= 3, E <= 14 minima re-derived.
tags: []
sources: []
created: 2026-07-23T20:11:41Z
updated: 2026-07-23T20:11:41Z
---

# wall/chains/L212_chain_structure_theorem/evidence

[[wall/chains/L212_chain_structure_theorem/_index|..]]

[[wall/chains/L212_chain_structure_theorem/evidence/main.py|main.py]]: Deterministic
verifier (exit 0 = green; --quick ~0.15 s, full ~0.2 s): soundness of all 422
backward-walk chains by forward replay with the margin identity, the 2-adic
peel determination, the tower-realization set equality over all 12390
composition words plus the full-mode r = 4, E <= 24 strip, the residue collapse
at k <= 6 / j <= 2 with its two-sided fence probe, the anchor identity with the
14 bar-attaining +1 chains, and the class census with the 55 pinned minima
re-derived.

***

`main.py` (exact integer arithmetic, deterministic, exit 0 = green;
`--quick` ~0.13 s, full ~0.14 s -- the only full-mode extra is the
r = 4, E <= 24 uniformity strip) checks, in order: soundness (the
205 + 217 = 422 backward-walk chains at r <= 4, E <= 20 forward-replay
exactly under the charter map with full extraction, each satisfying
the margin identity 2^E - 3^r v_0 = c rho and the word-formula rho);
determination (the 2-adic peel reconstructs every word from
(r, E, rho); no class carries a duplicate rho); the realization tower
(over all 12390 composition words, tower-accepted = backward-walk set
exactly, both signs, with the explicit v_i formula matching on every
accepted word); the full-mode r = 4 strip to E <= 24 (21252 words,
same set equality -- the uniformity belt the L213/L214 extended sweeps
lean on); the residue collapse (v_0 mod 2^k for k <= 6 in both the
unconditional and the k <= E simplified forms, v_0 mod 3^j for
j <= 2, and v_0 exactly); the anchor identity on every chain with the
14 bar-attaining +1 chains all on the anchor coset; and the class
census (55 / 58 realized classes; 43 both-sign classes, all 43 with
differing minima, 27 one-sign-only; the r <= 3, E <= 14 minima table
re-derived against 55 pinned literal rows; headline witnesses
replayed).
