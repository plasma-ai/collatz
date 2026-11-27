---
name: research/spine_potential/g1_tower_kill_l527/coupled_source_descent/evidence
desc: Exact original-source words, complete inverse fibers, finite different-clock controls and rational-conductor transport tests.
tags: []
sources: []
created: 2026-10-27T14:40:00Z
updated: 2026-10-27T14:43:45Z
---

# research/spine_potential/g1_tower_kill_l527/coupled_source_descent/evidence

[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/coupled_source_descent/evidence/main.py
```

The driver uses the shared Checker and exact integers and fractions. All
checks remain active with `python -O`. It writes disposable
`output/checks.json`, or a supplied `--outdir`; it reads no cached
success. Runtime is expected to be a few seconds on an ordinary workstation.
The full domain runs by default, without a reduced quick mode.

The finite domain is:

- Odd sources 3 through 20001: 5000 adjacent mergers when the first even
  run has length at least two, and 2496 bank arrivals when it has length
  one and the next depth is at least two.
- Every positive smaller source for each odd source below 501: 62250
  first-parity-difference checks, retaining the original integer pair.
- Complete inverse fibers for ten displayed depth pairs, then all 216
  combinations d=3,...,10, e=2,...,10 and binary-cylinder lifts 0,1,5.
  The latter check the three companion banks and the actual minimum over
  every word at the stated clock, calibrating L3880.
- Every smaller source for each of 27,103,159,751,871,1471, through its
  first repeated state with a checked ceiling of 4096 steps per source.
  Each closes into {1,2}. Exact endpoint-hit counts are retained in
  `assets/source_words.json`; the zero hits for source 871's endpoint 8383
  constitute the finite all-clock obstruction. No unbounded search or
  general termination assumption is used.
- Both complete collision rows in the same asset, including L3881's
  sources 159 and 27, the full words, carries and affine source relation.
  Parameters R=0,1,2,17 check the lifted binary cylinders and inequality.
  The all-R conclusion is the separate written affine proof.
- Denominator persistence for exponents 1,...,6, positive numerators below
  200 prime to three, and both inverse letters: 1596 exact tests.
- Rational conductor depths 1,...,100, and 30 positive integer shadow
  pairs with two extra known parity bits. These retain each offset and
  calibrate L3882; the displayed conductor examples are exact inputs.

The minus-map and multiplier-five controls retain their bounded cycles
and distinguish the adjacency identity's sign and multiplier. A finite companion reaches
bank one while its original reaches242, without an H1 transfer.

The inputs are explicit finite words and integer witnesses, not empirical
evidence for an infinite orbit. Their values are checked from the map and
the full affine rows. The general L3880-L3882 statements are supported by
their proofs; no computational range is promoted to an infinite supplier
or an independent review tier.
