---
name: spine_potential/L528_g2_prime_top_density_kill/leads/collision_face_ceiling
desc: |
  The equal-factor collision face in one inequality: a realizer of a
  steady-drift depth word with equal length-M factors at s < t obeys
  N_{t+M} <= log2((n+1)e^2) + D_t log2 3 (Proposition F). The
  escape-time complexity floor, the repetition law, and the two-sided
  repeat-excess theorem are this one face; the two-sided form is an
  identity with the one-sided form (no second prime channel). The
  conversion lemma p_w(N) <= 4 p_d(ceil(N/3)+1) makes the kappa_*
  depth-coordinate floor a formal consequence of the parity-coordinate
  B2 at A = 3. The firing functional E(d) names the face's exact reach
  {E = infinity}; for the (1/2,1/2)-Bernoulli reference measure
  E(d) < infinity a.e., so the face prices out and cannot close P5 at
  any sharpening of its constants. On the pair-balanced stratum the
  recurrence threshold is exact (7/(2c), c = (5 log2 3 - 7)/2) and an
  explicit aperiodic pair-balanced germ d* has E(d*) finite with both
  ends exact in log2 3 — a proved silence witness replacing the mu-null
  language. The weld identity RC1 collapses the whole block-power
  repetition board (A, E, Z, Z', V) into the face — each fires only
  where E = infinity — and the collapse is strict (the paperfolding
  germ). The Thue-Morse optimum: excess
  exactly ((35 - 15 log2 3)/2) R on the one-sided 2R-window at 3R.
  All tier 0 (author-recorded); prior-art reading owed.
tags: []
sources: []
status: open
created: 2026-08-01T06:06:58Z
updated: 2026-08-01T09:37:19Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/collision_face_ceiling

[[spine_potential/L528_g2_prime_top_density_kill/leads/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/collision_face_ceiling/evidence/_index|evidence/]]: Exact stdlib-only drivers for the collision face: the collapse
identity, the firing functional E_T, the Thue-Morse optimum and
complexity counts, an independent re-derivation of Proposition F's
ingredients, the conversion lemma, and literal two-sided repeat
checks; main.py is the exit-determining green gate. It runs all seven
gate drivers with pinned arguments, sends every report to a fresh
temporary directory outside evidence/ (nothing writes into evidence/
at run time), and exits 0 iff every driver exits 0 and prints its
verdict lines. explicit_witness.py (Theorem PB4's finite legs) is a
standalone eighth driver beside the gate.

***

**Lead, tier 0 (author-recorded).** Rungs, per clause: Proposition F, the
two-sided collapse identity, and the Thue–Morse optimum are **proved
(elementary)** — short derivations from the two consumed inputs, which keep
their own ledger standing; Theorem R with Corollaries RT/LC, Theorem CF,
Theorem CG, Corollary CG′, Lemma C and Proposition C2 are **candidate proofs
awaiting adversarial audit**; PB1–PB3 and the weld identity RC1 are **proved
(elementary)**; Theorem PB4 is a **candidate proof** (its finite head is
machine-certified computation); Corollaries RC2–RC4 are consequences of
tier-0 candidate inputs (`Z ⊊ Z′ ⊊ V`, THEOREM W(b), CG′) and are never
stronger than their weakest input; the `E_T` measurements are **computational
evidence** at their stated ranges; the board reading is **prose judgment**,
labelled where it appears. No tier is asserted; nothing here has been through
an independent pass.

Conventions: `d ∈ {2,3}^ℕ` is a steady-drift depth word;
`z_{i+1} = (3^{d_i}z_i + 2^{d_i})/2^{d_i+1}` the unit-gap plus-lane block map;
`N_t = Σ_{i<t}(d_i+1)` the parity clock, `D_t = Σ_{i<t}d_i` the ternary
weight, `ρ_t = D_t log₂3 − N_t` the drift;
`δ = 3log₂3 − 4 = log₂(27/16)`, `κ_* = 3/δ = 3.9741020…`,
`C_n = log₂((n+1)e²)`. A *realizer* is a positive integer `n` with
`z_0 = n+1` whose block depths are exactly `d`.

Consumed: the parity-word↔residue bijection —
[[wall/wallb/d1/L260_schedule_rigidity/_index|L260]](T1), tier 2 per its
`math/lemmas.md` row, whose own honesty clause records it as folklore
(parity-vector) — and the block-ledger Archimedean envelope (Lemma E0 form),
carried on
[[spine_potential/L528_g2_prime_top_density_kill/leads/steady_drift_return_residual/_index|steady_drift_return_residual]]
at that lead's candidate standing. Proposition C2 additionally consumes
[[spine_potential/L528_g2_prime_top_density_kill/leads/escape_time_complexity_floor/_index|escape_time_complexity_floor]]'s
Corollary B2 at that page's recorded tier-0 candidate standing, and
[[wall/foundations/L29_divergence_dichotomy/_index|L29]](i) (tier 1) for
pairwise distinctness through the orbit inclusion, exactly as B2's own page
does. Nothing else.

## 1. The face, in one line

> **Proposition F.** Let `n` realize `d`. If the length-`M` depth factors at
> positions `s < t` are equal, then `N_{t+M} ≤ C_n + D_t·log₂3`.

*Proof.* The common window unrolls to the same affine constant from `s` and
from `t`, so `2^{N_{t+M}−N_t} | z_t − z_s`. Strict plus-lane growth
(`A_d^+(z) − z = ((3^d − 2^{d+1})z + 2^d)/2^{d+1} > 0` for `d ≥ 2`, `z > 0`)
gives `0 < z_t − z_s < z_t`, so `2^{N_{t+M}−N_t} ≤ z_t`. The ledger gives
`z_t = (n+1)2^{ρ_t}Π_{i<t}(1 + 2^{d_i}/(3^{d_i}z_i)) ≤ (n+1)e²2^{ρ_t}`, since
`z_i ≥ (n+1)(9/8)^i` bounds the reciprocal sum by `4/(n+1) ≤ 2`. Take `log₂`
and substitute `ρ_t = D_t log₂3 − N_t`. ∎

Immediate corollaries, each already on the shelf in some coordinate system:
`p_d(L) ≥ ⌈(3L − C_n)/δ⌉` and `liminf p_d(L)/L ≥ κ_*` (take `M = L`,
`N_{t+L} ≥ N_t + 3L`, `ρ_t ≤ δt`);
[[spine_potential/L528_g2_prime_top_density_kill/leads/escape_time_complexity_floor/_index|escape_time_complexity_floor]]'s
Theorem A and its envelope pigeonhole `2^K + 2 ≤ Φ(p_w(K))`;
[[spine_potential/L528_g2_prime_top_density_kill/leads/repetition_length_rigidity/_index|repetition_length_rigidity]]'s
`2^{L(j−1)} | x_{k+L} − x_k`.

## 2. The two-sided repeat-excess theorem, and its collapse into the face

> **Theorem R (two-sided repeat excess).** Let `n` realize `d`. Suppose
> `0 ≤ K ≤ s < t` and `L ≥ 1` satisfy the two-sided context equalities
> `d_{s−K:s} = d_{t−K:t}` and `d_{s:s+L} = d_{t:t+L}`, and put
> `P = Σ_{i=s−K}^{s−1}d_i`, `F = Σ_{i=s}^{s+L−1}(d_i+1)`. Then
>
> `F + P·log₂3 − ρ_t ≤ C_n`.
>
> Consequently a germ with a sequence of two-sided repeats whose excess tends
> to `+∞` has no positive integer realizer; and every finite two-sided repeat
> in a realized prefix forces the seed floor
> `n + 1 ≥ e^{−2}·2^{F + P·log₂3 − ρ_t}` — a checkable quantitative bound on
> the one common seed, not a compactness-only exclusion.

*Proof.* Unroll the common future word from `s` and from `t`: the affine
constant is the same at both positions, so
`2^F(z_{t+L} − z_{s+L}) = 3^Q(z_t − z_s)` for the common future depth `Q`,
hence `2^F | z_t − z_s`. Unrolling the common past word into `s` and `t` and
subtracting gives `3^P | z_t − z_s`; the moduli are coprime, so
`2^F3^P | z_t − z_s`. The sign is spent here: strict plus-lane growth gives
`0 < z_t − z_s < z_t`, and the ledger of Proposition F bounds
`z_t ≤ (n+1)e²2^{ρ_t}`. So `2^F3^P ≤ (n+1)e²2^{ρ_t}`; take `log₂`. ∎

The sign site is the strict-growth step: on the minus lane `A₂⁻(4) = 4` while
`A₂⁺(4) = 5`, so the strict-difference contradiction fails on the twin's
constant depth-two fixed point and no cycle kill transports (checked
literally in the drivers).

**The two-sided form is an identity with the one-sided form** — not a
coupling of a future 2-adic window to a past 3-adic window, and not a second
mechanism. With a two-sided repeat of past length `K` and future length `L`
at centres `s < t`, and `P = Σ_{i=t−K}^{t−1}d_i`,

```
ρ_t − ρ_{t−K} = P·log₂3 − P − K
⟹  F + P·log₂3 − ρ_t  ≡  (F_future + F_past) − ρ_{t−K},
        F_past = Σ_{i=t−K}^{t−1}(d_i + 1).
```

The right side is Proposition F at `t−K` with the single window of length
`K+L`, and the two context equalities hold exactly when the
length-`(K+L)` factors at `s−K` and `t−K` are equal. **The `3^P` past leg is the
`2^{F_past}` future leg rewritten; there is no second completion and no
second prime channel.** Per-letter: a future letter is worth `3` at zero time
cost, a past letter `2log₂3 = 3.169925` at time cost `δ = 0.754888`, net
`2.415037 < 3`, so `K = 0` is strictly optimal — which is why the two-sided
route yields slope `3.5` and the one-sided route `κ_* = 3.974`. In
particular, multiplying the 2-power difference by the 3-power difference buys
nothing — not as an accident of a balanced product, but because the 3-adic
past datum *is* the 2-adic past datum.

Verified with exact rational coefficients of `log₂3`: 2000 random `{2,3}`
words, **0 mismatches**; exact equality on Thue–Morse contexts `R = 1…128`
(`evidence/collapse_check.py`); 500 further planted two-sided repeats with a
mutation control firing whenever `K > 0` (`evidence/resolve_check.py`).

> **Corollary RT (seed-effective finite floor).** If a germ realized by the
> positive seed `n` has equal length-`L` factors starting at `s < t`, then
> `t ≥ (3L − C_n)/δ`, and hence
> `p_d(L) ≥ max{1, ⌈(3L − C_n)/δ⌉}` for **every** `L ≥ 1` — explicit
> constant `C_n = log₂((n+1)e²)`, no "eventually".

*Proof.* Theorem R at `K = 0` (equivalently Proposition F): `F ≥ 3L` and
`ρ_t ≤ δt` give `3L − δt ≤ C_n`; every factor starting at a position
`0 ≤ i < (3L − C_n)/δ` is therefore distinct. ∎

This finite form is the one depth-coordinate statement the parity route does
not carry as stated: the analogue, in the germ's own coordinates, of the
finite floor criterion on
[[spine_potential/L528_g2_prime_top_density_kill/leads/escape_time_complexity_floor/_index|escape_time_complexity_floor]].

> **Corollary LC (complexity floor).** A realized germ obeys
> `p_d(2R) ≥ 7R + 1` for all sufficiently large `R` (LC1; coefficient
> `35 − 22log₂3 > 0` by `2^{35} > 3^{22}`), and
> `liminf_n p_d(n)/n ≥ κ_*` (LC2; immediate from Corollary RT).

This floor adds no new bound to the board:
[[spine_potential/L528_g2_prime_top_density_kill/leads/escape_time_complexity_floor/_index|escape_time_complexity_floor]]
already carries it in parity coordinates as Corollary B2 at depth ceiling
`A = 3`, with the exact constant identity
`(3/4)/((3/4)log₂3 − 1) = 3/(3log₂3 − 4) = κ_*` (cross-multiplication; both
sides clear to `(9/4)log₂3 − 3`). More: LC2 is **formally implied** by B2 at
`A = 3` through the conversion Lemma C (section 3) — a proved implication,
not a constant coincidence.

> **Corollary TM (subsumed by LC2).** The Thue–Morse depth germ
> `d_i = 2 + θ_i` (`θ` the Thue–Morse word), with any finite depth word
> prepended, has no positive integer realizer.

Recorded as **subsumed**: the depth word is a bijective letter recoding of
Thue–Morse, so `p_d = p_θ`, and `p_θ` sits strictly under the `κ_*` floor —
exact counts give `p_d(n) = 3n − 2` at every tabulated power-of-two length
`n ≤ 4096` (`evidence/tm_complexity.py`), certified against `κ_*` by the
integer comparison `3^{3p} < 2^{3n+4p}` at `n ≤ 512`
(`evidence/resolve_check.py`); classically `p_θ(n) ≤ (10/3)n` and
`10/3 < κ_*` ⟺ `3^{30} < 2^{49}`. The explicit context constructions are
needed only to make the exclusion *effective* at a stated scale — section 5's
constant.

## 3. The parity↔depth conversion: the depth floor is the parity floor

The **parity expansion** of an infinite depth word `d` is the binary word
`w(d) = 1^{d_0} 0 1^{d_1} 0 1^{d_2} 0 …` — the shortcut-`T`-orbit parity word
of any realizer, by the unit-gap block structure (block `i`: `d_i` odd
letters, then exactly one even letter, starting at parity position `N_i`).
This is the coordinate bridge:
[[spine_potential/L528_g2_prime_top_density_kill/leads/escape_time_complexity_floor/_index|escape_time_complexity_floor]]
reads `p_w` (parity-word factor complexity), the corollaries above read `p_d`
(depth-word factor complexity). The bridge is verified computationally on
constructed realizer prefixes: the `T`-orbit of `x₀ = z₀ − 1` reproduces
`w(d)` letter for letter, with `U = x+1` at block starts equal to the block
states (`evidence/resolve_check.py` section A, 3728 checks, 7 germ families).

> **Lemma C (conversion inequality).** For every `N ≥ 1`, with
> `m := ⌈N/3⌉ + 1`: **`p_w(N) ≤ 4·p_d(m)`.**

*Proof.* Every occurrence of a length-`N` factor of `w = w(d)` starts inside
some block `j`, at a phase `φ ∈ {0, 1, …, d_j}` ⊆ `{0,1,2,3}` (blocks have
length `d_j + 1 ≤ 4`). The occurrence is covered by blocks `j, …, j+k`: the
first block contributes `≥ 1` letter, every later block `≥ 3` letters, so
`k ≤ ⌈(N−1)/3⌉ ≤ m − 1` — the depth factor `d_{j..j+m−1}` of length `m`
covers it (the depth word is infinite, so this factor exists). The factor is
a function of the pair `(φ, d_{j..j+m−1})`: write out
`1^{d_j}0 1^{d_{j+1}}0 … 1^{d_{j+m−1}}0`, delete the first `φ` letters,
truncate to `N` letters — well-defined because `m` blocks supply
`≥ 3m ≥ N + 3 > N + φ − 1` letters for `φ ≤ 3`. Distinct length-`N` factors
of `w` therefore come from distinct pairs, and there are at most
`4·p_d(m)` pairs. ∎

The phase factor is load-bearing: the driver exhibits 62 of 96 sampled
`(word, N)` windows with `p_w(N) > p_d(m)`, and the observed maximum of
`p_w(N)/p_d(m)` is `3.667` (`≤ 4`, as proved).

> **Proposition C2 (B2 at `A = 3` implies LC2).** If a positive integer
> realizes `d` (so the `T`-orbit is divergent with pairwise distinct values
> and every entry depth is `≤ 3`), then B2 gives
> `liminf_N p_w(N)/N ≥ 1/((3/4)log₂3 − 1)`, and Lemma C converts it:
>
> `liminf_n p_d(n)/n ≥ (3/4) · 1/((3/4)log₂3 − 1) = 3/(3log₂3 − 4) = κ_*`.

*Proof.* A steady-drift realizer's `T`-orbit diverges (each block multiplies
`U = x+1` by `3^d/2^{d+1} ≥ 9/8`), has pairwise distinct values (L29(i) via
the orbit inclusion, as on the `escape_time_complexity_floor` page), and its
parity word is `w(d)`, whose 1-runs are the `d_i ≤ 3` — B2's hypotheses at
`A = 3`. For the conversion: given `n ≥ 2`, set `N := 3(n−1)`, so
`⌈N/3⌉ + 1 = n` and Lemma C reads `p_d(n) ≥ p_w(3(n−1))/4`. Then

```
p_d(n)/n ≥ (3(n−1)/(4n)) · p_w(3(n−1))/(3(n−1)),
```

and taking `liminf` (a subsequence liminf dominates the full liminf) gives
`liminf p_d(n)/n ≥ (3/4)·liminf_N p_w(N)/N`. The constant identity is exact:
`(3/4)/((3/4)x − 1) = 3/(3x − 4)` as rational functions (cross-multiplication;
both sides clear to `(9/4)x − 3`). ∎

**Consequence for the record.** Corollary LC2 is **formally implied** by
`escape_time_complexity_floor`'s B2 at `A = 3` through Lemma C, both
elementary, at candidate rung. What the depth-coordinate route adds and the
parity route does not carry as stated is Corollary RT's seed-effective finite
form (section 2) — explicit constant, no "eventually", in the germ's own
coordinates.

**Certified constants** (all by exact integer power comparisons, in the
drivers): `3^{1875} < 2^{2972}` certifies B2's `A = 3` table row
(`G < 1888/10⁴` exactly, since `(3/4)(2972/1875) − 1 = 1888/10⁴`);
`3^{10000} > 2^{15849}` gives the other side; together
`κ_* ∈ (3.97246, 3.97509)`. `2^{28} > 3^{15}` (the two-sided Thue–Morse
excess), `2^{35} > 3^{22}` (LC1), `2^{35} > 3^{15}` (the sharpened Thue–Morse
optimum, section 5).

## 4. Classification and ceiling

> **Definition.** `E(d) := sup{ N_{t+M} − D_t·log₂3 : M ≥ 1, s < t,
> d_{s:s+M} = d_{t:t+M} } ∈ (0, ∞]`.

> **Theorem CF.** (i) If `n` realizes `d` then `E(d) ≤ C_n`; hence
> `E(d) = ∞ ⟹ d has no positive integer realizer`. (ii) If `E(d) < ∞`, the
> face is silent on `d` for every seed with `n ≥ e^{−2}2^{E(d)} − 1`.

*Proof.* (i) is Proposition F with the supremum. (ii) is its contrapositive:
(F) is the face's only output. ∎

The face's reach is therefore **exactly** `{d : E(d) = ∞}` — a recurrence
condition on the germ, not a complexity condition. The complexity floor is its
weakest corollary (low complexity ⟹ early repeats ⟹ `E = ∞`).

> **Theorem CG.** For the `(1/2,1/2)`-Bernoulli measure `μ` on `{2,3}^ℕ`,
> `E(d) < ∞` for `μ`-a.e. `d`.

*Proof.* First moment + Borel–Cantelli: `P(some length-M factor occurs twice
in [0,T]) ≤ T²2^{−M}`; at `M = ⌈4log₂T⌉` this is `≤ T^{−2}`, summable. So a.s.
for all large `t` the longest earlier-recurring factor at `t` has length
`M(t) ≤ 4log₂t + 1`. Every letter adds at most `4` to `N`, so
`N_{t+M} − D_t log₂3 ≤ 4M(t) − ρ_t ≤ 16log₂t + 4 − ρ_t`. By the strong law
`ρ_t/t → 2.5log₂(3/2) − 1 = 0.462406… > 0`, so the right side → `−∞` and the
supremum is attained on a finite range. ∎

> **Corollary CG′.** Germs with `E(d) < ∞` exist (CG). On each, the face is
> silent for all large seeds. Since P5 asks that *no* germ have a realizer, and
> the face concludes only for `E(d) = ∞`, **the collision face cannot close P5
> at any sharpening of its constants.** It is a stratum instrument and CF names
> its stratum exactly.

**Honesty fence (loud).** `μ` is a reference measure; the germs that actually
have realizers form a countable, hence `μ`-null, set. CG does **not** say the
enemy escapes. It says the instrument's positive reach is `μ`-null, so the
instrument returns no information about a `μ`-generic germ — which is exactly
where a high-complexity enemy would sit. The face prices out; it does not
decide.

**Measured firing and silence (computational evidence, stated ranges).** The
truncated functional `E_T` (repeats inside `[0, T]`, factor length capped)
doubles when `T` doubles on the firing families — Thue–Morse, periodic,
Sturmian — linear growth, hence `E = ∞`, hence excluded, consistent with the
exclusion the ledger already carries for plus-lane periodic germs (L260's
sign law, read as a control here, not consumed). On an explicit
high-recurrence word (depths `2 + b_i`, `b` the binary expansion of `√2`,
re-derivable by exact `isqrt`), `E_T` is constant at `27.167` across a
256-fold increase to `T = 65536`, argmax frozen at `(t, M) = (21, 10)` — so
on this germ the face is silent for every seed with
`n + 1 ≥ e^{−2}2^{27.167} ≈ 2.0 × 10⁷`. This is computational evidence at the
stated range, not a proof about `√2` (whose recurrence is not known); Theorem
CG supplies the existence proof, and this germ is the explicit witness.
Honesty on the cap: the search caps the factor length and the driver prints
the longest previous factor against the cap, so a binding cap is visible,
never silent; **where the cap binds (the periodic and Sturmian rows saturate
`max lpf = cap`), the tabulated `E_T` is a lower bound** for the truth —
which only strengthens the firing reading. The silence rows keep the cap
slack throughout (`max lpf` 20→28 against cap 96).

## 4b. The pair-balanced stratum: exact threshold and an explicit silent germ

**Standing: tier 0, candidate.** All constants certified by exact integer
power comparisons; no float enters a verdict.

Write `μ(ξ)` for the pair-balancing map `ε_{2n} = ξ_n`, `ε_{2n+1} = 1 − ξ_n`
(the class
[[spine_potential/L528_g2_prime_top_density_kill/leads/carry_nonstabilisation_principle/_index|carry_nonstabilisation_principle]]'s
THEOREM U governs), and `c := (5log₂3 − 7)/2 > 0` (certificate `3^5 > 2^7`).

> **Proposition PB1.** For every `ξ` and every collision `(s,t,M)` of
> `d = 2 + μ(ξ)`,
> `N_{t+M} − D_t·log₂3 = (7/2)M − c·t + θ` with `|θ| ≤ (1+log₂3)/2 < 1.2925`.

*Proof.* Each source letter contributes the depth pair `(2+x, 3−x)` of sum `5`,
so `D_t = 5t/2 + δ_D` and `N_t = D_t + t = 7t/2 + δ_N` with `|δ_D|,|δ_N| ≤ 1/2`.
Substitute. ∎

> **Corollary PB2 (critical ratio).** On the pair-balanced stratum,
> `E(d) < ∞` iff `lpf_d(t) ≤ (2c/7)t + O(1)`; the exact threshold is
> `7/(2c) = 7/(5log₂3 − 7) = 7.5691017…` (certified enclosure
> `(7.5690814, 7.5691223)` from `⌊10⁶·log₂3⌋ = 1584962`).

This is a **recurrence** slope, distinct from the complexity slope `κ_*` of
section 3: it prices the pair-balanced stratum directly.

> **Proposition PB3 (source-side sufficient condition).** If for some
> `γ ≤ 2c/7` and `C₀ ≥ 0` the runs
> `R^σ_k(i₀) := max{L : ξ_i = σ ⊕ ξ_{i+k} on [i₀,i₀+L)}` satisfy
> `R^σ_k(i₀) ≤ γ(i₀+k) + C₀` for all `σ ∈ {0,1}`, `k ≥ 1`, `i₀ ≥ 0`, then
> `E(2 + μ(ξ)) ≤ 7C₀ + 7/2 + c + (1+log₂3)/2 = 7C₀ + 3·log₂3 + 1/2
> < 7C₀ + 5.2549`.

*Proof.* A collision `(s,t,M)` with `h = t−s` forces, at the `≥ ⌊M/2⌋` globally
even positions of the left factor, the affine equations `ξ_i = σ ⊕ ξ_{i+k}` on
consecutive `i` starting at `i₀ = ⌈s/2⌉`, with `k = ⌊h/2⌋`, `σ = h mod 2`. So
`M ≤ 2R^σ_k(i₀) + 1`. `h = 1` forces `ξ_i = 1 − ξ_i`, hence `M ≤ 1`. Otherwise
`k ≥ 1` and `t ≥ 2(i₀+k) − 1`; substitute into PB1 and use `7γ ≤ 2c`. ∎

> **Theorem PB4 (an explicit aperiodic pair-balanced germ off the face).**
> Let `ξ* := ∏_{n≥1} 1^n 0` and `d* := 2 + μ(ξ*)`. Then `d*` is aperiodic,
> pair-balanced, and
> ```text
> 1050 − 600·log₂3  ≤  E(d*)  ≤  7·(35367/2500) + 3·log₂3 + 1/2,
>       99.02249…  ≤  E(d*)  ≤  104.28249… ,
> ```
> both ends exact expressions in `log₂3`. Hence the face is silent on `d*`
> for every seed with `n + 1 ≥ e^{−2}·2^{104.2825} ≈ 3.3 × 10^{30}`.

*Proof.* Blocks start at `a_n = (n−1)(n+2)/2`, zeros sit at `o_n = a_n + n`, and
the zero-gap sequence `o_{n+1} − o_n = n+2` is **strictly increasing**, so each
gap value occurs exactly once.

(a) An agreement run (`σ = 0`, `k ≥ 1`) meets at most one zero: two consecutive
zeros `o < o′` in the left window would force `o+k, o′+k` to be consecutive
zeros with the same gap, hence `k = 0`. An interval starting in block `n` with
at most one zero has length `≤ o_{n+1} − a_n = 2n+2`.

(b) An anti-agreement run has exactly one `0` among each pair
`(ξ*_i, ξ*_{i+k})`, so its length equals the total zero count of its two
windows; from position `5` on, gaps are `≥ 4`, giving `L ≤ 2(L/4 + 1)`, i.e.
`L ≤ 4`.

(c) With the certified `γ = 13211/10⁵ < 2c/7` (certificate
`2^{7·13211+7·10⁵} < 3^{5·10⁵}`), the quadratic `γa_n − (2n+4)` has larger root
`31.29…`, so it is `≥ 0` for all `n ≥ 32`; hence the hypothesis of PB3 holds
with this `γ` for every `i₀ ≥ a_32 = 527`, and for `i₀ < 527` whenever
`k ≥ 500` (there `L ≤ 64 < γ·500`).

(d) The remaining head `i₀ < 527, k < 500` is a finite exact computation; the
driver (`evidence/explicit_witness.py`) sweeps `i₀,k ≤ 700`, both signs,
981,400 cases, and returns
`C₀ = max(L − γ(i₀+k)) = 35367/2500 = 14.1468` at `(σ,k,i₀,L) = (0,16,104,30)`.
PB3 then gives the stated upper bound. The lower bound is the exhibited
collision `(s,t,M) = (208, 240, 60)` in `d*`: pair balance pins its clocks
exactly at `N₃₀₀ = 1050`, `D₂₄₀ = 600`, so its score is exactly
`1050 − 600·log₂3 = 99.02249…`. Aperiodicity: `ξ*` has unbounded `1`-runs. ∎

**Why this belongs on this page.** The honesty fence above says the face's
positive reach is `μ`-null and offers the `√2`-digit germ as an explicit
silence witness — but that witness is carried as *computational evidence at a
stated range* and is not pair-balanced. `d*` is a **proved** silence witness
inside the pair-balanced class, i.e. inside the class the front's own carry
instrument governs. It also makes constructive the a.s. existence statement
recorded on
[[spine_potential/L528_g2_prime_top_density_kill/leads/carry_nonstabilisation_principle/_index|carry_nonstabilisation_principle]]'s
wall-SEVEN placement.

**Open on this section.** The `5.26` gap between the proved upper bound and
the exhibited collision's exact score is slack in PB3's constants; whether the
sup `E(d*)` is attained at `(208,240,60)` is evidence (the argmax freezes over
a `3000`-position scan), not proof. The exact recurrence threshold for the
general unit-gap `{2,3}` class — the analogue of PB2's `2c/7` slope — is open
(PB2 prices the pair-balanced stratum only). Whether `d*` has a realizer is
open: off-face says nothing — Theorem CF is silent there.

## 4c. The repetition board collapses into the collision face

**Standing: tier 0.** RC1 is proved (elementary); RC2–RC4 are consequences of
tier-0 candidate inputs (`Z ⊊ Z′ ⊊ V`, THEOREM W(b), CG′) and are never
stronger than their weakest input.

> **Proposition RC1 (the weld identity).** Let `d` carry `σ^q` beginning at
> block `j`, with period `b`, depth sum `D_σ` and parity length `L_σ = D_σ + b`.
> Then `(s,t,M) = (j, j+b, (q−1)b)` is a collision of `d` and
> ```text
> N_{t+M} − D_t·log₂3 = q·L_σ − D_σ·log₂3 − ρ_j,
> ```
> which is exactly THEOREM V's excess at that occurrence.

*Proof.* `d[j : j+qb] = σ^q` and `M = (q−1)b`, so the two windows are the same
word shifted by one period; `E`'s definition imposes only `M ≥ 1, s < t`, so
overlapping windows (`q > 2`) are admissible. Then
`N_{t+M} = N_{j+qb} = N_j + qL_σ` and `D_t = D_j + D_σ`; subtract. ∎

> **Corollary RC2 (collapse).**
> `reach(A) ⊆ reach(E) ⊆ reach(Z) ⊆ reach(Z′) ⊆ reach(V) ⊆ reach(CF) = {E = ∞}`.

*Proof.* The chain up to `V` is
[[spine_potential/L528_g2_prime_top_density_kill/leads/repetition_length_rigidity/_index|repetition_length_rigidity]]'s
own recorded `Z ⊊ Z′ ⊊ V` together with its derivation of `A`, `E` as
specializations. `V`'s hypothesis is that RC1's quantity `→ +∞` along a
sequence of occurrences, i.e. that the supremum defining `E` is `∞`. ∎

> **Corollary RC3 (the collapse is strict).** `reach(V) ⊊ reach(CF)`, witnessed
> by the paperfolding germ `ε_pf = μ(ξ^pf)` of
> [[spine_potential/L528_g2_prime_top_density_kill/leads/carry_nonstabilisation_principle/_index|carry_nonstabilisation_principle]]
> THEOREM W.

*Proof.* `E(ε_pf) = +∞`: for every `B = 2^r` one has
`ξ^pf[B:2B] = ξ^pf[3B:4B]`, hence `d[M:2M] = d[3M:4M]` with `M = 2B`, and by
pair balance `N_{4M} = 14M`, `D_{3M} = 15M/2`, so the score is
`M(14 − (15/2)log₂3) > 0` and grows linearly (`2^{28} > 3^{15}`). But THEOREM
W(b) records that every block repetition of `ε_pf` has demand `qL_σ ≤ 372`, so
RC1's quantity stays bounded above and `V` never fires: the witnessing
collision is a **nonconsecutive** repeat across a gap of length `M`, not a
block power. ∎

> **Corollary RC4 (board-wide pricing).** The block-power repetition family —
> `A`, `E`, `Z`, `Z′`, `V`, and every sharpening of their constants — has
> positive reach inside `{E = ∞}`. By Theorem CG that set is `μ`-null, and by
> Theorem PB4 it omits an explicitly named pair-balanced germ. Hence **no
> instrument of the family, at any sharpening, can close P5.**

## 5. The Thue–Morse optimum

> With `μ: 0 ↦ 01, 1 ↦ 10`, the level-`k` blocks of Thue–Morse are `μ^k(θ_j)`,
> and `θ_3θ_4 = 01 = θ_0θ_1`, so blocks `3,4` equal blocks `0,1`. Hence with
> `R = 2^k`, `d_{0:2R} = d_{3R:5R}`, and by balance (`N_{5R} = 17.5R`,
> `D_{3R} = 7.5R`) the excess is exactly
>
> `(17.5 − 7.5·log₂3)·R = ((35 − 15log₂3)/2)·R = 5.612781…·R`,
>
> positive by `2^{35} > 3^{15}`. This beats Corollary TM's `t = 7R` two-sided
> construction's `(28 − 15log₂3)·R = 4.225562·R` by a factor `4/3 − o(1)`,
> and uses the collapsed one-sided form only.

Checked literally at `k = 1…16` (`R` to `65536`): the factor equality holds
and the per-`R` excess is `5.612781` at every scale
(`evidence/tm_optimum_check.py`). Recorded beside it: the Thue–Morse germ is
already excluded by the complexity floor alone (Corollary TM's subsumption,
section 2); the context constructions are not needed for the conclusion, only
to make the exclusion *effective* at a stated scale, which is what this
constant buys.

## 6. Board effect (prose judgment, labelled)

1. The
   [[spine_potential/L528_g2_prime_top_density_kill/leads/steady_drift_return_residual/_index|steady_drift_return_residual]]
   instrument board gains a wall distinct from the deficit-sign,
   fixed-horizon, measure/dimension and 3-adic finite-memory walls it carries,
   and from the fixed-prime congruence wall beside them: the **equal-factor
   collision wall** (CF/CG′), which prices out the whole
   recurrence/complexity instrument family at once.
2. Filing
   [[spine_potential/L528_g2_prime_top_density_kill/leads/escape_time_complexity_floor/_index|escape_time_complexity_floor]],
   [[spine_potential/L528_g2_prime_top_density_kill/leads/repetition_length_rigidity/_index|repetition_length_rigidity]]
   and Theorem R as three mechanisms overstates the board; they are one face.
3. Why it cannot be pushed: (F)'s two inputs are both drift data, and the `+1`
   enters only through the single positivity step `0 < z_t − z_s`. The face is
   ghost-adjacent by construction — it fails to kill the deposit-free ghost
   only because the ghost has no Archimedean size, not because it reads the
   deposits. **Any next instrument must couple the deposits `2^{p_i}` to the
   conserved size without routing through `0 < z_t − z_s`.**

## Evidence

`evidence/main.py` (stdlib only, exact integers/Fractions, ~20 seconds) is
the green gate: it runs the seven drivers with pinned arguments, points every
report at a fresh temporary directory outside `evidence/`, and exits 0 iff
every driver exits 0 and prints its verdict lines. The drivers:
`collapse_check.py` (the section-2 identity, exact rationals, 2000 random
words + Thue–Morse contexts); `ceiling_driver.py` (the `E_T` firing
functional on five families, growth vs. silence, cap printed against the
longest previous factor); `tm_optimum_check.py` (section 5, `k = 1…16`);
`tm_complexity.py` (exact `p_d(n)` for the Thue–Morse depth word);
`independent_check.py` (the Proposition F ingredients re-derived from the
block map: strict growth, the envelope on a literal 66-block orbit, literal
integer divisibility on constructed cylinder seeds); `resolve_check.py` (an
independently written verifier: the parity↔depth bridge, the collapse with a
mutation control, Lemma C's inequality by exact in-window counting, the
certified constants, the Thue–Morse subsumption counts);
`q2_repeat_excess.py` (literal two-sided divisibility on cylinder orbits,
with past/future-context and sign mutations required to fail). Each prints
its numbers; committed outputs carry zero evidentiary weight.

Beside the gate, `evidence/explicit_witness.py` (standalone, ~10 seconds,
report path defaulting outside `evidence/`) carries section 4b's Theorem PB4
finite legs: the structure of `ξ*`, the agreement/anti-agreement lemmas, the
certified-`γ` sweep returning `C₀ = 35367/2500` over 981,400 cases, the tail
threshold `n = 32`, the PB3-constant certificate `3^{12} > 2^{19}`, and the
exhibited collision's exact clocks `(N₃₀₀, D₂₄₀) = (1050, 600)`.

## Not claimed

- **Not a kill.** Nothing here excludes a germ that was not already excluded;
  section 4 is a negative result about an instrument, and section 5 is a
  constant.
- **No literature novelty.** Proposition F's two inputs are folklore
  (parity-vector bijection) and an in-tree envelope; the complexity-floor
  corollary is the same bound `escape_time_complexity_floor` already records
  in parity coordinates, and that page's own honesty clause applies verbatim
  here. What this page adds is the collapse identity, the exact firing
  functional, the classification, the ceiling, the conversion lemma, and the
  Thue–Morse constant. The prior-art reading is owed before any novelty
  language.
- **Lemma C is one-directional.** No claim that `p_d` floors imply `p_w`
  floors (the unneeded converse), and no claim beyond the unit-gap `{2,3}`
  family.
- **The subsumption changes what LC is** (a coordinate change of a shelf
  bound), not whether it is correct.
- **Nothing is minted** and no route is adopted or ranked.

## OPEN ITEM — pooled verification (drain)

**Two-steward sequenced pass (about $250–300 per steward).** Shape and
estimate only; commissioning barred under the wind-down order
2E4E09B6; the item is named intake for a relaunch. Everything here is
tier-0/candidate. This pass reads the steady-drift lead's wall-steward
verdicts (the OPEN ITEM docket on
[[spine_potential/L528_g2_prime_top_density_kill/leads/steady_drift_return_residual/_index|steady_drift_return_residual]])
where the SEVENTH-wall identification is consumed; it does not wait on
the carry page's separately filed three-package pass.

**Steward one — the face and its calculus (5 lots).**
(1) Proposition F (the ledger inequality
`N_{t+M} ≤ log₂((n+1)e²) + D_t·log₂3`); (2) the two-sided
repeat-excess theorem and its collapse into the face (§2 — the
no-second-prime-channel identity); (3) Lemma C (the parity↔depth
conversion, §3); (4) Proposition C2 (B2 at `A = 3` implies LC2);
(5) the Thue–Morse optimum (§5) with the κ* floor.

**Steward two — reach, ceiling, and the survivor packages (after
steward one; 6 lots).** (1) Theorem R with Corollaries RT/LC;
(2) Theorem CF (the reach formula, both directions); (3) Theorem CG
and Corollary CG′ (the ceiling: the face closes P5 at no sharpening),
audited jointly with the V/CG′ quantifier weld against
[[spine_potential/L528_g2_prime_top_density_kill/leads/repetition_length_rigidity/_index|repetition_length_rigidity]];
(4) PB1–PB4, the pair-balanced stratum's exact threshold with its
explicit silent germ (§4b); (5) RC1–RC4, the repetition-board
collapse into the face (§4c, jointly with lot 3's V/CG′ weld reading
since RC2–RC4 consume THEOREM W(b) and CG′); (6) the
ghost/twin scoping of every ceiling clause (the face vanishes on the
deposit-free class — each verdict states its own ghost behavior).

The López–Stoll grave brick is NOT pooled here: its verification line
lives with the owning route page
([[spine_potential/L528_g2_prime_top_density_kill/routes/lopez_stoll_criticality_import/_index|lopez_stoll_criticality_import]]),
where the grave verdict and brick are filed.
