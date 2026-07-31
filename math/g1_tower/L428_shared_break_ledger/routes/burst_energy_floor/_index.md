---
name: g1_tower/L428_shared_break_ledger/routes/burst_energy_floor
desc: |
  The cumulative burst-energy floor: for any N distinct block depths
  below the certified-CF horizon of log2(3), the summed per-block
  demand is at least quadratic in N over the range — the only
  instrument shape that survives adversarial, history-conditional
  depth ramps. Carrier is a published count pigeonhole; the companion
  Legendre rigidity forces every sub-Legendre-cheap depth onto a
  convergent-denominator progression. Closes the burst gap's
  cumulative face onto one named object: the sqrt-occupancy law.
tags: []
sources: []
status: open
created: 2026-07-30T04:30:00Z
updated: 2026-07-30T04:30:00Z
---

# g1_tower/L428_shared_break_ledger/routes/burst_energy_floor

[[g1_tower/L428_shared_break_ledger/routes/_index|..]]

***

**Status: open route (tier-0 throughout). Serves map gap g1 (the demand
rate law) at the
[[g1_tower/L428_shared_break_ledger/routes/dlog_linear_forms_trichotomy/_index|trichotomy route]]'s
named burst gap — the cumulative face. H2-FLAGGED throughout: every
display below is (N, X)-quantified (sizes, never TENDING); the route is
fragment/shared currency by the door's clause 2 until its occupancy gap
is closed with the TENDING quantifier consumed there.**

Lens: R (certified `dist(D·L3, Z)` floors from the continued fraction of
`L3 = log2 3`) vs Z_2 (the block depth word); transfer identity the block
telescope of L579(vi) composed through THEOREM U (L379, tier 1, fenced to
the hop identity); sign-site: accumulated carry positivity `ε_C > 0`
one-sides every per-block display (each block cost `B + W/X ≥ F(D)`,
`F(D) = ln2·dist(D·L3, Z)`, is a genuine cost, not an absolute value,
because L579(vi)'s telescope error is positive at the Mersenne carry
`2^g − 1 ≥ 1`), so summed per-block floors are cancellation-free. The
floor itself reads a positional depth multiset — its one-sidedness is
inherited per block, never manufactured by the floor.

## The floor (the route's first display; mint-sized, carriers fetched)

Published carrier, verbatim (B. Borda, *Remarks on sums of reciprocals of
fractional parts*, arXiv:2305.07394, p. 4, inside the proof of Theorem 3;
PDF SHA-256 `b2120ab4d4d4247b7b6df1657583a65d9360eb2c2c4be13f3ea216092175a455`;
any irrational α, any K ≥ 0, `q_K ≤ N < q_{K+1}`):

> For any 1 ≤ n < n′ ≤ N we have 1 ≤ n′ − n < q_{K+1}, hence by the best
> rational approximation property of continued fraction convergents,
> ‖n′α − nα‖ ≥ ‖q_K α‖ ≥ 1/(2q_{K+1}). The pigeonhole principle thus
> shows that |{1 ≤ n ≤ N : ‖nα‖ ≤ t}| ≤ 4q_{K+1} t + 1.

Two lines follow (rearrangement: the k-th smallest of `‖nα‖` over
`n ≤ X` is `≥ (k−1)/(4q_{K+1})`): **for ANY N distinct positive depths
`D_1 < … < D_N ≤ X` below the certified-CF horizon of L3,**

    Σ_{n≤N} F(D_n) ≥ ln2·N(N−1)/(8·q_{K+1}(L3)) ≥ ln2·N(N−1)/(8·(a_max+2)·X),

`q_K ≤ X < q_{K+1}`, `a_max` the certified partial-quotient ceiling (the
trichotomy route's certified-CF section; L328's harness, tier 1 behind
the ladder; above the horizon the floor degrades polynomially through
L328's measure, never vanishing). Certification state, honest: the
raw-power harness certifies 14 terms today (`a_max = 23` through
`q = 190537`, so `c = 2(a_max+2) = 50` there — 28× below Ellison's
printed 1404), and the floor `F(D) ≥ ln2/(50·D)` is verified exactly,
zero violations, on `13 ≤ D ≤ 3000` with the planted-quotient mutation
firing (probe record); raw-power certification is infeasible past
exponent ~10^7 (a `q > 10^100` certificate would need `10^100`-bit
integers), so the deep horizon needs a certified-interval Lehmer-style
CF route or a source-carried import of a published deep computation —
an open route item, not a wall. QUADRATIC in N — on a full-density ramp
this is linear in X where the summed per-depth certified floor is only
logarithmic: the count bound prices the k-th cheapest block at
`k/(8q_{K+1})`, not at the worst case. Inhomogeneous variant at any fixed
shift γ (moving/shifted targets): Beresnevich–Leong, arXiv:1712.03758
Corollary 1 (SHA-256
`471c16d7c38811d85b1d88a33617be014b17c0a79c47ff7c43a88721db04ffa8`,
all constants printed, all irrational α) + Cauchy–Schwarz, one log worse.

The floor is the only instrument surveyed that survives the adversarial
clause: it reads the realized depth multiset only (count and range) —
selection rule, history, and conditioning are irrelevant. Survey
observations (exact-shape, recorded): measured min-mass over the N
cheapest depths ≈ `N²/(4X)` at `(X, N)` through `(10^6, 1000)` — the
floor is nearly sharp; composed through the telescope it charges the
`g ≡ 1` escape schedule (`d_n = n + 2`) linearly (`ln2·N/4` within 0.4%)
while staying silent on both record-margin schedules and on the
near-critical staircase (log-sparse ramp; no false fire) — the killed
cheap-window lane is untouched (nothing charges run length).

## Legendre rigidity (the R → Z_2 bridge; published)

Verbatim (Borda p. 6, via Legendre's theorem, Khinchin *Continued
Fractions* p. 30): for `q_k ≤ n < q_{k+1}`,

> If ‖nα‖ < 1/(2n), then … we have q_k | n.

At L3: **every block depth whose demand dips below the Legendre line
`ln2/(2D)` has its depth an exact MULTIPLE of the certified rung `q_k`
of its CF window** — cheapness at Legendre level is divisibility, not an
interval condition. So the enemy's only summable-F-mass depth schedules
ride the rigid countable progression family `∪_k q_k·Z`, handed to the
2-adic coset demand as an exact divisibility target (`q_k | D_n` against
`v_2(3^{D_n}·m_n + 1) = D_{n+1} + 1`) — the
[[g1_tower/L428_shared_break_ledger/leads/quantized_record_improvement/_index|quantized_record_improvement]]
lead's missing rigidity half acquires a published brick, and the growing
target codimension of the demanded coset against this rigid family is
the one live slack source in the pointwise-digit genre (the calibration
screen's terms). Survey census: 11 of the 1000 cheapest depths ≤ 10^6
are sub-Legendre, all 11 rung multiples.

## The walls the route respects (recorded so nobody re-walks)

1. **The rung-ramp wall (structural; elementary).** The convergent-rung
   ramp `d_n = q_n(L3)` carries TOTAL cumulative mass
   `Σ_k ‖q_k·L3‖ = 0.70083518…` (certified rungs; tail `< 10^{−10}` by
   `q_{k+2} ≥ 2q_k`) — an infinite strictly-increasing depth ramp with
   under half a nat of total F-demand. No divergent cumulative floor on
   ARBITRARY enemy ramps can exist; every display above is
   (N, X)-window-quantified exactly for this reason. This is the
   cumulative completion of the printed per-block dip wall (Ellison's
   `F(D) ≍ 1/D` infinitely often, the trichotomy route's Ellison-leg
   fidelity block).
2. **The geometric face.** On staircase ramps (`d_{n+1} = ⌈d_n·L3⌉`) the
   mass is a powers-mod-1 (Mahler-class) object: the door's killed
   cheap-window lane (Gelfond–Schneider + Kronecker–Weyl) walls every
   finite-cap statement; the route routes AROUND the staircase via
   L579(iv) self-termination — it prices exits, never the regime.
3. **Counting oscillates both ways, certified.** The one-sided
   bounded-remainder criterion (Ying–Zheng arXiv:2210.08441 Theorem 1.2,
   SHA-256
   `d29223ab7afc0fd6b38032e9e3baded174a2fbe372b4b06fa8f3fdde6798f44` —
   one-sided boundedness of the local discrepancy iff a CF-divisibility
   `k | q_{m+2n}` holds on a parity-anchored tail) certifiably FAILS at
   L3's dyadic windows (odd `q_k` at both parities on the certified
   ladder): the cheap-window counting function oscillates unboundedly in
   BOTH directions — no bar design may assume one-sided-bounded
   cheap-depth counts, and no enemy model may assume the reverse.
   (Sharpens the Kesten unbounded-remainder record already held on the
   quantization support material.)

## The composition target (the route's one open gap, named)

**The sqrt-occupancy law.** Composed through the telescope, the floor
converts "many blocks at bounded range" into linear demand; what no held
row supplies is the occupancy input: that a divergent H1 tail must
realize block-depth occupancy `N(X) ≫ √X` per late dyadic scale
(equivalently `Σ_j N_j²/2^j = ∞`). The TENDING quantifier must be
consumed exactly there (with clearance merely unbounded, low-Q epochs
recur and occupancy resets — the composition opens nothing weakened,
checked mechanically). Candidate suppliers, in corpus order: the
trichotomy route's Target-B per-block ratchet (bank-level control →
per-scale block counts); exit recurrence via L579(iv) (the regime
self-terminates, so log-sparse ramps cannot be tails — but recurrence
is not occupancy); the 2-adic coset coupling against the Legendre
progressions above. The floor cannot manufacture per-window
`φ(Q) → ∞` — `F ≤ (ln2)/2` is bounded; any consumer files under the
obstruction record's shape (i), consuming the infinite tail. First
measured wall (the route's first probe, posed): rerun the break-ledger
block census recording per orbit the occupancy statistic
`(N(X) per dyadic scale, Σ dist(D·L3, Z))` against the floor and the
rung-divisibility census of realized sub-Legendre blocks — if realized
divergence-candidate schedules cannot reduce per-scale occupancy below
`√X` without leaving the coset-admissible word set, the gap acquires
its first wall. The census ran (exact rational brackets throughout,
exit 0): 100,554 deduplicated seeds, 7.65·10^6 T-transitions, 364,232
raw blocks; all 191,238 realized orbit-scale floor comparisons
certified with zero violations; realized sub-Legendre depths
`D ∈ {2, 5, 12}` all rung-divisible with the planted `q_k + 1` divisor
mutation firing 3/3. The convergent control thins rapidly at late
scales (`j = 4`: 27 records, every `N_j = 1`; realized depths reach
only `D = 20`) — the harness, floor, and rung bookkeeping hold, the
first wall is measured, and the TENDING occupancy gap itself is
untouched: no convergent sample reaches the divergent tail (the
structural sampling obstruction), so the wall constrains bar designs,
never supplies the occupancy input.

## Posed sub-problem (mint-sized; no new imports)

Mint the floor + stratification as one row with runnable evidence:
(1) certify the ladder and `a_max` to the working horizon (the
trichotomy route's certified-CF harness extension — shared cost);
(2) verify the floor and its sharpness enemy on exact integer brackets
(`‖d·L3‖` via `3^d`-vs-`2^p` comparisons, no floats), including the
rung-multiple stacking optimum; (3) the occupancy census above.
Acceptance: zero floor violations on the battery; escape schedule
charged linearly; record-margin schedules and staircase silent;
mutation control (a planted wrong partial quotient) fires. Complementary
fragment pairing: the trichotomy route's Fragment A (2-adic cap,
polylog loss, g-bounded tails) and this floor (no gap hypothesis, dense
ramps) have complementary failure modes — a consumer pigeonhole can run
them in tandem; the uncovered face is exactly the sparse-unbounded-gap
corner of the occupancy gap.
