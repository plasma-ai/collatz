---
name: spine_potential/L529_no_divergent_orbit/leads/all_low_endpoint_transport/evidence
desc: |
  Exact-arithmetic driver for the all-low endpoint entry: Theorem 1
  exhaustively on all binary words of bounded length with the residue
  grown by honest per-step dynamics (no closed formula on the primary
  path), the anchor<->tape dictionary and the endpoint ceiling on a
  bounded anchor-word census, the boundary law's divisibility on every
  boundary case with the in-scope emptiness read off, the converse
  refuted by census, and the digit formula with its zero-letter
  reduction — four mutations firing.
tags: []
sources: []
created: 2026-07-30T23:21:17Z
updated: 2026-07-31T08:31:05Z
---

# spine_potential/L529_no_divergent_orbit/leads/all_low_endpoint_transport/evidence

[[spine_potential/L529_no_divergent_orbit/leads/all_low_endpoint_transport/_index|..]]

[[spine_potential/L529_no_divergent_orbit/leads/all_low_endpoint_transport/evidence/main.py|main.py]]:
Single driver, stdlib exact integers only, every bound on the command
line. Leg 1 (Theorem 1): all binary words of length `<= --word-len`
(default 12; 8,190 words), the realizing residue grown bit by bit with
each residue lift selected by re-running `T` and demanding the word's
parity — then `0 <= a_N < A_N`, the canonical form, the closed residue
formula, `3 ∤ C_N`, and tightness at the all-ones word are checked
against it; the sign-flipped residue mutation fires. Leg 2 (Lemma 2 +
Theorem 3): all anchor words with `<= --max-stages` gaps (default 3),
depths `<= --max-d` (default 3), gaps `<= --max-g` (default 6) — 54,486
stage-cases — the dictionary (`2^{d_0} r̄_N − 1` = the tape residue;
the displayed endpoint identity — the mantissa clause has no leg),
`a_N <= P_N`; the index-shift mutation fires. Leg 3
(Theorem 4): all 4,974 boundary cases obey `2·3^{d_{N−1}−1} | g_{N−1}`
(all `g_{N−1}` even — none inside the `g` odd fence); the "odd" mutation
fires on every one; the CONVERSE is refuted: 7,134 of the 12,108
divisibility-satisfying stage-cases are not boundary (smallest
`d = (1,1,1)`, `g = (1,2)`, `N = 2`). Leg 4 (Theorem D): the digit
formula on the same exhaustive word range, bits reassembling `R_N`, the
zero-letter reduction; the drop-`ω` mutation fires. Close:
`checks=17 failures=0 words=8190 stage_cases=54486 boundary=4974`.

[[spine_potential/L529_no_divergent_orbit/leads/all_low_endpoint_transport/evidence/results.json|results.json]]: ...

[[spine_potential/L529_no_divergent_orbit/leads/all_low_endpoint_transport/evidence/verify/_index|verify/]]: Preserved disjoint verifier leg and candidate package verdict for ALET.

***

Re-run from this directory:

```sh
python3 main.py --output results.json
```
