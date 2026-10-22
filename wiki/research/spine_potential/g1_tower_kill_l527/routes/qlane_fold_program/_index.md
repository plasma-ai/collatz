---
name: research/spine_potential/g1_tower_kill_l527/routes/qlane_fold_program
desc: |
  Q-lane widening route: of the 2-adic q-Pade machine's three
  pillars only the fold is grammar-bound (denominator clearing and
  unique-minimum nonvanishing are schedule-free on H1 staircases);
  the coefficient-absorption identity rewrites near-linear
  schedules as exact Tschakaloff ladders with S-unit coefficients.
  Increments: the Amou-Katsurada retrieval and the moving-comb
  fold lemma, the named missing object. Carries the transport
  no-go and mechanism census walls. Lead language.
tags: []
sources: []
status: open
created: 2026-07-31T06:10:00Z
updated: 2026-10-19T01:45:17Z
---

# research/spine_potential/g1_tower_kill_l527/routes/qlane_fold_program

[[research/spine_potential/g1_tower_kill_l527/routes/_index|..]]

***

**Status: open. Tier 0 — candidate identities and assessments on their own
chain; nothing here is a claim of record.** Setting: L601's seed
`ν(w) = −1 − Σ_i (2^{g_i} − 1)·2^{u_i}·3^{−w_i}` (the node identity on
[[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_resonant_comb_extension/_index|the
resonant-comb lead]]) — a 2-adic lacunary series whose coefficients are
S-units; the sign-site is the Mersenne prefactor `2^{g_i} − 1` and the
q-inhomogeneity constant of `T_q(z) = 1 + z·T_q(z/q)`. Companion route:
[[research/spine_potential/g1_tower_kill_l527/routes/measure_extraction_endgame/_index|measure_extraction_endgame]]
(the per-fiber measure this route widens the reach of).

## The coefficient-absorption identity (candidate proof)

Perturb a linear depth schedule: `d_i = c·i + b + ε_i` with partial sums
`E_i = Σ_{t≤i} ε_t = o(i²)`. Then the seed is an EXACT Tschakaloff
ladder at `Q = (3/2)^c` with coefficient stream
`c_i = (2^{g_i} − 1)·2^{E_i + ΔG_i}·3^{−E_i}` — S-units of log-height
`o(n²)`. Under this rewriting, of the q-machine's three pillars:

1. **Denominator clearing survives every schedule** (cost `3^{w_n}`,
   absorbed by the race);
2. **Unique-minimum nonvanishing survives every schedule** (needs only
   `u_t` strictly increasing — H1 supplies it with gaps → ∞);
3. **Only the fold breaks**: the multiplier-weighted series escapes
   into unboundedly many decimations off exact ladders.

The quality race is untouched asymptotically: certificate quality
`q(X) = v₂(X)/log₂|X|`, trivial cut → `1/L3 = 0.631` on quasi-linear
schedules, `ρ/L3` on geometric-ratio-ρ rays (ρ ≥ L3 is the liouville
shell, killed by the naive cut; the deep ray ρ = 3/2 sits at 0.9464 —
a 5.7% quality gain suffices there, the cheapest uncovered stratum);
the golden-window multiplier caps the printed lane at `φ/L3 = 1.0209`
(best measure `μ_opt = φ/(φ − L3) = 48.9`) — the lane exists at all
only because `L3 < φ`, and its whole clause-(ii) budget is 2.09% of
quality.

## The increments

- **The Amou–Katsurada retrieval (answered).** The printed literature
  on Mahler's method for generalized Tschakaloff series under
  coefficient growth: Duverney (Port. Math. 53 (1996); Period. Math.
  Hungar. 35 (1997)); Amou–Katsurada, J. Number Theory 77 (1999) and
  104 (2004); the place-general measure framework is Matala-aho,
  Proc. Roy. Soc. Edinburgh A 132 (2002) 639–659, Theorem 3.3 (page
  643; carded on
  [[../library/matala_aho_2002_diophantine_approximations_q_functional_equations/_index|the
  Matala-aho (2002) card]], claims checked there). The retrieval
  question — does their fold tolerate S-unit coefficient streams
  `2^{E}·3^{−E'}` with `E = o(i²)`? — is answered NO at printed
  strength: the Mahler-method prints' ceilings are log-height
  `O(n^{1+η})` with `η < 1/2` (resp. `O(n)` with a measure), at integer
  `q`, at the archimedean place; Matala-aho's framework allows any `q`
  of the number field with `|q|_v < 1` at any place, and only its
  Section 4 equations have fixed polynomial coefficients, so coefficient
  streams lie outside its Theorem 4.1, while its Theorem 3.3 takes any
  approximation forms that meet its growth bounds and the paper
  constructs none for coefficient streams. The covered-strata jump does
  not fire by citation. The sharper missing-object boundary is the conjunction
  (integer-q → split-height-q) AND (`O(n^{1+η})` → `o(n²)`) AND
  (`C` → `Z₂`), with the lcm mechanism of the printed proofs the
  interaction site where the three relaxations meet.
- **The sub-lacunarity decimation wall.** The one printed
  structured→general p-adic crossing (Corvaja–Zannier 2002) requires
  `m_{k+N}/m_k > L`; polynomial exponent growth is
  decimation-invariant, so the lacunarity hypothesis is unreachable
  by regrouping — "make the word lacunary by blocking" cannot be
  financed on any H1 staircase of this route's type.
- **The moving-comb fold lemma (the named missing object).** Integer
  forms from an ARBITRARY H1 staircase (`d_i → ∞`,
  `3d_{i+1} < 5d_i + 2`) with quality multiplier `≥ L3` uniformly.
  Pillars 1–2 are already schedule-free; the fold escape is the whole
  gap. The rigidity dichotomy of the resonant-comb lead bars collapse
  to Tschakaloff VALUES, not any finite fold — the distinction the
  pilot tests. Pilot (informative failure by design): the Padé
  construction at the true comb `λ_t = 2^{u_t}3^{−w_t}` on (i) periodic
  ε (must reproduce the ring), (ii) `⌊√i⌋`-increments, recording which
  decimations appear at what height cost; (iii) the deep ray, scoring
  lattice gain against the 5.7% target.

## Walls carried (why nothing cheaper works)

- **Transport no-go.** No countable family of covered fibers plus any
  approximation/transport argument supplies cell-uniformity: tail
  transport across a length-N prefix loses `≈ N·(1 + μ·L3·α)` bits
  against a `2^{−N}` agreement gain — the exchange rate exceeds 1 for
  every `μ > 0`, the ultrametric triangle never closes, and the
  sparse-edit ring `κ > μ(1 + L3) + 1` is optimal in kind. Coverage
  must come from machinery whose input class is the cell's grammar.
- **The mechanism census.** Printed 2-adic irrationality has exactly
  two mechanisms: explicit approximant sequences at quality > 1
  (effective, grammar-bound — this lane) and Subspace-descended digit
  theorems (ineffective, and dead by direction here: they consume
  digit-stream hypotheses, and the digit stream is the target). Printed
  p-adic Mahler-method value theorems DO exist at theorem level —
  Molchanov 1983, Wang 2006 (with measures; hypothesis `ρ² > n₀²max`
  transcribed), Chirskii 1999 — but all at geometric exponents only,
  useless on the quarry's polynomial staircases; the operative verdict
  stands: the missing object is a fold/multiplier uniformization, not
  a place or effectivity question.
- **The Ψ-reading of the per-fiber measure** (delivered to the door's
  ledger): clause (i) proved-candidate on fibers with height-arrival
  PASSED (a tail-consuming instrument; certificates of height
  `2^{0.9796K} < 2^K`); clause (ii) fails by GRAMMAR-ARRIVAL — the
  instrument requires exact-ladder words, and generic residual-cell
  members never arrive. A landed measure yields the per-fiber zero-run
  modulus `≤ (μ − 1)N + log₂(1/C)` — the lift-bit tail killed on the
  covered fibers; the integer-slice weakening `μ_Z` (denominators
  `A₁ = 1`) is all TIF* needs.

## Fences

1. The type-(19) cut-criterion lane stays walled
   ([[research/spine_potential/g1_tower_kill_l527/leads/cut_criterion_wall/_index|cut_criterion_wall]]);
   this route assesses (ii)-suppliers, never cut criteria; the
   geometric-stratum chain program enters only under that lead's
   recorded reopening condition.
2. No linear-forms one-family kill (the door's lane record); a
   Mahler-METHOD family kill is a different lane and is assessed above.
3. H1 enters ONLY in the TENDING form; family kills are per-word and
   quantifier-free (H1 selects targets through L577(E)).

## Assessment

An instrument-shelf entry: a fold-localization program. The
coefficient-absorption identity concentrates the q-machine's whole gap
in the fold (pillars 1–2 schedule-free on every H1 staircase), with
the transport no-go and the mechanism census carried as walls. The
named Amou–Katsurada retrieval is answered on the record above: the
covered-strata jump does not fire by citation, and the route's gap is
the sharper missing-object boundary the answer names.
