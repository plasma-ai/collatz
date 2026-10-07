---
name: research/models_computation/fixed_level_obstruction_l21/doors/survivor_density
desc: |
  Dormant door: an in-corpus, quantified account of survivor
  density — the fraction N3(k)/2^k of never-dipped classes tends to
  0 (classical, Terras 1976, cited on the claim page as context and
  deliberately not re-derived). L498 proves it in-corpus at an
  explicit geometric rate, N3(k)/2^k < (966/1000)^k; opening the
  door means only a self-contained ballot-refinement proof, for
  which the exact counts to k = 40 are the calibration data.
tags: []
sources: []
status: dormant
created: 2026-07-23T16:45:00Z
updated: 2026-10-07T21:10:00Z
---

# research/models_computation/fixed_level_obstruction_l21/doors/survivor_density

[[research/models_computation/fixed_level_obstruction_l21/doors/_index|..]]

***

**Dormant** (the density decay lives in sibling claims — see below;
no derivation on this door's own ballot-refinement terms exists,
and the claim deliberately does not assert the density statement).

**What the door wants.** The claim proves the never-dipped classes
are nonempty at every level and counts them exactly to k = 40; the
complementary fact — that their fraction N3(k)/2^k tends to 0, so
almost every class dips eventually — is classical (Terras 1976)
and is cited on the claim page as context only. An in-corpus proof
(L498 supplies one, below) upgrades the fixed-level obstruction
picture from "nonempty at every level" to a quantified thinning
statement: never-dipped classes persist forever but occupy a
vanishing fraction, with an explicit rate.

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

**What a sibling cluster pins.** The quantified thinning this
door wants exists in-corpus at the growth level:
[[theory/models_computation/L498_m3_survival_upper_bound/_index|L498's
all-k bound N3(k)^65 <= R^k states the density decay outright --
N3(k)/2^k <= (r3/2)^k < (966/1000)^k, geometric with an exact
rational ratio bound]], and
[[theory/models_computation/L497_m3_survival_growth_floor/_index|L497's
all-k floor pins the survival growth into the window from 19/10 up
to r3]], confining the fraction's k-th root asymptotically to the
band from 19/20 to r3/2 (no limit existence is claimed on either
row of that pair). What remains this door's own is the
self-contained ballot-refinement proof shape sketched above, if a
consumer wants it on this page's terms.

**Why it stays dormant.** No current claim in this cluster needs
the density statement: the obstruction (this page) is an existence
result, and the sigma/chi audit
([[theory/models_computation/L22_sigma_chi_agreement/_index|L22]])
quantifies over first-dip classes directly. The door opens when a
consumer appears — a certificate-family design that needs to know
how fast the uncovered set thins.
