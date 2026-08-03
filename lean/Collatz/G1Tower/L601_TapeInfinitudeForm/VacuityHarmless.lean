/-
Collatz/G1Tower/L601_TapeInfinitudeForm/VacuityHarmless.lean -- the
companion to `PdFreeStratum.lean`.

`PdFreeStratum.lean` shows the pd-free stratum inside `DivStar ∧ WordH1`
is MATERIAL: it contains an injective copy of Cantor space. This file
shows the same stratum is HARMLESS: `TIFStar`'s conclusion is
unconditionally true on every word whose pd positions are eventually
absent, so the implication-form convention cannot move `TIFStar`'s truth
value on any of them.

The mechanism is one existing kernel row per step, cited and never
re-proved:

* `Collatz.L527.exists_isPd_iterate_ge` -- pd positions recur beyond
  every index on every orbit (L527's kernel pd machinery);
* `Collatz.L601.wordIsPd_iff_isPd` -- word pd agrees exactly with L527
  pd at every realized position (`Proof.lean`);
* `Collatz.L601.realized_of_hasFiniteBinarySupport` -- every word whose
  seed has finite binary support is realized by a natural
  (`Minimal.lean`).

The consequence upgrades the prose assurance in `Statement.lean`'s header
("the choice cannot change `TIFStar`'s truth") to a kernel theorem stated
on the exact class the convention is about, and it exhibits the
recurrence-presupposing reading of "tends to infinity along pd times" as
an EQUIVALENT form of `TIFStar`, not a different statement.
-/
import Collatz.G1Tower.L601_TapeInfinitudeForm.Minimal
import Collatz.G1Tower.L601_TapeInfinitudeForm.PdFreeStratum

namespace Collatz.L601

/-! ### 1. pd recurrence transports to the realized word -/

/-- **pd positions recur on every realized word.** The orbit-side
recurrence is L527's `exists_isPd_iterate_ge`; `wordIsPd_iff_isPd`
carries it to the tape. -/
theorem exists_wordIsPd_ge {w : Word} {n : ℕ} (hreal : Realizes n w)
    (K : ℕ) : ∃ k, K ≤ k ∧ WordIsPd w k := by
  obtain ⟨k, hk, hpd⟩ := Collatz.L527.exists_isPd_iterate_ge n K
  exact ⟨k, hk, (wordIsPd_iff_isPd hreal k).2 hpd⟩

/-- **No eventually-pd-free word is realized.** This is the exact
complement of `PdFreeStratum`: the stratum on which `WordH1` is vacuous
is disjoint from the realizer slice. -/
theorem not_realizes_of_eventually_not_pd {w : Word} {K₀ : ℕ}
    (h : ∀ k, K₀ ≤ k → ¬ WordIsPd w k) (n : ℕ) : ¬ Realizes n w := by
  intro hreal
  obtain ⟨k, hk, hpd⟩ := exists_wordIsPd_ge hreal K₀
  exact h k hk hpd

/-! ### 2. Vacuity is harmless -/

/-- **`TIFStar`'s conclusion is free on the vacuity stratum.** Every word
whose pd positions are eventually absent has a seed with infinitely many
nonzero binary digits -- unconditionally, with no divergence hypothesis
and no appeal to L527. -/
theorem not_hasFiniteBinarySupport_of_eventually_not_pd {w : Word} {K₀ : ℕ}
    (h : ∀ k, K₀ ≤ k → ¬ WordIsPd w k) :
    ¬ HasFiniteBinarySupport (nu w) := by
  intro hfin
  obtain ⟨n, hreal⟩ := realized_of_hasFiniteBinarySupport w hfin
  exact not_realizes_of_eventually_not_pd h n hreal

/-- The pd-free case, which is the shape `Fidelity.lean`'s boundary
`example` uses to produce vacuous `WordH1`. -/
theorem not_hasFiniteBinarySupport_of_not_pd {w : Word}
    (h : ∀ k, ¬ WordIsPd w k) : ¬ HasFiniteBinarySupport (nu w) :=
  not_hasFiniteBinarySupport_of_eventually_not_pd (K₀ := 0) (fun k _ => h k)

/-- **The continuum-sized stratum of `PdFreeStratum.lean` is entirely
inside `TIFStar`'s automatic zone.** Materiality and harmlessness, on the
same family. -/
theorem wB_not_hasFiniteBinarySupport (b : ℕ → Bool) :
    ¬ HasFiniteBinarySupport (nu (wB b)) :=
  not_hasFiniteBinarySupport_of_not_pd (wB_not_pd b)

/-- No member of the stratum is realized by any natural number. -/
theorem wB_not_realizes (b : ℕ → Bool) (n : ℕ) : ¬ Realizes n (wB b) :=
  not_realizes_of_eventually_not_pd (K₀ := 0) (fun k _ => wB_not_pd b k) n

/-! ### 3. The two readings of H1 define the same TIF\* -/

/-- The **recurrence-presupposing** reading of "depth tends to infinity
along pd times": pd times actually recur, and depth tends to infinity
along them. This is the reading `Statement.lean`'s header contrasts with
the literal implication form `WordH1`. -/
def WordH1Recurrent (w : Word) : Prop :=
  (∀ K : ℕ, ∃ k, K ≤ k ∧ WordIsPd w k) ∧ WordH1 w

/-- `TIFStar` posed with the recurrence-presupposing reading. -/
def TIFStarRecurrent : Prop :=
  ∀ w : Word, DivStar w → WordH1Recurrent w → ¬ HasFiniteBinarySupport (nu w)

/-- `TIFStar` posed with the recurrence-presupposing reading and no
archimedean hypothesis. -/
def TIFStarMinimalRecurrent : Prop :=
  ∀ w : Word, WordH1Recurrent w → ¬ HasFiniteBinarySupport (nu w)

/-- **The convention is inert.** The literal implication-form reading and
the recurrence-presupposing reading give the same statement. Forward is
hypothesis-strengthening; backward is exactly `exists_wordIsPd_ge` on the
realizer the failing word would have to be. -/
theorem tifStar_iff_recurrent : TIFStar ↔ TIFStarRecurrent := by
  constructor
  · intro h w hdiv hH1 hfin
    exact h w hdiv hH1.2 hfin
  · intro h w hdiv hH1 hfin
    obtain ⟨n, hreal⟩ := realized_of_hasFiniteBinarySupport w hfin
    exact h w hdiv ⟨fun K => exists_wordIsPd_ge hreal K, hH1⟩ hfin

/-- The same inertness for the minimal (DIV\*-free) form. -/
theorem tifStarMinimal_iff_recurrent :
    TIFStarMinimal ↔ TIFStarMinimalRecurrent := by
  constructor
  · intro h w hH1 hfin
    exact h w hH1.2 hfin
  · intro h w hH1 hfin
    obtain ⟨n, hreal⟩ := realized_of_hasFiniteBinarySupport w hfin
    exact h w ⟨fun K => exists_wordIsPd_ge hreal K, hH1⟩ hfin

/-- **L527 through the recurrence-presupposing tape form.** The bridge
survives the convention swap intact. -/
theorem l527_iff_tifStarRecurrent :
    Collatz.L527.statement ↔ TIFStarRecurrent :=
  claim.trans tifStar_iff_recurrent

/-- **L527 through the minimal recurrence-presupposing tape form.** -/
theorem l527_iff_tifStarMinimalRecurrent :
    Collatz.L527.statement ↔ TIFStarMinimalRecurrent :=
  l527_iff_tifStarMinimal.trans tifStarMinimal_iff_recurrent

/-! ### 4. The anchor rate ceiling

`WordIsPd w k` says exactly that the integer potential
`φ(m) = 3·runDepth w m − 2m` attains its forward supremum at `k`. Two
immediate consequences, in the anchor-stream coordinates the G1 front
states its demand law in:

* `φ` is NON-INCREASING along pd positions, so depth grows at rate at
  most `2/3` per step along the anchor stream;
* therefore reaching depth `V` from an anchor of depth `D` costs at least
  `⌈3(V − D)/2⌉` steps. This is a hard, unconditional SUPPLY bound on the
  anchor stream: it holds on every word, with no divergence, no
  realization, and no H1 hypothesis.
-/

/-- **The anchor rate ceiling, extended-depth form.** From a pd position
`k₁`, no later position can exceed depth `runDepth w k₁ + (2/3)(k₂−k₁)`.
This is `WordIsPd` read at the single offset `k₂ − k₁`. -/
theorem three_mul_runDepth_le_of_wordIsPd {w : Word} {k₁ k₂ : ℕ}
    (h₁ : WordIsPd w k₁) (hle : k₁ ≤ k₂) :
    (3 : WithTop ℕ) * runDepth w k₂ ≤
      (3 : WithTop ℕ) * runDepth w k₁ + (2 * (k₂ - k₁) : ℕ) := by
  have h := h₁ (k₂ - k₁)
  rwa [Nat.add_sub_cancel' hle] at h

/-- **`φ` is non-increasing along pd positions.** Two pd positions
`k₁ ≤ k₂` satisfy `3·d(k₂) − 2k₂ ≤ 3·d(k₁) − 2k₁`; the second pd
hypothesis is not even needed. -/
theorem pd_potential_antitone {w : Word} {k₁ k₂ D₁ D₂ : ℕ}
    (h₁ : WordIsPd w k₁) (hle : k₁ ≤ k₂)
    (hD₁ : runDepth w k₁ = (D₁ : WithTop ℕ))
    (hD₂ : runDepth w k₂ = (D₂ : WithTop ℕ)) :
    3 * D₂ + 2 * k₁ ≤ 3 * D₁ + 2 * k₂ := by
  have h := three_mul_runDepth_le_of_wordIsPd h₁ hle
  rw [hD₁, hD₂] at h
  have hcast : ((3 * D₂ : ℕ) : WithTop ℕ) ≤ ((3 * D₁ + 2 * (k₂ - k₁) : ℕ) : WithTop ℕ) := by
    push_cast
    exact h
  have hnat : 3 * D₂ ≤ 3 * D₁ + 2 * (k₂ - k₁) := by exact_mod_cast hcast
  omega

/-- **The anchor supply bound.** Reaching depth `V` at a position beyond a
pd position of depth `D` costs at least `3(V − D)/2` steps. Unconditional:
no divergence, no realization, no H1. -/
theorem anchor_supply_bound {w : Word} {k₁ k₂ D V : ℕ}
    (h₁ : WordIsPd w k₁) (hle : k₁ ≤ k₂)
    (hD : runDepth w k₁ = (D : WithTop ℕ))
    (hV : (V : WithTop ℕ) ≤ runDepth w k₂) :
    3 * V ≤ 3 * D + 2 * (k₂ - k₁) := by
  have h := three_mul_runDepth_le_of_wordIsPd h₁ hle
  rw [hD] at h
  have hVle : (3 : WithTop ℕ) * (V : WithTop ℕ) ≤ (3 : WithTop ℕ) * runDepth w k₂ :=
    mul_le_mul_right hV 3
  have hchain : (3 : WithTop ℕ) * (V : WithTop ℕ) ≤
      (3 : WithTop ℕ) * (D : WithTop ℕ) + (2 * (k₂ - k₁) : ℕ) := le_trans hVle h
  have hcast : ((3 * V : ℕ) : WithTop ℕ) ≤ ((3 * D + 2 * (k₂ - k₁) : ℕ) : WithTop ℕ) := by
    push_cast
    exact hchain
  exact_mod_cast hcast

/-! ### 5. The vacuity boundary is rigid

"Eventually pd-free" is not weaker than "pd-free". A single pd position
anywhere forces one beyond every index, so the class on which `WordH1`
is vacuous is exactly the pd-free class -- the `∃ K₀` in the boundary
`example` of `Fidelity.lean` buys nothing.

Two cases carry it. If a pd position has infinite depth, the word has an
all-ones tail and every later position is pd outright. If it has finite
depth `D`, then `three_mul_runDepth_le_of_wordIsPd` makes the integer
potential `φ(m) = 3·d(m) − 2m` bounded above on the tail; a bounded-above
set of integers attains its maximum, and the maximising position is pd.
-/

/-- Beyond a pd position of finite depth every depth is finite and obeys
the ceiling in ℕ. -/
private lemma runDepth_nat_of_pd {w : Word} {k m D : ℕ}
    (hpd : WordIsPd w k) (hD : runDepth w k = (D : WithTop ℕ)) (hkm : k ≤ m) :
    ∃ d : ℕ, runDepth w m = (d : WithTop ℕ) ∧ 3 * d ≤ 3 * D + 2 * (m - k) := by
  have h := three_mul_runDepth_le_of_wordIsPd hpd hkm
  rw [hD] at h
  have hne : runDepth w m ≠ ⊤ := by
    intro hr
    rw [hr] at h
    rw [show (3 : WithTop ℕ) * ⊤ = ⊤ from by simp, top_le_iff] at h
    have hc : ((3 * D + 2 * (m - k) : ℕ) : WithTop ℕ) = ⊤ := by push_cast; exact h
    exact (WithTop.natCast_ne_top _) hc
  refine ⟨(runDepth w m).untop hne, (WithTop.coe_untop _ hne).symm, ?_⟩
  rw [(WithTop.coe_untop _ hne).symm] at h
  have hcast : ((3 * (runDepth w m).untop hne : ℕ) : WithTop ℕ) ≤
      ((3 * D + 2 * (m - k) : ℕ) : WithTop ℕ) := by
    push_cast
    exact h
  exact_mod_cast hcast

/-- An infinite run depth is exactly "no zero at or after `k`", which is
inherited by every later position. -/
private lemma no_zero_of_runDepth_top {w : Word} {k : ℕ} (h : runDepth w k = ⊤) :
    ¬ ∃ r : ℕ, bit w (k + r) = 0 := by
  intro hex
  rw [runDepth, dif_pos hex] at h
  exact (WithTop.natCast_ne_top _) h

private lemma runDepth_top_of_le {w : Word} {k m : ℕ}
    (h : runDepth w k = ⊤) (hkm : k ≤ m) : runDepth w m = ⊤ := by
  classical
  rw [runDepth, dif_neg]
  rintro ⟨r, hr⟩
  refine no_zero_of_runDepth_top h ⟨(m - k) + r, ?_⟩
  rw [← Nat.add_assoc, Nat.add_sub_cancel' hkm]
  exact hr

/-- An all-ones tail makes every position of the tail pd. -/
private lemma wordIsPd_of_top {w : Word} {k m : ℕ}
    (hD : runDepth w k = ⊤) (hkm : k ≤ m) : WordIsPd w m := by
  intro j
  rw [runDepth_top_of_le hD hkm]
  simp

/-- **The vacuity boundary is rigid.** If pd positions are eventually
absent then there are none at all. -/
theorem not_wordIsPd_of_eventually {w : Word} {K₀ : ℕ}
    (h : ∀ k, K₀ ≤ k → ¬ WordIsPd w k) (k : ℕ) : ¬ WordIsPd w k := by
  intro hpd
  by_cases hk : K₀ ≤ k
  · exact h k hk hpd
  have hk' : k ≤ K₀ := by omega
  by_cases hD : runDepth w k = ⊤
  · exact h K₀ le_rfl (wordIsPd_of_top hD hk')
  obtain ⟨D, hDval⟩ : ∃ D : ℕ, runDepth w k = (D : WithTop ℕ) :=
    ⟨(runDepth w k).untop hD, (WithTop.coe_untop _ hD).symm⟩
  -- On the tail `m ≥ K₀` every depth is finite and the integer potential
  -- `φ(m) = 3 d(m) − 2m` is bounded above by `φ(k)`.
  have hbound : ∀ m, K₀ ≤ m → ∃ d : ℕ,
      runDepth w m = (d : WithTop ℕ) ∧ 3 * d + 2 * k ≤ 3 * D + 2 * m := by
    intro m hm
    obtain ⟨d, hd, hle⟩ := runDepth_nat_of_pd hpd hDval (le_trans hk' hm)
    exact ⟨d, hd, by omega⟩
  classical
  -- A bounded-above set of integers attains its max: minimise the ℕ-valued
  -- deficit `φ(k) − φ(m)` over the tail.
  have hex : ∃ v : ℕ, ∃ m d : ℕ, K₀ ≤ m ∧ runDepth w m = (d : WithTop ℕ) ∧
      3 * D + 2 * m = v + (3 * d + 2 * k) := by
    obtain ⟨d, hd, hle⟩ := hbound K₀ le_rfl
    exact ⟨3 * D + 2 * K₀ - (3 * d + 2 * k), K₀, d, le_rfl, hd, by omega⟩
  obtain ⟨m₀, d₀, hm₀, hd₀, he₀⟩ := Nat.find_spec hex
  -- The minimiser is a pd position at or beyond `K₀`.
  refine h m₀ hm₀ ?_
  intro j
  obtain ⟨dj, hdj, hlej⟩ := hbound (m₀ + j) (le_trans hm₀ (Nat.le_add_right _ _))
  have hmin : Nat.find hex ≤ 3 * D + 2 * (m₀ + j) - (3 * dj + 2 * k) :=
    Nat.find_le ⟨m₀ + j, dj, le_trans hm₀ (Nat.le_add_right _ _), hdj, by omega⟩
  rw [hd₀, hdj]
  have hnat : 3 * dj ≤ 3 * d₀ + 2 * j := by omega
  have hcast : ((3 * dj : ℕ) : WithTop ℕ) ≤ ((3 * d₀ + 2 * j : ℕ) : WithTop ℕ) := by
    exact_mod_cast hnat
  push_cast at hcast ⊢
  exact hcast

/-- The vacuity class is exactly the pd-free class. -/
theorem eventually_not_wordIsPd_iff {w : Word} :
    (∃ K₀ : ℕ, ∀ k, K₀ ≤ k → ¬ WordIsPd w k) ↔ (∀ k, ¬ WordIsPd w k) := by
  constructor
  · rintro ⟨K₀, h⟩
    exact not_wordIsPd_of_eventually h
  · intro h
    exact ⟨0, fun k _ => h k⟩

/-! ### 6. pd is an anchor-only record, in word coordinates

`L577` (tier 1, prose) states on the orbit side that pd is an ANCHOR-ONLY
record: no non-anchor time carries information about pd, `D3`, H1 or H2.
The mechanism, in tape coordinates, is the one-step run law
`runDepth w k = runDepth w (k+1) + 1` at a one-letter, which makes the
potential `φ` drop by exactly 5 per step inside an odd run. Two pins:
pd propagates BACKWARD to the start of its run, and consequently every pd
position sits in a block whose anchor is itself pd.

This is what lets §4's supply bound be read ALONG THE ANCHOR STREAM, which
is the coordinate the G1 front's demand law must be stated in. It is a word
-coordinate companion to L577, not a kernel lift of it: L577's own lift is
the kernel lane's Phase-2 target and nothing here duplicates its block
tiling, its initial-segment fence, or its hop autonomy.
-/

/-- **The run law.** At a one-letter the depth is one more than the next
depth -- including the `⊤` case, where both sides are `⊤`. -/
theorem runDepth_of_true {w : Word} {k : ℕ} (h : w k = true) :
    runDepth w k = runDepth w (k + 1) + 1 := by
  classical
  by_cases hex : ∃ r : ℕ, bit w (k + r) = 0
  · have hex' : ∃ s : ℕ, bit w (k + 1 + s) = 0 := by
      obtain ⟨r, hr⟩ := hex
      cases r with
      | zero => simp [bit, h] at hr
      | succ r => exact ⟨r, by rw [show k + 1 + r = k + (r + 1) by omega]; exact hr⟩
    rw [runDepth, dif_pos hex, runDepth, dif_pos hex']
    norm_cast
    apply Nat.le_antisymm
    · apply Nat.find_le
      rw [show k + (Nat.find hex' + 1) = k + 1 + Nat.find hex' by omega]
      exact Nat.find_spec hex'
    · rcases Nat.eq_zero_or_pos (Nat.find hex) with h0 | hpos
      · exfalso
        have hs := Nat.find_spec hex
        rw [h0] at hs
        simp [bit, h] at hs
      · have hle : Nat.find hex' ≤ Nat.find hex - 1 := by
          apply Nat.find_le
          rw [show k + 1 + (Nat.find hex - 1) = k + Nat.find hex by omega]
          exact Nat.find_spec hex
        omega
  · have hex' : ¬ ∃ s : ℕ, bit w (k + 1 + s) = 0 := by
      rintro ⟨s, hs⟩
      exact hex ⟨s + 1, by rw [show k + (s + 1) = k + 1 + s by omega]; exact hs⟩
    rw [runDepth, dif_neg hex, runDepth, dif_neg hex']
    simp

/-- **pd propagates backward through a run.** If `k` carries a one and
`k+1` is pd, then `k` is pd: inside a run the potential `φ` strictly
decreases (by 5 per step), so the earlier position dominates. -/
theorem wordIsPd_of_true_of_succ {w : Word} {k : ℕ} (h : w k = true)
    (hpd : WordIsPd w (k + 1)) : WordIsPd w k := by
  intro j
  cases j with
  | zero => simp
  | succ i =>
      have hstep := runDepth_of_true h
      rw [show k + (i + 1) = k + 1 + i by omega, hstep]
      refine le_trans (hpd i) ?_
      have harith : (3 : WithTop ℕ) * (runDepth w (k + 1) + 1) +
            ((2 * (i + 1) : ℕ) : WithTop ℕ) =
          ((3 : WithTop ℕ) * runDepth w (k + 1) + ((2 * i : ℕ) : WithTop ℕ)) + 5 := by
        push_cast
        ring
      rw [harith]
      exact le_self_add

/-- **pd propagates back to the start of its run.** If every letter of
`[r, r+t)` is a one and `r + t` is pd, then `r` is pd. -/
theorem wordIsPd_of_run {w : Word} {r t : ℕ}
    (hones : ∀ s, s < t → w (r + s) = true) (hpd : WordIsPd w (r + t)) :
    WordIsPd w r := by
  induction t with
  | zero => simpa using hpd
  | succ t ih =>
      refine ih (fun s hs => hones s (by omega)) ?_
      refine wordIsPd_of_true_of_succ (hones t (by omega)) ?_
      rwa [show r + t + 1 = r + (t + 1) by omega]

end Collatz.L601
