---
name: research/models_computation/certificate_validity_decidable_l91/doors/closure_one_liner
desc: |
  Walled door: decide family validity by the classical closure
  one-liner — intersect the family with the violating set and test
  emptiness. Impossible by the claim's own part (i): neither the
  valid-word language nor the violating set V_m is regular, so
  there is no regular object to intersect with. The wall is what
  makes part (ii)'s bespoke procedure necessary rather than
  convenient.
tags: []
sources: []
status: walled
created: 2026-07-23T17:20:00Z
updated: 2026-10-07T21:08:44Z
---

# research/models_computation/certificate_validity_decidable_l91/doors/closure_one_liner

[[research/models_computation/certificate_validity_decidable_l91/doors/_index|..]]

***

**Walled** (by the claim's own [_proof](../../../../../theory/models_computation/L91_certificate_validity_decidable/_proof.md),
part (i) — the walling brick is a theorem).

**The approach.** Family validity asks whether L accepts a
nonempty word of the violating set V_m = {p : m^{a_p} >= 2^{|p|}}
(the empty word satisfies the inequality but is excluded from
every validity quantifier). If V_m were regular, the answer would
be a one-liner from closure properties: build an automaton for V_m,
intersect with L, test emptiness — all standard, all effective.
Every textbook instinct reaches for this first.

**Why it is walled.** Part (i) proves V_m is not regular, and
neither is its complement: the parameter t(a) — the number of zeros
that must follow 1^a before the dip inequality holds — is unbounded
(exact Bernoulli growth), and words 1^a, 1^{a'} with
t(a) < t(a') are Nerode-inequivalent via the suffix 0^{t(a)}.
Infinitely many Nerode classes on either side: no DFA, no NFA, no
closure argument. The wall is load-bearing for the shape of part
(ii): decidability must come from the structure of the FAMILY
(short paths and cycle ratios of its own automaton), not from the
ambient language of valid words.

**What survives the wall.** Nothing here needs reopening: the wall
is a theorem about V_m itself, not about any particular decision
strategy. Any route that begins "represent the valid words as a
regular language" — at any alphabet re-encoding of the SAME words —
dies on the same Nerode classes. Escapes must change the object:
richer word representations (e.g. carrying counters) leave the
regular world entirely and land in the cycle-reduction territory
the claim already occupies.
