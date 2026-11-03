/-
Collatz/SpinePotential/L607_TransducerCarrySustainability/ExactRelation.lean --
claim L607, N3: the exact height-indexed window relation through height
300, and its block form.

The remainder map `R m = ⌊2m/3⌋` has the Galois partner `P a = ⌈3a/2⌉`
(`a ≤ R y ↔ P a ≤ y`), so `R^j y = u` iff `P^j u ≤ y < P^j (u + 1)`, and
top windows are `R`-iterates. The realized triples at source height
`ell` are then value triples `(u, δ, v)` of class-`k` values for which
the halves of the source interval `[P^(ell-k) u, P^(ell-k) (u + 1))`
meet the output interval `[P^(ell-δ-k) v, P^(ell-δ-k) (v + 1))`; the
offset needs no threshold, since the output's class fixes it. A one-pass
scan carries the intervals level by level (`erScanFrom`); three kernel
chunks per scale cover heights `k < ell ≤ 300`. The label languages
through length 12 are avoidance languages, checked by subset runs on the
avoiding words only.
-/
import Collatz.SpinePotential.L607_TransducerCarrySustainability.Basic

namespace Collatz.L607

open Filter

/-! ### The remainder map and its Galois partner -/

/-- `P a = ⌈3a/2⌉`, the least `R`-preimage of `a`. -/
def erP (a : ℕ) : ℕ := (3 * a + 1) / 2

/-- The Galois connection `a ≤ R y ↔ P a ≤ y`. -/
theorem er_le_remainderMap_iff (a y : ℕ) : a ≤ remainderMap y ↔ erP a ≤ y := by
  unfold remainderMap erP; omega

/-- The Galois connection, iterated. -/
theorem er_le_iterate_iff (m a y : ℕ) : a ≤ remainderMap^[m] y ↔ erP^[m] a ≤ y := by
  induction m generalizing y with
  | zero => rfl
  | succ m ih =>
    rw [Function.iterate_succ_apply, ih, er_le_remainderMap_iff, Function.iterate_succ_apply']

/-- The `R^m`-preimage of a point is an interval. -/
theorem er_iterate_eq_iff (m u y : ℕ) :
    remainderMap^[m] y = u ↔ erP^[m] u ≤ y ∧ y < erP^[m] (u + 1) := by
  rw [← er_le_iterate_iff, ← not_le, ← er_le_iterate_iff]; omega

/-- `P` is strictly monotone. -/
theorem er_strictMono_erP : StrictMono erP := fun a b h => by unfold erP; omega

/-- `R` is monotone. -/
theorem er_monotone_remainderMap : Monotone remainderMap := fun a b h => by
  unfold remainderMap; omega

/-! ### Top windows are remainder iterates -/

/-- `R` drops the length by one. -/
theorem er_afsLen_remainderMap (m : ℕ) : afsLen (remainderMap m) = afsLen m - 1 := by
  rcases Nat.eq_zero_or_pos m with rfl | hm
  · rfl
  · rw [afsLen_of_pos hm]; rfl

/-- `R^j` drops the length by `j`. -/
theorem er_afsLen_iterate (j m : ℕ) : afsLen (remainderMap^[j] m) = afsLen m - j := by
  induction j generalizing m with
  | zero => rfl
  | succ j ih => rw [Function.iterate_succ_apply, ih, er_afsLen_remainderMap]; omega

/-- The value of an LSD-first AFS word, inverting `afsDigits`. -/
def erVal : List ℕ → ℕ
  | [] => 0
  | a :: w => (3 * erVal w + a) / 2

/-- `erVal` inverts `afsDigits`. -/
theorem er_erVal_afsDigits (n : ℕ) : erVal (afsDigits n) = n := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    rcases Nat.eq_zero_or_pos n with rfl | hn
    · rfl
    · rw [afsDigits_of_pos hn, erVal, ih _ (by omega)]; omega

/-- The digit word determines the value. -/
theorem er_afsDigits_injective : Function.Injective afsDigits :=
  Function.LeftInverse.injective er_erVal_afsDigits

/-- Every digit is below `3`. -/
theorem er_afsDigits_lt (n : ℕ) : ∀ a ∈ afsDigits n, a < 3 := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    rcases Nat.eq_zero_or_pos n with rfl | hn
    · simp [afsDigits_zero]
    · rw [afsDigits_of_pos hn]
      intro a ha
      rcases List.mem_cons.1 ha with rfl | ha
      · omega
      · exact ih _ (by omega) a ha

/-- Dropping `d` low digits is `d` remainder steps. -/
theorem er_drop_afsDigits (d v : ℕ) :
    (afsDigits v).drop d = afsDigits (remainderMap^[d] v) := by
  induction d generalizing v with
  | zero => rfl
  | succ d ih =>
    rw [Function.iterate_succ_apply, ← ih]
    rcases Nat.eq_zero_or_pos v with rfl | hv
    · simp [remainderMap, afsDigits_zero]
    · rw [afsDigits_of_pos hv, List.drop_succ_cons]; rfl

/-- The top `k`-window of `⟨v⟩` is the digit word of `R^(ell(v) - k) v`. -/
theorem er_topWindow (k v : ℕ) :
    topWindow k (afsDigits v) = afsDigits (remainderMap^[afsLen v - k] v) :=
  er_drop_afsDigits _ _

/-! ### The level relation as an interval test -/

/-- The embedding of value triples as window triples. -/
def erEmb (t : ℕ × ℕ × ℕ) : List ℕ × ℕ × List ℕ :=
  (afsDigits t.1, t.2.1, afsDigits t.2.2)

/-- The embedding of value triples is injective. -/
theorem er_erEmb_injective : Function.Injective erEmb := by
  rintro ⟨a, b, c⟩ ⟨a', b', c'⟩ h
  simp only [erEmb, Prod.mk.injEq] at h
  rw [er_afsDigits_injective h.1, h.2.1, er_afsDigits_injective h.2.2]

/-- The value triples realized at source height `ell`: a source `2y` whose `R^(ell-k)`-image
is `u`, and an output `y` of height `ell - δ` whose `R^(ell-δ-k)`-image is `v`. -/
def erSpecAt (k ell : ℕ) : Set (ℕ × ℕ × ℕ) :=
  {t | afsLen t.1 = k ∧ afsLen t.2.2 = k ∧ (t.2.1 = 1 ∨ t.2.1 = 2) ∧ k + t.2.1 ≤ ell ∧
    ∃ y, remainderMap^[ell - k] (2 * y) = t.1 ∧ remainderMap^[ell - t.2.1 - k] y = t.2.2}

/-- The window triples realized at source height `ell` are the embedded `erSpecAt k ell`. -/
theorem er_exactRelAt {k : ℕ} (hk : 1 ≤ k) (ell : ℕ) :
    exactRelAt k ell = erEmb '' erSpecAt k ell := by
  ext e
  constructor
  · rintro ⟨x, hx2, hxl, hky, rfl⟩
    have hx0 : x ≠ 0 := by rintro rfl; simp [afsLen_zero] at hky; omega
    have hδ := afsOffset_mem hx2 (by omega)
    have hsum := afsOffset_add_afsLen_half hx2
    refine ⟨(remainderMap^[ell - k] x, afsOffset x, remainderMap^[ell - afsOffset x - k] (x / 2)),
      ⟨?_, ?_, hδ, ?_, x / 2, ?_, rfl⟩, ?_⟩
    · dsimp only; rw [er_afsLen_iterate]; omega
    · dsimp only; rw [er_afsLen_iterate]; omega
    · dsimp only; omega
    · dsimp only; congr 1; omega
    · simp only [erEmb, er_topWindow, hxl]
      have : afsLen (x / 2) = ell - afsOffset x := by omega
      rw [this]
  · rintro ⟨⟨u, δ, v⟩, ⟨hu, hv, hδ, hkl, y, hy1, hy2⟩, rfl⟩
    simp only at hu hv hδ hkl hy1 hy2
    have hxl : afsLen (2 * y) = ell := by
      have := er_afsLen_iterate (ell - k) (2 * y); rw [hy1, hu] at this; omega
    have hyl : afsLen y = ell - δ := by
      have := er_afsLen_iterate (ell - δ - k) y; rw [hy2, hv] at this; omega
    have h2 : 2 * y / 2 = y := by omega
    have hsum := afsOffset_add_afsLen_half (x := 2 * y) (by omega)
    rw [h2] at hsum
    refine ⟨2 * y, by omega, hxl, by rw [h2]; omega, ?_⟩
    simp only [erEmb, er_topWindow, hxl, h2, hyl, ← hy1, ← hy2]
    have : afsOffset (2 * y) = δ := by omega
    rw [this]

/-! ### The interval scan -/

/-- The class-`k` values `[n_k, n_{k+1})`. -/
def erClass (k : ℕ) : List ℕ :=
  List.range' (afsClassStart k) (afsClassSize k)

/-- `erClass k` lists exactly the values of length `k`. -/
theorem er_mem_erClass {k u : ℕ} : u ∈ erClass k ↔ afsLen u = k := by
  have := afsClassStart_strictMono.monotone (Nat.le_succ k)
  rw [erClass, List.mem_range'_1, afsLen_eq_iff, afsClassSize]
  omega

/-- Level-0 intervals `(u, u, u + 1)` over the class. -/
def erBase (k : ℕ) : List (ℕ × ℕ × ℕ) :=
  (erClass k).map fun u => (u, u, u + 1)

/-- One preimage step on every interval endpoint. -/
def erStep (I : List (ℕ × ℕ × ℕ)) : List (ℕ × ℕ × ℕ) :=
  I.map fun t => (t.1, erP t.2.1, erP t.2.2)

/-- The level-`j` intervals: `u` with its `R^j`-preimage `[P^j u, P^j (u + 1))`. -/
def erI (k j : ℕ) : List (ℕ × ℕ × ℕ) :=
  erStep^[j] (erBase k)

/-- The level-`j` intervals in closed form. -/
theorem er_erI (k j : ℕ) :
    erI k j = (erClass k).map fun u => (u, erP^[j] u, erP^[j] (u + 1)) := by
  induction j with
  | zero => rfl
  | succ j ih =>
    rw [erI, Function.iterate_succ_apply', ← erI, ih, erStep, List.map_map]
    congr 1
    funext u
    simp [Function.iterate_succ_apply']

/-- One preimage step takes level `j` to level `j + 1`. -/
theorem er_erStep_erI (k j : ℕ) : erStep (erI k j) = erI k (j + 1) :=
  (Function.iterate_succ_apply' _ _ _).symm

/-- The intervals two levels down (empty below level 1). -/
def erPrevI (k : ℕ) : ℕ → List (ℕ × ℕ × ℕ)
  | 0 => []
  | j + 1 => erI k j

/-- The outputs of interval `t` against the intervals `I`, at offset `δ`: the `s ∈ I` met by the
halves of the even members of `t`. -/
def erOut (δ : ℕ) (t : ℕ × ℕ × ℕ) (I : List (ℕ × ℕ × ℕ)) : List (ℕ × ℕ × ℕ) :=
  I.filterMap fun s =>
    if max ((t.2.1 + 1) / 2) s.2.1 < min ((t.2.2 + 1) / 2) s.2.2 then some (t.1, δ, s.1) else none

/-- Membership in `erOut`, unfolded. -/
theorem er_mem_erOut {δ : ℕ} {t : ℕ × ℕ × ℕ} {I : List (ℕ × ℕ × ℕ)} {e : ℕ × ℕ × ℕ} :
    e ∈ erOut δ t I ↔ ∃ s ∈ I,
      max ((t.2.1 + 1) / 2) s.2.1 < min ((t.2.2 + 1) / 2) s.2.2 ∧ e = (t.1, δ, s.1) := by
  simp only [erOut, List.mem_filterMap]
  constructor
  · rintro ⟨s, hs, h⟩
    split_ifs at h with hc
    exact ⟨s, hs, hc, (Option.some.inj h).symm⟩
  · rintro ⟨s, hs, hc, rfl⟩
    exact ⟨s, hs, by simp [hc]⟩

/-- The interval test: some `y` has `R^j (2y) = u` and `R^m y = v`. -/
theorem er_hit_iff (j m u v : ℕ) :
    max ((erP^[j] u + 1) / 2) (erP^[m] v) < min ((erP^[j] (u + 1) + 1) / 2) (erP^[m] (v + 1)) ↔
      ∃ y, remainderMap^[j] (2 * y) = u ∧ remainderMap^[m] y = v := by
  simp only [er_iterate_eq_iff]
  constructor
  · intro h
    exact ⟨max ((erP^[j] u + 1) / 2) (erP^[m] v), by omega⟩
  · rintro ⟨y, h⟩
    omega

/-- The value triples of one level: offset `1` against the level below, offset `2` against the
level two below. -/
def erLevel (I0 I1 I2 : List (ℕ × ℕ × ℕ)) : List (ℕ × ℕ × ℕ) :=
  I0.flatMap fun t => erOut 1 t I1 ++ erOut 2 t I2

/-- The triples of level `j + 1` are those realized at source height `k + (j + 1)`. -/
theorem er_mem_erLevel (k j : ℕ) (t : ℕ × ℕ × ℕ) :
    t ∈ erLevel (erI k (j + 1)) (erI k j) (erPrevI k j) ↔ t ∈ erSpecAt k (k + (j + 1)) := by
  obtain ⟨u, δ, v⟩ := t
  simp only [erLevel, List.mem_flatMap, List.mem_append, erSpecAt, Set.mem_ofPred_eq]
  constructor
  · rintro ⟨_, hx, h⟩
    rw [er_erI, List.mem_map] at hx
    obtain ⟨u', hu', rfl⟩ := hx
    rcases h with h | h
    · obtain ⟨_, hs, hc, he⟩ := er_mem_erOut.1 h
      rw [er_erI, List.mem_map] at hs
      obtain ⟨v', hv', rfl⟩ := hs
      simp only [Prod.mk.injEq] at he
      obtain ⟨rfl, rfl, rfl⟩ := he
      obtain ⟨y, hy1, hy2⟩ := (er_hit_iff _ _ _ _).1 hc
      refine ⟨er_mem_erClass.1 hu', er_mem_erClass.1 hv', Or.inl rfl, by omega, y, ?_, ?_⟩
      · rwa [show k + (j + 1) - k = j + 1 by omega]
      · rwa [show k + (j + 1) - 1 - k = j by omega]
    · cases j with
      | zero => simp [erPrevI, erOut] at h
      | succ i =>
        obtain ⟨_, hs, hc, he⟩ := er_mem_erOut.1 h
        rw [erPrevI, er_erI, List.mem_map] at hs
        obtain ⟨v', hv', rfl⟩ := hs
        simp only [Prod.mk.injEq] at he
        obtain ⟨rfl, rfl, rfl⟩ := he
        obtain ⟨y, hy1, hy2⟩ := (er_hit_iff _ _ _ _).1 hc
        refine ⟨er_mem_erClass.1 hu', er_mem_erClass.1 hv', Or.inr rfl, by omega, y, ?_, ?_⟩
        · rwa [show k + (i + 1 + 1) - k = i + 1 + 1 by omega]
        · rwa [show k + (i + 1 + 1) - 2 - k = i by omega]
  · rintro ⟨hu, hv, hδ, hkl, y, hy1, hy2⟩
    refine ⟨(u, erP^[j + 1] u, erP^[j + 1] (u + 1)), ?_, ?_⟩
    · rw [er_erI]
      exact List.mem_map_of_mem (er_mem_erClass.2 hu)
    rcases hδ with rfl | rfl
    · left
      rw [show k + (j + 1) - k = j + 1 by omega] at hy1
      rw [show k + (j + 1) - 1 - k = j by omega] at hy2
      refine er_mem_erOut.2 ⟨(v, erP^[j] v, erP^[j] (v + 1)), ?_,
        (er_hit_iff _ _ _ _).2 ⟨y, hy1, hy2⟩, rfl⟩
      rw [er_erI]
      exact List.mem_map_of_mem (er_mem_erClass.2 hv)
    · right
      cases j with
      | zero => omega
      | succ i =>
        rw [show k + (i + 1 + 1) - k = i + 1 + 1 by omega] at hy1
        rw [show k + (i + 1 + 1) - 2 - k = i by omega] at hy2
        refine er_mem_erOut.2 ⟨(v, erP^[i] v, erP^[i] (v + 1)), ?_,
          (er_hit_iff _ _ _ _).2 ⟨y, hy1, hy2⟩, rfl⟩
        rw [erPrevI, er_erI]
        exact List.mem_map_of_mem (er_mem_erClass.2 hv)

/-- The scan over `n` levels from level `j0`: the state carries the intervals one and two levels
down (bound once per step, so the kernel shares them) and the triples met so far. -/
def erScanFrom (k j0 : ℕ) : ℕ → List (ℕ × ℕ × ℕ) × List (ℕ × ℕ × ℕ) × List (ℕ × ℕ × ℕ)
  | 0 => (erPrevI k j0, erI k j0, [])
  | n + 1 =>
    match erScanFrom k j0 n with
    | (a, b, acc) =>
      match erStep b with
      | c => (b, c, erLevel c b a ++ acc)

/-- The scan after `n` levels: the intervals one and two levels down, and the triples of every level
met. -/
theorem er_erScanFrom (k j0 n : ℕ) :
    (erScanFrom k j0 n).1 = erPrevI k (j0 + n) ∧ (erScanFrom k j0 n).2.1 = erI k (j0 + n) ∧
      ∀ t, t ∈ (erScanFrom k j0 n).2.2 ↔
        ∃ i < n, t ∈ erLevel (erI k (j0 + i + 1)) (erI k (j0 + i)) (erPrevI k (j0 + i)) := by
  induction n with
  | zero => simp [erScanFrom]
  | succ n ih =>
    obtain ⟨h1, h2, h3⟩ := ih
    rcases h : erScanFrom k j0 n with ⟨a, b, acc⟩
    rw [h] at h1 h2 h3
    simp only at h1 h2 h3
    subst h1 h2
    simp only [erScanFrom, h]
    refine ⟨rfl, er_erStep_erI k _, fun t => ?_⟩
    rw [List.mem_append, h3]
    constructor
    · rintro (ht | ⟨i, hi, ht⟩)
      · exact ⟨n, by omega, by rwa [er_erStep_erI] at ht⟩
      · exact ⟨i, by omega, ht⟩
    · rintro ⟨i, hi, ht⟩
      rcases Nat.lt_succ_iff_lt_or_eq.1 hi with hi | rfl
      · exact Or.inr ⟨i, hi, ht⟩
      · left; rwa [er_erStep_erI]

/-- A triple realized at a scanned height lies in the scan. -/
theorem er_mem_erScanFrom {k j0 n i : ℕ} (h1 : j0 ≤ i) (h2 : i < j0 + n) {t : ℕ × ℕ × ℕ}
    (ht : t ∈ erSpecAt k (k + (i + 1))) : t ∈ (erScanFrom k j0 n).2.2 := by
  obtain ⟨i, rfl⟩ : ∃ i', i = j0 + i' := ⟨i - j0, by omega⟩
  exact ((er_erScanFrom k j0 n).2.2 t).2 ⟨i, by omega, (er_mem_erLevel k _ t).2 ht⟩

/-- `exactRel k H` from three scan chunks covering levels `1..300-k` and a completeness scan to
height `h`. -/
theorem er_exactRel_eq {k H h : ℕ} (E : List (ℕ × ℕ × ℕ)) (hk : 1 ≤ k) (hkh : k ≤ h)
    (hhH : h ≤ H) (hH : H ≤ 300)
    (c1 : ∀ t ∈ (erScanFrom k 0 100).2.2, t ∈ E) (c2 : ∀ t ∈ (erScanFrom k 100 100).2.2, t ∈ E)
    (c3 : ∀ t ∈ (erScanFrom k 200 (100 - k)).2.2, t ∈ E)
    (hc : ∀ t ∈ E, t ∈ (erScanFrom k 0 (h - k)).2.2) :
    exactRel k H = erEmb '' {t | t ∈ E} := by
  ext e
  simp only [exactRel, Set.mem_ofPred_eq, er_exactRelAt hk, Set.mem_image]
  constructor
  · rintro ⟨ell, hk1, hk2, t, ht, rfl⟩
    refine ⟨t, ?_, rfl⟩
    obtain ⟨i, rfl⟩ : ∃ i, ell = k + (i + 1) := ⟨ell - k - 1, by omega⟩
    by_cases hi1 : i < 100
    · exact c1 t (er_mem_erScanFrom (by omega) (by omega) ht)
    by_cases hi2 : i < 200
    · exact c2 t (er_mem_erScanFrom (by omega) (by omega) ht)
    · exact c3 t (er_mem_erScanFrom (by omega) (by omega) ht)
  · rintro ⟨t, ht, rfl⟩
    obtain ⟨i, hi, ht⟩ := ((er_erScanFrom k 0 (h - k)).2.2 t).1 (hc t ht)
    rw [Nat.zero_add] at ht
    exact ⟨k + (i + 1), by omega, by omega, t, (er_mem_erLevel k i t).1 ht, rfl⟩

/-- The embedded relation has as many triples as the list has distinct entries. -/
theorem er_encard_image (E : List (ℕ × ℕ × ℕ)) :
    (erEmb '' {t | t ∈ E}).encard = E.toFinset.card := by
  rw [er_erEmb_injective.encard_image, ← Set.encard_coe_eq_coe_finsetCard]
  congr 1
  ext t
  simp

/-! ### The freed edge set and the window count -/

/-- The halving run keeps the word length. -/
theorem er_afsHalfRun_length (c : ℕ) (W : List ℕ) : (afsHalfRun c W).1.length = W.length := by
  induction W generalizing c with
  | nil => rfl
  | cons b W ih => simp [afsHalfRun, ih]

/-- The freed edge test on value triples: some carry `c ≤ 2` runs the halving over `⟨u⟩` to
carry `0` with `δ` terminal zeros, and `⟨v⟩` past its `δ` free letters is the kept prefix. -/
def erEdgeB (k : ℕ) (t : ℕ × ℕ × ℕ) : Bool :=
  (List.range 3).any fun c =>
    decide ((afsHalfRun c (afsDigits t.1)).2 = 0 ∧
      trailingZeros (afsHalfRun c (afsDigits t.1)).1 = t.2.1 ∧
      (afsDigits t.2.2).drop t.2.1 = (afsHalfRun c (afsDigits t.1)).1.take (k - t.2.1))

/-- The candidate triples: class values, offset `1` or `2`. -/
def erCands (k : ℕ) : List (ℕ × ℕ × ℕ) :=
  (erClass k).flatMap fun u => [1, 2].flatMap fun δ => (erClass k).map fun v => (u, δ, v)

/-- The freed edges on value triples. -/
def erEdges (k : ℕ) : List (ℕ × ℕ × ℕ) :=
  (erCands k).filter (erEdgeB k)

/-- The freed edge set is the embedded list `erEdges k`. -/
theorem er_windowEdgeSet {k : ℕ} (hk : 2 ≤ k) : windowEdgeSet k = erEmb '' {t | t ∈ erEdges k} := by
  ext ⟨W, δ, W'⟩
  simp only [windowEdgeSet, WindowEdge, canonWindows, Set.mem_ofPred_eq, Set.mem_image, erEdges,
    List.mem_filter, erCands, List.mem_flatMap, List.mem_map, er_mem_erClass, erEdgeB,
    List.any_eq_true, List.mem_range, decide_eq_true_eq]
  constructor
  · rintro ⟨⟨u, rfl, hu⟩, ⟨v, rfl, hv⟩, hδ, c, hc, h0, htz, R, hR, -, hW'⟩
    refine ⟨(u, δ, v), ⟨⟨u, hu, δ, by simpa using hδ, v, hv, rfl⟩, c, by omega, h0, htz, ?_⟩, rfl⟩
    rw [hW', List.drop_left' hR]
  · rintro ⟨⟨u, δ', v⟩, ⟨⟨u', hu, δ'', hδ, v', hv, he⟩, c, hc, h0, htz, hd⟩, he'⟩
    simp only [Prod.mk.injEq] at he
    obtain ⟨rfl, rfl, rfl⟩ := he
    simp only [erEmb, Prod.mk.injEq] at he'
    obtain ⟨rfl, rfl, rfl⟩ := he'
    have hδ' : δ'' = 1 ∨ δ'' = 2 := by simpa using hδ
    refine ⟨⟨u', rfl, hu⟩, ⟨v', rfl, hv⟩, hδ', c, by omega, h0, htz, (afsDigits v').take δ'', ?_,
      fun a ha => by have := er_afsDigits_lt v' a (List.mem_of_mem_take ha); omega, ?_⟩
    · rw [List.length_take]
      change min δ'' (afsLen v') = δ''
      omega
    · rw [← hd, List.take_append_drop]

/-- There are `n_{k+1} - n_k` canonical windows of length `k`. -/
theorem er_canonWindows_encard (k : ℕ) :
    (canonWindows k).encard = (afsClassStart (k + 1) - afsClassStart k : ℕ) := by
  have h : canonWindows k =
      afsDigits '' ↑(Finset.Ico (afsClassStart k) (afsClassStart (k + 1))) := by
    ext w
    simp only [canonWindows, Set.mem_ofPred_eq, Set.mem_image, Finset.coe_Ico, Set.mem_Ico]
    constructor
    · rintro ⟨u, rfl, hu⟩
      exact ⟨u, (afsLen_eq_iff u k).1 hu, rfl⟩
    · rintro ⟨u, hu, rfl⟩
      exact ⟨u, rfl, (afsLen_eq_iff u k).2 hu⟩
  rw [h, er_afsDigits_injective.encard_image, Set.encard_coe_eq_coe_finsetCard, Nat.card_Ico]

/-! ### Label languages of a value relation -/

/-- A path labeled `w` in the value relation `E`. -/
def erLangP (E : List (ℕ × ℕ × ℕ)) (w : List ℕ) : Prop :=
  ∃ τ : ℕ → ℕ, ∀ i (h : i < w.length), (τ i, w[i], τ (i + 1)) ∈ E

/-- The exact language is the label language of a value relation computing `exactRel`. -/
theorem er_mem_exactLang {k H : ℕ} {E : List (ℕ × ℕ × ℕ)}
    (hE : exactRel k H = erEmb '' {t | t ∈ E}) (w : List ℕ) :
    w ∈ exactLang k H ↔ erLangP E w := by
  simp only [exactLang, Set.mem_ofPred_eq, hE, Set.mem_image, erLangP]
  constructor
  · rintro ⟨σ, hσ⟩
    refine ⟨fun i => erVal (σ i), fun i hi => ?_⟩
    obtain ⟨⟨a, b, c⟩, ht, he⟩ := hσ i hi
    simp only [erEmb, Prod.mk.injEq] at he
    obtain ⟨h1, h2, h3⟩ := he
    show (erVal (σ i), w[i], erVal (σ (i + 1))) ∈ E
    rw [← h1, ← h2, ← h3, er_erVal_afsDigits, er_erVal_afsDigits]
    exact ht
  · rintro ⟨τ, hτ⟩
    exact ⟨fun i => afsDigits (τ i), fun i hi => ⟨_, hτ i hi, rfl⟩⟩

/-- One subset step of `E` on letter `a`. -/
def erNext (E : List (ℕ × ℕ × ℕ)) (S : List ℕ) (a : ℕ) : List ℕ :=
  (E.filterMap fun e => if e.1 ∈ S ∧ e.2.1 = a then some e.2.2 else none).dedup

/-- The subset run of `E` over a word. -/
def erRun (E : List (ℕ × ℕ × ℕ)) : List ℕ → List ℕ → List ℕ
  | S, [] => S
  | S, a :: w => erRun E (erNext E S a) w

/-- The subset run from `S` reaches `q` iff some labeled path from `S` ends at `q`. -/
theorem er_mem_erRun (E : List (ℕ × ℕ × ℕ)) (w : List ℕ) (S : List ℕ) (q : ℕ) :
    q ∈ erRun E S w ↔ ∃ τ : ℕ → ℕ, τ 0 ∈ S ∧ τ w.length = q ∧
      ∀ i (h : i < w.length), (τ i, w[i], τ (i + 1)) ∈ E := by
  induction w generalizing S with
  | nil =>
    rw [erRun]
    constructor
    · intro h
      exact ⟨fun _ => q, h, rfl, fun i hi => absurd hi (by simp)⟩
    · rintro ⟨τ, h1, h2, -⟩
      rw [← h2]
      exact h1
  | cons a w ih =>
    rw [erRun, ih]
    simp only [erNext, List.mem_dedup, List.mem_filterMap, List.length_cons]
    constructor
    · rintro ⟨τ, ⟨e, he, hs⟩, hq, hτ⟩
      split_ifs at hs with hc
      obtain ⟨hc1, hc2⟩ := hc
      have hs' := Option.some.inj hs
      refine ⟨fun i => match i with | 0 => e.1 | i + 1 => τ i, hc1, hq, fun i hi => ?_⟩
      cases i with
      | zero => simpa [← hc2, ← hs'] using he
      | succ i => simpa using hτ i (by omega)
    · rintro ⟨τ, h0, hq, hτ⟩
      refine ⟨fun i => τ (i + 1), ⟨(τ 0, a, τ 1), hτ 0 (by omega), by simp [h0]⟩, hq,
        fun i hi => by have := hτ (i + 1) (by simp; omega); rwa [List.getElem_cons_succ] at this⟩

/-- Membership in the label language of `E`, by the subset run from its sources. -/
def erMemB (E : List (ℕ × ℕ × ℕ)) : List ℕ → Bool
  | [] => true
  | a :: w => !(erRun E (E.map (·.1)) (a :: w)).isEmpty

/-- `erMemB` decides the label language. -/
theorem er_erMemB_iff (E : List (ℕ × ℕ × ℕ)) (w : List ℕ) : erMemB E w = true ↔ erLangP E w := by
  cases w with
  | nil => exact ⟨fun _ => ⟨fun _ => 0, fun i h => absurd h (by simp)⟩, fun _ => rfl⟩
  | cons a w =>
    simp only [erMemB, Bool.not_eq_true', List.isEmpty_eq_false_iff_exists_mem, er_mem_erRun,
      erLangP]
    constructor
    · rintro ⟨q, τ, -, -, hτ⟩
      exact ⟨τ, hτ⟩
    · rintro ⟨τ, hτ⟩
      exact ⟨_, τ, List.mem_map_of_mem (hτ 0 (by simp)), rfl, hτ⟩

/-- Label languages are factor-closed. -/
theorem er_erLangP_infix {E : List (ℕ × ℕ × ℕ)} {f w : List ℕ} (hw : erLangP E w)
    (hf : f <:+: w) : erLangP E f := by
  obtain ⟨s, t, rfl⟩ := hf
  obtain ⟨τ, hτ⟩ := hw
  refine ⟨fun i => τ (s.length + i), fun i hi => ?_⟩
  have := hτ (s.length + i) (by simp; omega)
  have key : (s ++ f ++ t)[s.length + i]'(by simp; omega) = f[i] := by
    rw [List.getElem_append_left (by simp; omega), List.getElem_append_right (by omega)]
    simp
  rw [key, Nat.add_assoc] at this
  exact this

/-- With offset labels, the label language holds only offset words. -/
theorem er_erLangP_offset {E : List (ℕ × ℕ × ℕ)} (hlab : ∀ t ∈ E, t.2.1 = 1 ∨ t.2.1 = 2)
    {w : List ℕ} (hw : erLangP E w) : IsAfsOffsetWord w := by
  obtain ⟨τ, hτ⟩ := hw
  intro a ha
  obtain ⟨i, hi, rfl⟩ := List.getElem_of_mem ha
  exact hlab _ (hτ i hi)

/-- The offset words of length `n`. -/
def erWords : ℕ → List (List ℕ)
  | 0 => [[]]
  | n + 1 => (erWords n).flatMap fun w => [1 :: w, 2 :: w]

/-- `erWords` lists every offset word of its length. -/
theorem er_mem_erWords {w : List ℕ} (hw : IsAfsOffsetWord w) : w ∈ erWords w.length := by
  induction w with
  | nil => simp [erWords]
  | cons a w ih =>
    have ha := hw a (by simp)
    have := ih fun b hb => hw b (by simp [hb])
    simp only [erWords, List.length_cons, List.mem_flatMap, List.mem_cons, List.cons.injEq,
      List.not_mem_nil, or_false]
    exact ⟨w, this, by rcases ha with rfl | rfl <;> simp⟩

/-- Through length `m`, the label language of `E` is the avoidance language of `F`, given that
the words of `F` are rejected and every avoiding offset word is accepted. -/
theorem er_lang_avoid (E : List (ℕ × ℕ × ℕ)) (F : List (List ℕ)) (m : ℕ)
    (hlab : ∀ t ∈ E, t.2.1 = 1 ∨ t.2.1 = 2) (hF : ∀ f ∈ F, erMemB E f = false)
    (hA : ∀ n < m + 1, ∀ w ∈ erWords n, (∀ f ∈ F, ¬ f <:+: w) → erMemB E w = true)
    (w : List ℕ) (hw : w.length ≤ m) :
    erLangP E w ↔ IsAfsOffsetWord w ∧ ∀ f ∈ F, ¬ f <:+: w := by
  constructor
  · intro h
    refine ⟨er_erLangP_offset hlab h, fun f hf hfw => ?_⟩
    have := (er_erMemB_iff E f).2 (er_erLangP_infix h hfw)
    rw [hF f hf] at this
    exact Bool.false_ne_true this
  · rintro ⟨hoff, hav⟩
    exact (er_erMemB_iff E w).1 (hA _ (by omega) w (er_mem_erWords hoff) hav)

/-- A word whose letters lie in an offset word is an offset word. -/
theorem er_isAfsOffsetWord_of_subset {v w : List ℕ} (hw : IsAfsOffsetWord w) (h : v ⊆ w) :
    IsAfsOffsetWord v :=
  fun a ha => hw a (h ha)

/-- The minimal forbidden factors of an avoidance language are its forbidden words, when no
forbidden word has a forbidden proper prefix or suffix. -/
theorem er_minForbidden_avoid {L : Set (List ℕ)} {m : ℕ} (F : List (List ℕ))
    (hL : ∀ w : List ℕ, w.length ≤ m → (w ∈ L ↔ IsAfsOffsetWord w ∧ ∀ f ∈ F, ¬ f <:+: w))
    (hF : ∀ f ∈ F, IsAfsOffsetWord f ∧ 1 ≤ f.length ∧ f.length ≤ m ∧
      (∀ g ∈ F, ¬ g <:+: f.dropLast) ∧ (∀ g ∈ F, ¬ g <:+: f.tail)) :
    minForbidden L m = {w | w ∈ F} := by
  ext w
  simp only [minForbidden, Set.mem_ofPred_eq]
  constructor
  · rintro ⟨hoff, h1, hm, hnot, hcase⟩
    rw [hL w hm] at hnot
    simp only [hoff, true_and, not_forall, not_not] at hnot
    obtain ⟨f, hf, s, t, rfl⟩ := hnot
    have hf1 := (hF f hf).2.1
    simp only [List.length_append] at hm h1 hcase
    have hs : s = [] := by
      rcases s with _ | ⟨a, s⟩
      · rfl
      · rcases hcase with h | ⟨-, h⟩
        · simp at h; omega
        · rw [hL _ (by simp at hm ⊢; omega)] at h
          exact absurd ⟨s, t, by simp⟩ (h.2 f hf)
    have ht : t = [] := by
      rcases List.eq_nil_or_concat t with rfl | ⟨t', b, rfl⟩
      · rfl
      · rcases hcase with h | ⟨h, -⟩
        · simp at h; omega
        · rw [hL _ (by simp at hm ⊢; omega)] at h
          exact absurd ⟨s, t', by simp [← List.append_assoc]⟩ (h.2 f hf)
    subst hs ht
    simpa using hf
  · intro hw
    obtain ⟨hoff, h1, hm, hdl, htl⟩ := hF w hw
    refine ⟨hoff, h1, hm, fun h => ((hL w hm).1 h).2 w hw (List.infix_refl w), Or.inr ⟨?_, ?_⟩⟩
    · exact (hL _ (by simp; omega)).2
        ⟨er_isAfsOffsetWord_of_subset hoff (List.dropLast_subset w), hdl⟩
    · exact (hL _ (by simp; omega)).2
        ⟨er_isAfsOffsetWord_of_subset hoff (List.tail_subset w), htl⟩

/-! ### The computed relations, `k = 3..8`

Each scan chunk is its own declaration, so each kernel evaluation starts with a fresh whnf
cache. -/

/-- The minimal forbidden factors of `E_3`, `E_4` and `E_5`. -/
def erF3 : List (List ℕ) := [[1, 1]]

/-- The minimal forbidden factors of `E_6`. -/
def erF6 : List (List ℕ) := [[1, 1], [1, 2, 1], [2, 2, 2, 2, 2]]

/-- The minimal forbidden factors of `E_7`. -/
def erF7 : List (List ℕ) := [[1, 1], [1, 2, 1], [2, 2, 2, 2, 2], [2, 2, 2, 2, 1, 2, 2, 2, 2]]

/-- The minimal forbidden factors of `E_8`. -/
def erF8 : List (List ℕ) := [[1, 1], [1, 2, 1], [2, 2, 2, 2]]

/-- `E_3` through height 300, as value triples. -/
def erE3 : List (ℕ × ℕ × ℕ) :=
  [(3, 2, 3), (3, 2, 4), (4, 1, 3), (4, 2, 4)]

set_option maxRecDepth 100000 in
/-- Every triple met at source heights `4..103` lies in `E_3`. -/
theorem er_scan3a : ∀ t ∈ (erScanFrom 3 0 100).2.2, t ∈ erE3 := by decide +kernel

set_option maxRecDepth 100000 in
/-- Every triple met at source heights `104..203` lies in `E_3`. -/
theorem er_scan3b : ∀ t ∈ (erScanFrom 3 100 100).2.2, t ∈ erE3 := by decide +kernel

set_option maxRecDepth 100000 in
/-- Every triple met at source heights `204..300` lies in `E_3`. -/
theorem er_scan3c : ∀ t ∈ (erScanFrom 3 200 (100 - 3)).2.2, t ∈ erE3 := by
  decide +kernel

set_option maxRecDepth 100000 in
/-- Every triple of `E_3` is met by source height `10`. -/
theorem er_scan3d : ∀ t ∈ erE3, t ∈ (erScanFrom 3 0 (10 - 3)).2.2 := by decide +kernel

/-- `E_3` is the exact relation through every height `10 ≤ H ≤ 300`. -/
theorem er_exactRel3 {H : ℕ} (h1 : 10 ≤ H) (h2 : H ≤ 300) :
    exactRel 3 H = erEmb '' {t | t ∈ erE3} :=
  er_exactRel_eq erE3 (by norm_num) (by norm_num) h1 h2 er_scan3a er_scan3b er_scan3c
    er_scan3d

/-- Every triple of `E_3` is a freed edge. -/
theorem er_edges3 : ∀ t ∈ erE3, t ∈ erEdges 3 := by decide +kernel

/-- Every label of `E_3` is an offset. -/
theorem er_lab3 : ∀ t ∈ erE3, t.2.1 = 1 ∨ t.2.1 = 2 := by decide +kernel

/-- `E_3` rejects every word of `erF3`. -/
theorem er_rej3 : ∀ f ∈ erF3, erMemB erE3 f = false := by decide +kernel

set_option maxRecDepth 100000 in
/-- `E_3` accepts every offset word of length at most 12 that avoids `erF3`. -/
theorem er_acc3 :
    ∀ n < 13, ∀ w ∈ erWords n, (∀ f ∈ erF3, ¬ f <:+: w) → erMemB erE3 w = true := by
  decide +kernel

/-- Through length 12, the exact language at `k = 3` is the avoidance language of `erF3`. -/
theorem er_exactLang3 (w : List ℕ) (hw : w.length ≤ 12) :
    w ∈ exactLang 3 300 ↔ IsAfsOffsetWord w ∧ ∀ f ∈ erF3, ¬ f <:+: w :=
  (er_mem_exactLang (er_exactRel3 (by norm_num) le_rfl) w).trans
    (er_lang_avoid erE3 erF3 12 er_lab3 er_rej3 er_acc3 w hw)

/-- `E_4` through height 300, as value triples. -/
def erE4 : List (ℕ × ℕ × ℕ) :=
  [(5, 2, 5), (5, 2, 6), (6, 1, 5), (6, 2, 6), (6, 2, 7), (7, 1, 5)]

set_option maxRecDepth 100000 in
/-- Every triple met at source heights `5..104` lies in `E_4`. -/
theorem er_scan4a : ∀ t ∈ (erScanFrom 4 0 100).2.2, t ∈ erE4 := by decide +kernel

set_option maxRecDepth 100000 in
/-- Every triple met at source heights `105..204` lies in `E_4`. -/
theorem er_scan4b : ∀ t ∈ (erScanFrom 4 100 100).2.2, t ∈ erE4 := by decide +kernel

set_option maxRecDepth 100000 in
/-- Every triple met at source heights `205..300` lies in `E_4`. -/
theorem er_scan4c : ∀ t ∈ (erScanFrom 4 200 (100 - 4)).2.2, t ∈ erE4 := by
  decide +kernel

set_option maxRecDepth 100000 in
/-- Every triple of `E_4` is met by source height `10`. -/
theorem er_scan4d : ∀ t ∈ erE4, t ∈ (erScanFrom 4 0 (10 - 4)).2.2 := by decide +kernel

/-- `E_4` is the exact relation through every height `10 ≤ H ≤ 300`. -/
theorem er_exactRel4 {H : ℕ} (h1 : 10 ≤ H) (h2 : H ≤ 300) :
    exactRel 4 H = erEmb '' {t | t ∈ erE4} :=
  er_exactRel_eq erE4 (by norm_num) (by norm_num) h1 h2 er_scan4a er_scan4b er_scan4c
    er_scan4d

/-- Every triple of `E_4` is a freed edge. -/
theorem er_edges4 : ∀ t ∈ erE4, t ∈ erEdges 4 := by decide +kernel

/-- Every label of `E_4` is an offset. -/
theorem er_lab4 : ∀ t ∈ erE4, t.2.1 = 1 ∨ t.2.1 = 2 := by decide +kernel

/-- `E_4` rejects every word of `erF3`. -/
theorem er_rej4 : ∀ f ∈ erF3, erMemB erE4 f = false := by decide +kernel

set_option maxRecDepth 100000 in
/-- `E_4` accepts every offset word of length at most 12 that avoids `erF3`. -/
theorem er_acc4 :
    ∀ n < 13, ∀ w ∈ erWords n, (∀ f ∈ erF3, ¬ f <:+: w) → erMemB erE4 w = true := by
  decide +kernel

/-- Through length 12, the exact language at `k = 4` is the avoidance language of `erF3`. -/
theorem er_exactLang4 (w : List ℕ) (hw : w.length ≤ 12) :
    w ∈ exactLang 4 300 ↔ IsAfsOffsetWord w ∧ ∀ f ∈ erF3, ¬ f <:+: w :=
  (er_mem_exactLang (er_exactRel4 (by norm_num) le_rfl) w).trans
    (er_lang_avoid erE4 erF3 12 er_lab4 er_rej4 er_acc4 w hw)

/-- `E_5` through height 300, as value triples. -/
def erE5 : List (ℕ × ℕ × ℕ) :=
  [(8, 2, 8), (8, 2, 9), (8, 2, 10), (9, 2, 10), (9, 2, 11), (10, 1, 8), (10, 2, 11), (11, 1, 8)]

set_option maxRecDepth 100000 in
/-- Every triple met at source heights `6..105` lies in `E_5`. -/
theorem er_scan5a : ∀ t ∈ (erScanFrom 5 0 100).2.2, t ∈ erE5 := by decide +kernel

set_option maxRecDepth 100000 in
/-- Every triple met at source heights `106..205` lies in `E_5`. -/
theorem er_scan5b : ∀ t ∈ (erScanFrom 5 100 100).2.2, t ∈ erE5 := by decide +kernel

set_option maxRecDepth 100000 in
/-- Every triple met at source heights `206..300` lies in `E_5`. -/
theorem er_scan5c : ∀ t ∈ (erScanFrom 5 200 (100 - 5)).2.2, t ∈ erE5 := by
  decide +kernel

set_option maxRecDepth 100000 in
/-- Every triple of `E_5` is met by source height `10`. -/
theorem er_scan5d : ∀ t ∈ erE5, t ∈ (erScanFrom 5 0 (10 - 5)).2.2 := by decide +kernel

/-- `E_5` is the exact relation through every height `10 ≤ H ≤ 300`. -/
theorem er_exactRel5 {H : ℕ} (h1 : 10 ≤ H) (h2 : H ≤ 300) :
    exactRel 5 H = erEmb '' {t | t ∈ erE5} :=
  er_exactRel_eq erE5 (by norm_num) (by norm_num) h1 h2 er_scan5a er_scan5b er_scan5c
    er_scan5d

/-- Every triple of `E_5` is a freed edge. -/
theorem er_edges5 : ∀ t ∈ erE5, t ∈ erEdges 5 := by decide +kernel

/-- Every label of `E_5` is an offset. -/
theorem er_lab5 : ∀ t ∈ erE5, t.2.1 = 1 ∨ t.2.1 = 2 := by decide +kernel

/-- `E_5` rejects every word of `erF3`. -/
theorem er_rej5 : ∀ f ∈ erF3, erMemB erE5 f = false := by decide +kernel

set_option maxRecDepth 100000 in
/-- `E_5` accepts every offset word of length at most 12 that avoids `erF3`. -/
theorem er_acc5 :
    ∀ n < 13, ∀ w ∈ erWords n, (∀ f ∈ erF3, ¬ f <:+: w) → erMemB erE5 w = true := by
  decide +kernel

/-- Through length 12, the exact language at `k = 5` is the avoidance language of `erF3`. -/
theorem er_exactLang5 (w : List ℕ) (hw : w.length ≤ 12) :
    w ∈ exactLang 5 300 ↔ IsAfsOffsetWord w ∧ ∀ f ∈ erF3, ¬ f <:+: w :=
  (er_mem_exactLang (er_exactRel5 (by norm_num) le_rfl) w).trans
    (er_lang_avoid erE5 erF3 12 er_lab5 er_rej5 er_acc5 w hw)

/-- `E_6` through height 300, as value triples. -/
def erE6 : List (ℕ × ℕ × ℕ) :=
  [(12, 2, 13), (12, 2, 14), (13, 2, 14), (13, 2, 15), (14, 2, 15), (14, 2, 16), (14, 2, 17),
   (15, 2, 17), (16, 1, 12), (16, 2, 17), (17, 1, 12), (17, 1, 13)]

set_option maxRecDepth 100000 in
/-- Every triple met at source heights `7..106` lies in `E_6`. -/
theorem er_scan6a : ∀ t ∈ (erScanFrom 6 0 100).2.2, t ∈ erE6 := by decide +kernel

set_option maxRecDepth 100000 in
/-- Every triple met at source heights `107..206` lies in `E_6`. -/
theorem er_scan6b : ∀ t ∈ (erScanFrom 6 100 100).2.2, t ∈ erE6 := by decide +kernel

set_option maxRecDepth 100000 in
/-- Every triple met at source heights `207..300` lies in `E_6`. -/
theorem er_scan6c : ∀ t ∈ (erScanFrom 6 200 (100 - 6)).2.2, t ∈ erE6 := by
  decide +kernel

set_option maxRecDepth 100000 in
/-- Every triple of `E_6` is met by source height `10`. -/
theorem er_scan6d : ∀ t ∈ erE6, t ∈ (erScanFrom 6 0 (15 - 6)).2.2 := by decide +kernel

/-- `E_6` is the exact relation through every height `10 ≤ H ≤ 300`. -/
theorem er_exactRel6 {H : ℕ} (h1 : 15 ≤ H) (h2 : H ≤ 300) :
    exactRel 6 H = erEmb '' {t | t ∈ erE6} :=
  er_exactRel_eq erE6 (by norm_num) (by norm_num) h1 h2 er_scan6a er_scan6b er_scan6c
    er_scan6d

/-- Every triple of `E_6` is a freed edge. -/
theorem er_edges6 : ∀ t ∈ erE6, t ∈ erEdges 6 := by decide +kernel

/-- Every label of `E_6` is an offset. -/
theorem er_lab6 : ∀ t ∈ erE6, t.2.1 = 1 ∨ t.2.1 = 2 := by decide +kernel

/-- `E_6` rejects every word of `erF6`. -/
theorem er_rej6 : ∀ f ∈ erF6, erMemB erE6 f = false := by decide +kernel

set_option maxRecDepth 100000 in
/-- `E_6` accepts every offset word of length at most 12 that avoids `erF6`. -/
theorem er_acc6 :
    ∀ n < 13, ∀ w ∈ erWords n, (∀ f ∈ erF6, ¬ f <:+: w) → erMemB erE6 w = true := by
  decide +kernel

/-- Through length 12, the exact language at `k = 6` is the avoidance language of `erF6`. -/
theorem er_exactLang6 (w : List ℕ) (hw : w.length ≤ 12) :
    w ∈ exactLang 6 300 ↔ IsAfsOffsetWord w ∧ ∀ f ∈ erF6, ¬ f <:+: w :=
  (er_mem_exactLang (er_exactRel6 (by norm_num) le_rfl) w).trans
    (er_lang_avoid erE6 erF6 12 er_lab6 er_rej6 er_acc6 w hw)

/-- `E_7` through height 300, as value triples. -/
def erE7 : List (ℕ × ℕ × ℕ) :=
  [(18, 2, 20), (18, 2, 21), (19, 2, 21), (19, 2, 22), (20, 2, 22), (20, 2, 23), (21, 2, 23),
   (21, 2, 24), (22, 2, 24), (22, 2, 25), (22, 2, 26), (23, 2, 26), (24, 1, 18), (24, 2, 26),
   (25, 1, 18), (25, 1, 19), (26, 1, 19), (26, 1, 20)]

set_option maxRecDepth 100000 in
/-- Every triple met at source heights `8..107` lies in `E_7`. -/
theorem er_scan7a : ∀ t ∈ (erScanFrom 7 0 100).2.2, t ∈ erE7 := by decide +kernel

set_option maxRecDepth 100000 in
/-- Every triple met at source heights `108..207` lies in `E_7`. -/
theorem er_scan7b : ∀ t ∈ (erScanFrom 7 100 100).2.2, t ∈ erE7 := by decide +kernel

set_option maxRecDepth 100000 in
/-- Every triple met at source heights `208..300` lies in `E_7`. -/
theorem er_scan7c : ∀ t ∈ (erScanFrom 7 200 (100 - 7)).2.2, t ∈ erE7 := by
  decide +kernel

set_option maxRecDepth 100000 in
/-- Every triple of `E_7` is met by source height `10`. -/
theorem er_scan7d : ∀ t ∈ erE7, t ∈ (erScanFrom 7 0 (15 - 7)).2.2 := by decide +kernel

/-- `E_7` is the exact relation through every height `10 ≤ H ≤ 300`. -/
theorem er_exactRel7 {H : ℕ} (h1 : 15 ≤ H) (h2 : H ≤ 300) :
    exactRel 7 H = erEmb '' {t | t ∈ erE7} :=
  er_exactRel_eq erE7 (by norm_num) (by norm_num) h1 h2 er_scan7a er_scan7b er_scan7c
    er_scan7d

/-- Every triple of `E_7` is a freed edge. -/
theorem er_edges7 : ∀ t ∈ erE7, t ∈ erEdges 7 := by decide +kernel

/-- Every label of `E_7` is an offset. -/
theorem er_lab7 : ∀ t ∈ erE7, t.2.1 = 1 ∨ t.2.1 = 2 := by decide +kernel

/-- `E_7` rejects every word of `erF7`. -/
theorem er_rej7 : ∀ f ∈ erF7, erMemB erE7 f = false := by decide +kernel

set_option maxRecDepth 100000 in
/-- `E_7` accepts every offset word of length at most 12 that avoids `erF7`. -/
theorem er_acc7 :
    ∀ n < 13, ∀ w ∈ erWords n, (∀ f ∈ erF7, ¬ f <:+: w) → erMemB erE7 w = true := by
  decide +kernel

/-- Through length 12, the exact language at `k = 7` is the avoidance language of `erF7`. -/
theorem er_exactLang7 (w : List ℕ) (hw : w.length ≤ 12) :
    w ∈ exactLang 7 300 ↔ IsAfsOffsetWord w ∧ ∀ f ∈ erF7, ¬ f <:+: w :=
  (er_mem_exactLang (er_exactRel7 (by norm_num) le_rfl) w).trans
    (er_lang_avoid erE7 erF7 12 er_lab7 er_rej7 er_acc7 w hw)

/-- `E_8` through height 300, as value triples. -/
def erE8 : List (ℕ × ℕ × ℕ) :=
  [(27, 2, 30), (27, 2, 31), (28, 2, 31), (28, 2, 32), (29, 2, 32), (29, 2, 33), (30, 2, 33),
   (30, 2, 34), (30, 2, 35), (31, 2, 35), (32, 2, 35), (32, 2, 36), (32, 2, 37), (33, 2, 37),
   (33, 2, 38), (34, 2, 38), (34, 2, 39), (35, 2, 39), (35, 2, 40), (36, 1, 27), (36, 2, 40),
   (37, 1, 27), (37, 1, 28), (38, 1, 28), (38, 1, 29), (39, 1, 29), (40, 1, 29), (40, 1, 30)]

set_option maxRecDepth 100000 in
/-- Every triple met at source heights `9..108` lies in `E_8`. -/
theorem er_scan8a : ∀ t ∈ (erScanFrom 8 0 100).2.2, t ∈ erE8 := by decide +kernel

set_option maxRecDepth 100000 in
/-- Every triple met at source heights `109..208` lies in `E_8`. -/
theorem er_scan8b : ∀ t ∈ (erScanFrom 8 100 100).2.2, t ∈ erE8 := by decide +kernel

set_option maxRecDepth 100000 in
/-- Every triple met at source heights `209..300` lies in `E_8`. -/
theorem er_scan8c : ∀ t ∈ (erScanFrom 8 200 (100 - 8)).2.2, t ∈ erE8 := by
  decide +kernel

set_option maxRecDepth 100000 in
/-- Every triple of `E_8` is met by source height `10`. -/
theorem er_scan8d : ∀ t ∈ erE8, t ∈ (erScanFrom 8 0 (16 - 8)).2.2 := by decide +kernel

/-- `E_8` is the exact relation through every height `10 ≤ H ≤ 300`. -/
theorem er_exactRel8 {H : ℕ} (h1 : 16 ≤ H) (h2 : H ≤ 300) :
    exactRel 8 H = erEmb '' {t | t ∈ erE8} :=
  er_exactRel_eq erE8 (by norm_num) (by norm_num) h1 h2 er_scan8a er_scan8b er_scan8c
    er_scan8d

/-- Every triple of `E_8` is a freed edge. -/
theorem er_edges8 : ∀ t ∈ erE8, t ∈ erEdges 8 := by decide +kernel

/-- Every label of `E_8` is an offset. -/
theorem er_lab8 : ∀ t ∈ erE8, t.2.1 = 1 ∨ t.2.1 = 2 := by decide +kernel

/-- `E_8` rejects every word of `erF8`. -/
theorem er_rej8 : ∀ f ∈ erF8, erMemB erE8 f = false := by decide +kernel

set_option maxRecDepth 100000 in
/-- `E_8` accepts every offset word of length at most 12 that avoids `erF8`. -/
theorem er_acc8 :
    ∀ n < 13, ∀ w ∈ erWords n, (∀ f ∈ erF8, ¬ f <:+: w) → erMemB erE8 w = true := by
  decide +kernel

/-- Through length 12, the exact language at `k = 8` is the avoidance language of `erF8`. -/
theorem er_exactLang8 (w : List ℕ) (hw : w.length ≤ 12) :
    w ∈ exactLang 8 300 ↔ IsAfsOffsetWord w ∧ ∀ f ∈ erF8, ¬ f <:+: w :=
  (er_mem_exactLang (er_exactRel8 (by norm_num) le_rfl) w).trans
    (er_lang_avoid erE8 erF8 12 er_lab8 er_rej8 er_acc8 w hw)

/-! ### The finite counts -/

/-- The difference of two embedded relations counts as the difference of their finsets. -/
theorem er_slack_encard (A B : List (ℕ × ℕ × ℕ)) :
    (erEmb '' {t | t ∈ A} \ erEmb '' {t | t ∈ B}).encard = (A.toFinset \ B.toFinset).card := by
  rw [← Set.image_sdiff er_erEmb_injective, er_erEmb_injective.encard_image,
    ← Set.encard_coe_eq_coe_finsetCard]
  congr 1
  ext t
  simp

/-- The minimality of each listed forbidden word: offset letters, length `1..12`, and no listed
word inside its proper prefix or suffix. -/
theorem er_minimal (F : List (List ℕ))
    (h : ∀ f ∈ F, (∀ a ∈ f, a = 1 ∨ a = 2) ∧ 1 ≤ f.length ∧ f.length ≤ 12 ∧
      (∀ g ∈ F, ¬ g <:+: f.dropLast) ∧ (∀ g ∈ F, ¬ g <:+: f.tail)) :
    ∀ f ∈ F, IsAfsOffsetWord f ∧ 1 ≤ f.length ∧ f.length ≤ 12 ∧
      (∀ g ∈ F, ¬ g <:+: f.dropLast) ∧ (∀ g ∈ F, ¬ g <:+: f.tail) :=
  h

/-- **N3 (the exact height-indexed window relation).** -/
theorem exactRelation_holds : exactRelation := by
  refine ⟨?_, ?_, fun k v _ => er_topWindow k v, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · -- the sources at height `ell` with top window `⟨u⟩`
    intro k ell u _ _ _
    ext x
    simp only [Set.mem_ofPred_eq, er_topWindow]
    constructor
    · rintro ⟨hx, hw⟩
      rw [hx] at hw
      exact ⟨((afsLen_eq_iff x ell).1 hx).1, ((afsLen_eq_iff x ell).1 hx).2,
        er_afsDigits_injective hw⟩
    · rintro ⟨h1, h2, h3⟩
      have hx := (afsLen_eq_iff x ell).2 ⟨h1, h2⟩
      exact ⟨hx, by rw [hx, h3]⟩
  · -- the preimage of a point
    intro u m
    unfold remainderMap
    omega
  · -- `R`-iterates of integer intervals
    intro j a b hab
    have hmono : Monotone (remainderMap^[j]) := er_monotone_remainderMap.iterate j
    ext c
    simp only [Set.mem_image, Set.mem_Icc]
    constructor
    · rintro ⟨m, ⟨h1, h2⟩, rfl⟩
      exact ⟨hmono h1, hmono h2⟩
    · rintro ⟨h1, h2⟩
      rcases h1.lt_or_eq with h1 | h1
      · have hP := (er_strictMono_erP.iterate j) (Nat.lt_succ_self c)
        refine ⟨erP^[j] c, ⟨?_, (er_le_iterate_iff _ _ _).1 h2⟩,
          (er_iterate_eq_iff _ _ _).2 ⟨le_rfl, hP⟩⟩
        by_contra h
        exact absurd ((er_le_iterate_iff _ _ _).2 (by omega)) (not_le.2 h1)
      · exact ⟨a, ⟨le_rfl, hab⟩, h1⟩
  · -- the edge counts
    simp only [er_exactRel3 (by norm_num : 10 ≤ 300) le_rfl,
      er_exactRel4 (by norm_num : 10 ≤ 300) le_rfl, er_exactRel5 (by norm_num : 10 ≤ 300) le_rfl,
      er_exactRel6 (by norm_num : 15 ≤ 300) le_rfl, er_exactRel7 (by norm_num : 15 ≤ 300) le_rfl,
      er_exactRel8 (by norm_num : 16 ≤ 300) le_rfl, er_encard_image]
    refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_cast
  · -- soundness against the freed automaton, and the window count
    intro k hk1 hk2
    refine ⟨?_, er_canonWindows_encard k⟩
    rw [er_windowEdgeSet (by omega)]
    interval_cases k
    · rw [er_exactRel3 (by norm_num) le_rfl]; exact Set.image_mono er_edges3
    · rw [er_exactRel4 (by norm_num) le_rfl]; exact Set.image_mono er_edges4
    · rw [er_exactRel5 (by norm_num) le_rfl]; exact Set.image_mono er_edges5
    · rw [er_exactRel6 (by norm_num) le_rfl]; exact Set.image_mono er_edges6
    · rw [er_exactRel7 (by norm_num) le_rfl]; exact Set.image_mono er_edges7
    · rw [er_exactRel8 (by norm_num) le_rfl]; exact Set.image_mono er_edges8
  · -- the slack counts
    simp only [er_windowEdgeSet (by norm_num : 2 ≤ 3), er_windowEdgeSet (by norm_num : 2 ≤ 4),
      er_windowEdgeSet (by norm_num : 2 ≤ 5), er_windowEdgeSet (by norm_num : 2 ≤ 6),
      er_windowEdgeSet (by norm_num : 2 ≤ 7), er_windowEdgeSet (by norm_num : 2 ≤ 8),
      er_exactRel3 (by norm_num : 10 ≤ 300) le_rfl,
      er_exactRel4 (by norm_num : 10 ≤ 300) le_rfl, er_exactRel5 (by norm_num : 10 ≤ 300) le_rfl,
      er_exactRel6 (by norm_num : 15 ≤ 300) le_rfl, er_exactRel7 (by norm_num : 15 ≤ 300) le_rfl,
      er_exactRel8 (by norm_num : 16 ≤ 300) le_rfl, er_slack_encard]
    refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_cast
  · -- completeness by heights 10/10/10/15/15/16
    exact ⟨by rw [er_exactRel3 le_rfl (by norm_num), er_exactRel3 (by norm_num) le_rfl],
      by rw [er_exactRel4 le_rfl (by norm_num), er_exactRel4 (by norm_num) le_rfl],
      by rw [er_exactRel5 le_rfl (by norm_num), er_exactRel5 (by norm_num) le_rfl],
      by rw [er_exactRel6 le_rfl (by norm_num), er_exactRel6 (by norm_num) le_rfl],
      by rw [er_exactRel7 le_rfl (by norm_num), er_exactRel7 (by norm_num) le_rfl],
      by rw [er_exactRel8 le_rfl (by norm_num), er_exactRel8 (by norm_num) le_rfl]⟩
  · -- the minimal forbidden factors through length 12
    have hmin3 := er_minimal erF3 (by decide +kernel)
    refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
    · rw [er_minForbidden_avoid erF3 er_exactLang3 hmin3]; ext; simp [erF3]
    · rw [er_minForbidden_avoid erF3 er_exactLang4 hmin3]; ext; simp [erF3]
    · rw [er_minForbidden_avoid erF3 er_exactLang5 hmin3]; ext; simp [erF3]
    · rw [er_minForbidden_avoid erF6 er_exactLang6 (er_minimal erF6 (by decide +kernel))]
      ext; simp [erF6]
    · rw [er_minForbidden_avoid erF7 er_exactLang7 (er_minimal erF7 (by decide +kernel))]
      ext; simp [erF7]
    · rw [er_minForbidden_avoid erF8 er_exactLang8 (er_minimal erF8 (by decide +kernel))]
      ext; simp [erF8]
  · -- the `k = 8` language through length 12
    intro w hw
    rw [er_exactLang8 w hw]
    simp [erF8]

/-! ### N3 (block form) -/

/-- A strictly increasing sequence brackets every value from its start on. -/
theorem er_bracket (s : ℕ → ℕ) (hs : ∀ j, s j < s (j + 1)) (m : ℕ) (hm : s 0 ≤ m) :
    ∃ j, s j ≤ m ∧ m < s (j + 1) := by
  induction m, hm using Nat.le_induction with
  | base => exact ⟨0, le_rfl, hs 0⟩
  | succ m _ ih =>
    obtain ⟨j, hj1, hj2⟩ := ih
    by_cases h : m + 1 < s (j + 1)
    · exact ⟨j, by omega, h⟩
    · exact ⟨j + 1, by omega, by have := hs (j + 1); omega⟩

/-- The block sequence read off an offset word from a start `s0`: step `3` when the letter
three on is `1`, else `4`. -/
def erBlockSeq (δ : ℕ → ℕ) (s0 : ℕ) : ℕ → ℕ
  | 0 => s0
  | j + 1 => if δ (erBlockSeq δ s0 j + 3) = 1 then erBlockSeq δ s0 j + 3 else erBlockSeq δ s0 j + 4

/-- **N3 (block form).** -/
theorem blockCharacterisation_holds : blockCharacterisation := by
  refine ⟨fun δ hδ => ⟨fun ⟨h11, h121, h2222⟩ => ?_, fun ⟨s, hs0, hstep, hpre, hpos⟩ => ?_⟩,
    by norm_num [meanLabel], by norm_num [meanLabel]⟩
  · -- the first `1` sits below four, and each `1` is followed by the next three or four on
    set s0 := if δ 0 = 1 then 0 else if δ 1 = 1 then 1 else if δ 2 = 1 then 2 else 3 with hs0
    have hs0lt : s0 < 4 := by rw [hs0]; split_ifs <;> omega
    have hpre : ∀ i, i < s0 → δ i = 2 := by
      intro i hi
      rw [hs0] at hi
      have h0 := hδ 0; have h1 := hδ 1; have h2 := hδ 2
      split_ifs at hi <;> interval_cases i <;> omega
    have hone0 : δ s0 = 1 := by
      have h0 := hδ 0; have h1 := hδ 1; have h2 := hδ 2; have h3 := hδ 3
      have := h2222 0
      rw [hs0]; split_ifs <;> simp_all
    set s := erBlockSeq δ s0 with hsdef
    have hsucc : ∀ j, s (j + 1) = if δ (s j + 3) = 1 then s j + 3 else s j + 4 := fun j => rfl
    have hone : ∀ j, δ (s j) = 1 := by
      intro j
      induction j with
      | zero => exact hone0
      | succ j ih =>
        rw [hsucc]
        split_ifs with h
        · exact h
        · have a1 := hδ (s j + 1); have a2 := hδ (s j + 2); have a3 := hδ (s j + 3)
          have a4 := hδ (s j + 4)
          have b1 := h11 (s j); have b2 := h121 (s j)
          have b3 : ¬ (δ (s j + 1) = 2 ∧ δ (s j + 2) = 2 ∧ δ (s j + 3) = 2 ∧ δ (s j + 4) = 2) :=
            h2222 (s j + 1)
          omega
    have hgap : ∀ j i, s j < i → i < s (j + 1) → δ i = 2 := by
      intro j i hi1 hi2
      have a1 := hδ (s j + 1); have a2 := hδ (s j + 2); have a3 := hδ (s j + 3)
      have b1 := h11 (s j); have b2 := h121 (s j); have hj := hone j
      rw [hsucc] at hi2
      split_ifs at hi2 with h
      · have : i = s j + 1 ∨ i = s j + 2 := by omega
        rcases this with rfl | rfl <;> omega
      · have : i = s j + 1 ∨ i = s j + 2 ∨ i = s j + 3 := by omega
        rcases this with rfl | rfl | rfl <;> omega
    have hinc : ∀ j, s j < s (j + 1) := fun j => by rw [hsucc]; split_ifs <;> omega
    refine ⟨s, hs0lt, fun j => by rw [hsucc]; split_ifs <;> simp, hpre, fun i hi => ⟨fun h => ?_,
      fun ⟨j, hj⟩ => hj ▸ hone j⟩⟩
    obtain ⟨j, hj1, hj2⟩ := er_bracket s hinc i hi
    rcases hj1.lt_or_eq with hj1 | hj1
    · have := hgap j i hj1 hj2; omega
    · exact ⟨j, hj1⟩
  · -- the `1`s sit at the block starts, three or four apart
    have hinc : ∀ j, s j < s (j + 1) := fun j => by rcases hstep j with h | h <;> omega
    have hmono : StrictMono s := strictMono_nat_of_lt_succ hinc
    have hsep : ∀ j j', s j < s j' → s j + 3 ≤ s j' := by
      intro j j' h
      have hjj : j + 1 ≤ j' := hmono.lt_iff_lt.1 h
      have := hmono.monotone hjj
      rcases hstep j with h' | h' <;> omega
    have hone : ∀ i, δ i = 1 → ∃ j, s j = i := by
      intro i hi
      by_cases h : i < s 0
      · have := hpre i h; omega
      · exact (hpos i (by omega)).1 hi
    refine ⟨fun i ⟨ha, hb⟩ => ?_, fun i ⟨ha, hb, hc⟩ => ?_, fun i ⟨ha, hb, hc, hd⟩ => ?_⟩
    · obtain ⟨j, hj⟩ := hone i ha
      obtain ⟨j', hj'⟩ := hone (i + 1) hb
      have := hsep j j' (by omega); omega
    · obtain ⟨j, hj⟩ := hone i ha
      obtain ⟨j', hj'⟩ := hone (i + 2) hc
      have := hsep j j' (by omega); omega
    · obtain ⟨j, hj1, hj2⟩ := er_bracket s hinc (i + 3) (by omega)
      have hsj : δ (s j) = 1 := (hpos (s j) (hmono.monotone (Nat.zero_le j))).2 ⟨j, rfl⟩
      rcases Nat.lt_or_ge (s j) i with h | h
      · rcases hstep j with h' | h' <;> omega
      · have : s j = i ∨ s j = i + 1 ∨ s j = i + 2 ∨ s j = i + 3 := by omega
        rcases this with h' | h' | h' | h' <;> rw [h'] at hsj <;> omega

end Collatz.L607
