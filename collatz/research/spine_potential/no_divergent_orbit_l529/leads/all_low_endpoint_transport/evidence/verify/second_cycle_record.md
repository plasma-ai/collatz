---
name: research/spine_potential/no_divergent_orbit_l529/leads/all_low_endpoint_transport/evidence/verify/second_cycle_record
title: Second independent verification record
desc: |
  Non-author adversarial disposition for the ALET lead package at pin
  009a3af4 -- refuted-as-stated on Lemma 2's canonical-mantissa
  identification by the exact witness d=(1,2), g=(1), N=1, with
  Theorem 1, the residue/endpoint identities, Theorems 3-4,
  Corollary 5, and Theorem D surviving by name. The exact certificate
  and a disjoint seed-first/matrix reproduction are kept beside the
  record. Card repair owed to the lead's author; no tier
  asserted.
tags: []
sources: []
created: 2026-08-05T00:00:00Z
updated: 2026-09-05T00:54:50Z
---

# Second independent verification record

[[research/spine_potential/no_divergent_orbit_l529/leads/all_low_endpoint_transport/evidence/verify/_index|..]]

***

An isolated fresh-context non-author pass (the batch second-cycle
verifier, its Subject A section) audited the lead package at pin
`009a3af42b189bd38eb6cf0a99a102c5c69b9313` and returned
**refuted-as-stated** on the package. The displayed tape-residue and
endpoint identities survive; what fails is Lemma 2's explicit
identification of the canonical transported value with the seed's `N`-th
anchor mantissa — the card's "i.e. `a^a_N` is that seed's mantissa at the
`N`-th anchor" sentence and the proof step that silently replaces
"realizes this finite one-prefix" by "realizes the exact anchor word
through stage `N`". This is a verdict on the tier-0 lead package, not a
refutation or proof of L529.

## The exact counterexample

The valid one-hop anchor word `d = (1,2)`, `g = (1)`, `N = 1` has
stage-one coordinates `P^a_1 = 3`, `Q^a_1 = 8`, `C^a_1 = 1`,
`r̄_1 = [−3^{−1}]_8 = 5`, `a^a_1 = (3·5+1)/8 = 2`. The canonical seed
asserted by Lemma 2 is `2r̄_1 − 1 = 9`, whose shortcut orbit begins
`9, 14, 7, 11, 17, 26`: it realizes the finite parity prefix
`1011 = 1^1 0^1 1^2` and the displayed identity
`x_4 + 1 = 18 = 3^2·2` is true — but `v_2(x_2 + 1) = 3`, not the declared
terminal depth `2`; `a^a_1 = 2` is even; and `x_4 = 17` is odd, not the
block exit. The tuple is not a spurious formal word: the same cylinder's
next representative `m_0 = 13` (seed `25`, orbit `25, 38, 19, 29, 44, 22`)
realizes the exact word with initial depth 1, gap 1, next depth 2, and odd
mantissa `(19+1)/4 = 5`. A genuine anchor word exists in the cylinder, but
its least representative need not preserve exact terminal depth.

The defect is the **missing eighteenth semantic site**: terminal
transported oddness/exact final depth has no evidence check. Every one of
the author evidence's 17 report sites was made to fail first under a
content mutation (all have teeth); the false mantissa clause alone has no
leg, and the evidence page's claim that its Leg 2 checks the mantissa
display is refuted with it. The flaw is systematic, not marginal: the
disjoint reproduction counts 22,888 even terminal transported values in
the author's own bounded inventory, smallest exactly the witness above,
with generated boundary cases reaching multiplicative order 4,374 and gap
13,122 beyond the author's census bounds.

## Survived by name

Theorem 1 (the all-low endpoint bound, with canonical form, closed
residue, `3 ∤ C_N`, and tightness at all-ones), the finite tape-residue
identity and the displayed endpoint identity of Lemma 2, Theorem 3's
ceiling `a^a_N ≤ P^a_N`, Theorem 4's boundary implication (re-derived from
the finite prefix and equality alone, without the false oddness
assertion), Corollary 5's stated re-scoping, and Theorem D's digit
formula. The author census counts (54,486 stage-cases; 4,974 boundary;
12,108 divisible; 7,134 non-boundary divisible) and smallest witnesses
reproduced exactly. Load-bearing dependencies passed at their live tiers:
L260(T1), L582(i)-(ii), L577(D); the package's use of L601 is
definition-only and admissible.

## Certificates (kept beside this record)

Both legs are exact-integer, import no author or first-verifier module,
and run from the repository root; exit 0 = green:

```sh
python3 collatz/research/spine_potential/no_divergent_orbit_l529/leads/all_low_endpoint_transport/evidence/verify/anchor_mantissa_counterexample.py
python3 collatz/research/spine_potential/no_divergent_orbit_l529/leads/all_low_endpoint_transport/evidence/verify/repro_disjoint.py --max-seed-bits 17
! python3 collatz/research/spine_potential/no_divergent_orbit_l529/leads/all_low_endpoint_transport/evidence/verify/repro_disjoint.py --max-seed-bits 8 --mutate-drop-letter
! python3 collatz/research/spine_potential/no_divergent_orbit_l529/leads/all_low_endpoint_transport/evidence/verify/repro_disjoint.py --max-seed-bits 8 --mutate-anchor-carry-sign
```

`anchor_mantissa_counterexample.py` is the refutation certificate
(expected terminal line `ALET_REFUTATION_CERTIFICATE_PASS …`): it fails
nonzero if any coordinate or orbit equality is lost, if the canonical
terminal value becomes odd, if seed 9 really has depth 2, or if seed 25
ceases to realize the exact word. `repro_disjoint.py` is the structurally
disjoint reproduction (expected terminal line `ALET_SECOND_REPRO_PASS`):
it enumerates seed residues and observes their words directly (no lift
selection) and composes generic exact 2×2 affine matrices, solving their
congruences (no bespoke anchor-state recurrence) — a seed-first/matrix
family absent from both the author legs and the first-cycle leg. Each
mutation command must exit nonzero at its named check.

## Relation to the first-cycle record

The record beside this one carries the earlier pass's candidate verdict
(refutation-failed at its own pin). That pass's frozen anchor checker
accepts the refuting tuple — `check_anchor_tuple((1, 2), (1,)) =
(0, 0, 0, None)` — because, like the author leg, it stops at the final
listed one-prefix and never tests the next parity, exact final depth, or
oddness of the alleged mantissa. This second cycle attacked precisely a
family absent from the first record; the first-cycle legs remain frozen
records beside it.

## Standing (no tier asserted)

The repair shape is recorded as the verifier filed it and is owed to the
lead's author, not executed here: retain the finite residue and
endpoint identities but delete the canonical-mantissa/whole-anchor
identification; or lift one further dyadic bit, require the next tape
letter to be zero (equivalently the terminal quotient odd), and choose the
corresponding representative rather than automatically the least one. The
lead's card still asserts the refuted Lemma-2 identification until that
repair lands. ALET remains a tier-0 lead on the live ledger.
