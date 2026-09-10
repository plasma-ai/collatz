---
name: theory/spine_potential/L606_halving_realizer_correctness/derivation
desc: |
  Candidate all-of-L_{3/2} correctness for the five-state
  division-by-two relation and a delay-optimal strict
  right-sequential realization: the raw relation's graph on canonical
  tapes is exactly {(<2n>, <n>)}, carried by the invariant
  N' = 2N + c and its accepting-split telescope [in] = 2[out]; the
  restricted function is a total 9-state sequential transduction, no
  final-output function, delay 2. Canonical-language restrictions
  remain external; five and nine states are realization counts.
tags: []
sources: []
status: open
created: 2026-07-31T17:30:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/spine_potential/L606_halving_realizer_correctness/derivation

[[theory/spine_potential/L606_halving_realizer_correctness/_index|..]]

[[theory/spine_potential/L606_halving_realizer_correctness/derivation/derivation|derivation]]: The self-contained candidate proofs behind the halving realizer:
doubling on every canonical word via the carry invariant
N' = 2N + c (A1-A3); inversion, the accepting-split telescope
[in] = 2[out], split uniqueness, odd-input exclusion (B1-B4);
length offset, right-subsequential extension, the strict 9-state
no-final-function machine, delay-2 optimality, split window
(C1-C5). Author-recorded candidate proofs throughout;
canonical-language restrictions stay external to the machine.

[[theory/spine_potential/L606_halving_realizer_correctness/derivation/evidence/_index|evidence/]]: Four independent implementations behind the halving realizer:
main.py rebuilds both transition tables from the arithmetic law,
byte-compares the filed presentation, and checks predicates P0-P7;
the util legs audit the strict 9-state sequential machine against
the tables as printed in derivation.md, replay schedule-driven
composite tape dynamics on words alone, and re-verify the raw
relation from the printed definitions with splits enumerated at
every position. Exact arithmetic throughout.

***

**Status: open. Tier 0 — candidate proof awaiting independent
adversarial audit. The claim of record for this package is
[[theory/spine_potential/L606_halving_realizer_correctness/_index|L606]]; this
lead remains the derivation home.**

For LSD-first canonical base-3/2 words, let `R` be the explicit raw
five-state inverse of the doubling carry machine (three carries
`{0,1,2}`, one terminal auxiliary state, one accept state; the machine
filed on the
[[research/spine_potential/g1_tower_kill_l527/routes/afs_tape_dichotomy/_index|afs_tape_dichotomy]]
route). The staged candidate theorem is

```
R ∩ (L_{3/2} × L_{3/2}) = {(⟨2n⟩, ⟨n⟩) : n >= 0} .
```

The doubling invariant is `N'_k = 2N_k + c_k`; the terminal input
suffix at an accepting split with carry `c_k` is exactly `⟨c_k⟩`, and
telescoping the invariant against that accept condition makes every
accepting split satisfy `[input] = 2[output]` — the integrality check
in machine form. The restricted halving function is right-sequential in
the strict sense: it is the restriction of a **total 9-state
deterministic sequential transduction with no final-output function**
(LSD-first; `derivation.md`, C3), and its output delay is 2, which is
optimal (C4). A two-symbol-buffer *sub*sequential realization with an
explicit final function also exists (C2) and is the weaker statement.
For `n > 0` the input/output length offset **equals**
`len ⟨c_m⟩ ∈ {1,2}`, where `c_m` is the doubling run's terminal carry;
both values are attained.

This is a five-state (and, for the strict machine, nine-state)
**realization count**, not a minimality result. Both canonical-language
restrictions (including output trimmedness) are external: because
`L_{3/2}` is not context-free (AFS), the finite transducer is not
claimed to decide membership in it. The raw odd input `⟨1⟩ = (2)`, for
example, accepts the word `(1)` of value `1/2`, which is excluded only
upon intersecting the output tape with `L_{3/2}`.

## Lens record

- **Completion pair:** the LSD carry is the finite-completion end; tape
  length is the archimedean scale. The exact terminal carry and the
  length offset connect them.
- **Transfer identity / carrier:** this lead carries `N'_k = 2N_k +
  c_k` and its telescoped accepting-split identity
  `[input] = 2[output]`.
- **Sign-site:** the lemma is pure numeration arithmetic. In the
  intended Collatz composition, `+1` enters as the forced digit 1
  written at the LSD end at each odd node (`[1·w] = 1/2 + r[w]`, the
  recorded EVG25 Cor. 3.2 convention, carded at
  [[library/eliahou_verger_gaugry_2025_cras/corollary_8|Corollary 8 of the version of record]]
  -- statement checked against the print, proof not verified; the label
  Cor. 3.2 is the arXiv version's, which the version of record renumbers
  to Corollary 8); the subsequent even transition
  feeds it into the carry recurrence. Omitting that write is
  sign-blind.
- **Non-positional input:** the input is identified, not nominal. The
  composite tape dynamics is a finite transduction *given the parity
  schedule*; reading the schedule off the tape instead would mean
  deciding, for `w ∈ L`, whether `[w]` is even — by the theorem above
  exactly an `L`-membership test on the halved word, a test the finite
  machine does not perform (`L_{3/2}` not being context-free, AFS). The
  accept/terminal condition is where that realized-orbit integrality is
  consumed. In H1's TENDING form the `1^d` schedule is printed, so a
  schedule-driven pose needs no oracle; a pose that silently reads
  parity off the tape has smuggled one in.
- **Ghost verdict:** the machine sees stateful whole-tape construction
  and is therefore ghost-opaque, but this correctness lemma alone does
  not kill the ghost or prove divergence impossible.

## Proof and evidence

The labeled candidate proofs are on the derivation page above: A1–C5
(correctness A1–B4, offset and subsequential extension C1–C2, strict
sequentiality C3, delay optimality C4, the two-letter split window
C5).

`evidence/main.py` rebuilds the nine doubling and nine halving
transitions from the arithmetic law, byte-compares the full filed
presentation against that rebuild (terminal rows included, with the
terminal words computed and traced under P4), and checks named
predicates P0–P7 using exact arithmetic. Its full mode checks
`0..50000` exhaustively, 200 banded mantissas, the 345 filed even orbit
positions, all odd inputs through 50000, and four subprocess-isolated
exit-determining mutations (covering P1, P4, P5; P2/P3/P6/P7 have no
armed mutation in this leg — the util legs below close the analogous
gaps).

`evidence/util/strict_sequential_audit.py` re-derives both transition
tables from the law, compares them against the tables *as printed* in
`derivation.md`, and checks V1–V6 (including C3's 9-state sequential
machine) exhaustively for `n <= 200000` and all odd `N' <= 200001`,
plus 1829 structured and large integers up to 1024 bits and 400
shortcut-orbit positions of each of 27, 703, 26623, `2^300 + 27`,
`2^500 + 703`; eight mutation legs each flip a named predicate.
`evidence/util/tape_dynamics.py` checks the LSD-end write-1 odd-step
law for all odd `n <= 200000` and replays 7343 schedule-driven
composite steps on the tape alone (three armed mutations).
`evidence/util/resolve_recheck.py` is a third independent
implementation (fresh code, definitions only, exact integer
arithmetic): exhaustive `n <= 250000` plus structured/large samples to
1024 bits, raw splits enumerated at every position by definition, strict
L-membership, offset, window, and strict-machine checks, with an armed
self-mutation. Computation supports but does not replace the quantified
proofs.

## Novelty and attribution

The doubling direction is an instance of the
Akiyama–Frougny–Sakarovitch addition/digit-set-conversion carry pattern
(Israel J. Math. 168 (2008); carded at
[[library/akiyama_frougny_sakarovitch_2008/_index|AFS (2008)]]: Proposition
13 with Figure 4 (a) for addition by digit-set conversion; Section 3.2.3
for the odometer). The route's survey records no printed
edit characterization of division by two on `L_{3/2}`; Frougny–Klouda
(RAIRO-TIA 46 (2012)) treats conversions between sibling rational
systems, and the capped-withholding determinization technique is
standard transducer theory (AFS print the odometer's sequentiality — as
a prose construction in §3.2.3 with Figure 3, not a numbered statement).
Subject to independent literature audit (no cited text is held in
`library/_index.md/` — a clause now stale for AFS, whose print is on the
card above; Frougny–Klouda remains unheld), the new package here is the
inverse terminal
relation, uniqueness of the accepting split, odd-input exclusion after
external restriction, the exact offset `len ⟨c_m⟩`, and the
delay-optimal 9-state strict right-sequential realization. No stronger
novelty claim is made.
