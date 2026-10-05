---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/refill_supply_census
desc: |
  Closed (refuted): the finite-prefix genuine-versus-CRT refill diagnostic is
  impossible in principle — every CRT hop schedule is realized by a
  genuine positive integer on its whole finite prefix. The exhibit
  realizer (50,171 bits, 10,000 hops, every hop identity verified,
  W = 4-tame) shows LINEAR total refill on a genuine prefix, and a
  seed-dependent constant absorbs any finite trace. Reopens only as
  a refill law over one infinite divergent bounded-density
  bounded-depth orbit.
tags: []
sources: []
research_state: closed
review_status: unreviewed
created: 2026-07-29T22:15:27Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/refill_supply_census

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/refill_supply_census/evidence/_index|evidence/]]: The 10,000-hop deterministic CRT schedule, its 50,171-bit genuine
least realizer with all hop identities and parity decisions verified,
the linear refill totals (4, 42, 426, 4424 at h = 10, 100, 1000,
10000), and the record-only telescoping control (factor 2,212 gap).

***

**Status: dead.**

**The proposal.** Census the depth-refill stream `Φ_i = v2(m_i + 1)` and
its positive increments along hop schedules, expecting a measurable gap
between genuine orbits (refill scarce, logarithmic) and backward-CRT
constructions (refill free) — the "genuine-versus-CRT gap" as the
mechanism's measurable content.

**The obstruction (exact, not statistical).** A CRT word realizer IS a
genuine positive integer orbit on the entire finite prefix it realizes.
The exhibit: a deterministic 10,000-hop schedule whose least realizer has
50,171 bits; all 50,171 parity decisions and all 10,000 hop identities
hold on the genuine orbit of that integer, every prefix is `W = 4`-tame,
and total positive refill is LINEAR — `4, 42, 426, 4424` at
`h = 10, 100, 1000, 10000` (0.4424 digits per hop at the endpoint,
against the proposed logarithmic profile). Record-only refill telescopes
(max `Φ = 3`, record total exactly 2, a factor-2,212 gap to the total),
so the control distinguishing the two counting conventions fires. Hence
NO finite-prefix census can carry the diagnostic: finite genuine data and
finite CRT data are the same data, and a seed-dependent additive constant
absorbs any single finite trace.

**What survives elsewhere.** The obstruction does not touch a refill law
quantified over ONE INFINITE orbit satisfying divergence + bounded
odd-density + bounded-depth returns — that remains theorem work for the DIV face's
per-block funding approach (kill_w_welded_bar), and the record-only
telescoping identity is the structural note worth carrying there. Any future finite-prefix
"genuine versus CRT" census proposal at this seam re-walks exactly this
stone and dies here.
