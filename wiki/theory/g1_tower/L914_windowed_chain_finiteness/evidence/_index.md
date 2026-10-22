---
name: theory/g1_tower/L914_windowed_chain_finiteness/evidence
desc: |
  Exact finite checks of the windowed chain equation on anchor pairs with
  up to four even steps, complete boxes of the margin condition with
  pinned solution lists replayed on actual orbits, and the two-hop margin
  algebra of clause (d) and the general-window margin of clause (e),
  with mutations. Evertse's theorem is not tested.
tags: []
sources: []
created: 2026-10-21T01:26:05Z
updated: 2026-10-21T01:26:05Z
---

# theory/g1_tower/L914_windowed_chain_finiteness/evidence

[[theory/g1_tower/L914_windowed_chain_finiteness/_index|..]]

[[theory/g1_tower/L914_windowed_chain_finiteness/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python wiki/theory/g1_tower/L914_windowed_chain_finiteness/evidence/main.py`.
The default run takes about a second; `--quick` lowers the seed bound of
leg 1 from 3000 to 600 and keeps legs 2-4 unchanged. The driver
writes no files, and every failure gives a nonzero exit, including under
`python -O`.

Leg 1 recomputes, from the parity word alone, every anchor pair with at
most four even steps in its window on the orbits of all seeds below the
bound, through their first 1. Each pair must satisfy the identity of (a),
have coordinate gcd 1 and a single positive coordinate equal to the sum
of the others' absolute values, carry its whole prime-to-6 content in the
two banks, and give back its window word from the unit terms. All four
even-step counts occur. Pairs from seeds below 200 also get an exhaustive
search for a vanishing proper subsum.

Leg 2 searches two boxes of the margin condition completely, at
`eta = 1/3`: one-even-step windows with both depths at most 200, and
windows `0 1^o 0` with `d`, `o` and `d'` at most 60. The condition forces
the source bank below `2^P`, so the least residue is the only candidate
for each depth tuple. The solutions are pinned as five depth pairs and
thirteen depth triples, and each is replayed on the shortcut orbit of
`2^d m - 1`. Counts at `eta = 1/9` are reported only, using the
one-even-step box of depth bound 200 and a two-even-step box of bound 40.

Leg 3 checks the certificate `2^4 < 3^3` and the margin inequality (4) of
the proof at the extreme depths allowed for each `d_(k-2) <= 400`. On the
orbits of seeds below 3000, every gap-one triple meeting the hypotheses of
(d) satisfies
`m_(k-2)^9 m_k <= 2^(8P)`; the number with pd sources is reported
separately. Dropping
the depth inequalities breaks the conclusion on the retained triple of
seed 2217 at time 0 (depths 1, 7 and 3, banks 1109 and 1777), and asking
for `eta = 1/2` breaks it on some hypothesis triple.

Leg 4 checks every canonical triple on the orbits of seeds below 600
whose first source is pd, whose final passage is canonical and whose
merged window has at most four even steps. All 3317 qualifying triples
must satisfy the explicit margin `eta_E=1/(5(E+1)2^E)` and the
inequalities supplying it. Named controls include a non-pd middle
anchor (seed 27, times 23, 30, 33), a nonconsecutive triple (seed 25,
times 0, 2, 9), and mixed windows (seed 7, times 0, 4, 7). The stronger
margin `eta=1/2` fails at seed 17, times 0, 2, 5. Whole-future pd status
is determined by the suffix through the first 1: all subsequent cycle
scores are smaller.

These checks support the finite algebra. The proof and its disclosed
Evertse premise carry the infinite conclusions.
