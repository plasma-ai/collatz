---
name: models_computation/L21_fixed_level_obstruction/doors/survivor_density
desc: |
  Dormant door: an in-corpus, quantified account of survivor
  density — the fraction N3(k)/2^k of never-dipped classes tends to
  0 (classical, Terras 1976, cited on the claim page as context and
  deliberately not re-derived). Opening it means a self-contained
  proof with an explicit rate, for which the exact counts to k = 40
  are the calibration data.
tags: []
sources: []
status: dormant
created: 2026-07-23T16:45:00Z
updated: 2026-07-23T16:45:00Z
---

# models_computation/L21_fixed_level_obstruction/doors/survivor_density

[[models_computation/L21_fixed_level_obstruction/doors/_index|..]]

***

**Dormant** (no in-corpus derivation exists; the claim
deliberately does not assert the density statement).

**What the door wants.** The claim proves the never-dipped classes
are nonempty at every level and counts them exactly to k = 40; the
complementary fact — that their fraction N3(k)/2^k tends to 0, so
almost every class dips eventually — is classical (Terras 1976)
and is cited on the claim page as context only. An in-corpus proof
would upgrade the fixed-level obstruction picture from "nonempty at
every level" to a quantified thinning statement: never-dipped
classes persist forever but occupy a vanishing fraction, with an
explicit rate.

**Shape of an opening.** The survivor condition 3^{a_j} > 2^j for
all j <= k confines the ones-count a_k to a_k > k log3 2, so
survivors sit in the upper large-deviation tail of the binomial
word count; a proof needs the survival condition at ALL prefixes,
not just the endpoint (a ballot-problem or cycle-lemma refinement
of the tail bound). The exact counts here are the calibration data
for any candidate rate: the fraction runs 0.02606201 (truncated) at
k = 20 down to 0.00582334 at k = 40, and a proposed bound
2^{-c k + o(k)} must be consistent with that slow decay (the decay
in range is far slower than any fixed exponential with large c —
fitting c is part of the door's work, not this page's claim).

**Why it stays dormant.** No current claim in this cluster needs
the density statement: the obstruction (this page) is an existence
result, and the sigma/chi audit
([[models_computation/L22_sigma_chi_agreement/_index|L22]])
quantifies over first-dip classes directly. The door opens when a
consumer appears — a certificate-family design that needs to know
how fast the uncovered set thins.
