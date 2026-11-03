---
name: theory/spine_potential/L606_halving_realizer_correctness
desc: |
  L606 (the halving realizer): the five-state division-by-two relation
  on the base-3/2 tape is correct on ALL of L_{3/2} — externally
  restricting both tapes to canonical words, its graph is exactly
  {(⟨2n⟩, ⟨n⟩) : n >= 0} — and the restricted halving function is
  strictly right-sequential: a total 9-state deterministic
  transduction with no final-output function and output delay exactly
  2, optimal. Five and nine states are realization counts, not
  minimality claims. Map: T.
tags: []
sources: []
id: L606
statement: |
  On the base-3/2 tape (canonical AFS words, least-significant digit
  first), the five-state rational relation filed on the
  afs_tape_dichotomy route (transition table with carry closure
  {0,1,2}), with BOTH tapes externally restricted to canonical
  L_{3/2} words, has graph exactly `{(⟨2n⟩, ⟨n⟩) : n >= 0}` — it
  computes division by two on ALL of L_{3/2}. The correctness is
  carried by the one-step doubling invariant `N' = 2N + c` with exact
  carry closure `{0,1,2}`, the transition-level inversion congruence
  `2b − c ≡ a (mod 3)`, the accepting-split value telescope
  `[in] = 2[out]`, and uniqueness of the accepting output split; the
  terminal carry satisfies `c_m in {1,2}` and the input/output length
  offset EQUALS `len ⟨c_m⟩ in {1,2}`. Moreover the restricted halving
  function is strictly right-sequential: it is realized by a total
  9-state deterministic right-sequential transducer with NO
  final-output function, with output delay exactly 2, and no
  realization has delay less than 2. Five and nine states are
  realization counts, not minimality claims; the canonical-language
  restrictions remain external to the finite machine. [map: T]
status: proved
tier: 0
lean: Collatz.L606.claim
depends_on: []
created: 2026-08-01T00:01:49Z
updated: 2026-10-07T20:22:45Z
---

# theory/spine_potential/L606_halving_realizer_correctness

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L606_halving_realizer_correctness/derivation/_index|derivation/]]: Candidate all-of-L_{3/2} correctness for the five-state
division-by-two relation and a delay-optimal strict
right-sequential realization: the raw relation's graph on canonical
tapes is exactly {(<2n>, <n>)}, carried by the invariant
N' = 2N + c and its accepting-split telescope [in] = 2[out]; the
restricted function is a total 9-state sequential transduction, no
final-output function, delay 2. Canonical-language restrictions
remain external; five and nine states are realization counts.

***

## Significance

The correctness lemma is the load-bearing floor of the AFS transducer
program on [[theory/spine_potential/L527_g1_tower_kill/_index|L527]]'s
`afs_tape_dichotomy` route: it promotes the route's filed probe-level
transducer evidence to a proved-candidate statement that the ÷2 edit on
the base-3/2 tape is a FINITE machine's job on all of `L_{3/2}`, and
strict right-sequentiality (no final-output function, delay exactly 2)
makes every downstream carry-coordinate statement well-posed. Everything
the carry-sustainability restatement
([[theory/spine_potential/L607_transducer_carry_sustainability/_index|L607]])
consumes from the machine side rides on this claim.

## Where the work lives

The full candidate derivation (A1–A3, B1–B4, C1–C5) and the evidence
battery live in this claim's
[[theory/spine_potential/L606_halving_realizer_correctness/derivation/_index|derivation package]].
This card is the claim of record for exactly that package.

## How to verify

Four independent drivers with sixteen armed mutation controls in all
(four, eight, three and one, in the order below), under
`derivation/evidence/` (in-repo paths, run from the repository root;
each prints named content predicates and exits nonzero on any
failure):

```
python3 wiki/theory/spine_potential/L606_halving_realizer_correctness/derivation/evidence/main.py --out-dir /tmp/l606-main
python3 wiki/theory/spine_potential/L606_halving_realizer_correctness/derivation/evidence/util/strict_sequential_audit.py --out-dir /tmp/l606-seq
python3 wiki/theory/spine_potential/L606_halving_realizer_correctness/derivation/evidence/util/tape_dynamics.py --out-dir /tmp/l606-tape
python3 wiki/theory/spine_potential/L606_halving_realizer_correctness/derivation/evidence/util/resolve_recheck.py
```

Content checks include P0–P7 (exhaustive round trips, banded mantissas,
orbit replay), V1–V6 (sequentiality), W1–W2 (tape dynamics), R1–R6
(third implementation, exhaustive to 250000); the mutation controls
rebuild the machine and fail their named predicates (dropped invariant,
broken inversion, planted transition, removed delay).

## Current standing

Tier 0, author-recorded: candidate proofs throughout, machine-verified
with mutation controls, recorded by the authoring chain after its own
adversarial audit. Independent verification beyond tier 0 belongs to
the verify channel; nothing here asserts it. The declaration named in
the `lean:` field, `Collatz.L606.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
tier stays 0 as recorded.

## Roadmap

- [x] All-of-L_{3/2} correctness (graph exactly `{(⟨2n⟩, ⟨n⟩)}`)
- [x] Strict right-sequentiality, 9 states, no final-output function
- [x] Delay exactly 2 and optimal; length offset `= len ⟨c_m⟩ in {1,2}`
- [ ] Independent fresh-context adversarial verification (tier 1 gate)

**Next**

1. Survive the verify channel (tier 1) so
   [[theory/spine_potential/L607_transducer_carry_sustainability/_index|L607]]
   and the route's (G3) instruments consume a verified machine floor.
