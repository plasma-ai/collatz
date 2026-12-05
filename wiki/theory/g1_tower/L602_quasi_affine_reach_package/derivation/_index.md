---
name: theory/g1_tower/L602_quasi_affine_reach_package/derivation
desc: |
  The q-ladder reach boundary (candidate proof; kills nothing): the
  named theta moves reach exactly the eventually quasi-affine block
  schedules, at one modulus, where DIV* and H1 are closed integer
  criteria in slope data alone, and the VW hypothesis is exactly a
  divergence-rate ceiling — a width-O(1/ell) density window hugging the
  sharp DIV* floor. Two new seed-irrational families inhabit the cell,
  conditional on Vaananen-Wallisser 1989. Records chain link 4's exact
  currency.
tags: []
sources: []
created: 2026-07-31T12:05:00Z
updated: 2026-12-05T03:44:34Z
---

# theory/g1_tower/L602_quasi_affine_reach_package/derivation

[[theory/g1_tower/L602_quasi_affine_reach_package/_index|..]]

[[theory/g1_tower/L602_quasi_affine_reach_package/derivation/derivation|derivation]]: The self-contained candidate proofs behind the reach boundary: the
collapse classification (Theorem C) with its telescope from L601's
series, positivity repair, unsplit (Bang) track, and three
non-collapse witnesses; the reach cell (Lemmas A-C, Theorem R) with
both R.1 directions and R.2; the divergence-rate-ceiling corollary
with the exact rho-window table; and the no-cancellation theorem.
Candidate proofs throughout; irrationality conditional on
Vaananen-Wallisser 1989.

[[theory/g1_tower/L602_quasi_affine_reach_package/derivation/evidence/_index|evidence/]]: Seven drivers, eight runs, four independent implementations: the
collapse/family battery at two 2-adic precisions; the exact VW
threshold chart; Lemma A at every anchor and Lemmas B-C and Theorem R
at late anchors of 407 schedules; R.1's negative direction via the
exact carry recursion;
the no-cancellation sweep; the independent census with lex-tie
closure and doubling probe; and the fourth independent K=4 brute-force
audit. main.py aggregates and asserts every all-green closing line
(exit 0 = green).

***

**Standing: see the claim card,
[[theory/g1_tower/L602_quasi_affine_reach_package/_index|L602]]. Candidate proof
throughout, and every irrationality statement is conditional on the
published Vaananen-Wallisser theorem (Manuscripta Math. 65 (1989)
199-212). This page records the exact currency of chain link 4 — the
transfer gap named on the
[[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/_index|ramp lead]]'s
chain to the kill — and prices the integrality demand owned by the
rank-1 door
[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|break_ledger_rate]].
Inputs read live: [[theory/g1_tower/L601_tape_infinitude_form/_index|L601]]
(the 2-adic seed and TIF\*),
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]] (the
anchor-only record criterion and the clearance), and
[[theory/g1_tower/L600_post_tape_universality/_index|L600]] (the wall this
instrument is legal against).**

An independent adversarial verification recorded on the
[[theory/g1_tower/L602_quasi_affine_reach_package/_index|L602]] card
(roadmap, "Outstanding repairs") graded five of its surfaces
refuted-as-stated, and three bear on this package: the clearance form
`Q = sigma*(s) n + tau*(s)` of item 2 and Lemma C dropped L577(B)'s
floor at 0 and was false when `sigma*(s) < 0` (period one,
`(a,c,b,e) = (1,2,1,1)`: `Q_i = max(0, 4 - i)` against
`sigma*(0) = -1`), and was corrected to
`Q = max(0, sigma*(s) n + tau*(s))`, which leaves R.2's
`sigma*(s) <= 0` branch untouched; `evidence/main.py` passes even when
the census numbers of item 6 are corrupted, so its exit 0 does not
gate them; and the drivers check Lemmas B-C only at late anchors, not
at every anchor of the 407 schedules.

## What this package settles

1. **Collapse classification (candidate proof).** Under the normalized
   named-move grammar, a positive block schedule collapses onto a finite
   rational combination of Tschakaloff values at one modulus **iff** it is
   eventually affine on each residue class of some finite period. Modulus
   `q = 3^A/2^{A+C}`; closed form
   `nu(w) = -1 - sum_s X_s{2^{e_s} T_q(2^{c_s} z_s) - T_q(z_s)}`.
   The negative face is SYNTACTIC — about the named moves — never a
   transcendence claim.
   - The "common quadratic coefficient across residues" step does not need the
     common-modulus claim: **positivity of `d` and `g` forces it** (the
     residue-cycle telescope of the quadratic coefficients sums to zero with
     nonnegative terms).
   - The grammar's two-way Mersenne split may be enlarged to **any** finite
     termwise monomial decomposition without enlarging the class (the odd part
     of `2^g-1` forces a zero exponent on one stream).
   - `ell` must be taken over the **`ell`-minimal presentation** for any
     threshold-FAIL verdict to be honest.
2. **The reach cell, in closed form.** For period `K`,
   `d_{Kn+s} = a_s n + b_s`, `g_{Kn+s} = c_s n + e_s`, `A = sum a_s > 0`,
   `C = sum c_s`, `M = A + C`, `alpha_s = sum_{r<s}(a_r+c_r)`,
   `psi_s = 3a_s - 2 alpha_s`, `p_s = alpha_s + a_s`,
   `L_s = M + psi_s - 2(B+E)`, `kappa_s = 3b_s - 2 beta_s`:
   - **score normal form** `B_{Kn+s} = -M n^2 + L_s n + kappa_s` (proved);
   - **eventually-pd residues**: lexicographic conditions on `(L, kappa)`
     (candidate proof);
   - **clearance** `Q = max(0, sigma*(s) n + tau*(s))`
     with `sigma*(s) = 2 p_s + max( max_{s'>s} psi_{s'}, max_{s'} psi_{s'} - 2M )`
     (candidate proof);
   - **DIV\*** iff `3^A > 2^{A+C}` (both directions; the negative direction via
     the exact carry recursion `u <- 3^d 2^{-d-g} u + (1 - 2^{-g})`);
   - **H1** iff `sigma*(s) > 0` at every eventually-pd residue — via
     [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]](E)'s tending
     iff, read live at tier 0.
   Both membership conditions are decidable finite integer computations in the
   **slopes alone**, never the intercepts.
3. **The threshold is a divergence-rate ceiling.** With `rho = A/M` the
   asymptotic 1-density and `rate = log_2(3) rho - 1`,
   `gamma = rate/(1+rate)`, so `gamma < Gamma(ell,0)` is exactly
   `rate < Gamma(ell,0)/(1-Gamma(ell,0))`, i.e.
   `log_3 2 < rho < 1/(log_2(3)(1-Gamma(ell,0)))`. The left endpoint is the
   sharp DIV* density floor; the window's width is `O(1/ell)`.
4. **Two new inhabitants (candidate proof, conditional on VW 1989).**
   `d_{2n}=n+D_0, d_{2n+1}=3n+D_1` with `g_{2n}=n+G_0, g_{2n+1}=n+G_1`
   (`ell=4`) and with `g_{2n}=G_0, g_{2n+1}=2n+G_1` (`ell=3`), for arbitrary
   `D_i, G_i >= 1`: both in DIV* and tending-H1, both with irrational 2-adic
   seed, hence no non-negative integer realizes any eventual tail.
5. **The chart's denominator-dominant row is EMPTY** — `DIV*` provably fails
   there.
6. **H1 is a real constraint on the collapsed class.** Census over `K <= 3`,
   slopes in `{0..4}`: 3246 DIV* classes, 219 fail H1; of the 3027 with both,
   only 1464 clear the threshold. Artifact:
   `evidence/resolve_reach_verify.py`; per-K DIV* split 8 / 152 / 3086;
   presentation-doubling probe (68 tuples): DIV*/H1 invariant, `ell`
   nondecreasing — consistent with R2 and the `ell`-minimality caveat.
7. **No-cancellation theorem (candidate proof).** The aggregated coefficient of
   every `q^Z` orbit of the collapse is nonzero, so `ell` IS the orbit count,
   unconditionally. Three steps: an orbit spans at most two consecutive levels
   (`B_s = B + sum_{r<=s} a_r` lies in an interval of length `A`); inside one
   level the 3-adic valuations `-W_s` are pairwise distinct (`W_s` strictly
   increasing because every `b_r >= 1`), with a `c_s = 0` pair combining to
   `X_s (1 - 2^{e_s}) != 0` because `e_s >= 1`; and the two-level valuation
   equation forces `max_H W - max_L W = -B`, impossible since `max_H W >= 1`
   and `max_L W <= B`. Consequence: `ell` cannot be lowered from inside the
   mechanism, and with R2 forbidding it from falling under refinement, both
   directions of the point-count lever are shut. The obstruction is the
   POSITIVITY OF THE DEPTH INTERCEPTS -- the Collatz side pinning the theta
   side -- not a 3-adic coincidence: the 3-adic half of the cancellation
   equation, `2A(W_s' - W_s) = D(B_s + B_s' - A)`, is satisfiable on its own.

## Chain link 4, restated exactly: the residue after the reach boundary

**Rung: partial result / candidate synthesis** (the constituent theorems
carry their own rungs: Theorem C, Theorem R, the no-cancellation theorem,
and the two families are candidate proofs — the last two conditional on
VW 1989; the chart arithmetic is exact).

L527 is untouched. This is a perimeter record for the one surviving instrument
family, not a transfer theorem: no argument here reaches an arbitrary
`DIV* AND H1` word, and the irrationality conclusions are conditional on the
published Vaananen-Wallisser theorem (Manuscripta Math. 65 (1989) 199-212,
article pp. 200-201), imported verbatim and never re-proved.

The named theta mechanism — block telescope, Mersenne split, residue
regrouping, q-difference merge, VW 1989 — has a MEASURED perimeter.
The obstruction to a general `DIV* ∧ H1` transfer separates into exactly
two surviving currencies plus one discharged one:

1. **Collapse currency (survives, syntactic).** The moves reach exactly
   the eventually quasi-affine schedules (Theorem C). Outside that class
   the failure is syntactic — quadratic run growth, quadratic gap growth,
   and the `⌊c(3/2)^i⌋` ray each fail the affine-residue test at every
   period — never a transcendence claim: another mechanism may represent
   those seeds; the named one cannot.
2. **Threshold currency (survives, and is quantitative).** Within the
   collapsed class the mechanism concludes exactly on the 1-density
   window `log_3 2 < ρ < 1/(log_2 3 · (1−Γ(ℓ,0)))`, width `O(1/ℓ)`,
   hugging the sharp DIV* density floor — equivalently the
   divergence-rate ceiling `rate < Γ/(1−Γ)`. Both point-count levers are
   SHUT: regrouping only refines orbits and lowers `Γ` (R2), and
   coefficient cancellation never occurs (the no-cancellation theorem —
   `ℓ` IS the orbit count, forced by positivity of the depth
   intercepts). The `ℓ`-minimality caveat binds every FAIL verdict; the
   affine escape strip `1 ≤ h, h/c ≤ θ₂` sits inside this currency as a
   known threshold-failure face; `ℓ ≤ 2K` with generic equality, so the
   reach shrinks as the word's minimal quasi-affine period grows. The
   only remaining lever on this currency is a strictly stronger
   Hermite–Padé input than VW's printed `Γ(ℓ,0)`. **The Hermite–Padé
   lane is RETIRED:** its
   print-subsumption branch is dead (the LS-2021 audit located the
   real→2-adic-aperiodicity gap), and the strip
   is covered at period 1 by the Rochev closure
   ([[research/spine_potential/g1_tower_kill_l527/leads/hankel_window_period_perimeter/_index|hankel_window_period_perimeter]]
   — period 1 is the reach in ANY encoding, with the measure-strength
   regression named there). Revival condition, exact: a stated
   period-≥2 aim paying the measured factor 2.2239 in the
   cyclotomic-dividend exponent at `m = 4`, or a measure-strength
   improvement past the named regression.
3. **Membership currency (DISCHARGED on the collapsed class).** On the
   whole quasi-affine class both cell conditions are closed integer
   criteria in the slope data alone: `DIV* ⟺ 3^A > 2^{A+C}` and
   `H1 ⟺ σ*(s) > 0` at every eventually-pd residue (Theorem R.1/R.2 via
   [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]](E), tier 0,
   read live). Consequently the denominator-dominant chart row is EMPTY
   (DIV* provably fails there), and the membership obligation survives
   only OUTSIDE the collapsed class — where it re-merges into currency 1.

**What a general-word transfer must therefore consume.** (a) To cross
currency 1: a variable-modulus / infinite-point theta theorem, a
higher-dimensional Mahler system, or another identity whose term grammar
carries non-quasi-affine second differences. (b) To cross currency 2 while
keeping these values: a strictly stronger approximation theorem on the
sub-threshold faces — more regrouping and coefficient bookkeeping are
proven dead ends. (c) Off the collapsed class it must re-prove membership
without closed criteria. (d) And in every case it must still consume
integrality of `ν(w)` — no finite positional window substitutes (the
[[theory/g1_tower/L600_post_tape_universality/_index|L600]] wall: this mechanism
is legal precisely because it reads the entire infinite tail).

**The quantified obstruction (the sharpest current form).** The mechanism
reaches a union over `(K, slopes)` of density slivers of width `O(1/ℓ)`
above `log_3 2`, while the enemy class runs up to density 1. Even inside
the quasi-affine `DIV* ∧ H1` corner the coverage is partial: of 3246 DIV*
slope classes (K ≤ 3, slopes ≤ 4, unit intercepts), 219 fail H1, and only
1464 of the 3027 survivors (48%) clear the VW threshold. H1 is a real
constraint on the cell, with the clean signature `σ*(s) ≤ 0` at an
eventually-pd residue. The remaining distance to the kill is: every
`DIV* ∧ H1` word outside this measure-zero union — with the two exhibited
families (`ℓ = 3` and `ℓ = 4`, arbitrary positive intercepts) proving the
covered side is genuinely inhabited (TIF\*
([[theory/g1_tower/L601_tape_infinitude_form/_index|L601]]) holds there: those
words are NOT counterexample words, conditional on VW).

**Cross-checks, stated loud.**

- *L600 wall:* legal — infinite-tail instrument, not a positional window.
- *G1 design law:* respected — the construction data `(K, a_s, b_s, c_s,
  e_s)` are explicit and priced; outside the class the method records
  collapse failure rather than smuggling a universal inequality.
- *Escape strip:* placed inside currency 2 as a threshold-failure face;
  R2 + no-cancellation prove the named moves cannot move it.
- *Sign-site:* the `+1` is spent three ways — the telescope constant
  `−1`, the Mersenne weight `2^{g_i}−1` that creates the points, and
  VW's own inhomogeneity `f(qx) = xf(x)+1`; the linear form the
  irrationality contradiction kills contains those coefficients, so the
  argument genuinely spends the site (verified against the printed
  functional equation, VW p. 199).

The threshold currency's sole-lever sentence is measured further:
the strongest located print — Rochev 2011 Theorem 1.1, already p-adic
and m-point — buys exactly the period-1 (two-point) quasi-affine
fibers, whole-corridor and indeed whole-quadrant, and the period-p
demand is priced exactly (the `m = 2p` bridge, the `s ≤ 2` perimeter,
and the dividend-exponent deficit per period) on
[[research/spine_potential/g1_tower_kill_l527/leads/hankel_window_period_perimeter/_index|the perimeter lead]],
serving
[[research/spine_potential/g1_tower_kill_l527/routes/cyclotomic_hankel_2adic_window/_index|the cyclotomic-Hankel route]].

**Fences carried.** Every irrationality statement is conditional on VW
1989 (imported, hypothesis-checked at page level; the proof pp. 201–212
is NOT audited). The negative face of Theorem C is syntactic. The unsplit
(Bang) paragraph remains the classification's highest-risk joint — the
split-only theorem, which the three witnesses and this residue need, is
safe regardless. No claim here moves L527: this is the exact price list
of chain link 4, not a payment.

## Fences

- Every irrationality statement carries the VW conditionality.
- The negative face is syntactic: outside the class the named moves fail; no
  claim is made that no theta or Mahler representation exists.
- The `ell`-minimality caveat binds every FAIL verdict.
- Items 2, 3, 5, 6, 7 are single-author work and carry the
  same candidate-proof rung; independent audit is owed.
- Lemma B's lexicographic tie branch and Lemma C's exact value were
  additionally exercised by a second, independent implementation
  on every lex-tie schedule of the census (380 schedules including non-unit
  intercepts, 14,391 anchors, complete quadratic-envelope brute-force
  horizons): 0 mismatches; Lemma B's condition (ii) binds on 181 of them.
  L577(A) was re-verified against all-times records on a fourth independent
  tape implementation.
- A fourth independent adversarial audit re-implemented Lemmas A-C, Theorem R,
  and the no-cancellation aggregation independently on fresh K=4 ground (260
  schedules, 145,600 anchors, complete brute-force pd/clearance with exact
  quadratic-envelope horizons): 0 mismatches, 0 vanishing orbits with ell
  running to 8; Lemma B's condition (ii) binds on 53 of them
  (evidence/audit_k4_reach.py).
- What survives of the presentation caveat: cancellation cannot lower `ell` for
  a given presentation, so only the choice of a coarser (minimal-period)
  presentation can -- a finite decidable question, flagged for a separate claim.

## Re-run

```sh
python3 evidence/main.py
```

Exits 0 only if all eight runs pass and every driver's output closes on
its all-green status line.
