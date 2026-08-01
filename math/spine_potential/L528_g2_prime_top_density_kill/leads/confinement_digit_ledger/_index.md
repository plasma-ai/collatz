---
name: spine_potential/L528_g2_prime_top_density_kill/leads/confinement_digit_ledger
desc: |
  L528's bounded-gap residual family read in digit form. THEOREM I: the exact
  even-step deposit ledger nu(W_eps) = -1 - sum_j 2^{p_j} 3^{-D_{j+1}} with
  syndetic deposit spacing d_{j+1}+1 in {3,4}, the exact seed-bit recursion and
  block cylinder packet, seed-determines-code, and the identification of L528
  restricted to the family with "every admissible code has a 2-adic seed of
  infinite binary support". THEOREM G: on this family the named quasi-affine /
  Mahler genre reaches exactly the eventually-periodic codes, which L260
  already kills -- the aperiodic bulk escapes the named syntax (syntactic
  scope only). THEOREM C: the exact raw-column carry-annihilation criterion.
  THEOREM A: a first aperiodic digit-forcing class, the supercritical
  zero-window codes, with the pattern-occurrence strengthening. THEOREM D: the
  exact block ledger discharges L647's storage identity A1 and pinch B1 on
  every unit-gap word of depths >= 2, so the Phi/support identification needs
  no import. THEOREM E: the sharpened forcing excess 3r - rho_j strictly
  enlarges THEOREM A's class and is the exact endpoint of the defect-floor
  mechanism. All candidate/tier 0.
tags: []
sources: []
status: open
created: 2026-07-31T23:44:52Z
updated: 2026-08-01T00:19:28Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/confinement_digit_ledger

[[spine_potential/L528_g2_prime_top_density_kill/leads/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/confinement_digit_ledger/evidence/_index|evidence/]]: Exact stdlib-only drivers for the confinement digit ledger.
confinement_digit_driver.py is the package battery: 16,770 exit-determining
checks — all prefixes of all 256 eight-block codes compared five ways
(direct cylinder residues, the I.2 digit recursion, the I.1 deposit ledger,
the C.1-C.4 raw carry normalisation, the I.3 block packets), a 160-anchor
actual integer prefix realizer with 159 I.4 determinism hops, an explicit
supercritical periodic fixture and 200 powers-code nonperiodicity
certificates, the annihilation criterion exercised on two prefix families,
and nine exact THEOREM A window certificates; 3/3 mutation controls rebuild
the object and each breaks a named predicate (deposit position shifted,
word bit deleted from the lift, even-step +1 deleted).
independent_check.py is a shared-nothing reimplementation: brute-force
least-residue search that knows nothing of the deposit formula, compared
against I.1 and C.1-C.3 on all sixteen four-block codes, plus the zero-code
and powers-code fixtures and the THEOREM A window table re-derived from its
stated rule. l647_discharge_check.py is THEOREM D's battery: A1 verified as
the rep identity itself by an independent modular inverse on all 1024
ten-block codes and five beyond-corner families including unbounded depths,
B1 on 1,168 scanned positive orbits and 256 constructed realizers, and the
d >= 2 scope boundary exhibited at unit depth. sharpened_horn_a.py is
THEOREM E's battery: Lemma E0's exact factorisation on 775 real orbits, the
bank bound, the powers-code E vs E' table, and the critical-window code
certifying Z strictly inside Z' with aperiodicity certified; lambda is
enclosed rationally by 7/12 < lambda < 3/5 and no float enters any
assertion. effective_floor.py is COROLLARY E.1's battery: the floor at
6,758 zero windows across 6,248 confined orbits, with the tightness
instance n = 507 at window (0,3) where the slack is exactly the rational
37/5 stand-in for e^2. resolve_d_e0_check.py is a second shared-nothing
implementation of THEOREM D and Lemma E0 from the statements alone (own
cylinder recursion, modular inverses, orbit runner): 225 words, 5,370
blocks, 49,467 exit-determining checks, 2/2 mutation controls. Every driver
states that its scope is finite identity and prefix checks only, with no
L528 conclusion.

***

**Standing.** Every theorem on this page is at **tier 0, candidate**, on this
tree's own chain. The finite batteries are **computational evidence** at finite
horizons only. Nothing here proves L528.

## 0. Setting

Depths `d_j = 2 + ε_j ∈ {2,3}`, unit gaps, `W_ε = 1^{d_0}0 1^{d_1}0 ⋯` for
`ε ∈ {0,1}^ℕ`. Exclusive sums `N_j = Σ_{i<j}(d_i+1)`, `D_j = Σ_{i<j} d_i`, and
the even-step position `p_j = N_j + d_j = D_{j+1} + j`. Write
`λ = log_2(3/2)` and `ρ_j = D_j λ − j`, so `2^{ρ_j} = 3^{D_j}/2^{N_j}`.

"Admissible code" means a code in this block grammar. It does **not** mean a
positive integer realizes the infinite word; every finite prefix is an honest
nonempty parity cylinder, and positive realizability of the infinite code is
the open issue.

Only L601's *definitional* vocabulary is consumed — the cylinder carry `C_t`,
the prefix residues `R_t`, the seed `ν(w) = lim R_t`, the endpoint
`y_t = (3^{O_t}R_t + C_t)/2^t`, and the elementary fact

  (0.1)  `ν` has finitely many nonzero binary digits ⟺ `ν ∈ Z_{≥0}`.

L601's PROPOSITION is load-bearing nowhere on this page.

## 1. THEOREM I — the deposit ledger and the identification

**I.1 (the ledger).** For every code `ε`, in `Z_2`,

  `ν(W_ε) = −1 − Σ_{j≥0} 2^{p_j} 3^{−D_{j+1}}`,   `p_{j+1} − p_j = d_{j+1}+1 ∈ {3,4}`.

*Proof.* In `z = x+1` coordinates an odd step is `z ↦ (3/2)z` and the even step
is `z ↦ (z+1)/2`, so a block is `z_{j+1} = (3^{d_j}z_j + 2^{d_j})/2^{d_j+1}`.
Unrolling gives `2^{N_J}z_J = 3^{D_J}z_0 + B_J` with `B_{J+1} = 3^{d_J}B_J +
2^{p_J}`, hence `B_J = Σ_{j<J} 3^{D_J−D_{j+1}}2^{p_j}`. Since `v_2(z_J) = d_J`
is bounded and `N_J → ∞`, `2^{N_J}z_J → 0` in `Z_2`, so
`z_0 = −Σ_j 2^{p_j}3^{−D_{j+1}}` and `ν = z_0 − 1`. The spacing is
`(N_j + d_j + 1 + d_{j+1}) − (N_j + d_j)`. ∎

**I.2 (the seed-bit recursion).** With `R_{t+1} = R_t + b_t 2^t`,

  `b_t ≡ y_t + ω_t (mod 2)`,  `y_{t+1} = (3^{ω_t}y_t + ω_t + 3^{O_{t+1}}b_t)/2`.

*Proof.* Substituting into the cylinder identity gives
`2y_{t+1} = 3^{ω_t}y_t + ω_t + 3^{O_{t+1}}b_t` in both parity cases; both
powers of 3 are odd, so integrality forces the congruence. ∎

**I.3 (the block cylinder packet).** `R_{N_{j+1}} = R_{N_j} + 2^{N_j}H_j` with

  `H_j = [3^{−D_j}(2^{d_j} − y_{N_j} − 1)]_{2^{d_j+1}}`,  `0 ≤ H_j < 2^{d_j+1}`,

whose binary digits low-to-high are `b_{N_j},…,b_{N_{j+1}−1}`.

*Proof.* A lift `R_{N_j} + 2^{N_j}h` has endpoint `y_{N_j} + 3^{D_j}h`, and a
value `x` runs exactly `v_2(x+1)` odd steps before its even step, so the lift
follows `1^{d_j}0` iff `v_2(y_{N_j}+3^{D_j}h+1) = d_j`, i.e.
`y_{N_j}+3^{D_j}h+1 ≡ 2^{d_j} (mod 2^{d_j+1})`. The odd coefficient `3^{D_j}`
is invertible, giving the unique `H_j`. ∎

**Consequence (the pre-kill respected).** A length-`J` code prefix fixes **one**
cylinder mod `2^{N_J}`, not a supply of independent choices. No counting of
admissible paths against seed supply occurs anywhere on this page.

**I.4 (seed determines code).** If a positive odd seed realizes the family and
`z_j = 2^{d_j}a_j` with `a_j` odd, then `z_{j+1} = (3^{d_j}a_j+1)/2` and

  `d_{j+1} = v_2(3^{d_j}a_j + 1) − 1`.

So `ε` is a property of the seed, never an adaptive choice along an orbit.

**I.5 (the identification with L528's residual).** For every `ε`,

  `L528 restricted to this family` ⟺ `∀ε: #supp_2 ν(W_ε) = ∞`,

and by THEOREM G the quantifier may equivalently range over aperiodic codes
only.

*Proof.* By (0.1) a finite-support `ν` is a non-negative integer; it is not `0`
because the word begins with an odd letter, and by cylinder uniqueness it is
*the* positive realizer of `W_ε`. Such a realizer diverges: the block map is
strictly increasing (`(9z+4)/8 > z`, `(27z+8)/16 > z`), the iterates are
strictly increasing integers, and within-block values dominate their anchor.
Its word has depth `≤ 3` at every time, so with `A_k = 3·depth(k) − 2k ≤ 9−2k
→ −∞` every tail has a maximising index; the maximiser is a pd time in L527's
sense, so pd times of depth `≤ 3` are cofinal and `V = 3` witnesses the L528
enemy shape. Conversely an L528 enemy inside the family is exactly such a
realizer, whose seed has finite support. ∎

**Note on dependencies.** I.5 consumes only (0.1), cylinder uniqueness, and
L527's pd definition — no anchor-coordinate import. The `Φ`-coordinate form is
the corollary below, and by THEOREM D it too is unconditional here.

**I.6 (corollary, the anchor-coordinate form).** `Φ_j(W_ε) → ∞ ⟺ ν(W_ε)` has
infinitely many nonzero binary digits. Proved from THEOREM D, below, with no
external import.

## 2. THEOREM G — the genre pricing (syntactic scope)

On this family:

1. every eventually-periodic code has a supercritical eventually-periodic
   parity tail and is not positively realizable;
2. an eventually quasi-affine schedule is exactly an eventually-periodic code;
3. under the normalized named-move grammar — universal block telescope,
   optional termwise Mersenne split, finite residue partition, termwise
   recognition as `A_s z_s^n q^{−binom(n,2)}` at one modulus, then finite
   q-difference aggregation only — the collapsible members of this family are
   exactly the eventually-periodic codes.

Hence the named quasi-affine/Mahler genre reaches, on this bounded-gap family,
only ground already killed by L260. **The aperiodic bulk escapes this named
syntax.** No claim is made that it has no other Mahler, holonomic, rationality,
or transcendence representation; the negative face is syntactic, exactly as
L602's own scope note rules.

*Proof.* (1) A block period `K` has `P = Σ_{s<K}(d_s+1)`, `M = Σ_{s<K}d_s`, and
`3^{d}>2^{d+1}` for `d ∈ {2,3}` (9>8, 27>16), so `3^M > 2^P`. L260(T1–T2),
tier 2, then forbids any positive realizer, even eventually.

(2) In `d_{Kn+s} = a_s n + b_s`, `g_{Kn+s} = c_s n + e_s`, boundedness of `d`
forces every `a_s = 0` and `g ≡ 1` forces every `c_s = 0`.

(3) By I.1, `−ν = 1 + Σ_j X_j` with `X_j = 2^{D_{j+1}+j}3^{−D_{j+1}}`. (This is
L602's telescope `−ν = 1 + Σ_i (2^{g_i}−1)X_i` specialised to `g ≡ 1`, where the
Mersenne factor `2^{g_i}−1 = 1` and the split clause is vacuous.) If
`X_{Kn+s} = A_s z_s^n q^{−binom(n,2)}`, then `D_{Kn+s+1} = −v_3(X_{Kn+s})` would
carry a quadratic term unless `v_3(q) = 0`, and a quadratic term contradicts the
bounded `K`-block increments of `D`. So each `F_s(n) := D_{Kn+s+1}` is affine in
`n`. Adjacent differences are the depths `d ∈ {2,3}`, so bounded, forcing equal
linear coefficients across residues — including the wrap, by comparing `F_0(n)`
with `F_{K−1}(n−1)`. Hence every `d_{Kn+s}` is constant in `n`. Conversely an
eventually-periodic code makes each residue stream geometric. ∎

**Dependencies.** L260 (tier 2) for (1). L602/L603 **inform the vocabulary
only**; the instance in (2) and the exponent comparison in (3) are proved
directly here and consume no theorem of either card.

## 3. THEOREM C — the carry-annihilation criterion

Let `u_{j,r}` be bit `r` of the 2-adic unit `3^{−D_{j+1}}` and set the raw
deposit column

  (C.1) `a_t = 1_{t=0} + Σ_{j: p_j ≤ t} u_{j,t−p_j}`.

With `κ_0 = 0`, define uniquely `b_t ≡ a_t + κ_t (mod 2)`, `b_t ∈ {0,1}`, and
`κ_{t+1} = (a_t + κ_t + b_t)/2`. Then `b_t` is exactly bit `t` of `ν(W_ε)`, and
all seed 1-digits beyond `B` are annihilated **exactly when**

  (C.4) `a_t + κ_t ≡ 0 (mod 2)` and `κ_{t+1} = (a_t+κ_t)/2` for every `t ≥ B`;

equivalently `R_t = R_B` for `t ≥ B`, equivalently `y_t ≡ ω_t (mod 2)` with
`y_{t+1} = (3^{ω_t}y_t+ω_t)/2` for `t ≥ B`.

*Proof.* Put `A = 1 + Σ_j 2^{p_j}3^{−D_{j+1}}`, so `ν = −A` by I.1; expanding
the inverse units shows `a_t` is `A`'s raw coefficient at `2^t`, and
`a_t ≤ 1+t` so the tail is `≡ 0 (mod 2^t)`. Induction gives the invariant
`Σ_{s<t}(a_s+b_s)2^s = 2^t κ_t`, hence `Σ_{s<t}b_s 2^s ≡ −A (mod 2^t)` for every
`t`, so the `b_s` are the canonical binary digits of `ν`. Tail bits vanish
precisely when `b_t = 0` throughout, which is (C.4). ∎

**Prefix-checkable, and honest about its strength.** Computing (C.1) through
column `t` needs only the blocks with `p_j ≤ t` and
`3^{−D_{j+1}} mod 2^{t−p_j+1}`. (C.4) is an exact **criterion**, not a
non-vanishing theorem: a deposit at `p_j` can have output bit `b_{p_j} = 0`,
because earlier inverse-unit columns and the running carry enter the same
column. See the obstruction record below.

## 4. THEOREM A — a first aperiodic digit-forcing class

For a zero-code window `ε_j = ⋯ = ε_{j+r−1} = 0` write `E(j,r) = 3r − D_j λ`.
Let `Z` be the class of aperiodic codes with zero windows `(j_m,r_m)` such that
`E(j_m,r_m) → +∞`. Then every `ε ∈ Z` has `ν(W_ε)` with infinitely many nonzero
binary digits — equivalently (C.4) fails cofinally.

The class is nonempty: `ε^pow_j = 1_{j ∈ {2^m}}` belongs, with
`j_m = 2^m+1`, `r_m = 2^m−1`, `D_{j_m} = 2^{m+1}+m+3`, and (using `λ < 3/5`
from `3^5 = 243 < 256 = 2^8`) `E(j_m,r_m) > (9/5)2^m − (3/5)m − 24/5 → ∞`.

*Proof.* If `ν = n` had finite support then `n ≥ 1` realizes the word. On a zero
window the orbit agrees with `(110)^∞` for `3r` parity steps, so L260(T3) at
tier 2 gives the exact defect floor `2^{3r} ≤ x_{N_j}+5`. Bounding
`z_{N_j} ≤ (3/2)^{D_j}(n+1)` (odd steps multiply by `3/2`; even steps send `z`
to `(z+1)/2 ≤ z`) and using `(n+1)(3/2)^{D_j} ≥ 2` gives
`x_{N_j}+5 ≤ 3(n+1)(3/2)^{D_j}`, hence `E(j,r) ≤ log_2(3(n+1))` for every zero
window — bounded, a contradiction. ∎

**Pattern-occurrence strengthening.** For any nonempty finite block pattern
`σ` with parity word `P_σ` of length `L_σ` and L260 fixed point
`−α_σ/δ_σ < 0`: if an aperiodic code has occurrences of `σ^{q_m}` at `j_m` with
`q_m L_σ − D_{j_m}λ → +∞`, its seed has infinitely many nonzero digits. The
profile is supercritical because it is a product of `d ∈ {2,3}` blocks; the
argument is THEOREM A's with `2^{q_mL_σ} ≤ δ_σ x_{N_{j_m}} + α_σ ≤
(δ_σ+α_σ)(n+1)(3/2)^{D_{j_m}}`. THEOREM A is the `σ = 0` instance.

## 5. THEOREM D — L647's bank discharged on unit-gap depth-≥2 words

Let `W` be any unit-gap block word with all `d_j ≥ 2` (depths may be unbounded;
the family of §0 is `d_j ∈ {2,3}`). Write `S_{N_j} = Σ_{k<N_j, ω_k=1}
2^k 3^{−O_{k+1}}`. For every `j ≥ 1`:

1. `0 < S_{N_j} < 5`;
2. `R_{N_j}` is odd and `R_{N_j} ≤ 2^{N_j} − 5`;
3. hence `R_{N_j} + S_{N_j} < 2^{N_j}`, i.e. `1 ≤ y_{N_j} < 3^{D_j}`: the anchor
   is its own least positive residue mod `3^{D_j}` — **L647's storage identity
   A1 holds unconditionally on `W`** — and `Φ_j = R_{N_j} + S_{N_j}`, strictly
   increasing;
4. if a positive integer `n` realizes `W` then `Φ_j ≤ n+5` for all `j` —
   **L647's pinch B1 holds unconditionally on `W`, with no threshold**;
5. consequently `Φ_j → ∞ ⟺ ν(W)` has infinitely many nonzero binary digits.

*Proof.* Write `q_i = 2^{p_i}3^{−D_{i+1}}`; as a real number
`q_i = 2^i(2/3)^{D_{i+1}}`, and `d_j ≥ 2` gives `D_{i+1} ≥ 2(i+1)`, so
`q_i ≤ (4/9)(8/9)^i` and `Σ_i q_i ≤ 4`. The block telescope of I.1 gives
`S_{N_J} = 1 + Σ_{i<J−1}q_i − q_{J−1} ∈ (0,5)`, which is (1). (I.1's
derivation applies verbatim to any unit-gap word, unbounded depths included:
the 2-adic convergence uses only `v_2(2^{N_J}z_J) = N_J + d_J → ∞`, never a
depth bound.)

For (2): 2-adically `ν+1 = −Σ_i q_i` with `v_2(q_i) = p_i` strictly increasing,
so `v_2(ν+1) = p_0 = d_0 < N_1`; and `ν+3 = 2 − Σ_i q_i` with
`v_2(2) = 1 < 2 ≤ p_0`, so `v_2(ν+3) = 1 < N_1`. Hence `ν ≢ −1, −3 (mod
2^{N_j})` for `j ≥ 1`, so `R_{N_j} ∉ {2^{N_j}−1, 2^{N_j}−3}`; and `ν` is odd,
so `R_{N_j}` is odd. The next odd value down is `2^{N_j}−5`.

(3) is (1)+(2), with `y_{N_j} = 3^{D_j}(R_{N_j}+S_{N_j})/2^{N_j} ≥ 1`; strict
increase holds because `R` is non-decreasing (`H_j ≥ 0` in I.3) and `S`
increases by `2^{N_j}3^{−D_j}(1−(2/3)^{d_j}) > 0`. (4): a positive realizer lies
in every prefix cylinder, so `n ≥ R_{N_j}` and `Φ_j < n+5`. (5): `Φ_j` strictly
increasing, so bounded ⟺ not `→ ∞`; bounded `Φ` makes `R_{N_j}` a bounded
non-decreasing integer sequence, eventually constant at some `n` lying in every
cylinder, so `ν = n ∈ Z_{≥0}`, non-zero as `ν` is odd; the converse is (4). ∎

**Scope is sharp.** `d_j ≥ 2` is load-bearing: at `d_j ≡ 1` the series
`Σ 2^i(2/3)^{D_{i+1}}` diverges and `S` is unbounded. The general threshold is
mean depth `> log_{3/2} 2 ≈ 1.7095`.

## 6. THEOREM E — the sharpened forcing excess, and the mechanism's endpoint

**Lemma E0 (the exact block ledger).** Along a positive realizer,
`z_{N_j} = (n+1)·2^{ρ_j}·P_j` with `P_j = Π_{i<j}(1+1/z_{p_i})` over the
even-step values `z_{p_i} = 3^{d_i}a_i`, and `1 ≤ P_j ≤ P_∞ ≤ e^{4/(n+1)} ≤ e^2`.

*Proof.* `z_{j+1} = (3/2)^{d_j}z_j/2·(1+1/z_{p_j})` and `ρ_{j+1}−ρ_j = d_jλ−1`,
so the factorisation is the telescoped block map. Since `z_{i+1} > (9/8)z_i`,
`z_{p_i} = (3/2)^{d_i}z_i ≥ (9/4)(9/8)^i(n+1)`, so `Σ_i 1/z_{p_i} ≤ 4/(n+1)`. ∎

**THEOREM E.** With the sharpened excess `E'(j,r) = 3r − ρ_j = E(j,r) + j`, let
`Z'` be the aperiodic codes having zero windows with `E'(j_m,r_m) → +∞`. Every
`ε ∈ Z'` has a seed of infinite binary support, and `Z ⊊ Z'`. The
pattern-occurrence form sharpens the same way, to
`q_m L_σ − ρ_{j_m} → +∞`.

*Proof.* As THEOREM A, with Lemma E0 in place of the loose bound: `2^{3r} ≤
z_{N_j}+4 ≤ (n+1)2^{ρ_j}e^2 + 4 ≤ 2e^2(n+1)2^{ρ_j}` (using `ρ_j ≥ j log_2(9/8)
≥ 0`), so `E'(j,r) ≤ log_2(2e^2(n+1))` for every zero window. Containment holds
because `E(j_m,r_m) → ∞` forces `r_m → ∞`, hence `j_m → ∞` (an infinite zero
tail would be eventually periodic), so `E' = E + j → ∞`. Strictness is
exhibited by the critical-window code of the evidence. ∎

**How much wider.** THEOREM A needs `r > D_jλ/3`; THEOREM E needs
`r > (D_jλ−j)/3`. On a one-heavy code (`D_j = 3j`) the requirement drops from
`r > 0.585 j` to `r > 0.252 j`; on a zero-heavy code (`D_j = 2j`), from
`r > 0.390 j` to `r > 0.057 j`.

**COROLLARY E.1 (the effective seed floor).** If a code contains a zero window
`(j,r)`, any positive realizer satisfies

  `n + 1 ≥ (2^{3r} − 4)·e^{−2}·2^{−ρ_j}`,

equivalently `sup_{(j,r)} E'(j,r) ≤ log_2(2e^2(n+1))`: **an L528 enemy in this
family has sharpened window excess bounded by the logarithm of its own seed.**
This is THEOREM E read in the other direction, and it gives the mechanism a
finite checkable face — a window is either short enough to be consistent with a
given seed range or it excludes that range outright.

The bound is attained. At `n = 507`, window `(0,3)`, one has `ρ_0 = 0` and
`P_0 = 1`, so it reduces to L260's floor exactly: `2^9 = 512 ≤ 507+5 = 512`.
No constant-factor improvement is available; the only slack in THEOREM E is the
bank factor `P_j ∈ [1, e^2]`. The germ-side face of the same mechanism is
welded exactly to the cylinder-lift coordinates on
[[spine_potential/L528_g2_prime_top_density_kill/leads/steady_drift_return_residual/_index|steady_drift_return_residual]]
(its two-shell weld section): THEOREM C's and THEOREM E's seed-side faces and
that lead's germ-side lift/zero-run faces are one obstruction read from
opposite ends.

## 7. The exact remaining obstruction

The universal aperiodic family remains open, and the wall is now quantitative
rather than merely unproved.

Because Lemma E0 is an **identity** with `P_j` pinned in `[1, e^2]`, the
quantity `(n+1)2^{ρ_j}` is the true size of the anchor up to a bounded factor.
Any argument of the form "a supercritical repetition of parity length `ℓ` at
block `j` contradicts finiteness of the seed" therefore reaches exactly

  `ℓ > ρ_j + log_2(n+1) + O(1)`

and no further. Since `ρ_j ≥ j·log_2(9/8)` grows linearly, the L260 defect-floor
mechanism can only ever reach codes containing repetitions of **linear** length.
This is a bound on repetition *length*, never on the repetition *exponent*:
overlap-free words such as Thue–Morse have squares of period `2^m` at position
`2^m` — exactly linear length — and are therefore INSIDE the reach (the
varying-pattern floor THEOREM V on
[[spine_potential/L528_g2_prime_top_density_kill/leads/repetition_length_rigidity/_index|repetition_length_rigidity]],
with the Thue–Morse corollary worked there: excess `≥ 5b/2` at `b = 2^m`). The
codes outside the reach are those of bounded repetition **demand** — every
repetition `σ^q` at block `j` satisfying `qL_σ − D_σ·log_2 3 − ρ_j = O(1)`;
such codes exist on this family and are mid-density, low-repetition codes
(measured 1-density ≈ 0.31), not lacunary ones — on lacunary codes the
truncation/rational-approximation criterion coincides with this mechanism's up
to the constant `3·log_2 3` (worked on
[[spine_potential/L528_g2_prime_top_density_kill/leads/carry_nonstabilisation_principle/_index|carry_nonstabilisation_principle]]
§5, which also certifies the outside class nonempty with a 2-automatic
witness). A different global input, not a better ledger, is required *there,
and only there*: a pointwise non-stabilisation principle for (C.4), i.e. a
proof that the recursively determined parity forecast in `y_t ≡ ω_t (mod 2)`
disagrees with the prescribed word infinitely often.

Two fences bind and are respected throughout: no counting of admissible paths
against seed supply (I.3 shows each prefix selects one nested cylinder), and no
class-wide virtual-height estimate.

**Refuted sub-route, recorded.** Syndetic deposits do not individually force
output bits: on the executed powers prefix, the 128 deposit sites yield 66 zeros
and 62 ones. The repaired object is the exact criterion (C.1)–(C.4), never a
density heuristic.

## 8. Sign-site and transfer scope

The `+1` enters at one place — the even step, `z ↦ (z+1)/2` — and becomes the
deposit `2^{p_j}`. Deleting it gives `2^{d_j+1}z_{j+1} = 3^{d_j}z_j`, not even
integral when `v_2(z_j) = d_j`. THEOREMs A and E spend the same plus sign again
through L260's fixed point `−5`; on the `3x−1` twin that fixed point changes
sign and the supercritical profile is positively inhabited, so the argument is
**not twin-transportable**.

**Transfer.** I.1–I.4, THEOREM C, THEOREM D and Lemma E0 hold verbatim on every
unit-gap schedule with `d_j ≥ 2`, unbounded depths included — in particular on
THEOREM S's sparse sub-critical family, where the same argument identifies
bounded `Φ` with finite support. THEOREM G and the specific window arithmetic of
THEOREMs A/E do not transfer verbatim: they use bounded depths and explicit long
`d = 2` windows respectively.

## 9. Dependencies

- **Consumed:** L260 (tier 2) — eventual periodic rigidity, the supercritical
  sign theorem, and the exact `(110)^∞` defect floor; L527's pd definition, for
  the enemy shape in I.5.
- **Definitional only:** L601's `ν, C_t, R_t, y_t` vocabulary and (0.1).
- **Informing only, not consumed:** L602/L603, for the named-grammar
  terminology of THEOREM G.
- **Not consumed:** L647. THEOREM D discharges its A1 and B1 on this family
  directly, so I.6 carries no import.
- **Own-chain context:** `band_deficit_partition` supplies the residual's
  coordinate motivation; the facts needed here are re-established explicitly.

**Prior art.** The 2-adic conjugacy/seed object is classical
(Bernstein; Bernstein–Lagarias), recorded on L601's card, and **no novelty is
claimed for it**. The bespoke content offered for audit is the blockwise
even-step deposit indexing with its syndetic spacing, the raw-column
annihilation criterion, the genre pricing on this family, the
supercritical-window forcing classes, and THEOREMs D and E. Their novelty
remains subject to a primary-source audit not yet performed.

## 10. Evidence

All six drivers are stdlib-only exact arithmetic (`int`/`Fraction`; no float
enters any assertion — where `λ` is needed it is enclosed rationally by
`7/12 < λ < 3/5`, certified by `3^12 > 2^19` and `3^5 < 2^8`), runnable with
any CPython ≥ 3.10 from the repository root, exit-determining.

`evidence/confinement_digit_driver.py` (the package battery; output path as
argument, committed at `evidence/confinement_digit_report.txt`, deterministic —
repeat runs byte-identical, SHA-256
`df2e7940272cec26d53d1325ea9b2a64746554ccdb31c4d55a2ffcda6041bc3d`):

    CONFINEMENT DIGIT DRIVER PASS
    exit-determining checks: 16770
    exhaustive finite cylinders: 256 codes, 7168 nonempty prefixes
    actual prefix realizer: 160 anchors, 488 parity steps, 159 deterministic next-depth hops
    mutations rejected: 3/3 (deposit position; lift parity; even-step +1)

It checks all prefixes of all 256 eight-block codes five ways (direct cylinder
residues, digit recursion I.2, deposit ledger I.1, raw carry normalisation
C.1–C.4, block packets I.3), a 160-anchor actual integer prefix realizer with
159 I.4 determinism hops, the genre fixtures, the annihilation criterion on two
prefix families, and nine exact THEOREM A window certificates. The three
mutation controls each rebuild the object with the mutation applied and fail a
named predicate.

`evidence/independent_check.py` (a shared-nothing reimplementation: brute-force
least-residue search knowing nothing of the deposit formula, compared against
I.1 and C.1–C.3 on all sixteen four-block codes; output at
`evidence/independent_check.out.txt`): `INDEPENDENT CHECK PASS`.

`evidence/l647_discharge_check.py` (THEOREM D's battery: A1 verified as the
rep identity itself via independent modular inverse on all 1024 ten-block
codes and five beyond-corner families incl. unbounded depths; B1 on 1,168
scanned positive orbits and 256 constructed realizers; the `d ≥ 2` scope
boundary exhibited at unit depth; output at
`evidence/l647_discharge_check.out.txt`): `L647 DISCHARGE CHECK PASS`.

`evidence/sharpened_horn_a.py` (Lemma E0's exact factorisation on 775 real
orbits, the bank bound, the powers-code `E` vs `E'` table, and the
critical-window code certifying `Z ⊊ Z'` — `E' ≥ m → +∞` with `E ≤ −340` and
falling, aperiodicity certified; output at `evidence/sharpened_horn_a.out.txt`):
`SHARPENED HORN-A CHECK PASS`.

`evidence/effective_floor.py` (COROLLARY E.1 at 6,758 zero windows across
6,248 confined orbits; tightness at `n = 507`, window `(0,3)`, slack exactly
the rational `37/5` stand-in for `e²`; output at
`evidence/effective_floor.out.txt`): `EFFECTIVE FLOOR CHECK PASS`.

`evidence/resolve_d_e0_check.py` (a second shared-nothing implementation of
THEOREM D and Lemma E0 from the statements alone — own cylinder recursion,
modular inverses, orbit runner; 225 words, 5,370 blocks, 49,467 checks; 2/2
mutation controls; output at `evidence/resolve_d_e0_check.out.txt`):
`RESOLVE D/E0 CHECK PASS`.

The pooled verification of this page rides the drain OPEN ITEM on
[carry_nonstabilisation_principle](../carry_nonstabilisation_principle/_index.md)
§11 (second in its dependency order).
