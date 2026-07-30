---
name: ceiling_law_derived
desc: |
  The per-rung ceiling law derived: Lemma A (shifted, unconditional via the
  phase-free bound c <= q*3^q), Lemma B (prefix, exact iff), Corollary C
  (CF-only D-free ceilings), the zero-row theorem proved at every rung, and
  the one remaining conjectural ingredient (the plateau datum) named. Tier 0.
tags: []
sources: []
created: 2026-07-29T23:16:38Z
updated: 2026-07-29T23:16:38Z
---

# ceiling_law_derived

**Tier 0, author-recorded** (produced at CONVERGE, iteration 1 of the
`ra_rung_cell` probe; zero-row fold and one prose correction at RESOLVE;
runnable checks `scripts/ceiling_law_derived.py` and
`scripts/plateau_zero_row.py`, both exit 0, exact rational/integer arithmetic
only).

The lead records the per-rung ceiling law as a *conjecture* with two exact data
points; (R-a)'s next rung adds a third. The results below replace the data-point
framing: the ceiling arithmetic is a theorem, and the only conjectural
ingredient left is the plateau datum.

Notation: `(p, q) = (p_k, q_k)` a supercritical convergent of `L3 = log2 3`
(`3^q > 2^p`), `D = 3^q − 2^p > 0`, `p' = p_{k+1}`, `L* = p + p' − 1`, and `c_φ`
the rotated affine constant `Σ_{j: w_j = 1} 3^{#ones after j} 2^j`.

**Lemma A (shifted form, d = 0).** Let `M = L* − 1` and let `b*` be the largest
integer with `D·2^b < 2^M` (that is `floor(M − log2 D)`, the law's value). If
`c_φ < 2^{b*}` then the exact largest firing `b0` for the Theorem-A cell
`(M, φ, 0)` is exactly `b*`.
*Proof.* At `b*`: `D < 2^{M−b*}` with both integers, so `2^{M−b*} − D ≥ 1` and
hence `2^M − D·2^{b*} ≥ 2^{b*} > c_φ` — fire. At `b*+1`: `D·2^{b*+1} ≥ 2^M` by
maximality of `b*`, and `c_φ ≥ 0` — no fire. ∎

**Lemma A' (a priori, phase-free).** `c_φ ≤ q·3^q` at every phase.
*Proof.* The i-th one of the lower Christoffel word of slope `q/p` sits at
position `j_i ≤ i·p/q`, so its term `3^{q−i}2^{j_i} ≤ 3^{q−i}2^{ip/q} ≤
3^{q−i}3^i = 3^q`, using `2^{p/q} ≤ 3` — supercriticality is exactly what makes
the bound work — and there are `q` terms. ∎
Since `b* > p' − 3 + log2 q'` and `log2(q·3^q) < p + 1 + log2 q`, Lemma A's
hypothesis holds at EVERY phase whenever `p' − p ≥ 4 + log2(q/q')`, which holds
at every supercritical rung `k ≥ 2` (direct check at k ∈ {2, 4}: p′−p = 5 resp.
46 against thresholds < 4; for k ≥ 6, `p' − p ≥ p_{k−1} ≥ 65`). **So the
shifted-form ceiling law is unconditional on the whole ladder** (the k = 0 rung
(1,1) is vacuous), given only the plateau datum.

**Lemma B (prefix form, d = 1), an exact iff.** Let `b*` be the largest integer
with `D²·2^{2b} < 2^{L*−1}`. The `c_φ`-included ceiling equals `b*` **iff**

    2·c_φ·D·2^{b*} + c_φ²  <  2^{L*−1} − D²·2^{2b*}

— one exact integer comparison. *Proof.* Fire at `b*` is
`(D·2^{b*} + c_φ)² < 2^{L*−1}`, which expands to exactly that; no-fire at
`b*+1` is automatic because `(D·2^{b*+1} + c_φ)² ≥ D²·2^{2b*+2} ≥ 2^{L*−1}` by
maximality. ∎
The criterion is not vacuous, but its slack is astronomical: the perturbation is
a relative `2^{−(b* + bitlen D − bitlen c_φ)}` of the leading term while the
available gap is a factor in `(1, 4]`. Measured relative perturbation:
`2^−194` at (84,53), `2^−11828` at (1054,665), `2^−37603` at (50508,31867) — the
criterion holds at all three. The law can only fail at a rung where `D²` sits
within that relative distance of a power of two.

**Corollary C (a D-free, CF-only exact ceiling).** With `u = D/2^p = 2^δ − 1`
and `δ = q·L3 − p ∈ (0,1)`:

    shifted:  b* = max{ b : u  < 2^{p'−2−b} }
    prefix:   b* = max{ b : u² < 2^{p'−p−2−2b} }

`δ` is bracketed by exact rationals from any exact bracket `A < L3 < B`
(`δ ∈ (qA − p, qB − p)`), and `u` by `δ·ln2 < 2^δ − 1 ≤ δ·ln2 + (δ·ln2)²`, with
`ln 2` bracketed exactly by partial sums of `ln 2 = Σ_{k≥1} 1/(k·2^k)` (positive
terms; tail `< 1/((n+1)2^n)`). **Nothing here evaluates `3^q` or `D`.** The
bracket PINS and matches the measured ceiling at all three rungs and both forms
(`208`, `11849`, `24739`, `37633`, `125758`).

**Closed form and the consequence for the enemy map.** Substituting the standard
CF estimate `δ = 1/(q_{k+1} + q_k·θ_k)` with `θ_k = [0; a_{k+2}, a_{k+3}, …]`:

    b0_max^shifted(k) = floor( p_{k+1} − 2 + log2((q_{k+1} + q_k θ_k)/ln 2) )
    b0_max^prefix(k)  = floor( (p_{k+1} − p_k)/2 − 1 + log2((q_{k+1} + q_k θ_k)/ln 2) )

The ceiling at rung k is essentially the NEXT convergent's numerator `p_{k+1}`,
so each new rung buys a frontier ≈ `2^{p_{k+1}}` and the whole ladder's
exclusion schedule is readable off the continued fraction of `log2 3` with no
rung-sized computation. Conditional projection (on the plateau datum, and on CF
terms past `a_11`, which are NOT certified here):

    rung k=12: (p,q)=(176251,111202), p'=301994, L*=478244
               prefix ceiling 62888, shifted ceiling 302010,
               stage-2 frontier 2^301970

and the lead's stage-2 conversion (valid while `L* ≤ 531441 = 3^12`) covers
rungs k = 6, 8, 10, 12 and stops at k = 12; k = 14 needs a longer pad stage.

**Zero-row theorem (the staircase's first row, proved for every rung).** With
`W` the canonical mechanical word (`W(n) = e(n+1) − e(n)`,
`e(n) = floor(n·α)`, `α = 1/L3`) and the profile the lower Christoffel word of
slope `β = q/p`: minimised over all p phases, the prefix defect count is zero
exactly for `L ≤ p − 1`, and phase 0 is optimal.
*Proof.* The profile's periodic extension at phase j is the mechanical word of
slope β with intercept `ρ = {jβ}`; since `gcd(q,p) = 1` the p phases realise
exactly the intercepts `j/p`. Summing letters, agreement on `[0, L)` is
equivalent to `floor(mα) = floor(mβ + ρ)` for all `m ∈ [1, L]`. As `β > α`
(because `p/q < L3`) and `ρ ≥ 0`, the right side dominates, so the condition is
`mβ + ρ < floor(mα) + 1` — weakest at `ρ = 0`, which is why phase 0 is optimal.
For `m < p`: if `floor(mβ) > floor(mα)`, some integer N has `mα < N ≤ mβ`,
i.e. `p/q ≤ m/N < L3`; equality is impossible (`gcd(p,q) = 1` would force
`m ≥ p`), so `p/q < m/N < L3 < p'/q'` puts m/N strictly inside the Farey
interval `(p/q, p'/q')`, whence `N ≥ q + q' > q'` (the two neighbor gaps
`m/N − p/q ≥ 1/(Nq)` and `p'/q' − m/N ≥ 1/(Nq')` sum to `1/(qq')`); but
`N ≤ mβ < pβ = q < q'` — contradiction. At `m = p`: `pβ = q` exactly while
`pα = q − δ/L3 ∈ (q−1, q)` (δ = q·L3 − p ∈ (0,1), L3 > 1), so the floors
differ — for every `ρ ≥ 0`. ∎
Machine-checked exactly (`scripts/plateau_zero_row.py`, exit 0) at the five
nontrivial supercritical rungs — (3,2), (19,12), (84,53), (1054,665) and the
new (50508,31867); the k = 0 rung (1,1) is vacuous (`p − 1 = 0`). The measured
zero row at the new rung, 50507 with argmax phase 0, is exactly `p − 1` at the
provably optimal phase.

**The remaining gap, named.** With the zero row proved, the plateau datum
reduces to its SECOND row — `L* = p_k + p_{k+1} − 1` with `d_min = 1` there and
`d_min = 0` through `L* − 1` for the shifted form — which is
measured at three rungs and unproved. Its shape is that of a Sturmian agreement
length (the mechanical word of slope `1/log2 3` against the periodic Christoffel
word of a convergent slope, minimised over phases). Whether the classical
three-distance / Ostrowski literature supplies it verbatim in this
phase-minimised form is NOT settled here, and is the highest-value literature
check to run next.

**Fence.** These are statements about the ceiling arithmetic of the Theorem-Z /
Theorem-A cell tests at supercritical convergents of `log2 3`, nothing more.
They assert no plateau fact, close no face, move no cap, and make no F1/F2/F3,
all-scale, uniform-intercept, SC_HIRC or Collatz claim.
