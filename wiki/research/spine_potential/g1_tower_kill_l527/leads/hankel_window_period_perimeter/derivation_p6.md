---
name: research/spine_potential/g1_tower_kill_l527/leads/hankel_window_period_perimeter/derivation_p6
title: The P6 derivation of the R1 family H1 boundary
desc: |
  The P6 derivation: the run-start reduction (Lemma 1), the finite
  window (Lemma 2), the late-block pd characterization (Proposition
  3), the H1 boundary WordH1(v) iff 3c > 2h (Theorem 4), and the
  composition theorem restricting TIF*_min to the R1 family (Theorem
  5 = P7). Author-recorded candidate-proof material.
tags: []
sources: []
created: 2026-07-31T15:10:00Z
updated: 2026-10-07T15:43:31Z
---

# The P6 derivation of the R1 family H1 boundary

***

*Author-recorded candidate-proof material (tier 0): the P6 derivation
for
[[research/spine_potential/g1_tower_kill_l527/leads/hankel_window_period_perimeter/_index|the perimeter lead]]
(Theorem 4 below is P6; Theorem 5 is P7).*

Everything below is stated against the KERNEL definitions of
`lean/Collatz/G1Tower/L601_TapeInfinitudeForm/Statement.lean` — not
against any lead's paraphrase:

- `runDepth w k` = the least `r >= 0` with `bit w (k+r) = 0` (`⊤` iff the
  tail from `k` is all ones);
- `WordIsPd w k`  ⟺  `∀ j, 3·runDepth w (k+j) ≤ 3·runDepth w k + 2j`
  (in `WithTop ℕ`);
- `WordH1 w`  ⟺  `∀ V, ∃ K, ∀ k ≥ K, WordIsPd w k → V < runDepth w k`.

## Setting

Fix positive integers `d0, g0, c, h`. The R1 word (the frozen ramp
lead's family, at its display) is

    v = 1^{D_0} 0^{G_0} 1^{D_1} 0^{G_1} ...   with  D_i = d0 + c*i,
                                                    G_i = g0 + h*i.

Positions from 0. Run `i` occupies `[s_i, s_i + D_i)` and gap `i` occupies
`[s_i + D_i, s_{i+1})`, where `s_i = Σ_{t<i} (D_t + G_t)`. Since `G_i ≥ 1`
for every `i`, no tail is all-ones and every `runDepth` is finite:

    δ(k) = D_i − u   for k = s_i + u, 0 ≤ u < D_i        (run positions)
    δ(k) = 0         for k in a gap.

So on this family `WordIsPd` reads: `∀ j ≥ 0: 3δ(k+j) ≤ 3δ(k) + 2j`, in ℕ.

## Lemma 1 (run-start reduction)

For every position `k`:

    WordIsPd(v, k)  ⟺  for every run index m with s_m > k:
                        3·D_m ≤ 3·δ(k) + 2·(s_m − k).

*Proof.* (⇒) These are the instances `j = s_m − k`. (⇐) Take any `j ≥ 0`,
`k' = k + j`. If `δ(k') = 0` the instance is trivial. If `k'` lies in the
same run as `k` (possible only when `k` is a run position and `j <
δ(k)`), then `δ(k') = δ(k) − j` and `3(δ(k) − j) ≤ 3δ(k) + 2j` holds.
Otherwise `k'` lies in a run `m` with `s_m > k`, at offset `u = k' − s_m ≥
0`, so `δ(k') = D_m − u` and `j = (s_m − k) + u`. From the run-start
instance at `m`:

    3δ(k') = 3D_m − 3u ≤ [3δ(k) + 2(s_m − k)] − 3u
           ≤ 3δ(k) + 2(s_m − k) + 2u   (since −3u ≤ 2u)
           = 3δ(k) + 2j.  ∎

## Lemma 2 (finite window)

For a position `k` let `m₁(k) := min{m : s_m > k}` and, for `m ≥ m₁(k)`,

    φ_k(m) := 3·D_m − 2·(s_m − k).

Then `φ_k(m+1) − φ_k(m) = 3c − 2(D_m + G_m)`, and `D_m + G_m = (d0+g0) +
(c+h)m` is strictly increasing. With

    m° := min{ m ≥ 0 : 2(d0 + g0 + (c+h)m) > 3c },

`φ_k` is strictly decreasing on `m ≥ m°`. Hence, with `M(k) := max(m₁(k),
m°)`,

    sup_{m ≥ m₁(k)} φ_k(m) = max_{m₁(k) ≤ m ≤ M(k)} φ_k(m),

and by Lemma 1: `WordIsPd(v,k) ⟺ max_{m₁(k) ≤ m ≤ M(k)} φ_k(m) ≤ 3δ(k)`.
A FINITE, exact criterion. ∎

## Proposition 3 (late-block pd characterization)

Write `τ_i := 3·D_{i+1} − 2·G_i = (3c − 2h)·i + A`, `A := 3d0 + 3c − 2g0`.
For blocks with `i + 1 ≥ m°`:

- run position `k` (depth `δ ∈ [1, D_i]`):  `pd(k) ⟺ 5δ ≥ τ_i`;
- gap position `k` at distance `ω = s_{i+1} − k ∈ [1, G_i]`:
  `pd(k) ⟺ 2ω ≥ 3·D_{i+1}`.

*Proof.* `m₁(k) = i+1 ≥ m°`, so Lemma 2's window is the single index
`i+1`. For a run position, `s_{i+1} − k = δ + G_i`, so `φ_k(i+1) = 3D_{i+1}
− 2δ − 2G_i ≤ 3δ ⟺ 5δ ≥ τ_i`. For a gap position, `δ(k) = 0` and
`φ_k(i+1) = 3D_{i+1} − 2ω ≤ 0 ⟺ 2ω ≥ 3D_{i+1}`. ∎

So for `i+1 ≥ m°` the pd positions of run `i` are exactly the depths
`δ ∈ [max(1, ceil(τ_i/5)), D_i]` (empty iff `τ_i > 5·D_i`), and the pd
positions of gap `i` are exactly the `ω ∈ [ceil(3D_{i+1}/2), G_i]` (empty
iff `2G_i < 3D_{i+1}`).

## Theorem 4 (the H1 boundary — unconditional, elementary)

    WordH1( v(d0,g0,c,h) )  ⟺  3c > 2h.

*Proof.* **Case 3c > 2h.** `τ_i → +∞` with slope `3c − 2h ≥ 1`, and
`2G_i − 3D_{i+1} = (2h − 3c)i + (2g0 − 3d0 − 3c) → −∞`. Pick `i₁ ≥ m°`
with `2G_i < 3D_{i+1}` for all `i ≥ i₁` (no gap position of block `i ≥ i₁`
is pd). Given `V`, pick `i₂ ≥ i₁` with `τ_i > 5V` for `i ≥ i₂`, and set
`K = s_{i₂}`. Any pd position `k ≥ K` lies in a block `i ≥ i₂`, cannot be
a gap position, and as a run position satisfies `5δ(k) ≥ τ_i > 5V`, i.e.
`runDepth(k) > V`. That is WordH1. (Non-vacuity, recorded: run STARTS are
pd for all large `i`, since `5D_i − τ_i = (2c + 2h)i + (2d0 + 2g0 − 3c) →
+∞`; so the pd position set is infinite and H1 is a statement with
content.)

**Case 3c ≤ 2h.** `τ_i` is non-increasing in `i` (strictly decreasing iff
`3c < 2h`; constant `= A` iff `3c = 2h`). Set `δ* := max(1,
ceil(max(τ_{m°}, A)/5))` — a constant independent of `i` — actually any
constant `δ* ≥ max(1, ceil(τ_i/5))` for all `i ≥ m°` works, and since
`τ_i ≤ τ_{m°}` for `i ≥ m°`, `δ* := max(1, ceil(τ_{m°}/5))` does. Since
`D_i → ∞`, there is `i₃ ≥ m°` with `D_i ≥ δ*` for all `i ≥ i₃`. Then for
EVERY `i ≥ i₃` the run position `k_i` with `δ(k_i) = max(1, ceil(τ_i/5))
≤ δ*` is pd (Proposition 3, its interval nonempty). Take `V := δ*`: for
every `K` there is `i ≥ i₃` with `k_i ≥ K`, `WordIsPd(k_i)` and
`runDepth(k_i) ≤ δ* = V`, i.e. NOT `V < runDepth(k_i)`. So WordH1 fails. ∎

## Theorem 5 (composition: the R1-family closure of TIF*_min)

**Candidate proof; conditional on Rochev 2011 Theorem 1.1
(UNVERIFIED-IMPORT, statement verified from the primary page images) and on
THEOREM R1(a) of the frozen ramp lead (tier-0 carrier).**

For EVERY positive `(d0, g0, c, h)`:

    WordH1( v(d0,g0,c,h) )  →  ¬ HasFiniteBinarySupport( nu(v) ).

Hence TIF*_min (`Collatz.L601.TIFStarMinimal`), restricted to the R1
two-parameter-block family, holds — the family contains NO counterexample
candidate to L527 (which stays open on the ledger; the bridge is the
kernel-backed `l527_iff_tifStarMinimal` of row L687, tier 0).

*Proof.* If `3c ≤ 2h`: WordH1 fails (Theorem 4) and the implication is
vacuous. If `3c > 2h`: by the whole-quadrant closure (the route's
computed window: hypotheses of Rochev Thm 1.1 hold at every positive
`(c,h)`; on the corridor `λ = c·log₂3/(c+h) < log₂3 < 8/5 <
189/116 < threshold`; off the corridor `λ = 1 < threshold`), the numbers
`1, f_q(ρ), f_q(ρ·2^{−h})` are Q-linearly independent, and R1(a) then
forces `nu(v) ∉ Q`. Finite binary support would give `nu(v) ∈ ℤ_{≥0} ⊆ Q`
(kernel vocabulary lemma `finiteBinarySupport_iff_exists_nat`). ∎

## Consequences (exact)

1. **P5(c) is ANSWERED.** The binding question the perimeter lead's
   P5(c) poses — "for which positive `(d0,g0,c,h)` does H1 hold for the
   R1 word; in particular does H1 hold OFF the corridor?" — has the exact
   answer `3c > 2h`, i.e. `h/c < 3/2`. H1 DOES hold off the corridor, on
   the whole band `log₂3 − 1 < h/c < 3/2`, for every `(d0,g0)`.
2. **The quadrant widening is REAL, not vacuous.** On the off-corridor
   band the R1 words satisfy WordH1 while (per the frozen lead's R1(c)
   DIV* leg and the arithmetic corridor/DIV* identity) DIV* fails there —
   so these words lie OUTSIDE TIF*'s original hypothesis class and INSIDE
   TIF*_min's. The band `log₂3 − 1 < h/c < 3/2` is the first concrete
   inhabited family in the minimal form's strict extension — and the
   closure covers it. (Remark rung: the ¬DIV* half of this sentence rides
   R1(c)'s recorded characterization plus a computational-evidence probe
   in the driver; nothing else in this note consumes it.)
3. **For `h/c ≥ 3/2` nothing is claimed and nothing is owed:** those
   words fail WordH1, so TIF*_min says nothing about them, in either
   direction. (Their seeds are still irrational — conditional — by the
   quadrant closure; that fact is simply not TIF*_min currency.)
4. **What this does NOT touch, said plainly:** L527 itself. The
   general-word transfer (the corridor-close map's entry 5) is exactly as
   open as the perimeter lead measures it. This closes the R1 SLICE of
   the word class, everywhere that slice meets TIF*_min's hypothesis.

## Machine verification

`evidence/r1_word_h1_boundary.py` (stdlib only, exact integers
throughout; every gate asserts a COMPUTED comparison — the L600UNLOCK
banned move is the named anti-pattern):

- H1a: `pd_direct` (the definitional check, brute-forced over the full
  finite window Lemma 2 justifies, with the window's tail-domination
  inequality asserted exactly per position) ≡ `pd_closed` (Lemma 1+2
  reduction) at EVERY position of sampled blocks, across a 16-point
  parameter grid covering `3c > 2h`, `3c = 2h`, `3c < 2h`.
- H1b: Proposition 3's interval laws exact per late block (run-depth
  interval + gap-distance interval).
- H1c: case `3c > 2h`: per-block min pd depth equals
  `max(1, ceil(τ_i/5))`, grows without bound across the checked range,
  and run starts are pd; gap pd positions are eventually absent.
- H1d: case `3c ≤ 2h`: pd positions of depth ≤ δ* exist in EVERY late
  block (the explicit H1-refuting sequence), δ* exact per the theorem.
- H1e: the H1 verdict per grid point equals `3c > 2h`.
- Mutations (all must FIRE): flipped pd inequality; dropped `2j` term;
  wrong threshold slope (`3c − h`); boundary misclassification
  (`3c = 2h` claimed to satisfy H1).

`evidence/r1a_third_check.py`: a third independent implementation of
both sides of R1(a) (kernel carry recursion transcribed from
`Statement.lean`'s `carry`/`ones` vs the closed form via 2-adic series),
fresh parameter points including off-corridor and boundary, modulus
2^300, with three mutation controls.
