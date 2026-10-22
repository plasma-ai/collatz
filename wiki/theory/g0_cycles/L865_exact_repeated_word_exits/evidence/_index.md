---
name: theory/g0_cycles/L865_exact_repeated_word_exits/evidence
desc: Exact integer checks of maximal word repetitions, endpoint parity, raw-type determinants and signed cyclic controls.
tags: []
sources: []
created: 2026-10-21T04:42:46Z
updated: 2026-10-21T04:42:46Z
---

# theory/g0_cycles/L865_exact_repeated_word_exits/evidence

[[theory/g0_cycles/L865_exact_repeated_word_exits/_index|..]]

[[theory/g0_cycles/L865_exact_repeated_word_exits/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python wiki/theory/g0_cycles/L865_exact_repeated_word_exits/evidence/main.py`.
The default run checks every odd positive start through 20001 against
literal maximal run iteration; all 127 words beginning in 1 and ending in
0 of lengths 2 through 8 on the 64 odd integers from -63 through 63;
and all 20592 ordered pairs of distinct types with both parameters in
1 through 12. The word checks include the first failing copy and the
positive-input size inequality, rather than only valid prefixes.

Named controls are the cycles through 1, -1, -5 and -17, and the positive
rational cycle through $319/13$. The last two check the cyclic switch
identity used in the research account; the rational control is explicitly
not a positive integer cycle. All arithmetic is integer or exact rational.
No source data, cached output, or external service is read. Runtime is a
few seconds. `--quick` reduces only the finite grids and keeps every named
control. Failures remain active under `python -O`.

These are author checks. The uniform repetition and switch assertions
are proved on the claim's proof page, not inferred from these finite grids.
