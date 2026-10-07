---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/carry_nonstabilization_principle
desc: |
  The pointwise carry non-stabilization principle (NSP), claim-shaped
  on the unit-gap family; a first proved class by a new instrument
  (THEOREM U's injective universal pair-balance collapse, the
  Pade/doubling pinch, infinite support on shifted-TM tails);
  enemy-seed exclusions, peel to 10^6; the corrected target
  nonempty on the paperfolding word (repetition
  mechanism provably silent, though the collision face fires;
  truncation route fails, exact Pade order/height bar). All
  candidate/tier 0.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-08-01T02:17:08Z
updated: 2026-10-07T22:35:10Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/carry_nonstabilization_principle

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/carry_nonstabilization_principle/evidence/_index|evidence/]]: Evidence for the carry non-stabilization principle:
`resolve_battery.py` (397,513 exact checks: THEOREM U's seed
identity, injectivity, U2's peel, W's paperfolding invariants, LEMMA
M's transport, truncation table, TM-square kill); two shared-nothing
attack drivers (deposit/product identities, Pade order/doubled
valuation, finite-prefix transport); and the convergence battery
(seed three ways, Pade data without rationality, shift transport,
TM-square counter-finding). All exit 0.

***

**Standing.** Every theorem on this page is at **tier 0, candidate**,
author-recorded. The finite batteries are **computational evidence** at finite
horizons only. Nothing here proves L528. The class of THEOREM 3 is reachable by
an already-filed mechanism (§5) — for that class the contribution is the
instrument and the statement, not new ground. §7's witness class is beyond
the filed repetition-demand mechanism, but its named code lies on the
collision face of `collision_face_ceiling` (§7.4), and its named instance is
closed at the prior-art rung through the Bugeaud–Yao Remark (§7.3); the NSP
itself stays open.

## 0. Setting

The setting is `confinement_digit_ledger`'s §0, consumed by citation and not
restated: depths `d_j = 2 + ε_j ∈ {2,3}`, unit gaps, `D_j = Σ_{i<j} d_i`,
`N_j = D_j + j`, `p_j = N_j + d_j = D_{j+1} + j`, the seed `ν(W_ε) ∈ Z_2`, the
deposit ledger I.1, the raw-column carry normalization C.1–C.4, the elementary
fact (0.1) that `ν` has finitely many nonzero binary digits iff `ν ∈ Z_{≥0}`,
and the identifications I.5 / I.6. `λ = log_2(3/2)`, `ρ_j = D_jλ − j`, with the
rational enclosure `7/12 < λ < 3/5` (`3^12 > 2^19`, `3^5 < 2^8`).

Throughout, `μ` is the Thue–Morse morphism read as an operator on codes:

  `μ(ξ)_{2n} = ξ_n`,  `μ(ξ)_{2n+1} = 1 − ξ_n`.

Its image is exactly the **pair-balanced** codes, `ε_{2n} + ε_{2n+1} = 1` — an
uncountable subfamily of the `{2,3}` grammar, of 1-density exactly `1/2` (mean
depth `5/2`), containing Thue–Morse itself as the fixed point `μ(t) = t`.

## 1. The principle, claim-shaped

The normalization **annihilation-stabilizes after column `B`** if `b_t = 0` for
every `t ≥ B` — equivalently C.4 holds from `B` on, equivalently `ν ∈ Z_{≥0}`.
This does *not* say the integer carry `κ_t` becomes constant, and its negation
does *not* say `b_{p_j} = 1` at infinitely many deposit sites (§7 of
`confinement_digit_ledger` records the refuted sitewise form: 66 zeros against
62 ones on the executed powers prefix).

> **NSP (open).** For every aperiodic code `ε`, the raw-column normalization
> does not annihilation-stabilize: `#supp_2 ν(W_ε) = ∞`.

By I.5 this is exactly L528 restricted to this family; by I.6 it is exactly
`Φ_j(W_ε) → ∞`. Two controls are built into the quantifier and both are
semantic, not decorative:

1. **Eventually periodic codes are outside it.** Their seeds are rational
   (`ε ≡ 0` gives exactly `−5`; `ε ≡ 1` gives `−19/11`) and L260 already
   forbids positive realizers on this supercritical family. Any proposed
   mechanism must fall *silent* there rather than purport to re-kill it.
2. **Plus lane only.** On the `3x−1` twin the same depth-2 periodic schedule is
   realized by `5 → 7 → 10 → 5`, seed `+5`, finite support. A lane-blind
   mechanism is convicted by that twin.

**Sign-site.** Each deposit `2^{p_j}3^{−D_{j+1}}` is the image of the even-step
`+1` in `z ↦ (z+1)/2`; deleting the `+1` deletes the whole sum and leaves the
homogeneous seed `−1`.

**The honest dividing line (repaired class name).** The sub-class on which the
NSP is *genuinely open* is not "bounded repetition exponent" — that predicate
does not fence off the defect floor (§5) — but **bounded repetition demand**:
codes all of whose block repetitions `σ^q` carry bounded `q L_σ`. LEMMA M and
THEOREM W below certify that this ground is nonempty and contains an explicit
2-automatic member.

## 2. THEOREM U — the universal pair-balance collapse

For a binary word `ξ` write `T_ξ(z) = Σ_{n≥0} (−1)^{ξ_n} z^n`, and
`α = 128/243` (so `v_2(α) = 7` and `T_ξ(α) ∈ Z_2` converges, a 2-adic unit
`≡ (−1)^{ξ_0} (mod 2^7)`).

> **THEOREM U (candidate).** For **every** `ξ ∈ {0,1}^ℕ`, in `Z_2`,
>
>   `ν(W_{μ(ξ)}) = −269/115 − (2/27)·T_ξ(128/243)`.
>
> Moreover `ξ ↦ ν(W_{μ(ξ)})` is injective: if `ξ ≠ ξ'` first disagree at
> `n_0` then `v_2(ν(W_{μ(ξ)}) − ν(W_{μ(ξ')})) = 2 + 7n_0` exactly.

*Proof.* Write `ε = μ(ξ)`, `S_{j+1} = Σ_{i≤j} ε_i`. Pair-balance gives
`S_{2n} = n` and `S_{2n+1} = n + ξ_n`. By I.1 and `p_j = D_{j+1} + j`,
`D_{j+1} = 2(j+1) + S_{j+1}`,

  `−ν − 1 = Σ_j 2^{p_j}3^{−D_{j+1}} = Σ_j 2^j(2/3)^{D_{j+1}}
          = (4/9)·Σ_j x^j c^{S_{j+1}}`,  `x = 8/9, c = 2/3`.

Split by parity of `j` (legal: the series converges 2-adically with term
valuations `p_j` strictly increasing, and any partition of a null-termed
series may be resummed in `Z_2`): `j = 2n` contributes `Σ_n α^n c^{ξ_n}` and
`j = 2n+1` contributes `cx·Σ_n α^n`, with `α = cx² = 128/243`. Using
`c^{ξ} = (1+c)/2 + ((1−c)/2)(−1)^{ξ}` for `ξ ∈ {0,1}`,

  `Σ_j x^j c^{S_{j+1}} = [(1+c)/2 + cx]/(1−α) + ((1−c)/2)·T_ξ(α)`.

At `c = 2/3, x = 8/9`: `(1+c)/2 + cx = 77/54`, `1−α = 115/243`, and
`(4/9)(77/54)(243/115) = 154/115`, `(4/9)(1/6) = 2/27`; so
`ν = −1 − 154/115 − (2/27)T_ξ(α) = −269/115 − (2/27)T_ξ(α)`.

Injectivity: if `ξ, ξ'` first disagree at `n_0`, then
`T_ξ(α) − T_{ξ'}(α) = ±2α^{n_0}(1 + Σ_{k≥1} d_kα^k)` with `d_k ∈ {0,∓1}`; the
bracket is `≡ 1 (mod 2^7)`, a unit, so the difference has valuation exactly
`1 + 7n_0`, and the seed difference `−(2/27)(T−T')` has valuation exactly
`2 + 7n_0`. ∎

**Instances.** (i) `ξ = t`: `μ(t) = t`, and `T_t(z) = Π_{r≥0}(1 − z^{2^r})`
(the classical product form of the Thue–Morse ±1 series, re-verified
machine-side to 400 bits), recovering THEOREM 1's first display; `ξ = 1 − t`
gives the complement code and flips the sign of the `P`-term. (ii) The
letter-scaled family: for `d_j = D + m·μ(ξ)_j` (unit gap, `d_j ≥ 2`; I.1/C/D
hold verbatim by `confinement_digit_ledger` §8's transfer clause),

  `ν = −1 − (2/3)^D·[ ((1+c)/2 + cx)/(1−α_{D,m}) + ((1−c)/2)·T_ξ(α_{D,m}) ]`,
  `x = 2^{D+1}/3^D`, `c = (2/3)^m`, `α_{D,m} = cx² = 2^{m+2D+2}/3^{m+2D}`,

universally in `ξ` — the `(D,m)` Thue–Morse family previously recorded is the
`ξ = t` diagonal of this two-parameter × uncountable family. Only
`(D,m) = (2,1)` lies in this shell's `d ∈ {2,3}` grammar.

**Evidence.** `evidence/resolve_battery.py` section B: for 14 words (the two
Thue–Morse codes, paperfolding, three periodic controls, eight seeded-PRNG
words) the seed is computed three independent ways — parity-vector inversion
on honest integers (knowing nothing of deposits), the I.1 ledger from the
code, and the closed form from `ξ` alone — and agrees mod `2^k`,
`k ∈ {96, 288, 576}`; likewise at `(D,m) ∈ {(3,1),(2,2),(4,3)}` mod `2^240`.
Exact rational controls: `ν(μ(0^∞)) = −287/115`, `ν(μ(1^∞)) = −251/115`,
`ε ≡ 0` (not pair-balanced) gives `−5`, and the `3x−1` twin's zero code gives
`+5` by the twin parity inversion. Mutations rejected: pair-balance broken
(doubling instead of complementing) and wrong `α` each break the identity.
Section C: the injectivity valuation `2 + 7n_0` at `n_0 ∈ {0,3,17}` and on a
dense-disagreement pair.

## 3. THEOREM 2 — a self-contained degree-one Padé/doubling pinch

In `Q_2`, `P(128/243) ∉ Q`.

*Proof.* Put `α = A/B = 2^7/3^5`, `P_m(z) = Π_{i<m}(1 − z^{2^i})`, `k = 2^m`,
so `P(z) = P_m(z)P(z^k)`. The degree-one pair `V = 1 − z`, `U = 1 − 2z` has
remainder `E(z) = V(z)P(z) − U(z)` whose coefficients are
`(−1)^{t_n} − (−1)^{t_{n−1}}` for `n ≥ 2`, hence lie in `{0,±2}`, with
`E(z) = 2z³ + O(z⁴)` (from `P`'s opening `1,−1,−1,1`). Since `v_2(α) = 7`, the
cubic term is the unique least-valuation term and `v_2(E(α^k)) = 1 + 21k`.

Suppose `P(α) = a/b ∈ Q` in `Q_2`, coprime, `b > 0`. `P(α)` is a 2-adic unit,
so `a,b` are odd. From the split,
`(1−α^k)(a/b) − P_m(α)(1−2α^k) = P_m(α)E(α^k)`. With
`C_m = Π_{i<m}(B^{2^i} − A^{2^i})` and `P_m(α) = C_m/B^{k−1}`, multiplying by
the odd denominator `bB^{2k−1}` produces the integer

  `N_m = a(B^k − A^k)B^{k−1} − bC_m(B^k − 2A^k)`.

Every factor of `C_m` is odd, so `P_m(α)` is a unit and `v_2(N_m) = 1 + 21k`;
in particular `N_m ≠ 0` and `2^{1+21k} ≤ |N_m|`. At the ordinary place
`0 < A < B`, `0 < C_m < B^{k−1}` and `|B^k − 2A^k| < B^k`, so
`|N_m| < (|a| + 3|b|)B^{2k−1}`. But `2^{21} = 2097152 > 59049 = 243²`, so as
`k = 2^m → ∞` the two bounds cross. ∎

No identification of a 2-adic value with a real value occurs: the rationality
hypothesis lives only in `Q_2`, and the archimedean estimate is applied to the
explicit integer `N_m`, whose formula contains only `a, b, A, B, C_m`.

**Reach of the pinch.** On the `(D,m)` family the same degree-one pair needs
`3·v_2(α_{D,m}) > 2·log_2 3^{m+2D}`, i.e. `m + 2D < 6/log_2(9/8) ≈ 35.3`;
certified for `m + 2D ≤ 30` by `λ < 3/5`. The instrument degrades with depth
and dies near `m + 2D = 36`.

**Prior art, explicit.** The bare p-adic value is **already published and
stronger**: Bugeaud–Yao, *Ann. Mat. Pura Appl.* **196** (2017) 929–946,
Theorem 1.1 with the Remark following Theorem 3.1, gives transcendence at
`rp^w/s`, covering `(p,w,r,s) = (2,7,1,243)`. That source is already consumed
elsewhere in this corpus, on `routes/moved_corner_residue_pincer`, at
`2^19/3^13`. **No novelty is claimed for THEOREM 2 in isolation**; the
self-contained proof exists so the chain carries no import.

## 4. LEMMA T — exact tail-affine transport, with the shift form

For codes `ε, η` with `ε_j = η_{j+m}` for all `j ≥ J` (`m ≥ 0`), the deposit
positions differ by a fixed integer on the tail, so each tail deposit is
multiplied by one fixed nonzero rational `r`, and splitting both convergent
ledgers at `J` gives an exact affine identity

  `ν(W_ε) = r·ν(W_η) + (rational)`,  `r ≠ 0`.

At `m = 0`, `r = (2/3)^Δ` with `Δ = D_J(ε) − D_J(η)`, and the identity is
`ν(W_ε) = rν(W_η) + (r−1) + rA_J(η) − A_J(ε)` with `A_J = Σ_{j<J}q_j`. At
`J = 0`, `r = 3^{D_m}/2^{D_m+m}` and
`ν(W_{σ^m η}) = rν(W_η) + (r−1) − rA_m`. It is an identity in `Q_2`; when the
exponent is negative the separate rational terms need not lie in `Z_2`, and no
such claim is used. In particular irrationality transfers in both directions.

## 5. THEOREM 3 — the proved class, and its honest placement

Let `T_orb` be the codes eventually equal to `σ^m(t)` or `σ^m(1−t)` for some
`m ≥ 0`. For every `ε ∈ T_orb`, `#supp_2 ν(W_ε) = ∞`: the normalization does
not annihilation-stabilize, `Φ_j → ∞` by I.6, and by I.5 no member is an L528
enemy.

*Proof.* THEOREM 2 makes both base seeds irrational (via THEOREM U's `ξ = t`
instance); LEMMA T carries irrationality to every member; a 2-adic integer of
finite canonical support is a non-negative rational integer by (0.1); THEOREM
C identifies those digits with `b_t`. ∎

**Placement — this class is NOT beyond the defect floor.** Thue–Morse is
overlap-free, but overlap-freeness bounds the repetition *exponent*, not the
repetition *length*: for `b = 2^m` and `0 ≤ i < b` one has
`t_{b+i} = t_{2b+i} = 1 − t_i`, so blocks `[b,3b)` carry a square of period `b`
blocks at position `b`. With `D_σ = 5b/2`, `L_σ = 7b/2`, `D_b = 5b/2`, the
varying-pattern floor (`repetition_length_rigidity`, and its fixed-point
sharpening) gives excess `b(11/2 − 5λ) ≥ 5b/2 → ∞`, so a positive realizer
would need `n + 1 ≥ 2^{201}`-scale already at `b = 128`. **`T_orb` is inside
the reach of the filed repetition mechanism**; this page's THEOREM 3 is a
second, independent proof by a different instrument.

**The lacunary side, closed (exact tool, recorded because it is reusable).**
If `ε` has `1`s exactly at `n_1 < n_2 < …` then
`ν(W_ε) = −5 + (4/3)Σ_{k≥1}2^{k−1+3n_k}3^{−(k−1+2n_k)}`, verified against I.1
mod `2^{900}`. Truncating after `I` terms gives a rational of odd denominator
whose 2-adic error criterion `LIOU(I) = a_{I+1} − b_I log_2 3` differs from
THEOREM E's sharpened zero-window excess at the same run by the **constant**
`3 log_2 3`: on lacunary codes the rational-approximation route and the
defect floor are the same instrument in two languages, so lacunary ground is
already covered and adds no new reach. Reopening condition: approximants that
are not ledger truncations, with odd height `2^{o(3 n_I·(…))}` — genuine
cancellation in the cleared numerator.

## 6. THEOREM U2 — enemy exclusion on the pair-balanced class

By I.5, an L528 enemy inside the pair-balanced class with seed `n` is exactly
a `ξ` with `ν(W_{μ(ξ)}) = n ∈ Z_{≥0}`, i.e., by THEOREM U, with

  `T_ξ(α) = r_n := −27(115n + 269)/230`.

> **THEOREM U2 (candidate).** (i) If `ν(W_{μ(ξ)}) = n ∈ Z_{≥0}` then
> `n ≡ 3 (mod 4)`. (ii) For each `n` there is at most one such `ξ`, and it is
> computed by a deterministic peel: `u_0 = −27(115n+269)/2`, and for `k ≥ 0`,
> `u_k ≡ 115 (mod 128)` forces `ξ_k = 0`, `u_k ≡ 13 (mod 128)` forces
> `ξ_k = 1`, any other residue proves no `ξ` exists; then
> `u_{k+1} = 243(u_k − 115(−1)^{ξ_k})/128`. (iii) No eventually periodic `ξ`
> has `ν(W_{μ(ξ)}) ∈ Z_{≥0}` — an L260-free closure of the periodic escape
> hatch on this class.

*Proof.* (i) `T_ξ(α) = (−1)^{ξ_0} + α·T_{σξ}(α)` with `T_{σξ}(α)` a unit, so
`T_ξ(α)` is a unit and `T_ξ(α) ≡ ±1 (mod 2^7)`. `v_2(r_n) =
v_2(115n+269) − 1 = 0` forces `115n + 269 ≡ 2 (mod 4)`, i.e. `3n ≡ 1 (mod 4)`,
i.e. `n ≡ 3 (mod 4)`.

(ii) Uniqueness is THEOREM U's injectivity. For the peel: with
`T_k := T_{σ^kξ}(α) = u_k/115`, the recursion `T_k = (−1)^{ξ_k} + αT_{k+1}`
reads `u_{k+1} = 243(u_k − 115(−1)^{ξ_k})/128`; integrality of `u_{k+1}` and
the unit congruence on `T_k` force `u_k ≡ ±115 ≡ {115, 13} (mod 128)`, the two
cases determining `(−1)^{ξ_k}` (both cannot hold, `115 ≢ 13`). Conversely if
the peel runs forever then `r_n = Σ_{k<K}(−1)^{ξ_k}α^k + α^K(u_K/115)` with
`v_2(α^K u_K/115) = 7K → ∞`, so `r_n = T_ξ(α)`.

(iii) If `ξ` is eventually periodic and `T_ξ(α) = r_n`, the peel reconstructs
`ξ`, so the sequence `T_k` of tail values is eventually periodic and the
integers `u_k = 115·T_k` are bounded. But `|u_0| = 27(115n+269)/2 ≥ 8289 >
243`, and `|u| > 243` forces `|u_{k+1}| ≥ 243(|u_k| − 115)/128 > |u_k|`
(equivalent to `115|u_k| > 243·115`): the `|u_k|` are strictly increasing.
Contradiction. ∎

**Exclusion zone (computational evidence).** `evidence/resolve_battery.py`
section D runs the peel for every `n ≡ 3 (mod 4)`, `n ≤ 10^6` (250,000
candidates): **all die by depth 3** (histogram: 242,188 at depth 0; 7,690 at
1; 120 at 2; 2 at 3). With (i), **no pair-balanced code has `ν = n` for any
`0 ≤ n ≤ 10^6`** — via I.5, no L528 enemy in the entire uncountable
pair-balanced class has seed `≤ 10^6`. The measured survival is `1/32` at
depth 0 (7,812 of 250,000), where (i) already makes `u_0` odd and two of its
64 odd residues mod 128 pass, and about `1/64` thereafter (122 of 7,812),
where two of all 128 residues pass.

**Consistency.** (iii) re-proves, by exact 2-adic arithmetic and without
L260, the restriction to this class of THEOREM G(1)'s "eventually periodic
codes are not positively realizable". The two mechanisms are independent;
nothing is consumed from G here.

## 7. LEMMA M and THEOREM W — the corrected target is nonempty and named

### 7.1 LEMMA M (repetition transport under μ)

> **LEMMA M (candidate).** Let `ξ` have all squares of period `≤ P` (as a
> binary word; `P ≥ 1`). Then for `ε = μ(ξ)`:
>
> 1. every square of `ε` has period `≤ 4P + 3`;
> 2. every repetition `σ^q` (`q ≥ 2`) occurring in `ε` has total block length
>    `qb ≤ 3(4P+3)` and parity demand `qL_σ ≤ 12(4P+3)`;
> 3. zero windows and one windows of `ε` have length `≤ 2` (true of every
>    μ-image);
> 4. hence the hypotheses of THEOREM A (zero-window and pattern forms),
>    THEOREM E (both forms), and the varying-pattern floor THEOREM V are
>    **unsatisfiable** on `ε`: each requires an excess `→ +∞` along a sequence
>    of occurrences, while every occurrence's demand is bounded by the
>    absolute constant `12(4P+3)`.

*Proof.* (1) Let `ε[i, i+2b)` be a square of period `b`. If `b` is even: for
every position `i+r` of the left copy, the constraint `ε_{i+r} = ε_{i+r+b}`
transfers to `ξ` at the same parity; running over both parities, the indices
`m` with `2m` or `2m+1` in `[i, i+b)` form `b/2` consecutive integers (count:
`⌊(i+b−1)/2⌋ − ⌊(i−1)/2⌋ = b/2`), each satisfying `ξ_m = ξ_{m+b/2}` (from
`ε_{2m} = ξ_m` or from `ε_{2m+1} = 1−ξ_m`, either way the complement cancels).
That is a genuine `ξ`-square of period `b/2`, so `b ≤ 2P`. If `b` is odd,
write `p = (b−1)/2`. Even positions `2m ∈ [i, i+b)` give
`ε_{2m} = ε_{2m+b}` with `2m+b` odd, i.e. `ξ_m = 1 − ξ_{m+p}`; odd positions
give `ξ_m = 1 − ξ_{m+p+1}`. On the overlap of the two index ranges — at least
`(b−3)/2` consecutive `m` — both hold, so `ξ_{m+p} = ξ_{m+p+1}`: a constant
run of length `≥ (b−1)/2`. A constant run of length `R` contains a square of
period `⌊R/2⌋`, so `⌊R/2⌋ ≤ P`, `R ≤ 2P+1`, hence `(b−1)/2 ≤ 2P+1`,
`b ≤ 4P+3`.

(2) A block repetition of `ε` *is* a binary repetition of `ε` (the depth word
`d = 2 + ε` and `ε` determine each other letterwise). `σ^q` contains the
square `(σ^{⌊q/2⌋})²` of period `⌊q/2⌋b ≤ 4P+3`, so `qb ≤ 2(4P+3) + b`, and
`b ≤ 4P+3` from `σ²`; hence `qb ≤ 3(4P+3)`. `L_σ = D_σ + b ≤ 3b + b = 4b`
gives `qL_σ ≤ 4qb ≤ 12(4P+3)`.

(3) Three consecutive equal letters of `μ(ξ)` would contain a full pair
`(ε_{2m}, ε_{2m+1})`, which is `01` or `10`.

(4) THEOREM A's pattern form needs `q_mL_σ − D_{j_m}λ → +∞`; THEOREM E's
needs `q_mL_σ − ρ_{j_m} → +∞`; THEOREM V needs
`q_iL_i − D_i log_2 3 − ρ_{j_i} → +∞`; the zero-window forms need
`3r_m − D_{j_m}λ → +∞` or `3r_m − ρ_{j_m} → +∞`. By (2) and (3) every demand
term is `≤ 12(4P+3)` (resp. `3r ≤ 6`), and the subtracted supplies are
`≥ 0`, so every excess is bounded above by an absolute constant and never
tends to `+∞`. ∎

**Scope note (parity level).** The sibling law of
`repetition_length_rigidity` reads repetitions of the *parity* word. A parity
square whose left copy contains `κ ≥ 2` block boundaries forces the code
factor `x·a·x` with `|x| = κ−1` (an agreement run at shift `κ`), not
necessarily a full code square, so (1)–(2) do not bound it by themselves. On
the witness below this channel is measured, not proved: the scanned parity
word of `μ(pf)` (200,000 steps, periods `≤ 100`) has maximal parity-square
period 35 — exactly `L_σ` of the period-10 code square, i.e., every observed
parity square is a code square's shadow.

### 7.2 THEOREM W (the paperfolding witness)

Define the word `ξ^{pf}` by

  `ξ^{pf}_{4k} = 0`,  `ξ^{pf}_{4k+2} = 1`,  `ξ^{pf}_{2k+1} = ξ^{pf}_k`.

These recurrences determine every letter (descend on odd indices, read
`mod 4` on even ones); the word equals the textbook regular paperfolding
sequence (machine cross-check against the odd-part-mod-4 definition on
`2^17` letters), is 2-automatic (the recurrences are a base-2 DFAO read from
the low bits), and satisfies `ξ^{pf}_{2s} = s mod 2`.

> **THEOREM W (candidate).** (a) Every square of `ξ^{pf}` has period `≤ 7`
> (on the scanned prefix exactly the periods `{1,3,5}` occur); in particular
> `ξ^{pf}` is aperiodic. (b) Consequently (LEMMA M with `P = 7`)
> `ε* = μ(ξ^{pf})` is an aperiodic, 2-automatic, admissible `{2,3}` code on
> which THEOREMs A, E, and V are all silent, with every block repetition of
> demand `qL_σ ≤ 12·31 = 372`. (c) Its seed is exactly
>
>   `ν(W_{ε*}) = −269/115 − (2/27)·T_{pf}(128/243)`,
>
> where `T_{pf}(z) = Σ(−1)^{ξ^{pf}_n}z^n` satisfies the inhomogeneous
> doubling equation
>
>   `T_{pf}(z) = 1/(1 + z²) + z·T_{pf}(z²)`,
>
> hence `T_{pf}(α) = Σ_{k≥0} α^{2^k−1}/(1 + α^{2^{k+1}})` in `Z_2`.

*Proof of (a).* For `K ≥ 1` let `A_K` be the longest run of consecutive `m`
with `ξ_m = ξ_{m+K}` (suppressing the superscript). A square of period `b` is
an agreement run of length `b` at shift `b`, so it suffices to bound `A`.

- `K ≡ 2 (mod 4)`: at even `m = 2s`, `ξ_{2s} = s mod 2` and
  `ξ_{2s+K} = (s + K/2) mod 2` with `K/2` odd — disagreement at *every* even
  position, so `A_K ≤ 1`.
- `K ≡ 0 (mod 4)`: every even position agrees (`K/2` even); at odd
  `m = 2r+1`, agreement means `ξ_r = ξ_{r+K/2}`. The odd positions of an
  agreement run form consecutive `r`-values agreeing at shift `K/2`, so a run
  contains at most `A_{K/2}` odd positions: `A_K ≤ 2A_{K/2} + 1`.
- `K` odd: at even `m = 2s` in a run, `2s+K` is odd, so agreement means
  `ξ_{s+(K−1)/2} = ξ_{2s} = s mod 2`: consecutive `s` give an *alternating*
  factor of `ξ` of length = the number of even positions in the run. An
  alternating factor of length 4 is a period-2 square, i.e., two consecutive
  agreements at shift 2 — impossible since `A_2 ≤ 1`. So a run contains at
  most 3 even positions: `A_K ≤ 7`.

Resolving the recursion from the base cases: for `2^a ∥ K` with `a ≥ 2`,
`A_K ≤ 2^{a−1}·A_{2q} + 2^{a−1} − 1 ≤ 2^a − 1` (`q` odd, `A_{2q} ≤ 1`). Now a
square of period `b` forces `b ≤ A_b`: impossible for `b ≡ 2 (mod 4)`
(`A ≤ 1`) and for `b ≡ 0 (mod 4)` (`A_b ≤ 2^a − 1 < 2^a ≤ b`); for odd `b`,
`b ≤ 7`. Aperiodicity: an eventual period `π` yields squares of period `kπ`
for every `k`, contradicting the bound. ∎

*Proof of (c).* THEOREM U gives the seed. For the functional equation, split
`T(z)` over even/odd indices: `Σ_s (−1)^{ξ_{2s}} z^{2s} = Σ_s (−1)^s z^{2s} =
1/(1+z²)` and `Σ_s (−1)^{ξ_{2s+1}} z^{2s+1} = z·T(z²)` by `ξ_{2s+1} = ξ_s`.
At `z = α` all series converge in `Z_2` and `1 + α²` is a unit. Iterating `m`
times and letting `m → ∞` (`v_2(α^{2^m−1}T(α^{2^m})) → ∞`) gives the
doubling expansion. ∎

**Evidence.** Battery sections E–G: the fold/recurrence cross-definition on
`2^17` letters; square scan to period 64 finding exactly `{1,3,5}`; the three
`A_K` invariants confirmed for all `K ≤ 64`; longest alternating factor 3; no
eventual period `≤ 64` on a deep window; `μ(pf)` square periods
`{1,2,3,6,10}` (bound 31); max equal-letter run 2; 86,015 maximal block
repetitions with max demand `qL = 70` and max THEOREM-V excess (upper bracket)
`83/3`; the functional equation and doubling expansion verified mod `2^420`;
the exhaustive pullback check of LEMMA M(1) over all `ξ ∈ {0,1}^{12}`; and an
independent bounded-square control family (an 800-letter word with all square
periods `≤ 2` built by bounded backtracking, whose μ-image has square periods
`≤ 5 ≤ 11`).

### 7.3 Where the principle now stands, and the exact bar

**The corrected target is certified nonempty.** `ε* = μ(ξ^{pf})` is the first
named code in this grammar that is simultaneously (i) aperiodic, (ii)
2-automatic — so its deposit ledger collapses exactly, to one Mahler value at
one algebraic point — and (iii) provably beyond the reach of the entire filed
repetition-demand mechanism (THEOREMs A/E/V silent by LEMMA M, not by
measurement). The NSP instance for `ε*` is, by THEOREM U and (0.1):

> **Open instance (the named target).** `T_{pf}(128/243) ∉
> −(27/2)·(269/115 + Z_{≥0})` — in particular, `T_{pf}(128/243) ∉ Q`
> suffices. Equivalently `#supp_2 ν(W_{ε*}) = ∞`; equivalently (I.6)
> `Φ_j(W_{ε*}) → ∞`.

By THEOREM U2's exclusion zone, `ν(W_{ε*})` is already known not to equal any
integer `≤ 10^6` (computational evidence).

**The truncation route to it provably fails (dead route, recorded).** The
doubling expansion's partial sums `S_k = Σ_{j≤k} α^{2^j−1}/(1+α^{2^{j+1}})`
approximate `T_{pf}(α)` with 2-adic error valuation exactly `7(2^{k+1}−1)`,
but their cleared odd heights grow like the telescoped denominator
`Π_{j≤k}(243^{2^{j+1}} + 128^{2^{j+1}}) = (243^{2^{k+2}} −
128^{2^{k+2}})/(243² − 128²)`: measured exactly, `log_2` height `∈ [16,17],
[48,49], [111,112], …, [8099,8100]` at `k = 0…8` against valuations `7, 21,
49, …, 3577` — deficit `→ −∞` like `−(4log_2 243 − 14)·2^k ≈ −17.7·2^k`. A
Liouville/truncation criterion can therefore never fire on this family of
approximants. *Walling brick:* the exact height telescope above (a theorem);
the same closure in different coordinates as the lacunary-lane record of §5's
companion (`LIOU = E' + 3log_2 3` there — here the approximants are not
ledger truncations, and the failure is by height, not by coincidence with the
floor).

**The exact remaining bar (successor-door material), in corrected
coordinates.** The completion is fixed first: `T_{pf}(128/243)` here is the
**2-adic value** (§2's definition — the series converges in `Z_2`; the open
instance above is a statement about that 2-adic number). A crossing
argument may therefore use the series' 2-adic valuation, but only plain
integer sizes on the archimedean side — a rational equal to the 2-adic sum
need not equal the real sum, so the real remainder's `α^R` smallness is
unavailable.

> **Criterion (candidate).** Let `A_d, B_d ∈ Z[z]`, `deg ≤ d`, write
> `R_d(z) = B_d T_{pf} − A_d = Σ_{n≥R} r_n z^n` with order `R > d` (automatic
> when `A_d` is the degree-`≤ d` truncation of `B_d T_{pf}`), and put
> `a_d := 3^{5d}A_d(α) ∈ Z`, `b_d := 3^{5d}B_d(α) ∈ Z`, `α = 128/243`. If
> `v_2(r_R) ≤ 6` and the 2-adic value `T_{pf}(α) = p/q` in lowest terms
> (`p, q` odd — the value is a 2-adic unit), then `m_d := p·b_d − q·a_d` is a
> nonzero integer with `v_2(m_d) = 7R + v_2(r_R)` and
> `|m_d| ≤ max(|p|,|q|)·(|a_d| + |b_d|)`, hence
>
>   `max(|p|,|q|) ≥ 2^{7R + v_2(r_R)}/(|a_d| + |b_d|)`.

*Proof.* 2-adically `p/q = T_{pf}(α)` gives `m_d = q·3^{5d}·R_d(α)`;
`v_2(r_n α^n) = v_2(r_n) + 7n`, so when `v_2(r_R) ≤ 6` the first term's
valuation `7R + v_2(r_R)` is strictly below every later term's `≥ 7(R+1)`
and `v_2(R_d(α)) = 7R + v_2(r_R)` exactly; `v_2(q) = 0`. Finite valuation
forces `m_d ≠ 0`, so `|m_d| ≥ 2^{v_2(m_d)}`; the size bound is the triangle
inequality. ∎

Two consequences recalibrate the formulation. **(i) Pointwise nonvanishing is a
needed input and is now certified, not argued from rationality-of-`T`:** the
paragraph's earlier form observed only that `B·T − A ≢ 0` as a series (else
`T_{pf}` is a rational function, contradicting THEOREM W(a)) — which says
nothing at the point `α`; the `v_2(r_R) ≤ 6` certificate closes exactly that
gap, degree by degree. **(ii) The bar is a two-parameter trade, and the
stated corner is not binding:** `log_2` of the bound is
`7R + v_2(r_R) − log_2(|a_d|+|b_d|)`, and `|a_d|+|b_d| ≤ 3^{5d}·S·(1 +
243/115)` with `S = Σ_i |b_i|`, so the operative quantity is
`7R − d·log_2 243 − log_2 S`. The previously stated bar —
`ord/deg > log_2(243)/7 = 1.1321…` with heights `e^{o(d)}` — is exactly the
`o(d)`-height corner of this region; with the generic Padé order `R = 2d+1`
the height budget is `log_2 S < (14 − log_2 243)·d = 6.0752…·d`, so heights
may grow like `2^{cd}` for any `c < 6.0752` and the instance still closes.

**Prior art (the criterion's shape, recorded).** The criterion is a
published shape, not a new one: Theorem 3.1's proof in the held
Bugeaud–Yao manuscript
([[../library/bugeaud_yao_2017_padic_irrationality_exponents/_index|bugeaud_yao_2017_padic_irrationality_exponents]]) runs
the same mechanism end to end — a Padé remainder whose p-adic value is
computed exactly by leading-term domination under a nonvanishing
certificate (their (3.3)–(3.4)), archimedean control by plain integer
sizes on the cleared values ((3.6), (3.8)), and the order-versus-height
sandwich feeding their exclusion Lemma 2.1 — and the Remark after it
carries the same trade at rational arguments `r p^w/s`: its size condition
`max{r p^w, s} < p^{2w}` reads `243 < 2^{14}` at `(p, w, s) = (2, 7, 243)`
— the height budget `(14 − log_2 243)·d` above in per-degree form — and
its exponent figure is the `2.3044…` quoted below. Corpus-specific is only the packaging: raw Padé
degree `d → ∞` at the fixed point with no Mahler iteration, which forces
the explicit degree-by-degree certificate `v_2(r_R) ≤ 6` — checked
computationally where the published route consumes Hankel-nonvanishing
theorems, the recognized bottleneck for such use (Bugeaud, *On the
rational approximation to p-adic Thue–Morse numbers*, arXiv:2110.01855) —
and the weaker Liouville-form conclusion by the standard nonzero-integer
pinch; the "no imported theorem" phrasing below records logical
self-containment, not method novelty.

**Measured, exact (evidence: `evidence/pade_2adic_bound/main.py`, stdlib
only, no float in any inequality).** The primitive integer `[d/d]` Padé
denominators of `T_{pf}` for `d = 1…110`: order conditions re-checked
directly; `R = 2d + 1` for every `d ≥ 6`; `v_2(r_R) ∈ {1,…,6}` at **all 110
degrees** — nonvanishing certified throughout, never at the `≥ 7` failure
threshold; `log_2 S/d ∈ [0.154, 1.000]` against the `6.0752` budget (about a
sixth used). Hence, unconditionally and with no imported theorem
(candidate):

> If the 2-adic value `T_{pf}(128/243) = p/q` in lowest terms, then
> `max(|p|,|q|) > 2^{617}` (attained at `d = 107`; the bound grows `≈ 5.8·d`,
> a sample, not a ceiling). Under the STRICTLY STRONGER joint hypothesis
> that one rational equals both the real and the 2-adic sums, the real
> remainder additionally supplies `α^R` and the figure improves to
> `q > 2^{805}`; the page's instance needs only the 2-adic reading, so
> `2^{617}` is the operative certified bound.

**Prior art (the partial, recorded).** The `2^{617}` statement itself has
no literature hit; its genre is established art. Certified finite sweeps
of approximation data yielding unconditional "if rational, then the
height exceeds B" bounds are classical via continued-fraction convergents
— Brent, *Computation of the regular continued fraction for Euler's
constant*, Math. Comp. 31 (1977): if `γ` or `e^γ` equals `P/Q` then
`|Q| > 10^{10000}`; Brent–McMillan, *Some new algorithms for
high-precision computation of Euler's constant*, Math. Comp. 34 (1980)
305–312, raising the figure to `10^{15000}` — with no located instance
instrumented by Padé forms carrying p-adic valuation certificates. And
the conclusion is strictly subsumed by the close recorded next:
transcendence of `T_{pf}(128/243)` in `Q_2` retires the height bound, so
the partial's standing value is methodological (the instrument
combination and its exact certificates), not the number.

**Prior art (the shorter route, recorded).** The value is a `Q`-affine image
of a published object: with `u` the regular-paperfolding 0/1 code of
`routes/moved_corner_residue_pincer` (`u_{4n} = 1`, `u_{4n+2} = 0`,
`u_{2n+1} = u_n`) and `G = Σ u_n z^n`, machine-checked exactly
(`evidence/pade_2adic_bound/main.py`): `u_n = 1 − ξ^{pf}_n`,
`G = 1/(1−z⁴) + z·G(z²)` — Bugeaud–Yao's `G_{0,2}`, their (4.6) at
`(α, β) = (0, 2)` — and `T_{pf} = 2G − 1/(1−z)`, so at `α = 128/243`
(`1/(1−α) = 243/115 ∈ Q`) `T_{pf}(α)` is irrational (transcendental) in
`Q_2` **iff** `G(α)` is. §3 of this page already records that the Remark
following Bugeaud–Yao Theorem 3.1 "gives transcendence at `rp^w/s`, covering
`(p,w,r,s) = (2,7,1,243)`" (recorded there for the Thue–Morse value at this
same argument), and the pincer route records that "the same Remark applies"
to the paperfolding member. That read has been performed against the held
manuscript
([[../library/bugeaud_yao_2017_padic_irrationality_exponents/_index|bugeaud_yao_2017_padic_irrationality_exponents]]), clause by
clause, and **the Remark's hypotheses admit the instance**: `r = 1` and
`s = 243` are coprime with `r ≠ 0`, `s > 0`, and `2 ∤ rs`; `G_{0,2}` has
integer coefficients and its (4.6) is exactly the paper's (3.1) shape at
`d = 2` with `A = 1`, `B = 1 − z⁴`, `C = z`, `D = 1` in `Z[z]`; the orbit
values `(128/243)^{2^m}` lie in `(0, 1)`, where `B·C·D` never vanishes;
the nonzero Hankel subsequence with `ρ = 1` is the paper's own
Theorem 4.4/4.1(i) route (`B(0) ≡ 1`, `C(0) ≡ 0` mod 2, and `G_{0,2}`
mod 2 not rational since `β ≠ α + 1`); and the Remark's size condition
`max{rp^w, s} = 243 < 2^{14}` holds, so even its irrationality-exponent
clause applies — `μ(G_{0,2}(128/243)) ≤ 14/(14 − log_2 243) = 2.3044…`
— though the instance needs only irrationality. Hence,
composed through the proved affine transfer, **the open instance above is
closed by published prior art**: `T_{pf}(128/243)` is transcendental in
`Q_2`, so `#supp_2 ν(W_{ε*}) = ∞` and `Φ_j(W_{ε*}) → ∞`. Honest rungs
carried with the close: source-transcription corrections are author-recorded.
The Remark's alleged transcendence leg cites Wang–Xu [WX06, p. 464] —
Adv. Math. (China) 35 (2006) 463–475, held, its p. 464 Theorem — whose
[[../library/wang_xu_2006_padic_transcendence_measures_mahler/evidence/verify/page_464_theorem/_index|original scoped FAIL]] records the measure-transcription defects.
The `m = deg_y P = 1` reductions, conditions (2) reading `d^2 > d` and
`d > 1`, and the proposed sufficiency of `B·C·D ≠ 0` along the orbit
remain unverified author reasoning. The DISTINCT held Wang 2006 paper
(Acta Math. Sin. Engl. Ser. 22 (2006) 187–194) has a separate
[[../library/wang_2006_padic_transcendence_mahler_values/evidence/verify/theorem_1/_index|original scoped FAIL]] for an omitted integer qualification.
The proposed use of its Theorem 1 on the Remark's first-order equation as
its `n_0 = 1` case, the second-cover claim, and the claimed independence
of that cover remain unverified author reasoning. Both original FAIL findings
retain their frozen subjects; these source-transcription corrections supply no
fresh fidelity, proof or application verdict — and its μ clause is stated with
verification omitted ("slightly technical, but direct and routine"), the
same conditional standing `moved_corner_residue_pincer` records for its own
instance.

**The two-step check, discharged:** step (i) — read the Remark and
check its hypotheses admit `(2, 7, 1, 243)` for `G_{0,2}` — has run and
passed (the clause-by-clause record above), so step (ii) — prove
`log_2 S(d) < 6.0752·d` for the paperfolding Padé denominators as a
theorem (measured `≤ d` here) via the mod-2 Hankel-determinant
nonvanishing route — is not needed for the instance and stays recorded
only as the citation-independent alternative should the Remark's reading
ever be refuted. No successor door is opened.

**Dead micro-route, recorded (the naive automatic-source construction).**
Coding a square-free source word through a block code does NOT bound image
demand in general: the corpus already holds a machine refutation
(`repetition_length_rigidity`, the suffix-nested `221/2221/22221`
construction), and the same failure recurs at the 2-block-coding level — the
4-letter square-free 2-block coding of Thue–Morse pulls parity-level
near-squares `x·a·x` back to genuine `t`-squares of period `2^a`, which exist
at every scale. Reopening condition: a source construction controlling
*gapped* squares (`xax`-type agreement runs), not just squares — THEOREM W's
`A_K` bounds are exactly such a control, obtained directly on the binary
word rather than through a coding.

### 7.4 Standing correction to THEOREM W(b): the named target is on the collision face

THEOREM W(b) records `ε* = μ(ξ^pf)` as an admissible `{2,3}` code "on which
THEOREMs A, E, and V are all silent". That remains true **and is not the same
as being outside the front's repetition instruments**: the equal-factor
collision face of
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/collision_face_ceiling/_index|collision_face_ceiling]]
**fires** on `ε*`.

> **Fact.** For every `B = 2^r`, `ξ^pf[B:2B] = ξ^pf[3B:4B]`; applying `μ` and
> writing `M = 2B` gives `d[M:2M] = d[3M:4M]`. By pair balance `N_{4M} = 14M`
> and `D_{3M} = 15M/2`, so the collision score at `(s,t,M) = (M, 3M, M)` is
> `M(14 − (15/2)log₂3)`, positive and linear in `M` because `2^{28} > 3^{15}`.
> Hence `E(ε*) = +∞`, and Theorem CF excludes `ε*` outright.

*Proof of the block identity.* `ξ^pf(n)` is the bit one above the lowest zero
bit of `n` (equivalent to the page's recurrences `ξ_{4k}=0`, `ξ_{4k+2}=1`,
`ξ_{2k+1}=ξ_k`). For `0 ≤ j < B−1`, `B+j` and `3B+j` differ by `2^{r+1}` so
agree on bits `0..r`, and the lowest zero bit of `j` lies strictly below `r`,
so the read value depends only on those bits. For `j = B−1` the two indices are
`2^{r+1}−1` and `2^{r+2}−1`, both all-ones, both reading `ξ^pf(0) = 0`. ∎

**No contradiction with LEMMA M.** LEMMA M bounds *consecutive* block powers;
this witness is a repeat across a gap of length `M`, i.e. **nonconsecutive**.
Both statements stand.

**Consequences for this page's frontier, stated plainly.**

1. Both of this page's completed infinite-support targets — the Thue–Morse
   class of THEOREM 3 and `ε*` — lie inside `{E = ∞}`. The first completed
   target off the collision face is recorded on
   [[research/spine_potential/g2_prime_top_density_kill_l528/leads/steady_drift_return_residual/_index|steady_drift_return_residual]]
   (§7b, THEOREM QP): PB4's germ `d*` and the quadratic-progression
   pair-balanced class, excluded through THEOREM U and a Tschakaloff/Padé
   irrationality lemma (tier-0 candidate). That section also proves that
   the entire QP class has finite collision excess, using PB3; its Lemma SP
   constructs short forms for arbitrary pair-balanced sources but leaves
   evaluation nonvanishing open. Its conditional SR criterion (§7d)
   gives a sufficient condition for the positive-seed subproblem by
   selecting denominators with an explicit real lower bound; that
   selection is not established.
   [[research/spine_potential/g2_prime_top_density_kill_l528/leads/coprime_sp_separation_obstruction/_index|Theorem CS]]
   now gives coprime exact-SP pairs for the already excluded Thue–Morse
   source with nonzero remainders but failed real separation at unbounded
   indices. This limits a selection mechanism, not this page's completed
   exclusions. The alternative
   [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|modular criterion SM]]
   has infinitely many witness levels but still needs height control.
2. The wall-SEVEN placement is therefore: *the pair-balanced family is not
   contained in the face* (an existence statement, now constructive — see
   `collision_face_ceiling` Theorem PB4, which names an explicit aperiodic
   pair-balanced germ with `E < ∞`), *while every currently completed instance
   on this page is inside it*.
3. The successor Padé/citation item on `T_pf(128/243)` targets a germ Theorem
   CF already excludes; it is calibration, not new stratum removal, and must
   not be absorbed as rung-(ii) movement on
   [[research/spine_potential/g2_prime_top_density_kill_l528/doors/steady_drift_lift_forcing/_index|steady_drift_lift_forcing]].

Nothing here disturbs THEOREM U, THEOREM 2, THEOREM U2 or LEMMA M.

## 8. The L527-side analog, stated and not claimed

L601's original tape form is `DIV*(w) ∧ H1(w) ⟹ #supp_2 ν(w) = ∞`; L687
(tier 0) gives the minimal form `H1(w) ⟹ #supp_2 ν(w) = ∞`. Every code in
`T_orb` — and likewise `ε*`, whose depths are `≤ 3` — has pd score tending to
`−∞`, so pd positions are cofinal and **H1 fails nonvacuously**. This page
therefore supplies **no** L527 instance. What transfers is only a
construction target: a Mahler-type collapse for an explicit H1 word plus a
height-beating auxiliary pair.

## 9. Dependencies

- **Consumed at live tier-0 candidate standing:** THEOREM I (ledger, I.5,
  I.6), THEOREM C, THEOREM D — all on `confinement_digit_ledger`; THEOREM V
  (the varying-pattern floor) for §5's placement only.
- **Consumed for the placement in §5:** `repetition_length_rigidity`'s
  repetition law and early-square kill lemma (tier 0, candidate), and L260
  (tier 0) through them.
- **Definitional only:** L601's `ν, R_t, y_t` vocabulary and (0.1).
- **External, for word classification only:** overlap-freeness of Thue–Morse
  (Berstel–Séébold, *Discrete Appl. Math.* **46** (1993) 275–281) — used in
  §5's aperiodicity bookkeeping; NOT used by THEOREM W, whose square bound is
  proved self-contained above.
- **External, consumed in §7.3 at the prior-art rung:** Bugeaud–Yao (2017),
  the Remark following Theorem 3.1, at `(p,w,r,s) = (2,7,1,243)` for
  `G_{0,2}`, closing the open instance through the affine transfer; its
  transcendence leg rides Wang–Xu [WX06, p. 464], author-recorded and
  unverified. For THEOREM 2 (§3) the same source is stronger prior art and
  NOT consumed: that proof is self-contained.
- **External, recorded as classical kin and NOT consumed:** the bounded-square
  binary avoidance line (Entringer–Jackson–Schatz 1974; Fraenkel–Simpson
  1995; Rampersad–Shallit–Wang 2005) — the neighborhood of LEMMA M's
  hypothesis; and the classical fact that the regular paperfolding word has
  squares only of periods `{1,3,5}` (Allouche's line) — THEOREM W(a) proves
  the weaker `≤ 7` bound self-contained and the battery observes exactly
  `{1,3,5}`; the corpus consumes only the self-contained bound. These
  attributions are from the author's knowledge; an independent literature
  sweep is owed, and none of them is load-bearing.

## 10. Evidence

`evidence/resolve_battery.py` (stdlib-only, exact `int`/`Fraction`, no float
in any assertion, all horizons fixed constants printed in the report;
deterministic): **397,513 exit-determining checks**, sections A–H as cited
throughout; output committed beside it as
`evidence/resolve_battery_report.txt`. Run from the repository root:

    python3 wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/carry_nonstabilization_principle/evidence/resolve_battery.py /tmp/carry_nsp_report.txt

The two earlier drivers (`thue_morse_nsp_driver.py`, 64,530 checks;
`independent_audit.py`, 14,888 checks, shared-nothing) and the convergence
battery (`converge_independent_check.py`, 2,656 checks) were each re-run
from byte-identical copies (SHA-256 verified) and reproduced their recorded
outputs byte-for-byte.

`evidence/pade_2adic_bound/main.py` (stdlib-only, exact `int`/`Fraction`,
floats only in printed `log_2` displays, never in an inequality) carries
§7.3's corrected-coordinates block: the affine-transfer identities
(a)–(e), the 2-adic crossing criterion's per-degree data for `d = 1…110`
(order conditions re-checked directly, independent of the solver), the
nonvanishing certificate `v_2(r_R) ≤ 6` at all 110 degrees, and the
certified bound `max(|p|,|q|) > 2^{617}` at `d = 107`. Exits 0 iff every
check passes.

## 11. Open verification obligations

**Three-package verification.** Independent fresh-context verification of
`../band_deficit_partition/_index.md`, `../confinement_digit_ledger/_index.md`,
and this page, in that dependency order; bridge-free legs first (THEOREM U,
THEOREM 2, THEOREM W), then the five named seams: THEOREM U resummation
legality, LEMMA M(1) even-period counting, THEOREM W's odd-K alternating
factor, U2(iii) |u|-growth, and the truncation-height telescope. §7.3's
citation read has run and passed (recorded there); its clause-by-clause
record is inside this pass's audit scope like any other page content, but
no further step waits on the pass.
