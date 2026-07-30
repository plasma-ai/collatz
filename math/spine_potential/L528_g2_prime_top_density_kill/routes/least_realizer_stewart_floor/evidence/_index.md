---
name: spine_potential/L528_g2_prime_top_density_kill/routes/least_realizer_stewart_floor/evidence
desc: |
  Machine evidence for the route's probed obstruction: the displayed
  anchor-pair elimination form is degenerate — E = (3^o − 2^ℓ)x_s +
  2^ℓΓ collapses identically to 2^ℓ(x_{s'} − x_s), so the raw
  valuation floor is a word-level length tautology, and the normalized
  floor v2(x_{s'} − x_s) ≥ bank is false on integer and word data
  alike. Exact tabulation with identity and mutation controls.
tags: []
sources: []
created: 2026-07-29T22:15:00Z
updated: 2026-07-29T22:15:00Z
---

# spine_potential/L528_g2_prime_top_density_kill/routes/least_realizer_stewart_floor/evidence

[[spine_potential/L528_g2_prime_top_density_kill/routes/least_realizer_stewart_floor/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/routes/least_realizer_stewart_floor/evidence/main.py|main.py]]:
stdlib only, exact integer arithmetic throughout. Exits nonzero on any
transport-identity failure, on a mutation control failing to fire, or on
an empty registered comparison class; exit 0 = the tabulation and its
controls completed exactly as stated.

***

**What it checks.** The route's pre-registered anchor-pair tabulation, on
successive exact pd anchors of depth ≤ 2: the local bank b = #{j ∈ [s,s') :
w_j = 1, A(j) < A(s')}, ℓ = s'−s, o = odd steps, Γ = x_{s'} − (3^o/2^ℓ)x_s,
conductor |3^o − 2^ℓ|, and the integral tame defect by pure integer
comparisons — on integer orbits (odd seeds ≤ 1023, references 703 and
26623, eight deterministic 96-bit seeds) and both word surrogates (the
critical mechanical word's least prefix realizers and the capped (100)^∞
stream). Two floors are tested with exact conditional tables: the literal
raw floor v2(E) ≥ b for E = (3^o − 2^ℓ)x_s + 2^ℓΓ, and its normalization
v2(E) − ℓ = v2(x_{s'} − x_s) ≥ b. A wrong-factor mutation control (deleting
the 2^ℓ factor from the carry term) must fail in every nonempty source
class, so the identity check has teeth.

**What the run establishes** (bare run, deterministic; a wider run at
`--small-seed-max 2047 --large-seeds 16 --word-horizons 256,512,1024`
gives the same verdicts on 29,021 rows). The proposed form simplifies
identically: E = 2^ℓ(x_{s'} − x_s), so v2(E) = ℓ + v2(x_{s'} − x_s) ≥ ℓ ≥
o ≥ b. The raw floor therefore holds on EVERY word realizer — a length
tautology, independent of fixed-integer stabilization, H2, or the
conductor — and the registered realizer fence fires on it. After
subtracting the tautological ℓ, the normalized floor fails on both
classes: 13,513 pairs (12,345 integer, max bank 19; 1,168 word), identity
exact on all, controls fired, with the first integer break and the first
capped-word break both at bank 1, excess 0, and conditional minimum
excess 0 at every bank threshold tested.

**What it does not check.** The least-realizer normal form itself
(SC_HIRC as divergence of the least enemy-prefix realizer) is untested
here, and this tabulation excludes neither a differently normalized
value-bearing invariant, nor comparisons across nonconsecutive anchors,
nor any quantity not algebraically equal to interval length plus endpoint
congruence. The successive-anchor word controls carry bank ≤ 1 — a finite
range limitation of the table, not of the algebraic obstruction.
