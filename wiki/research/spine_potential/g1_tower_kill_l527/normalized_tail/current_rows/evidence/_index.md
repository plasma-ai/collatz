---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/evidence
desc: "Reproducible finite seed-block, normal-cut and approximation tests delimiting replacement routes."
tags: []
sources: []
created: 2026-10-27T13:09:47Z
updated: 2026-10-27T13:15:33Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/evidence

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/evidence/main.py`.
The default driver takes about one second and uses exact integers, fractions and python-flint. `--quick` omits the two greedy seed constructions, retaining the approximation profile. Logarithms report scale only; checks compare exact rational numbers. All checks remain active under `python -O`.

Starting from 27, at clocks B=64,256,1024 add 2^B k, with k chosen modulo 2^d to force the next d odd steps. The sparse depths 16,32,64 require blocks with 8,16,31 one-bits. The larger depths 96,384,1536 require 52,201,744 one-bits. On the finite prefixes, there are respectively 298 and zero middle pd times of depth at most two, where middle means 160<=t<896 and pd is defined using only the stored future. Neither count is an infinite H1 assertion.

Both words fail the fixed real depth envelope at chart bank 2^89. Exact required finite bank thresholds lie between 2^207 and 2^208 for the sparse word and between 2^1360 and 2^1361 for the larger-depth word. A larger bank can pass a finite word, so these are not all-order obstructions.

The complexity-jump calculation proposes normal cuts and directly verifies each Hankel rank modulo 65521. It finds 197 and 130 such cuts with n<=200. Both words agree with the seed-27 chart modulo 2^58. At n=24,M=58 the exact normalized lower norm exceeds 2n/5+3; the driver proves this by raising its squared rational lower bound to the fifth power. This refutes only a uniform finite rate, not a cofinal H1 bound.

For the entropic critical source with seed 3, the nearest-integer gain through 200 bits is maximal at M=176. The primitive odd-denominator rational Euclidean profile is maximal at M=37, with (u,v)=(-259,746); Gauss reduction, congruence, odd denominator and gcd are checked. Maxima are selected by exact rational comparisons. The longest seed-bit block in the checked 200 bits has length nine. None of these finite profiles establishes irrationality or an asymptotic approximation restriction.

`util/seed_profiles.py` contains the full deterministic inputs and procedures and loads the source helpers retained with L3356 by repository-relative path. No cached output or private scratch file is consumed.
