---
name: wall/sign_datum/L159_sign_datum_fragment_entailment/evidence/verify
desc: |
  Independent second verification route for L159: the campaign's
  shortcut-free LTE recompute (full-bigint valuations, no pow-mod
  on the verdict path, product-split identity, growth along
  N = 2^k), the Lemma 4 fence sweep on both strata and both signs
  with cut mutants and the per-sign least off-fence instances, and
  the sign-swap twin defeating the minus side at every B in the
  box. Shares no code with main.py; same law (deterministic,
  exact arithmetic, exit 0).
tags: []
sources: []
created: 2026-07-24T02:30:00Z
updated: 2026-07-24T02:30:00Z
---

# wall/sign_datum/L159_sign_datum_fragment_entailment/evidence/verify

[[wall/sign_datum/L159_sign_datum_fragment_entailment/evidence/_index|..]]

[[wall/sign_datum/L159_sign_datum_fragment_entailment/evidence/verify/main.py|main.py]]:
three attack surfaces in exact integer arithmetic: a shortcut-free
LTE recompute (v2(3^N +- 1) from the full bigint, no pow-mod on the
verdict path, product-split identity on every even N, growth along
N = 2^k, the mod-8 dichotomy recovered from direct values); the
Lemma 4 fence sweep proving the off-fence failure set exact on both
strata and both signs, with affine- and congruence-cut mutants each
rejected by an on-fence counterexample; and the sign-swap twin
closing the minus side at every B via N = 2^B, plus sigma-parity
forcing both signs. Exit 0 = the attack failed to refute.

***

`main.py` preserves the verification campaign's surviving attack
leg runnable, adopted under the anatomy's second-route provision:
the LTE legs are recomputed shortcut-free (3^N as a full bigint,
no modular shortcut anywhere on the verdict path) with the mod-8
dichotomy recovered from the direct values rather than proved
separately; the Lemma 4 fence sweep re-derives the off-fence
failure set on both strata and both signs, rejects the affine- and
congruence-cut mutants by explicit on-fence counterexamples, and
certifies the least off-fence instance per sign ((7, 0, +1) at
c = +1, (5, 0, -1) at c = -1) by scanning everything below it --
the minimality scan the main suite does not carry; and the
sign-swap twin closes the minus side at every B in the box via
N = 2^B. Run it exactly like a main evidence leg: `--quick`
(~0.03 s) or full (~0.05 s); exit 0 = green. It is a frozen
verification record: the per-commit battery runs the primary
`main.py` only, and this leg re-runs at the ceremonies that
touch the claim.
