---
name: spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer
desc: |
  The bi-adic pincer on the moved corner: the word-computable carry
  residue at power-of-three conductors is pinned two-sidedly -- hop
  integrality below, FLOOR's finite bank at the 2^rho scale above --
  making the corner kill EQUIVALENT to a computable word law. The
  anchored T=0 repulsion form collapses to the face statement by an
  exact storage identity, and the collapse extends to every window
  offset (candidate lemma W1: the windowed forms read tree-neighbor
  cylinder minima). The surviving leverage: the mantissa rate statement
  (RATE) at unbounded anchor depth, the stratum-dichotomy kills with
  the dodging class as the delimited enemy, and the adelic
  sign-rigidity target (SIGN-RIG) for the deposit stream.
tags: []
sources: []
status: open
created: 2026-07-30T13:17:36Z
updated: 2026-07-30T13:22:11Z
---

# spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer

[[spine_potential/L528_g2_prime_top_density_kill/routes/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/evidence/_index|evidence/]]: Exit-determining leg for the pincer's arithmetic: the per-step carry
law vs the deposit recursion and (MASTER) on all 147 blocks of four
honest transients, the anchor factorisation via the exact even-step
bank product, the pinch identity on all 140 past-threshold blocks
(both counts pinned), and the A1 storage identity plus the exact
Gamma increment law on 323,847 exhaustive word prefixes; main.py
exits 0 = green, every check mutation-audited.

***

**Status: open route (tier 0 throughout; a map — it asserts navigation,
never standing). Three candidate lemmas and one candidate identity carry
the chain's gaps; every one is audit-owed and stated as such.**

## The object

Fix the anchor-block frame (L577's coordinates; blocks `(d_j, g_j)`,
anchors `x_{r_j}`, `D_j = sum d_i`, `E_j = sum g_i`, `N_j = D_j + E_j`,
`2^{rho_j} = 3^{D_j}/2^{N_j}` exact). The **word constant** `c_j` — the
compounded +1 carries, `c <- 3c + 2^k` at the odd step at elapsed time
`k` — obeys the closed **deposit recursion**

```
c_{j+1} = 3^{d_{j+1}} c_j + 2^{N_j} (3^{d_{j+1}} - 2^{d_{j+1}}),
```

each block depositing a 2-power-clocked S-unit `3^d - 2^d`. If a
positive integer `n` follows the word for `j` blocks then, exactly
(Terras vocabulary; L10(a')/L115(i), proved tier 1 read live),

```
(MASTER)   2^{N_j} x_{r_j} = 3^{D_j} n + c_j ,
```

and the seeds following the prefix form exactly one residue class mod
`2^{N_j}`. The route's instrument is the **carry residue at the
power-of-three conductor**: `rep_{3^{D_j}}(c_j 2^{-N_j})`,
word-computable per `j`, read against the threshold scale `2^{rho_j}` —
normalized, `Phi_j := rep_{3^{D_j}}(c_j 2^{-N_j}) / 2^{rho_j}` (anchor
coordinate). The mantissa coordinate `G_N` (the same residue read at the
mantissa `m_N = (x_{r_N}+1)/2^{d_N}`) differs by the endpoint depth
factor exactly: `G_N / 2^{rho_N} = 2^{d_0 - d_N} (s_N + C_N/3^{D_N})` —
the two normalizations are NOT interchangeable, and the difference is
load-bearing below.

**Corner word** = NT (`rho_j -> infinity`), convergent ledger
(`sum 2^{-rho_j} < infinity`), H2_V-word (cofinally
`3 d_{j+1} <= 2 g_j + 5V`). The word-level corner receives the orbit
corner a fortiori (L577(C)/the freeze's transfer).

## The chain

1. HELD —
   [[spine_potential/L683_garcia_tal_floor/_index|L683]] (proved,
   tier 1 read live), FLOOR: convergent reciprocal sum over the odd
   points of every divergent positive T-orbit. Buys: the corner's value
   calibration exists at all.
2. HELD (tier-0 compositions riding tier-1 rows) —
   [[spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law/_index|floor_forced_word_law]]
   +
   [[spine_potential/L528_g2_prime_top_density_kill/leads/even_bank_ledger_cap/_index|even_bank_ledger_cap]](a),
   riding L379's f-bracket and
   [[g2_divergence/div/L325_divclose_equivalence_package/_index|L325]]
   (both tier 1 read live) and L577(C)(D) (tier 0): on every divergent
   orbit the forced package holds — finite bank `P_inf < infinity`, NT,
   convergent ledger — and the exact anchor factorisation
   `x_{r_j} + 1 = (n+1) 2^{rho_j} P_j`, `P_j` increasing to `P_inf`.
   Scope: plus lane only (no twin FLOOR). Buys: the pinch's upper jaw
   and the corner's own hypotheses as free inputs.
3. HELD — L10(a')/L115(i) (proved, tier 1 read live): (MASTER) and
   one-class-per-prefix disjointness. Buys: the identity both faces of
   the instrument reduce from.
4. GAP — **the three candidate lemmas** (owner: this front; audit is the
   posed verification task). (i) The 3-adic jaw: `m_N >= G_N`
   unconditionally (hop integrality mod `3^{D_N}`, seed-free,
   elementary). (ii) The **pinch lemma B1**: on a realized corner word,
   past the effective threshold `(n+1) P_j < 2^{N_j}`,
   `rep_{3^{D_j}}(c_j 2^{-N_j}) = x_{r_j} = (n+1) 2^{rho_j} P_j - 1`
   exactly — the residue functional is pinned to the finite orbit
   constant `(n+1) P_inf` forever (`evidence/main.py`: exact on all 147
   blocks of four honest transients, all 140 past-threshold blocks pass
   the pinch). (iii) The **coherence lemma**: a word with
   `G_N < 2^{rho_N + c}` for all large `N` and NT has every hop, at
   every large `N`, an exact integer identity (`K_N = 0`: a multiple of `3^{D_{N+1}}`
   strictly smaller than it is zero — the sizes sit exponentially below
   the conductor since `2 - log2 3 > 2/5`), so the word IS the orbit
   word of one of its own `G` values, realized and divergent.
   Consequence, the **equivalence**: the moved-corner kill
   `{Div ∧ NT ∧ H2 ∧ sum 2^{-rho} < infinity} = empty` is EQUIVALENT to
   the computable word law — *no corner word keeps `log2 G_N - rho_N`
   bounded* — with the kill direction needing only the criterion half.
   No orbit quantifier remains.
5. GAP — **the repulsion itself, with the anchored form corrected**
   (owner: the door program for the windowed forms; this front for the
   mantissa side). The survey's weakest anchored form X1 (*for every
   corner word and every `C`, infinitely many `j` have
   `rep_{3^{D_j}}(c_j 2^{-N_j}) > C 2^{rho_j}`*) **collapses to the face
   statement X0** (`n_min(j) -> infinity`, the least positive member of
   the prefix seed class): the exact **storage identity**

   ```
   (A1)   rep_{3^{D_j}}(c_j 2^{-N_j}) * 2^{N_j} = 3^{D_j} n_min(j) + c_j ,
   ```

   equivalently `Phi_j = n_min(j) + Gamma_j` with
   `Gamma_j = c_j/3^{D_j}` bounded on corner words (its increments are
   exactly `2^{-rho_j}(1 - (2/3)^{d_{j+1}})`, summable by the ledger),
   makes `limsup Phi_j = infinity` equivalent to `n_min` unbounded —
   candidate identity, machine-checked exhaustively
   (`evidence/main.py`: every prefix of every `(d,g)` word with
   `d, g <= 3`, length `<= 5`, 323,847 checks; an independent probe run
   checked 597,870 words to length 6) with the boundary case (a seed
   class touching `2^{N_j} - Gamma_j`) part of the owed audit. The
   anchor coincidence of
   [[spine_potential/L528_g2_prime_top_density_kill/routes/forced_window_reduction/_index|forced_window_reduction]]'s
   obstruction (ii) therefore returns at the T=0 offset: the anchored
   residue IS the cylinder minimum in disguise, and the
   [[spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_counting_fence/_index|counting fence]]'s
   no-free-lunch step (a bounded-height word is eventually a fixed
   integer's orbit word — the restatement is PF-H2-minus itself) is the
   same fact one level up. **The collapse extends to the whole window
   (candidate lemma W1, audit owed; machine-checked, 323,847 exhaustive
   prefixes at 9 offsets each, wraps censused):**
   `rep_{3^{D_j}}(c_j 2^{-t}) * 2^t = 3^{D_j} m_j(t) + c_j` at EVERY
   offset `t`, with `m_j(t)` the cylinder minimum of the
   length-`t` truncation (left of the endpoint — a j-independent
   realizer profile)
   or of the all-even pad word `w · 0^s` (right — on realized orbits at
   or above `2^{N_j}`: the enemy cliff, exact on all 140 past-threshold
   blocks). Every windowed kernel-face functional is
   realizer-measurable, so the windowed X2 family is the face statement
   time-shifted — dead as a lever in every variant (the
   conductor-window axis reads the affine cousins `3n + 3^u`, 277/277
   applicable blocks; the moved-constant variant is 3-adically twisted
   with no floor and no jaw). The endpoint two-sided pincer (bank
   above, 3-adic jaw below) dies by the exact closure
   `(n+1) P_j = n + Gamma_j + 2^{-rho_j}` (all j, one line from
   (MASTER) plus the bank factorisation): the two jaws are one
   invariant, zero slack. **What survives as genuine leverage:** (a)
   the mantissa-`G` normalization read as the unified display
   `G_j 2^{N_j + delta_j} = 3^{D_j} n_min^+(j) + (c_j + 2^{N_j})`
   (`delta_j` the anchor depth, `n_min^+` the half-letter-refined
   cylinder minimum): its entire content is the rate statement (RATE) —
   on every corner word `limsup_j [log2 n_min^+(j) - delta_j] =
   +infinity` — which restates the face wherever depth is bounded
   cofinally (including at the pd cells themselves) and carries genuine
   letter-indexed rate content exactly where `delta_j -> infinity`, a
   regime the corner hypotheses admit (extremal word `delta_j = j + 1`
   with tolls at the powers of two, exact to 64 blocks); (b) the
   stratum dichotomy on the deposit flow in the gamma coordinate
   (`gamma_j = c_j/2^{N_j}`, a finite affine IFS per alphabet):
   eventually-periodic words die by fixed-point negativity
   (`x_w = c_P/(2^{N_P} - 3^{D_P}) < 0` on the plus lane, monotone
   `n_min`), fixed-point-hugging words die by two-log at explicit
   threshold `~2.9e3 · rho_j` (Bugeaud, Compositio 132 (2002), Thm 2,
   via the forced two-term ultrametric reduction), and the delimited
   enemy is the DODGING CLASS — bounded fixed-point deviation at almost
   all `j` under the deviation cocycle `gamma_{j+1} - gamma*_t =
   q_t (gamma_j - gamma*_t)` (pairwise fixed-point separations bounded
   per alphabet); (c) the adelic sign-rigidity target (SIGN-RIG): the
   deposit stream `-Gamma_J` has strictly negative real limit (deposit
   positivity — the sign-site in one display) and 2-adic limit the
   realizer, and must admit no positive-integer 2-adic limit under
   NT + ledger + H2 — the face in adelic coordinates, no discount
   claimed; A1's boundary case and the many-log wrap event
   `|Gamma_j - g| < 2^{-rho_j}` (`g` a positive integer) are the SAME
   event, where (a)'s and (c)'s obligations meet, and the
   bounded-depth sub-face (`d_j <= V` for all `j`, plus NT) is its
   first posable instance — open, covered by no row. A scope
   correction rides here: H2_V bounds the clearance cone (`Q_r <= 5V`),
   never the deposit exponents — a finite deposit alphabet is a stratum
   assumption, not an H2 consequence. Uniformity over an ADAPTIVELY
   CHOSEN word from the NT-and-H2 class — the fence's
   height-calibration shape — is the species any surviving lever must
   prove; a sharper bound at fixed data is not the demand, and no
   pointwise rate uniform in `t` alone exists: the seed-1 saturation
   diagonal `(10)^k` meets the exact subcritical floor
   `n_min(N_j) >= 2^{-rho_j} - Gamma_j` with equality, so the living
   species is ledger-calibrated (the escape clock bounded in the
   ledger data, never in `t`).
6. HELD —
   [[spine_potential/L528_g2_prime_top_density_kill/routes/face_freeze_anchor_form/_index|face_freeze_anchor_form]](5)
   with the L577 contingency named (tier 0), frame
   [[spine_potential/L315_reaching_one_iff_kills/_index|L315]] (proved,
   tier 2 read live): corner empty + the post-FLOOR DIV side gives
   kill(FaceCARRY) and kill(FaceDIV), hence L528. The composed warrant
   is the contiguous held prefix only; with gaps 4 and 5 open the map
   warrants nothing about L528 — it navigates.

## Probe record

Exact-integer probe outcomes, recorded at their finite scope (tier-0
observations; ensembles and horizons as stated, nothing asymptotic):

- **Bounded-width survival search** (beam width up to 1024 over 60-cell
  positive-entropy H2-class words, 239 offsets): the adaptive beam
  recovered six bits of offset relative to the periodic counting-fence
  member (best running-max upper bit 648 vs 654) and produced no
  bounded-offset exhibit. Finite beam evidence only.
- **Offset re-entry census** (honest transients of 27/703/871/626331
  vs 135 non-orbit words, offsets `B in {32, 64, 128}`): every honest
  transient re-enters at every index (maximum internal gap 1); every
  non-orbit word shows one initial hit interval and no return (last
  `B = 128` hits at indices 42–47). No constructive unbounded-gap enemy
  found. Under A1 the anchored bounded-gap question is not the crux:
  in the anchor coordinate, infinitely many bounded-offset returns
  already force `n_min` stabilization directly; the gap question stays
  meaningful only for the mantissa-`G` normalization — confirmed and
  sharpened by the unified display: realized corner orbits return at
  EVERY index eventually as an identity (`log2 G_j - rho_j =
  log2((n+1)P_j) - delta_j`), the census explained, and returns at
  growing depth are the surviving corridor.
- **Window collapse checks** (exact, green): W1 verified on 323,847
  exhaustive prefixes at 9 offsets each (~2.9M window values) plus
  orbit verification of `m_j(t)` on 88,845 sampled offsets; wraps
  censused (6,286, all at `t - N = -4`, none nearer the endpoint; the
  endpoint never wraps in the ensemble). The mantissa identity family
  ((U) and kin) verified on 257,418 exhaustive prefixes plus all 147
  transient blocks, zero boundary hits. Finite scopes as stated.
- **Adversarial corridor beam** (finite-scope): width 256 with forced
  depth growth cannot hold the corridor — best `log2 n_min^+ - delta`
  grows ~quadratically (452 bits at 40 blocks), saturating the beam's
  information floor `~ N_j - 2j`; the corridor's per-step admission is
  `~ 2^{delta_j - N_j}`-thin, so any fixed-width adaptive family fails
  exponentially. Calibration of the demanded species, not a proof.
- **Dodging-class probe** (finite-scope): the greedy adversary holds
  fixed-point deviation `<= 4` over 300 blocks at a three-letter
  alphabet — the two-log stratum kill is dodgeable, and the dodge is
  constructive and generic; the forced two-term reduction behind the
  stratum kill verified on 1,022 instances, zero failures.

## Fences

- **L582** (proved, tier 1 read live) consumed, not violated: every
  finite prefix has convergent realizers, so the word law is a germ
  statement — only the infinitely-often form over the infinite word
  stands, and that is what the all-`j` pinch contradicts. The
  fixed-integer-at-unbounded-precision demand of
  [[spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_residual/_index|post_floor_residual]]
  is met structurally: one integer sits in every cylinder.
- **EMPTY-II as stated does not suffice**: family mismatch — the
  enemy's conductors `3^{D_j}` (kernel face) and
  `Delta_j = 3^{D_j} - 2^{N_j}` (near-critical S-units at calibrated
  distance `rho_j`) are outside the CF-ladder rung family, and
  L557(c)/L596 (tier 1 read live) forbid transport. Opt-in: re-cut the
  family specification to the enemy-anchored family with the deposit
  recursion as its native transport law.
- **Baker/two-log is an order short** (`B^2 log y` against the needed
  `nu_3 >= D_j`), with the mechanism now exact: two-log reaches only
  the fixed-point-hugging stratum (threshold `~2.9e3 · rho_j`), and the
  deviation cocycle shows the dodge is constructive and generic. The
  species "p-adic many-log with constant polynomial in the reset count"
  is graded against the published frontier at theorem level: the record
  product-form constant is super-exponential in the number of logs (Yu,
  Acta Math. 211 (2013), `~(38n)^n`; the series is Yu I: J. reine
  angew. Math. 502 (1998), II: Acta Arith. 89 (1999), III: Forum Math.
  19 (2007)); polynomial-in-m constants exist in print only for p-adic
  log-sums of rationals whose p-adic smallness beats the archimedean
  height (Palojärvi–Seppälä, second-kind Padé) — the opposite parameter
  corner from the deposit staircase — and no effective valuation bound
  exists for sums of three or more S-unit monomials. The endpoint
  many-log bound is moreover equivalent to the face (its exceptional
  family is exactly the orbit-word family). What transfers is the Padé
  MACHINERY, not any theorem: the staircase-Padé program (interpolation
  at the deposit staircase's exponent pairs, degeneracy horn forced to
  exhibit realization) is the posed wedge on the dodging class, its
  first increment the exact `r = 2` determinant test. That test is run
  (exact rational arithmetic, exit-determining): the literal
  Palojärvi–Seppälä `m = 2, k = 1, t = 1` determinant is nonzero on all
  4,032 ordered distinct regime pairs `1 ≤ d_i, g_i ≤ 8`, with ratio to
  the powered alternant exactly `−1/24` throughout — nonvanishing is
  free at `r = 2`. The probe isolates the real obstruction: every
  `α = q − 1` with `q = 3^d/2^{d+g}` has `v_3(α) = 0` (identically —
  `v_3(q) > 0` forces it), and 266,240 bounded scalar-rescaling checks
  `α_s = 3^s(q−1), t_s = 3^{−s}` admit no exception, so the source's
  Taylor-log system is out of its p-adic convergence domain on this
  family at every parameter. The literal Taylor-log transplant is dead
  as an all-parameter algebraic obstruction; the surviving program owes
  a genuinely different analytic function system or an interpolation
  scheme not expanding `log(1 + αt)` at `q − 1` — that design
  obligation, not the determinant, is the wedge's open first step.
- **Ghost (L34, tier 1 read live)**: the ghost ray has no residues and
  no FLOOR; the chain consumes exact plus integrality at every hop —
  the ghost fails exactly there, as it must (NT alone does not separate
  it).
- **Twin/sign**: the deposit stream is strictly positive on the plus
  lane (`c <- 3c + 2^k` at every odd step) and FLOOR's calibration is
  plus-lane-only; on the twin the deposits alternate and the class dies
  at cycle closure (`c' ≡ 0 mod 3^D - 2^N` — the 139-exhibit). Two
  named break sites; the twin one-liner passes.

## Kin

[[spine_potential/L528_g2_prime_top_density_kill/routes/stage_end_coset_factorization/_index|stage_end_coset_factorization]]'s
`(xi_N - Gamma(N))/A(N) = n_min(N)` is the same identity family at the
2-power face: both factorizations exhibit the least coset representative
as the cylinder minimum plus a bounded carry term — the anchor
coincidence now has an exact exhibit on BOTH conductor faces. Compose,
never duplicate: a repulsion statement proved for either face's residue
transfers its content through (MASTER), and the (RES)-family object of
the retired door program is this object with the CT hypothesis swapped
for NT. The two faces are moreover WELDED through the bank (candidate
identities, audit owed, exact at every checked block):
`2^{delta_0} C_j = c_j - Delta_j` (the mantissa carry is the value
carry minus the S-unit gap — the two ledgers are one object at
L557(c)'s conductor family) and, on realized orbits,
`c_j - Delta_j = 3^{D_j} (n+1)(P_j - 1)`; consequences
`Gamma_j > 1 - 2^{-rho_j}` word-level and, with NT, the universal
ledger floor `sum_j 2^{-rho_j} > 1`. The enemy conductors carry their
own native transport law `Delta_{j+1} = 3^{d_{j+1}} Delta_j +
2^{N_j}(3^{d_{j+1}} - 2^{d_{j+1}+g_{j+1}})` — the same affine flow as
the carry with deposit letter `3^d - 2^{d+g}` — so a joint two-face
(CRT) reading offers no third functional: both faces are one
invariant, and the class minimum remains the only non-identity
reading.

## Evidence

`evidence/main.py` (exit 0 = green, ~2 seconds) checks exactly: the
per-step carry law against the deposit recursion and (MASTER) on all
147 blocks of the four honest transients; the anchor factorisation with
the exact even-step bank product; the pinch identity on all 140
past-threshold blocks (both counts pinned); the A1 storage identity and
the exact `Gamma` increment law on every prefix of every `(d,g)` word
with `d, g <= 3`, length `<= 5` (323,847 prefixes). Every check is
exit-determining and mutation-audited. What the leg cannot do is seek
the falsifier that matters — a divergent orbit; it exists to stop a
wrong identity, recursion, or normalization from being built on.

## Lens

Completion pair: the plus map on R×Z_2 with Z_3 read at the kernel face
`3^{D_j}`, against the minus twin. Transfer identities by carrier:
(MASTER) via L10(a')/L115(i); the S-unit face
`Delta_j = 3^{D_j} - 2^{N_j}` in L557(c)'s conductor family. Sign-site:
the +1 enters as the strictly positive deposit stream and as the
plus-lane FLOOR calibration; the pinch display
`rep = (n+1) 2^{rho_j} P_j - 1` is the exact-integrality site the ghost
cannot enter.

## What would sharpen this

The posed sub-problem, in order: (1) the POOLED identity-layer audit —
the three candidate lemmas, A1 and its whole extension family (W1, the
mantissa display (U) and kin, the closure, the weld), including the
mirrored top-window boundary cases — PLUS the monotone-ladder
conversion lemma (infinitely-often returns at bounded depth force a
fixed realizer: elementary from monotone `n_min` and nested classes), a
coherence-independent second leg for the equivalence — one verification
docket, cleanly child-shaped; (2) the stratum-kill filing and its
pre-Padé kill probe (a constructive dodging enemy achieving deep
valuations at sub-two-log cost would kill the wedge before it is
built); (3) the bounded-depth sub-face (`d_j <= V` all `j`, plus NT) —
the first posable instance of (SIGN-RIG)'s wrap pricing and the honest
sub-frontier; (4) the `r = 2` staircase-Padé determinant test. A
theorem of shape (RATE), the dodging-class kill, or (SIGN-RIG) at the
adaptive species closes gap 5; gap 4's audit is cheap by comparison
and unlocks the equivalence either way.
