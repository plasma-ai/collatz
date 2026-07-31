---
name: spine_potential/L527_g1_tower_kill/leads/hankel_window_period_perimeter
desc: |
  The measured perimeter of the 2-adic cyclotomic-Hankel window
  (candidate proofs P1-P7): Rochev (1.13) covers the corridor iff
  s <= 2, so two Tschakaloff points are maximal (P1); a period-p
  quasi-affine schedule needs exactly 2p points at one modulus (P2);
  the covered sub-corridor is log_2(3)/T(2p) - 1 < H/C < log_2(3) - 1,
  so period 1 alone is whole-corridor and the reach shrinks
  monotonically (P3); the perimeter is encoding-robust -- Rochev's own
  degree trick (d = p, s = 2) improves the threshold at every p >= 2
  and still fails (P4); against the DIV*-free tape-form target the
  instrument covers the whole positive quadrant and the uncovered set
  is a low band that swallows the corridor as p grows (P5); the R1
  family's H1 boundary is exactly 3c > 2h, unconditional (P6); and
  TIF*_min holds restricted to the whole R1 family, conditional on
  the Rochev import and frozen R1(a) (P7). The successor demand is
  priced: period 2 costs a factor 2.2239 in the cyclotomic-dividend
  exponent at m = 4.
tags: []
sources: []
status: open
created: 2026-07-31T15:10:00Z
updated: 2026-07-31T15:10:00Z
---

# spine_potential/L527_g1_tower_kill/leads/hankel_window_period_perimeter

[[spine_potential/L527_g1_tower_kill/leads/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/hankel_window_period_perimeter/derivation_p6|derivation_p6]]: The P6 derivation: the run-start reduction (Lemma 1), the finite
window (Lemma 2), the late-block pd characterization (Proposition 3),
the H1 boundary WordH1(v) iff 3c > 2h (Theorem 4), and the
composition theorem restricting TIF*_min to the R1 family (Theorem 5
= P7). Author-recorded candidate-proof material.

[[spine_potential/L527_g1_tower_kill/leads/hankel_window_period_perimeter/evidence/_index|evidence/]]: Seven drivers: the exact (m,s) perimeter with rational certificates;
the period-p bridge verified against the L601 carry recursion at
p = 1..6 with mutation controls; the period-graded reach law; the
two-encoding robustness check; the DIV*-free widening; the H1
boundary against the kernel definitions (20418 checks); and a third
independent implementation of R1(a). main.py aggregates with
content-sense gates on each driver's printed verdict (exit 0 =
green).

***

**Status: open lead, tier 0 (author-recorded); candidate proof
throughout. P6 is unconditional; every irrationality clause is
conditional on Rochev 2011 Theorem 1.1 (UNVERIFIED-IMPORT — statement
verified from the primary page images, proof unaudited on this tree)
and on THEOREM R1(a) of the frozen ramp lead
([[spine_potential/L527_g1_tower_kill/leads/tschakaloff_ramp_seed_irrationality/_index|tschakaloff_ramp_seed_irrationality]]),
a tier-0 carrier, cited never promoted. Inputs read live:
[[g1_tower/L601_tape_infinitude_form/_index|L601]] (proved, tier 0 —
the seed, the telescope, the kernel `WordH1`),
[[g1_tower/L577_anchor_clearance_reduction/_index|L577]] (proved,
tier 1), and
[[spine_potential/L687_tape_form_g1_horn_minimal/_index|L687]]
(proved, tier 0, kernel-backed
`Collatz.L601.l527_iff_tifStarMinimal`).**

The 2-adic cyclotomic-Hankel window that closes the R1 corridor
([[spine_potential/L527_g1_tower_kill/routes/cyclotomic_hankel_2adic_window/_index|the route]])
has an exactly computable perimeter, and the perimeter is the wall on
this flank. Two Tschakaloff points are the most the printed threshold
affords, and two points are exactly one period of run/gap schedule.
The lead records the perimeter, the bridge that converts schedule
period into point count, the graded reach law they compose to, the
successor demand a stronger print must meet, and the R1 family's
exact H1 boundary with the family-restricted TIF\*_min closure it
completes.

## THEOREM P1 — the threshold's perimeter is `s ≤ 2` (candidate)

In Rochev 2011 Theorem 1.1 at `P(y) = y`, `Q = 1` (so `d = 1`,
`δ₀ = 1`, `P(1) ≠ 0`), write

    T(m; s₁…s_m) = (2d/3 + α)/(2d/3 − γ),   s = Σ_j s_j,
    α = (2s + 1/d)/(6s²),  β = (2s + 3/δ₀)/(6(s + 1/δ₀)²),
    γ = β + Z(m+2, s+1) + Z(m+2, s+2)

for the (1.13) threshold. Then `T` is strictly decreasing in `m` at
fixed `s` (because `Z(a,b)` decreases in `a`) and strictly decreasing
in `s` (because `α`, `β` and both `Z` terms do), and

> **`T(m; s₁…s_m) > log₂3` if and only if `s ≤ 2`.**

Since `m ≤ s`, the point count satisfies `m ≤ 2`: **the two-point
case is maximal.** The covered configurations are exactly
`(m,s) ∈ {(1,1), (1,2), (2,2)}`.

| `m` | `s_j` | `s` | `α` | `β` | `γ` | `T` | covers `Λ < log₂3`? |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1/2 | 5/24 | 0.261344682 | 2.878370063 | yes |
| 1 | 2 | 2 | 5/24 | 7/54 | 0.160482280 | 1.728619102 | yes |
| 2 | 1,1 | 2 | 5/24 | 7/54 | 0.156142936 | 1.713926206 | yes |
| 1 | 3 | 3 | 7/54 | 3/32 | 0.115246667 | 1.444083090 | **no** |
| 2 | 2,1 | 3 | 7/54 | 3/32 | 0.111748841 | 1.434980568 | **no** |
| 3 | 1,1,1 | 3 | 7/54 | 3/32 | 0.109736084 | 1.429794522 | **no** |
| 2 | 2,2 | 4 | 3/32 | 11/150 | 0.088144616 | 1.314412589 | **no** |
| 4 | 1,1,1,1 | 4 | 3/32 | 11/150 | 0.084041965 | 1.305156929 | **no** |
| 6 | 1×6 | 6 | 13/216 | 5/98 | 0.056799950 | 1.191820823 | **no** |

The `(m,s) = (2; 2,2)` row uses (1.11)'s FIRST leg,
`γ = β + 5/32 − 289/(900π²) − Z(4,1)`, and fails as well — so the
perimeter is not an artefact of one leg of (1.11).

**Exact certificates, no floating point.**

- `m = 2, s = 2` covers: `γ > β = 7/54` gives
  `T > (7/8)/(2/3 − 7/54) = 189/116`; `189/116 > 8/5` because
  `945 > 928`; `8/5 > log₂3` because `3^5 < 2^8`.
- `m = 3, s = 3` fails: `π² > 9` with `Σ_{n≥0} f(n) ≤ f(0) + ∫₀^∞ f`
  gives `Z(5,4) < (1/16 + 1/20)/9 = 1/80` and
  `Z(5,5) < (1/25 + 1/25)/9 = 2/225`, so
  `γ(3) < 3/32 + 1/80 + 2/225 = 829/7200` and
  `T(3) < (7/8)/(2/3 − 829/7200) = 17200/11913 < 3/2 < log₂3` (last
  step `3² > 2³`).

## THEOREM P2 — the period-to-points bridge: period `p` needs exactly `2p` points (candidate)

Let `p, C, H ≥ 1` and `D_t, G_t ≥ 1` for `0 ≤ t < p`, and let `v` be
the parity word whose blocks are

    d_{pi+t} = D_t + C·i,     g_{pi+t} = G_t + H·i     (i ≥ 0, 0 ≤ t < p)

— an eventually-affine (quasi-affine) run/gap schedule of period `p`.
Put

    q' = 3^{pC}/2^{p(C+H)},        σ = 2^{C+H}3^{−C},
    μ  = 2^{Σ_t (D_t+G_t)} 3^{−Σ_t D_t},
    κ_t = 2^{Σ_{t'<t}(D_{t'}+G_{t'})} 3^{−Σ_{t'<t} D_{t'}}   (κ₀ = 1),
    x_t = μσ^t,   w₀ = 2^{H−G_{p−1}},   w_t = 2^{−G_{t−1}} (t ≥ 1).

Then in `ℤ₂`, with `f = f_{q'}` the Tschakaloff series at modulus
`q'`, the [[g1_tower/L601_tape_infinitude_form/_index|L601]] seed of
`v` is

    ν(v) = −1 − [ x₀f(x₀) + Σ_{t=1}^{p−1} κ_t(1 + x_t f(x_t)) ] +
           [ w₀x₀2^{−H}f(x₀2^{−H}) +
             Σ_{t=1}^{p−1} w_tκ_t(1 + x_t2^{−H}f(x_t2^{−H})) ].

So `ν(v)` is a `ℚ`-rational combination of `1` and the **`2p`**
values of `f_{q'}` at `{μσ^t, μσ^t2^{−H} : 0 ≤ t < p}`, all at the
**single** modulus `q'`.

*Derivation.* With `A_j = Σ_{k<j} d_k`, `r_j = Σ_{k<j}(d_k+g_k)`,
`D = Σ_t D_t`, `M = Σ_t (D_t+G_t)`, `D_{<t} = Σ_{t'<t}D_{t'}`,
`M_{<t} = Σ_{t'<t}(D_{t'}+G_{t'})`:

    A_{pi+t} = iD + pC·i(i−1)/2 + D_{<t} + tCi,
    r_{pi+t} = iM + p(C+H)·i(i−1)/2 + M_{<t} + t(C+H)i,

so `E_{pi+t} := 2^{r}3^{−A} = κ_t(μσ^t)^i (q')^{−C(i,2)}`. Summing
`Σ_{i≥0} y^i(q')^{−C(i,2)} = f_{q'}(q'y) = 1 + y f_{q'}(y)` — the
`q`-inhomogeneity, i.e. the sign-site — class by class in the
telescope `ν = −1 − Σ_{j≥1}(1 − 2^{−g_{j−1}})E_j`, with the `t = 0`
class starting at `i = 1` and the others at `i = 0`, gives the
display. The Mersenne weight contributes the factor `2^{−Hi}`, which
sends `x_t ↦ x_t2^{−H}`: that is what doubles `p` into `2p`.

**Hypothesis (i) is satisfied for every `p`.** `σ = Q^{−1}` for
`Q = 3^C/2^{C+H}`, and `q' = Q^p`, so `(q')^ℤ = Q^{pℤ}`. A ratio of
two of the `2p` points has the form `σ^k2^{eH}` with `|k| ≤ p−1`,
`e ∈ {0,±1}`; matching 3-adic valuations against `Q^{pn}` forces
`k = pn`, hence `k = n = 0`, and then `2^{eH} = 1`, i.e. `e = 0`. So
no ratio lies in `(q')^ℤ` and the points are distinct. **The
`m = 2p` configuration is hypothesis-legal for every period; only the
threshold obstructs.**

At `p = 1` the display is exactly R1(a), with the two points `ρ` and
`ρ2^{−h}`.

## THEOREM P3 — the period-graded reach law (candidate)

P1 and P2 compose: Rochev (1.13) is available for a
period-`p` quasi-affine schedule exactly on the sub-corridor

> **`log₂3/T(2p) − 1 < H/C < log₂3 − 1`.**

| `p` | `m = 2p` | `T(2p)` | `H/C` lower edge | corridor top |
|---|---|---|---|---|
| 1 | 2 | 1.713926206 | −0.075244611 | 0.584962501 |
| 2 | 4 | 1.305156929 | 0.214384618 | 0.584962501 |
| 3 | 6 | 1.191820823 | 0.329866427 | 0.584962501 |
| 4 | 8 | 1.139400685 | 0.391049278 | 0.584962501 |
| 6 | 12 | 1.089874065 | 0.454262057 | 0.584962501 |
| 8 | 16 | 1.066226099 | 0.486516323 | 0.584962501 |
| 20 | 40 | 1.025612178 | 0.545381905 | 0.584962501 |
| 50 | 100 | 1.010099142 | 0.569115778 | 0.584962501 |
| 120 | 240 | 1.004183965 | 0.578358704 | 0.584962501 |

Three facts, each with enclosure separation:

1. **`p = 1` is the only period covered on the whole corridor** — its
   lower edge is negative; every `p ≥ 2` has a strictly positive
   edge.
2. **The edge rises strictly with `p`**: the reach shrinks
   monotonically.
3. **The wall is graded, not a cliff.** Every band is nonempty
   because `T(m) > 1` always; but `α(m) → 0` and `γ(m) → 0`, so
   `T(2p) → 1` and the edge `→ log₂3 − 1`. At `p = 120` the band is
   `0.0066` wide.

This is the exact form of the
[[spine_potential/L527_g1_tower_kill/leads/theta_reach_boundary/_index|theta_reach_boundary]]
verdict "reach = eventually quasi-affine schedules" in the threshold
currency: the schedules are reachable, but the *printed threshold*
pays for only one period, and each further period costs a measured
amount of the corridor.

## THEOREM P4 — the perimeter is encoding-robust (candidate)

`2p` values can be asked of Theorem 1.1 in two ways, and the better
one still fails. Rochev's Remark 1.1 gives `f_{P,q} = f_{R,q^t}` when
`P(y) = R(y^t)`; since `Π_n(Q) = Π_{k≤n}Q^{pk} = (Q^p)^{n(n+1)/2}`,
the bridge's own function satisfies `f_{q'} = f_{P,Q}` for
**`P(y) = y^p`**. In that encoding `d = deg_y P = p`,
`δ₀ = ord_{y=0}y^p = p`, and one takes `m = 2`, `s_1 = s_2 = 1`, base
points `α₁ = μQ^{−(p−1)}`, `α₂ = μ2^{−H}Q^{−(p−1)}`; the conclusion's
`f^{(σ)}(α_jq^k)`, `0 ≤ k < d = p`, lists exactly the `2p` values —
**at a cost of only `s = 2`**. Since `λ(Q^t) = λ(Q)`, the height side
is unchanged. Hypotheses hold as in P2.

| `p` | E1: `d=1, m=2p, s=2p` | E2: `d=p, m=2, s=2` | E2 better? | E2 covers? |
|---|---|---|---|---|
| 1 | 1.713926206108 | 1.713926206108 | (equal) | yes |
| 2 | 1.305156929283 | 1.310889909916 | yes | **no** |
| 3 | 1.191820823244 | 1.197827427214 | yes | **no** |
| 4 | 1.139400685024 | 1.144930710689 | yes | **no** |
| 6 | 1.089874065411 | 1.094366501122 | yes | **no** |
| 12 | 1.043346203970 | 1.046074134008 | yes | **no** |
| 50 | 1.010099141941 | 1.010858057007 | yes | **no** |

Exact certificate at the decisive row `p = 2`: `α = 3/16`,
`β = 11/75`, and `π² > 9` with the integral test gives
`γ < 11/75 + 7/324 + 1/72 = 2951/16200`, hence
`T_{E2}(2) < (4/3 + 3/16)/(4/3 − 2951/16200) = 49275/37298 < 3/2 <
log₂3` (last step `3² > 2³`). And `T_{E2}(p) → 1` as `p → ∞`.

**So period 1 is the reach of Rochev's printed theorem however the
`2p` values are packaged**, and the two remaining slack clauses of
the print are both closed: Remark 1.1's `P(y) = R(y^t)` trick is
fully exploited by E2 (and unavailable in the reverse direction,
since `y = R(y^t)` forces `t = 1`), and Remark 1.2 needs a
root-of-unity ratio among the `α_jq^k`, which the points `μσ^t2^{eH}`
never have.

## The successor demand (the bar a stronger print must clear)

To cover the whole corridor at `m` points a print must supply a
cyclotomic-dividend exponent

    γ_need(m) = 2/3 − (2/3 + α(m))/log₂3.

| `m` | `γ` (Rochev) | `γ_need` | deficit | needed/have |
|---|---|---|---|---|
| 2 | 0.156142936 | 0.114603132 | −0.041539806 | 0.733963 |
| 3 | 0.109736084 | 0.164259641 | +0.054523556 | 1.496861 |
| 4 | 0.084041965 | 0.186897167 | +0.102855201 | **2.223855** |
| 5 | 0.067865372 | 0.199778649 | +0.131913277 | 2.943749 |
| 6 | 0.056799950 | 0.208074207 | +0.151274256 | 3.663281 |

**Period 2 costs a factor 2.2239 in the dividend exponent.** That is
the flank's named missing object now, stated as a number rather than
as a wish: any push past period 1 must beat Rochev's
`Σ_ℓ e_ℓ(n)φ(ℓ)` asymptotics by that factor at `m = 4`, or must
weaken (1.13) itself (Rochev's own Remarks 1.1 and 1.2 weaken it when
`P` has roots of unity among its roots, or when two of the `α_jq^k`
have a root-of-unity ratio — neither applies here, since `P(y) = y`
and the ratios are `σ^k2^{eH}`).

## THEOREM P5 — the DIV\*-free frame: the wall is a low band that swallows the corridor (candidate)

[[spine_potential/L687_tape_form_g1_horn_minimal/_index|L687]]
(kernel-backed `Collatz.L601.l527_iff_tifStarMinimal`) makes L527
equivalent to TIF\*_min — for every parity word `w`, `H1(w)` implies
`ν(w)` has infinitely many nonzero binary digits — and records that
**no DIV\* hypothesis occurs in the tape form**. The escape corridor
`0 < h/c < log₂3 − 1` *is* DIV\* (equivalently `3^c > 2^{c+h}`), so
it is not the index set the target consumes. Two consequences.

**(a) The instrument covers the whole positive quadrant, not the
corridor.** Off the corridor `H(q) = 2^{c+h}`, so `λ = 1` exactly,
and `T(m;s) > 1` always (because `α, γ > 0`). Every other hypothesis
of Theorem 1.1 is corridor-free, and R1(a)'s telescope converges
2-adically for all `c, h ≥ 0` with `d₀, g₀ ≥ 1` (`v₂(E_j) = r_j →
∞`). So `ν(v) ∉ ℚ`, hence `ν(v) ∉ ℤ_{≥0}`, for **every** positive
`(d₀,g₀,c,h)`.

**(b) The uncovered set is a LOW band that converges onto the
corridor.** With coverage automatic off the corridor, the covered set
in `H/C` is `(log₂3/T(2p) − 1, ∞)`, so the uncovered set is
`0 < H/C ≤ log₂3/T(2p) − 1`:

| `p` | `T(2p)` | uncovered band in `H/C` | as % of the DIV\* corridor |
|---|---|---|---|
| 1 | 1.713926206 | (empty) | 0.0000% |
| 2 | 1.305156929 | (0, 0.214384619] | 36.6493% |
| 3 | 1.191820823 | (0, 0.329866428] | 56.3910% |
| 4 | 1.139400685 | (0, 0.391049278] | 66.8503% |
| 8 | 1.066226099 | (0, 0.486516323] | 83.1705% |
| 20 | 1.025612178 | (0, 0.545381905] | 93.2337% |
| 120 | 1.004183965 | (0, 0.578358704] | 98.8711% |
| 1000 | 1.000500250 | (0, 0.584170020] | 99.8645% |

Empty exactly at `p = 1`; strictly growing in `p`; filling the
corridor as `p → ∞`. The lost band is the *slow-gap* end — gaps
growing slowly against the runs — which is the deep end of the
divergent regime.

**(c) The question this turns up — answered by P6.** TIF\*_min is
conditioned on `H1(w)`, so the quadrant widening is real progress
only where `H1` holds. **For which positive `(d₀,g₀,c,h)` does `H1`
hold for the R1 word — in particular off the corridor, where the
orbit does not diverge?** This is positional and decidable per
`(c,h)` from L577(C)'s closed anchor form and one-block recursion
`Q_r = max(0, 3d′ − 2g, Q_{r′} − 2(d′+g))`; it is R1(c)'s territory
on the frozen ramp lead. **P6 answers it exactly:** `WordH1` holds
iff `3c > 2h`, so H1 holds off-corridor exactly on
`log₂3 − 1 < h/c < 3/2`, for every `(d₀,g₀)`.

## THEOREM P6 — the R1 family's H1 boundary is `3c > 2h` (candidate; unconditional)

Let `v = v(d₀,g₀,c,h)` be the R1 word (runs `D_i = d₀ + ci`, gaps
`G_i = g₀ + hi`, all parameters positive), and let `WordH1` be
[[g1_tower/L601_tape_infinitude_form/_index|L601]]'s word-side H1
(the kernel predicate: run depth tends to infinity along the
positions satisfying the subtraction-free pd inequality
`3·d(k+j) ≤ 3·d(k) + 2j`). Then

> **`WordH1(v(d₀,g₀,c,h))  ⟺  3c > 2h`.**

*Proof shape (full derivation:
[[spine_potential/L527_g1_tower_kill/leads/hankel_window_period_perimeter/derivation_p6|derivation_p6]]).*
(i) Run-start reduction: `WordIsPd` at any position reduces exactly
to the run-start constraints `3D_m ≤ 3δ(k) + 2(s_m − k)`, since
within-run and gap positions are dominated (`−3u ≤ 2u`). (ii) Finite
window: `φ_k(m) = 3D_m − 2(s_m − k)` has increments
`3c − 2(D_m + G_m)`, so it is strictly decreasing once
`2(D_m + G_m) > 3c` — the supremum is attained in an explicit finite
window. (iii) Late-block characterization: for blocks `i` past the
window onset, a run position of depth `δ` is pd iff
`5δ ≥ τ_i := (3c−2h)i + (3d₀+3c−2g₀)`, and a gap position at distance
`ω` from the next run start is pd iff `2ω ≥ 3D_{i+1}`. (iv) If
`3c > 2h`: `τ_i → ∞`, gap pd positions die out, every pd position in
block `i` has depth `≥ τ_i/5 → ∞`, and run starts are eventually pd
(non-vacuity) — H1 holds. If `3c ≤ 2h`: `τ_i` is non-increasing, so
pd positions of bounded depth `max(1, ⌈τ_i/5⌉)` exist in every late
block — an explicit H1-refuting witness sequence. ∎

The boundary is strict: `3c = 2h` FAILS (the witness depth is the
constant `max(1, ⌈(3d₀+3c−2g₀)/5⌉)`).

Consistency: on the corridor this agrees with (and is the
exact-boundary extension of) the frozen ramp lead's R1(c) clearance
display, whose own proof sketch carries `3c − 2h > 0`; the derivation
here is independent of L577 — it consumes only the kernel
definitions.

## THEOREM P7 — TIF\*_min holds restricted to the whole R1 family (candidate; conditional)

Conditional on the route's two named dependencies — Rochev 2011
Theorem 1.1 (UNVERIFIED-IMPORT; statement primary-verified) and
THEOREM R1(a) (frozen tier-0 carrier) — for EVERY positive
`(d₀,g₀,c,h)`:

> **`WordH1(v) → ¬HasFiniteBinarySupport(ν(v))`.**

*Proof.* `3c ≤ 2h`: vacuous by P6. `3c > 2h`: `ν(v) ∉ Q` by the
whole-quadrant closure (the route's window at every positive `(c,h)`:
on-corridor `λ = c·log₂3/(c+h) < log₂3 < 8/5 < 189/116 < threshold`;
off-corridor `λ = 1`), and finite binary support would force
`ν(v) ∈ ℤ_{≥0} ⊆ Q` (L601's vocabulary lemma). ∎

**Consequences (exact):**

1. Through the kernel row `l527_iff_tifStarMinimal` (L687), the R1
   family contains **no counterexample candidate to L527** — the R1
   slice of the tape form is closed, everywhere the slice meets
   TIF\*_min's hypothesis.
2. **The off-corridor band `log₂3 − 1 < h/c < 3/2` is inhabited
   TIF\*_min territory:** there `WordH1` holds while DIV\* fails
   (R1(c)'s recorded DIV\* characterization; divScale bit-drift probe
   in the evidence). These are the first concrete words witnessing
   that TIF\*_min's DIV\*-drop is a STRICT hypothesis widening on
   abstract words — the kernel's hypothesis-pair collapse
   (`WordH1 → DivStar` on realized words) does not extend off the
   realizer slice.
3. For `h/c ≥ 3/2`, H1 fails and TIF\*_min says nothing — the
   quadrant closure's irrationality there is true (conditional) but
   is not TIF\*_min currency. Do not book it as family coverage
   beyond P7's statement.
4. L527 itself is untouched: the general-word transfer (the
   corridor-close map's entry 5) is exactly as open as before; this
   lead measures the wall and closes the R1 slice, nothing more.

## Fences

- Fiber currency only: P1–P3 are statements about *this instrument's*
  reach on named quasi-affine fibers, never about the residual
  `DIV*∧H1` cell, and never a transcendence or no-instrument-exists
  claim.
- H1 enters only in the TENDING form (the kernel `WordH1` IS that
  form).
- Irrationality conclusions are conditional on the named prints,
  never re-proved, never promoted.
- P1 and P3 are conditional on Rochev's printed (1.9)/(1.11)
  constants as read from the primary pages; note the direction — a
  *weaker* true theorem only strengthens P1/P3, so the import risk
  here is one-sided in the safe direction.
- P2 imports nothing: it is the L601 carry recursion plus finite
  algebra. P6 imports nothing: it consumes only the kernel
  definitions.
- The negative face of P6 (`3c ≤ 2h`) is a statement about THIS
  family's pd structure, never a no-instrument-exists claim.
- The frozen theta pages (the ramp lead among them) are cited, never
  edited.

## Re-run

```sh
python3 evidence/main.py
```

Exits 0 only if all seven drivers pass and every driver's printed
content carries its own all-green verdict (content-sense gates;
booleans computed, never hardcoded).
