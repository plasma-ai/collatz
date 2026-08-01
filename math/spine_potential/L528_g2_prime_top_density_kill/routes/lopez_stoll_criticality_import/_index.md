---
name: spine_potential/L528_g2_prime_top_density_kill/routes/lopez_stoll_criticality_import
desc: |
  Audit-then-import route on an unpublished external claim:
  Lopez-Stoll (arXiv 2101.12747, 2021, no journal ref) Theorem 1
  states a divergent trajectory of any zeta in Q_odd has ones-ratio
  limit EXACTLY ln2/ln3. Infinite depth-{2,3} words have ones-ratio
  in [2/3, 3/4] > log_3(2) and their realizers grow per block — if
  Theorem 1 stands, no rational realizer of any such germ exists:
  the immune-stratum family dies at once. The audit of the Sturmian
  proof IS the route; no import before it survives.
tags: []
sources: []
status: open
created: 2026-08-01T06:58:00Z
updated: 2026-08-01T06:37:47Z
---

# spine_potential/L528_g2_prime_top_density_kill/routes/lopez_stoll_criticality_import

[[spine_potential/L528_g2_prime_top_density_kill/routes/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/routes/lopez_stoll_criticality_import/evidence/_index|evidence/]]: Exact grounding suite for the criticality-import route:
ground_checks.py — six exact-integer legs including the steering
family with its (110)^J parity words and least representatives
12*8^J - 5 (check B), the criticality inequality 2/3 > log_3(2)
via 9 > 8 (check C), the Terras bijection at j = 6 (check D), the
band-criticality identity 1/(1+log2(3/2)) = log_3(2) (check E),
and the exhaustive Rozier Lemma 2.4 replication j <= 14 (check F).
Exit 0 at adoption.

***

An audit-then-import route: the strongest published-adjacent statement
the prior-art reading surfaced, whose soundness would collapse the
hardest named residual — and whose failure point would map where the
criticality route dies. Tier-0 lead language throughout; the external
claim is carried strictly at manuscript standing.

## The external claim and its chain

The ones-ratio constraint chain on divergent orbits, at three
strengths (h = ones among the first ℓ parity letters):

1. **Published, survey-level.** Lagarias 1985 (Amer. Math. Monthly
   92, relation (2.31)): a divergent INTEGER trajectory satisfies
   `lim inf h/ℓ ≥ log₃2`.
2. **Published, journal.** Monks–Yazinski, Discrete Math. 275 (2004),
   Theorem 2.7(b): the same lower bound for every divergent
   `x ∈ Q_odd`; Theorem 2.7(a) brackets the eventually-cyclic case by
   `ln2/(ln3 + 1/m) ≤ lim h/ℓ ≤ ln2/(ln3 + 1/M)` (m, M the extreme
   cycle elements).
3. **UNPUBLISHED manuscript.** López–Stoll, "The 3x+1 Periodicity
   Conjecture in R" (arXiv 2101.12747, v1 January 2021, no revisions,
   no journal reference as of this reading), Theorem 1: if the
   trajectory of `ζ ∈ Q_odd` is divergent then `lim h/ℓ` EXISTS and
   EQUALS `ln2/ln3`. The proof (§6, via Lemmas 18–26) runs through
   the conjugacy map `Φ` evaluated over Sturmian words in R — the
   same authors' published Integers 9 (2009) machinery.

## Why the strong form kills the immune stratum

Exact arithmetic, inline: a depth-2 block has parity word `(1,1,0)`
and block map `z ↦ (9z+5)/8`; a depth-3 block has parity word
`(1,1,1,0)` and block map `z ↦ (27z+19)/16`. So any orbit realizing an
infinite depth-{2,3} word has parity ones-ratio forever in
`[2/3, 3/4]` and grows by a factor `≥ 9/8` per block — a realizer of
an infinite germ is automatically a divergent orbit with
`lim inf h/ℓ ≥ 2/3 > log₃2` (exactly: `9 > 8`). Theorem 1, if sound,
forces every divergent rational orbit to the EXACT critical ratio
`log₃2 < 2/3` — contradiction. Hence NO `ζ ∈ Q_odd` (integers
included) realizes any infinite depth-{2,3} germ: the full binary P5
family dies germ-wise, at whatever standing the audited theorem
earns. This subsumes the single-germ kill of
[[spine_potential/L528_g2_prime_top_density_kill/routes/tm_code_seed_transcendence/_index|tm_code_seed_transcendence]]
(W_TM is one inhabitant) and discharges the gap object of
[[spine_potential/L528_g2_prime_top_density_kill/routes/fifth_wall_kick_forcing/_index|fifth_wall_kick_forcing]]
on this family — which is precisely why suspicion is the correct
prior: a sound proof of this strength has sat unpublished and
apparently uncited for five years. Refutation-first is the required
posture.

## Posed sub-problem (the route IS the audit)

Fresh-context adversarial audit of López–Stoll Theorem 1, Lemmas
18–26 (the §6 chain), refutation-first. The named audit surfaces, in
suspicion order: (a) the upper-bound arm (`lim sup h/ℓ ≤ log₃2` for
divergent rational orbits) — the lower arm is the standard Lemma 19
convergence argument and matches the published chain, so any gap
likely lives where equality is forced; (b) Lemma 23 (existence of
`Φ_R(v)` for `lim h/ℓ > log₃2`) and Lemma 26 (accumulation points of
the orbit of `Φ_R(v)`) — whether "accumulation points" delivers
`∉ Q_odd` at the claimed generality; (c) the R-to-2-adic transport
steps (15)/(16). Fork, both arms priced: the proof SURVIVES → import
lands the P5-family kill at candidate standing (a breakthrough-grade
event for this ladder, subject to the wall pricing below); the proof
BREAKS → the located gap is a reusable death-map for every
Sturmian/criticality-shaped attack on the stratum, filed as the
obstruction.

**First probe.** Re-derive Lemma 19's lower-bound half exactly (cheap,
standard) and extract the manuscript's exact statement chain for
Lemmas 18–26 into a typed obligations list — the checklist the audit
consumes. The manuscript is public (arXiv 2101.12747); the corpus
library holds the adjacent published pieces (Bernstein–Lagarias 1996
conjugacy; the Monks–Yazinski statement is quoted with its theorem
number above).

## Wall pricing, sign-site, battery

Divergence-only and rational-scoped: twin-safe by scope (says nothing
about cycles). The ghost (L34, tier 1) does not inhabit this claim's
domain — the statement consumes the genuine map's arithmetic through
`Φ`'s series, where the `+1` enters as the sign-site (each parity-1
step contributes the `+1` that `Φ`'s summands carry; the
constant-stride ghost has no `Q_odd` seed coordinate) — but the audit
must confirm the proof actually consumes that input rather than only
Ax1–Ax3-style counting. No almost-all/all gap: the claim is
all-quantifier over `Q_odd`. Completion pair: Z₂ parity stream vs the
R-evaluated conjugacy series (the manuscript's own two completions).
An import that survives audit still lands as an external candidate
carrier — tiers are earned by this tree's own verification chain,
never assumed from a manuscript.
