---
name: research/g1_tower/shared_break_ledger_l428/routes/burst_energy_floor
desc: |
  The cumulative burst-energy floor: for any N distinct block depths
  below the certified-CF horizon of log2(3), the summed per-block
  demand is at least quadratic in N over the range — the only
  instrument shape surviving adversarial history-conditional depth
  ramps. Carrier is a published count pigeonhole; the companion
  Legendre rigidity forces every sub-Legendre-cheap depth onto a
  convergent-denominator progression. Closes the burst gap's
  cumulative face onto the sqrt-occupancy law.
tags: []
sources:
  - "C. Hercher, There are no Collatz m-cycles with m <= 91, J. Integer Seq. 26 (2023), Art. 23.3.5 = arXiv:2201.00406v3; Lemma 22 (held: library/hercher_2023_no_mcycles_91/hercher_2023_no_mcycles_91.pdf)"
  - "J. Simons, B. de Weger, Theoretical and computational bounds for m-cycles of the 3n+1 problem, Acta Arith. 117 (2005) 51-70; elaborated v1.44 (2010) SS6.2 (carded: library/simons_de_weger_2010_mcycles_bounds) -- champion table reproduced at printed strength and retired as an import (even-index-only)"
  - "D. H. Lehmer, Euclid's algorithm for large numbers, Amer. Math. Monthly 45 (1938) 227-233; R. P. Brent, Computation of the regular continued fraction for Euler's constant, Math. Comp. 31 (1977) 771-777 (the certified digits -> certified quotients template)"
status: open
created: 2026-07-30T04:30:00Z
updated: 2026-10-19T01:45:17Z
---

# research/g1_tower/shared_break_ledger_l428/routes/burst_energy_floor

[[research/g1_tower/shared_break_ledger_l428/routes/_index|..]]

***

**Status: open route (tier-0 throughout). Serves map gap g1 (the demand
rate law) at the
[[research/g1_tower/shared_break_ledger_l428/routes/dlog_linear_forms_trichotomy/_index|trichotomy route]]'s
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
fractional parts*, arXiv:2305.07394, p. 4, inside the proof of Theorem 3,
carded at
[[../library/borda_2023_reciprocals_fractional_parts/theorem_3|Borda (2023), Theorem 3]]
with the page-4 passage transcribed verbatim, claims checked, proof not
verified;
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
L328's measure, never vanishing). Certification state: the raw-power
harness certifies 14 terms (`a_max = 23` through `q = 190537`, so
`c = 2(a_max+2) = 50` there — about 39× below `1932 = 2(964+2)`, the
value over the denominators up to `10^{160}` that
[[../library/ellison_1971_theorem_pillai/_index|Ellison (1971)]] covers
on page 12-07; the `1404 = 2(700+2)` from the print's partial-quotient
bound 700 is wrong, since log 2/log 3 has `a_231 = 964` in that range),
and
the floor `F(D) ≥ ln2/(50·D)` is verified exactly, zero violations, on
`13 ≤ D ≤ 3000` with the planted-quotient mutation firing (probe
record). **The deep horizon is closed in substance — the
certified-interval Lehmer route, executed.** The mechanism is the
corpus's own, already consumed at claim rows twice (L376, tier 1,
whose evidence certifies the CF of L3 through index 530 by
dual-bracket agreement on `tools.core.exactlog`'s exact enclosure;
L372, tier 0, whose necklace harness reaches depth 2997); its
correctness rests on the cylinder step of a held published proof
(Hercher 2023, page 15, the opening of the proof of Lemma 22: every real
strictly between two reals sharing a quotient prefix shares that prefix,
so an enclosure whose endpoints agree certifies the agreed prefix; the
lemma's statement is the smallest-denominator corollary; lineage Lehmer
1938, Brent 1977).
Executed at the full published-table horizon: 229,484
certified partial quotients of L3 from a 786,432-bit enclosure computed
by TWO independent certified sources (exact-rational atanh binary
splitting with a three-line geometric tail lemma; MPFR directed
rounding), lockstep-Euclid streams agreeing on their whole common
prefix, verified in one shot by a division-free continuant cylinder
straddle with a firing mutation battery (planted quotient errors
shallow and deep all rejected). Cost law, measured: 3.427 bits/term,
6.64 bits per decade of horizon, ~8 s total — the old raw-power wall
(`10^100`-bit integers) was an artifact of materializing exponents; the
interval route needs `~2·log₂q` bits. The certified all-parity champion
ladder (n, a_n): (0,1), (3,2), (5,3), (7,5), (9,23), (14,55),
(218,100), (230,964), (330,2436), (528,3308), (2764,4878), (4312,8228),
(18287,24477), (21150,59599), (122416,104733), (169725,698813). The
resulting **champion step law** — per window `F(D) ≥
ln2/((a_{K+1}+2)·D)`, uniform headline forms `F(D) ≥ ln2/(114·D)` for
ALL `D ≤ 1.31·10^106` (the entire q_217 consumption scale, 12× below
Ellison) and `F(D) ≥ ln2/(1,397,630·D)` out to `5.30·10^118378` —
versus the L328 fallback's 12.3 orders of floor lost per depth decade.
The Legendre-rigidity rung family below deepens from 13 to 229,483
certified rungs. Import disposition: the published champion table
(Simons–de Weger 2005/2010 §6.2, carded) is REPRODUCED exactly at printed
strength (nine champion rows, three q-magnitudes — a fidelity
certificate its printed-strength consumers inherit) and RETIRED as an
import: the printed table is even-index-only by its authors' Lemma-9
use, while the floor's window constant is parity-blind — the all-parity
maximum over the same range is a_169725 = 698,813, 6.7× the printed
104,733, so a trusting import would have been materially false for the
floor. Champion honesty: no theorem bounds a_max(T) for L3; champions
are empirical and Gauss–Kuzmin-typical on the certified range; the step
law, not one uniform c, is the honest object, re-certified at every
horizon extension. QUADRATIC in N — on a full-density ramp
this is linear in X where the summed per-depth certified floor is only
logarithmic: the count bound prices the k-th cheapest block at
`ln2·(k−1)/(4q_{K+1})`, not at the worst case. Inhomogeneous variant at
any fixed shift γ (moving/shifted targets): Beresnevich–Leong, arXiv:1712.03758
[[../library/beresnevich_leong_2017_inhomogeneous_shifted/corollary_1|Corollary 1]]
(all constants printed, all irrational α) + Cauchy–Schwarz, one log worse.
The corollary is carded (claims checked; proof not verified); its sum
omits the closest index `n*`, whose term is unbounded, and the
Cauchy–Schwarz step is the route's, not the paper's.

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

Verbatim (Borda p. 6, carded at
[[../library/borda_2023_reciprocals_fractional_parts/theorem_4|Borda (2023), Theorem 4]]
with the page-6 step transcribed, claims checked, proof not verified; via
Legendre's theorem, Khinchin *Continued Fractions* p. 30
([[../library/khinchin_continued_fractions/theorem_19|Theorem 19]])): for
`q_k ≤ n < q_{k+1}`,

> If ‖nα‖ < 1/(2n), then … we have q_k | n.

Cautions against the prints: the ellipsis elides Borda's citation "by
Legendre's theorem [26, p. 30]", so the Khinchin pointer is Borda's; and
the divisibility form `q_k | n` is Borda's restatement, not Khinchin's
wording — Theorem 19 says that an irreducible `a/b` with
`|α − a/b| < 1/(2b²)` is a convergent of α.

At L3: **every block depth whose demand dips below the Legendre line
`ln2/(2D)` has its depth an exact MULTIPLE of the certified rung `q_k`
of its CF window** — cheapness at Legendre level is divisibility, not an
interval condition. So the enemy's only summable-F-mass depth schedules
ride the rigid countable progression family `∪_k q_k·Z`, handed to the
2-adic coset demand as an exact divisibility target (`q_k | D_n` against
`v_2(3^{D_n}·m_n + 1) = D_{n+1} + 1`) — the
[[research/g1_tower/shared_break_ledger_l428/leads/quantized_record_improvement/_index|quantized_record_improvement]]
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
   `F(D) = O(1/D)` infinitely often, part (1) of the theorem on page
   12-08, which prints the dip only and no matching lower bound; the
   trichotomy route's Ellison-leg fidelity block).
2. **The geometric face.** On staircase ramps (`d_{n+1} = ⌈d_n·L3⌉`) the
   mass is a powers-mod-1 (Mahler-class) object: the door's killed
   cheap-window lane (Gelfond–Schneider + Kronecker–Weyl) walls every
   finite-cap statement; the route routes AROUND the staircase via
   L579(iv) self-termination — it prices exits, never the regime.
3. **Counting: no one-sided bound is in sight.** The one-sided
   bounded-remainder criterion (Ying–Zheng arXiv:2210.08441
   [[../library/ying_zheng_2022_bounded_remainder/theorem_1_2|Theorem 1.2]] —
   one-sided boundedness of the local discrepancy iff a CF-divisibility
   `k | q_{m+2n}` holds on a parity-anchored tail) is an eventual
   condition, so no finite ladder decides it at L3's dyadic windows: the
   certified ladder has odd `q_k` at both index parities up to its last
   indices, so no tail starting inside the certified range qualifies, but
   two-sided unbounded oscillation of the cheap-window counting function
   is the expected reading, not a certified one — no bar design may
   assume one-sided-bounded cheap-depth counts, and no enemy model may
   assume the reverse. (Extends the Kesten unbounded-remainder record
   already held on the quantization support material.) The criterion is
   carded (claims checked; proof not verified); as printed it concerns the one-sided
   interval `[0, c)` of `{jα}` with starting point `θ = 0` and `c = h/k`
   in lowest terms — the transfer to the symmetric window `‖jα‖ ≤ t` and
   the choice of a dyadic `k` are the route's steps, not the paper's.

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
(1) the certified ladder to the working horizon — DE-RISKED, spec
fixed: default evidence tier re-runs only in-corpus primitives
(`log2_enclosure(3, 6700)` + the L376 dual-bracket pattern + the
division-free continuant verifier) at horizon `10^1000` in under a
minute; a `--deep` tier reproduces the full 229,484-term horizon
(needs the three-line atanh tail lemma as a second in-corpus enclosure,
or gmpy2 as substrate — both enclosures, prefix agreement demanded);
acceptance battery, all demonstrated firing: raw-power anchor of the
first 14 terms, filed `c = 50` reproduced below `q_13`, the SdW
nine-row agreement, verifier rejecting planted single-term mutations
shallow and deep, narrow-enclosure prefixes staying honest;
(2) verify the floor and its sharpness enemy on exact integer brackets
(`‖d·L3‖` via `3^d`-vs-`2^p` comparisons, no floats), including the
rung-multiple stacking optimum; (3) the occupancy census above.
Acceptance: zero floor violations on the battery; escape schedule
charged linearly; record-margin schedules and staircase silent;
mutation control (a planted wrong partial quotient) fires. The
certified stream is simultaneously L618's index data at depth (every
depth-continuant display poseable at certified indices `r < j ≤
229,484` without materializing a 2-3 power) and the cross-level divisor
law's enumeration input — one artifact, three consumers. Complementary
fragment pairing: the trichotomy route's Fragment A (2-adic cap,
polylog loss, g-bounded tails) and this floor (no gap hypothesis, dense
ramps) have complementary failure modes — a consumer pigeonhole can run
them in tandem; the uncovered face is exactly the sparse-unbounded-gap
corner of the occupancy gap.
