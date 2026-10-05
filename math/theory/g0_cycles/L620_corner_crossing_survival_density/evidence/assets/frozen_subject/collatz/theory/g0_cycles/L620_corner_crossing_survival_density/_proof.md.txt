---
name: theory/g0_cycles/L620_corner_crossing_survival_density/_proof
desc: |
  Proofs of L620's four parts -- the telescoping beta identity, the
  closed-form depth-nu certificate, the exact 2-adic phase law, and the
  certified depth-nu Haar firing mass with the band population law and
  census growth constant -- plus Lemma E, the monotone bucketing that yields
  rigorous lower bounds on sigma_nu at depths the exact sums do not
  reach. Candidate proofs awaiting adversarial audit; tier 0.
tags: []
sources: []
created: 2026-07-31T23:24:34Z
updated: 2026-07-31T23:24:34Z
---

# theory/g0_cycles/L620_corner_crossing_survival_density/_proof

[[theory/g0_cycles/L620_corner_crossing_survival_density/_index|..]]

***

**Ladder label: candidate proof awaiting adversarial audit** for Lemmas
A–C, Theorem D, and Lemma E. Tier 0 throughout. Notation as in the
statement: corner cell `K`, `A`, `Delta = 2^A − 3^K > 0`,
`N = 3^K − 2^K`, `F = N/Delta`, `q = 2/3`,
`G(j) = 2^j 3^{K−j} − 2^K > 0` for `j < K`; band edges
`b_r = ⌊F(1+q^r)⌋`; first-order class `x ≡ −1 mod 2^{r+1}` (L369's
floor-adic pinch). For an odd `x` in the first-order class write
`x+1 = 2^{r+1}v`, `g = v_2(v)`, `s = r+1+g`, and let `(j_ν, δ_ν)` be the
crossing jumps of `x`'s letter word with `D_ν = Σ_{i≤ν} δ_i`, `D_0 = 0`,
`E_ν = j_ν − r`. By L369's crossing expansion, `j_1 = s`,
`δ_1 = v_2(3^s u − 1)` with `u = v/2^g`, and each subsequent jump sits
`h_ν` further on with `h_ν = v_2(y_ν + 1)`, so `E_1 = 1+g` and
`E_{ν+1} = E_ν + h_ν`. Put

    α_ν = Σ_{i≤ν} 2^{D_{i−1}} (2^{δ_i} − 1) q^{E_i}.

## Lemma A (telescoping beta — part (A))

For every `ν`, the `2^K` coefficient of the depth-`ν` partial sum is
exactly

    β_ν := Σ_{i≤ν} 2^{D_{i−1}}(2^{δ_i}−1) = 2^{D_ν} − 1.

*Proof.* `2^{D_{i−1}}(2^{δ_i}−1) = 2^{D_{i−1}+δ_i} − 2^{D_{i−1}} =
2^{D_i} − 2^{D_{i−1}}`; sum and telescope against `2^{D_0} = 1`. ∎

At `ν = 2` with `δ_2 = 1` this is `2^{d+1}−1`: any hand-built depth-2
cylinder table's `β` is the `ν = 2, e = 1` instance of a closed form,
not a per-row coincidence.

## Lemma B (the depth-bounded certificate — part (B))

Using `3^K q^r = 3^{K−r}2^r`, for every `ν`

    P_ν − N q^r = 2^K ( (3/2)^{K−r}(α_ν − 1) − (β_ν − q^r) ),
    P_ν := Σ_{i≤ν} 2^{D_{i−1}}(2^{δ_i}−1) G(j_i).

Hence if `α_ν > 1` and

    K − r  ≥  log_{3/2}( (2^{D_ν} − 1) · 3^{E_ν} ),

then `P_ν > N q^r ≥ E(x)`, so no closing word exists and `x` is excluded
as a corner-cell cycle minimum. (Use `α_ν − 1 ≥ 3^{−E_ν}` — `α_ν` is a
rational with denominator dividing `3^{E_ν}` — and
`β_ν − q^r < 2^{D_ν} − 1`.)

*(A former corollary claiming the corner-cell certificate at bounded
depth is exactly `α_ν > 1` was removed by the pooled verification's
exact counterexample: `E_ν = j_ν − r` is unbounded at bounded depth —
the witness takes `E ≈ 2.06·10^{20}`, and `2.71·E` dwarfs `K − r`, not
the reverse. The conditional implication above is the surviving form.)*

## Lemma C (the exact phase law — part (C))

Inside the first-order class of band `r`, under Haar measure on the
2-adic phase, `g`, `δ_1`, `h_1`, `δ_2`, `h_2`, … are independent with

    P(g = k) = 2^{−(k+1)} (k ≥ 0),    P(δ = k) = P(h = k) = 2^{−k} (k ≥ 1).

*Proof.* `v` is Haar on `Z_2`, so `g = v_2(v)` is `Geom_0` and
`u = v/2^g` is Haar on `Z_2^*`. Multiplication by the unit `3^s`
permutes `Z_2^*`, so `3^s u − 1` is Haar on `2Z_2`, giving
`δ_1 = v_2(3^s u − 1) ~ Geom_1` and `y = (3^s u − 1)/2^{δ_1}` Haar on
`Z_2^*`; iterate. ∎

The law does not depend on `r` at all; and the class counts of any fixed
cylinder family depend on `r` only through `3^{r+1} mod 2^m`, hence are
periodic in `r`.

## Theorem D (the certified Haar firing mass — part (D))

Define `H_ν = {(3/2)^{K−r} ≥ (2^{D_ν} − 1)3^{E_ν}}` and
`τ_ν = Pr[α_ν ≤ 1 or H_ν fails]` under Lemma C's law. Lemma B
certifies exclusion exactly on `{α_ν > 1} ∩ H_ν`, of Haar measure
`1 − τ_ν`; the set identity is the whole proof. `σ_ν := Pr[α_ν ≤ 1]`
is the alpha-test survival probability, and `1 − σ_ν ≥ 1 − τ_ν` is an
upper bound for the certified firing mass. Any finite-band statement
must separately enumerate a finite union of phase cylinders and charge
at most one endpoint discrepancy per residue cylinder; it must not
identify full Haar support with the finite band.

Computed exactly (`evidence/main.py`, exact integers/`Fraction`,
one-sided bracketed truncation `4·10^{-28}`):

    σ_1 = 0.571430752324108…   = 4/7 + 2.180895…·10^{-6}   (bracket lower end + 2^{-93} … + 2^{-91})
    σ_2 = 0.157216648326405…   (bracket + 2^{-95} … + 2^{-91} + 2^{-140})

both certified as brackets — the printed rationals are the exact
partial sums `ŝ_1` (`g ≤ 90`) and `ŝ_2` (`g ≤ 90, h ≤ 140`), with
geometric tails `2^{-91}` and `2^{-91} + 2^{-140}` and lower masses
`2^{-93}` and `2^{-95}` from the surviving cylinders
(`evidence/bracket_check.py` enumerates both survivors and the tails
directly). `σ_1` re-derives the
full_window door's recorded constant `4/7 + 2.18·10^{-6}` from an
independent framework, and the same computation independently reproduces
the door's recorded refutation that `dmax(g) = ⌊g/2⌋+1` first fails at
`g = 11` with `dmax = 7`. The direct six-fold sum with one-sided
truncation (`evidence/sigma3_exact.py`, exact dyadic accumulators)
brackets the depth-3 value:

    σ_3 ∈ [0.066220417180682, 0.066220417180685]   (exact tail allowance
    5/2^51 = 2.220446049250313…·10^{-15}, displayed width 3·10^{-15}),

strictly below `σ_2`, and strictly above Lemma E's rigorous depth-3
lower bound `0.066215276111` (deficit `5.141·10^{-6}`, the DP's grid
loss, positive as one-sidedness requires).

**Band population law.** `N_r = #{x ∈ B_r : x ≡ −1 mod 2^{r+1}} =
F/(2·3^{r+1}) + O(1)`, because `b_r − b_{r+1} = Fq^r(1−q) + O(1) =
Fq^r/3 + O(1)` and the first-order class meets an interval of length `ℓ`
in `ℓ/2^{r+1} + O(1)` points. Consequently the first-order census to
height `H` above the floor grows as `H^{log_{3/2}3} = H^{2.7095…}`, with
exact per-4x-rung constant `3^{log_{3/2}4} = 4^{log_{3/2}3} = 42.7847…`
— the recorded "about 46x per 4x rung" is one ladder step of this
constant, not the constant.

## Lemma E (monotone bucketing — the rigorous lower bounds)

Let `V(S, M)` be the probability that a phase with remaining budget
`S = 1 − α_ν` and multiplier `M = 2^{D_ν}q^{E_ν}` survives the next `k`
crossings. Then `V` is nondecreasing in `S` and nonincreasing in `M`.

*Proof.* Induction on `k`. For `k = 0`, `V ≡ 1`. For `k ≥ 1`,
`V(S,M) = Σ_{h,δ} 2^{−h−δ} 1[M(2^δ−1)q^h ≤ S] V(S − M(2^δ−1)q^h,
M2^δq^h)`. Raising `S` can only turn indicators on and raises each
surviving `S`-argument; raising `M` can only turn indicators off, lowers
each surviving `S`-argument and raises each `M`-argument. Apply the
inductive hypothesis termwise. ∎

**Corollary (the computable bound).** Representing `S` and `M` on the
grid `2^{−B}` with the term and `M` rounded UP and `S` rounded DOWN, and
discarding `h > H`, `g > G` and low-weight states, yields a rigorous
lower bound on `σ_ν`. Computed values (grid slack — h-tail plus pruned
mass — `≤ 3.9·10^{-11}`): at `B = 14`, `σ_3 ≥ 0.066215276111` and
`σ_4 ≥ 0.033544503758`; at `B = 10` (state count saturates near 165,000,
so the DP runs deep), `σ_10 ≥ 0.002481310878` and
`σ_20 ≥ 0.000090280088`. The bound lands below the exact `σ_1`, `σ_2`,
`σ_3` at every grid, as it must.

## Scope

Nothing here asserts the asymptotic decay rate of `σ_ν` (a positive-drift
walk held below a barrier; the variational reading `ρ = 0.863744`, i.e.
`0.2113` bits per crossing, is a heuristic large-deviation computation) —
that rate and the `4.39` bits-per-crossing description cost are
measurements recorded on the consuming door, not claims of this page. In
particular `σ_∞ = 0`: bounded-depth crossing families eventually kill
every phase — the exclusion content of a bounded-depth cut is a density
statement, never a genre closure.
