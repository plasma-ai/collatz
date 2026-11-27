---
name: theory/spine_potential/L609_lifetime_occupancy_density
desc: |
  L609 (lifetime occupancy density): every divergent positive
  shortcut orbit has geometrically sparse class occupancy
  (`V_k < s_k lambda^k`, `lambda = 199/200`, `k >= 4078`), lifetime
  occupation below `V` in `O(V^(1-eta))` with explicit `eta > 1/81`
  (never quoted without the additive `n_4078`), superlinear running
  maximum (`liminf log X_T/log T >= gamma > 81/80`), and lifetime
  image below `V` of relative density `O(V^(-1/81))`. All
  divergence-conditioned; H1 consumed nowhere. Map: T.
tags: []
sources: []
id: L609
statement: |
  Let `(x_t)` be a DIVERGENT positive shortcut orbit, `ell`, `n_k`,
  `s_k`, `V_k` as in L608, `r = 3/2`, `lambda = 199/200`,
  `q = r lambda = 597/400`, `gamma = log r / log q`. Then, exactly
  as recorded on
  the working lead (sections N24, N24.1, N24.2), each at its stated
  fence and rung: (N24, the occupancy bootstrap) `V_k < s_k
  lambda^k` for every `k >= 4078` — the pincer's `1/k^2` capacity
  (L608) feeds back through the dip count and closes a four-piece
  induction over the full 50-period `[4078, 4127]`, then forever by
  the period growth law; (N24.1) `#{t : x_t < n_(k+1)} <= n_4078 +
  (796/197) q^k`, so with the exact sharp certificate `(200/199)^80
  < 3/2 < (200/199)^81` the lifetime occupation of the region below
  `V` is `O(V^(1-eta))` with explicit `eta > 1/81`, strictly
  sublinear against trivial injectivity — NEVER quoted without the
  additive `n_4078` (the statement is asymptotic; no finite
  computation exhibits it); the exponent 81 is least admissible for
  this `lambda`, and the pushed factors `lambda = 497/500` and
  `lambda = 993/1000` clear the same closure at computed least
  thresholds `K2 = 4088` (`eta > 1/68`) and `K2 = 5209`
  (`eta > 1/58`) respectively; (N24.2) whenever `T + 1 > n_4078`,
  `X_T := max_(t<=T) x_t >= (2/3)((197/796)(T+1-n_4078))^gamma`,
  hence `liminf_T log X_T/log T >= gamma > 81/80`, and the lifetime
  image below `V` has relative density `O(V^(-1/81))` (the
  `O`-constant absorbs `n_4078`; the coefficient is `197/796` — the
  reciprocal of N24.1's `796/197` — and the offset is
  `T + 1 - n_4078`; injectivity (N17) enters only to identify
  occupation with image count in the density clause). The
  divergence hypothesis is load-bearing throughout: the terminal
  cycle `1 <-> 2` has running maximum 2 and bounded occupancy,
  refuting every unconditional form. H1 is consumed nowhere.
  [map: T]
status: proved
tier: 0
lean: Collatz.L609.claim
depends_on: [L529, L607, L608]
created: 2026-08-01T06:40:00Z
updated: 2026-11-05T19:32:15Z
---

# theory/spine_potential/L609_lifetime_occupancy_density

[[theory/spine_potential/_index|..]]

***

## Significance

The pincer of [[theory/spine_potential/L608_occupancy_residue_pincer/_index|L608]]
holds class occupancy to `s_k/k^2`; this card records what feeding
that capacity back through its own dip count buys: geometric
sparsity of class occupancy, an explicitly sublinear lifetime
occupation of every low region, and — the first individual-orbit
growth floor of its kind on this route — a superlinear running
maximum for every divergent orbit, with explicit constants and an
exact rational sharpness certificate. Against the published
frontier as surveyed at filing (trivial injectivity's linear floor;
Rozier's Lower Bound Hypothesis, conjectural — carded as
[[../library/rozier_2017_lower_bound_hypothesis/hypothesis_2_3|Hypothesis 2.3]],
statement checked against the print, a hypothesis with nothing to
verify; Krasikov-Lagarias
convergent-side density counts), no unconditional individual-orbit
superlinear growth bound for divergent 3x+1 orbits is recorded;
this one is divergence-conditioned by necessity (the terminal cycle
refutes the unconditional form) and carries its additive constant
compulsorily.

## Where the work lives

The full candidate derivation and the evidence battery live in
[[theory/spine_potential/L607_transducer_carry_sustainability/derivation/_index|L607's shared derivation package]]
(sections N24, N24.1, N24.2) — this card is the claim of record for
exactly that package at its filed statements; the shared package is
the derivation home. The route context and fences are on
[[research/spine_potential/g1_tower_kill_l527/routes/afs_tape_dichotomy/_index|afs_tape_dichotomy]].

## How to verify

The bootstrap and running-max legs under the shared package's `evidence/util/`
(in-repo paths, from the repository root; named content predicates,
subprocess-isolated mutations failing by name):

```
python3 wiki/theory/spine_potential/L607_transducer_carry_sustainability/derivation/evidence/util/occupancy_bootstrap_check.py
python3 wiki/theory/spine_potential/L607_transducer_carry_sustainability/derivation/evidence/util/occupancy_pincer_recheck.py
python3 wiki/theory/spine_potential/L607_transducer_carry_sustainability/derivation/evidence/util/running_max_check.py --out-dir /tmp/l609-runmax
python3 wiki/theory/spine_potential/L607_transducer_carry_sustainability/derivation/evidence/util/n24_n27_recheck.py --out-dir /tmp/l609-n24rc
python3 wiki/theory/spine_potential/L607_transducer_carry_sustainability/derivation/evidence/util/lambda_push_check.py
```

`occupancy_bootstrap_check.py` B0-B5 (mutations `kprime_pad_zero`,
`tiers_untruncated`, `lambda_nine_tenths` firing by name);
`occupancy_pincer_recheck.py` R8 and R10-R11 (independently written:
the exponent pair `(200/199)^80 < 3/2 < (200/199)^81`, the class cover
and the four-piece closure at exact `n_j, s_j`; it takes no options);
`running_max_check.py` (10 predicates; mutations `exponent_80`,
`wrong_reciprocal`, `drop_additive` firing by name);
`n24_n27_recheck.py` part A (A1-A7, independently written: the
assembled running-max inequality end-to-end at exact rationals);
`lambda_push_check.py` (the pushed thresholds `4088`/`5209` with the
positive control `4078` and mutations `lambda_99_100`, `eta_mid_67`,
`radio_4087` firing by name). The feasibility scan
(`occupancy_mechanism_probe.py` and any orbit-sampling calibration)
is OFF-card: cross-check only, certifies nothing.

## Current standing

Tier 0, author-recorded: candidate proofs at their stated fences,
recorded after the author's own adversarial audit and a
re-verification pass within the authoring work (independent
re-implementations of the assembled inequality and both threshold
searches). No report or grade of that pass is retained, so it
warrants no tier; tier 1 needs an independent fresh-context
adversarial verification with a retained record, and nothing here
asserts it.

**Kernel proof.** `Collatz.L609.claim` (in
`lean/Collatz/SpinePotential/L609_LifetimeOccupancyDensity/`) proves the
Lean rendering of the statement and passes the universal axiom audit on
the standard trio, with no `sorry` and no `native_decide`; divergence
is [[theory/spine_potential/L529_no_divergent_orbit/_index|L529]]'s
notion. The four-piece closure is transcribed from
`occupancy_bootstrap_check.py` and `lambda_push_check.py` as
`closureStep`, and the bootstrap is proved once for any factor whose
closure holds from its base, then applied at `199/200`, `497/500` and
`993/1000`. The kernel evaluates the closure directly up to one 50-period
past the first step at which the induction tier is live (`k = 4158`,
`4168`, `5312` for the three bases), because before that step the dip
tiers still grow and the 50-step growth law does not apply; from there
the growth law carries every later step. No independent whole-statement
fidelity audit is recorded, so the kernel proof moves no tier.

## Roadmap

- [x] Occupancy bootstrap (N24) with the four-piece 50-period closure
- [x] Lifetime occupation `O(V^(1-eta))`, `eta > 1/81` sharp, additive
      constant compulsory (N24.1), plus the computed lambda-push
      thresholds
- [x] Superlinear running maximum with explicit constants (N24.2)
- [x] Kernel proof of the whole statement's Lean rendering
      (`Collatz.L609.claim`)
- [ ] Independent fresh-context adversarial verification (tier 1 gate)
- [ ] Independent whole-statement fidelity audit of the Lean rendering
- [x] A below-threshold companion bound:
      [[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980
      bounds the lifetime occupation below V by 9.03 V^(1-eta*) for every V,
      with eta* = 1 - H(log_3 2) = 0.0500444...]], by an iterated collision
      step rather than this bootstrap; its exponent exceeds the 1/58 of the
      pushed lambda and it needs no n_4078 onset, so N24.1-N24.2 are
      dominated at every scale

**Next**

1. Survive an independent fresh-context adversarial verification (tier 1).
2. The route's surviving obligations are unchanged (arm 2 pass-gap
   upper bound or critical-slowness exclusion); this card narrows
   neither — see the shared derivation package's ghost-verdict section.
