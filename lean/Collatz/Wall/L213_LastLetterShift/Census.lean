/-
Collatz/Wall/L213_LastLetterShift/Census.lean -- the kernel census
for claim L213's Corollary B: the HIGH classes at c = -1 within the
card's caps r <= 4, E <= 20 are exactly the card's nine.

Machinery: the L224 reflection layer (`comps` enumerates every
positive-letter word of a class, `walkV` decides realization, `rhoL`
computes rho) plus the enumerator's soundness half (`comps_sound`;
its completeness is Reflection's `comps_complete`). `highChk` is the
Bool twin of "the (r, E, -1) class is realized and HIGH", bridged
both ways (`high_of_highChk`, `not_high_of_highChk`), and the single
kernel sweep `highChk_eval` walks all 6195 in-cap words per scan. The
card's evidence runner (`evidence/main.py`, full mode) finds the same
nine high classes and checks the +1 positivity cap in exact integer
arithmetic.
-/
import Collatz.Wall.L213_LastLetterShift.Statement
import Collatz.Wall.L224_C2bTheoremR6.Reflection

namespace Collatz

namespace L213

/-- Soundness of the composition enumerator (completeness is
Reflection's `comps_complete`): every enumerated word has the right
length, positive letters, and the right sum. -/
theorem comps_sound : ∀ (r E : ℕ), ∀ w ∈ comps r E,
    w.length = r ∧ (∀ x ∈ w, 1 ≤ x) ∧ w.sum = E := by
  intro r
  induction r with
  | zero =>
    intro E w hw
    match E, hw with
    | 0, hw =>
      have hnil : w = [] := by simpa [comps] using hw
      subst hnil
      exact ⟨rfl, by simp, rfl⟩
  | succ n ih =>
    intro E w hw
    rw [show comps (n + 1) E = (List.range E).flatMap
        fun a => (comps n (E - (a + 1))).map ((a + 1) :: ·) from rfl,
      List.mem_flatMap] at hw
    obtain ⟨a, ha, hw⟩ := hw
    rw [List.mem_map] at hw
    obtain ⟨t, ht, rfl⟩ := hw
    obtain ⟨hlen, hlet, hsum⟩ := ih (E - (a + 1)) t ht
    have haE := List.mem_range.mp ha
    refine ⟨by simp [hlen], ?_, ?_⟩
    · intro x hx
      rcases List.mem_cons.mp hx with rfl | hx
      · omega
      · exact hlet x hx
    · rw [List.sum_cons, hsum]
      omega

/-- The census checker at `(r, E)`: some `(r, E, -1)` walk succeeds
AND every successful walk has `rho >= 2^E + 1` -- the Bool twin of
"the class is realized and HIGH". -/
def highChk (r E : ℕ) : Bool :=
  ((comps r E).any fun w => (walkV false w).isSome) &&
    ((comps r E).all fun w =>
      !(walkV false w).isSome || decide (2 ^ E + 1 ≤ rhoL w))

/-- Bridge, positive face: a true `highChk` proves the class realized
and HIGH. -/
theorem high_of_highChk {r E : ℕ} (h : highChk r E = true) :
    RealizedClass (-1) r E ∧ 2 ^ E < muE (-1) r E := by
  rw [highChk, Bool.and_eq_true] at h
  obtain ⟨hany, hall⟩ := h
  rw [List.any_eq_true] at hany
  obtain ⟨w, hw, hsome⟩ := hany
  obtain ⟨hlen, hlet, hsum⟩ := comps_sound r E w hw
  have hc : (-1 : ℤ) = sgn false := rfl
  have hcls : RealizedClass (-1) r E :=
    ⟨_, rhoSetE_mem_of_walkV hc w hlet hsome hlen hsum⟩
  have hge := le_muE_of_sweep hc (M := 2 ^ E + 1) hall hcls
  exact ⟨hcls, by omega⟩

/-- Bridge, negative face: a false `highChk` refutes "realized and
HIGH". -/
theorem not_high_of_highChk {r E : ℕ} (h : highChk r E = false) :
    ¬ (RealizedClass (-1) r E ∧ 2 ^ E < muE (-1) r E) := by
  rintro ⟨hcls, hhi⟩
  suffices htrue : highChk r E = true by
    rw [h] at htrue
    exact Bool.false_ne_true htrue
  have hc : (-1 : ℤ) = sgn false := rfl
  rw [highChk, Bool.and_eq_true]
  constructor
  · -- the class minimum is the rho of an enumerable word
    obtain ⟨w, hlen, hlet, hsum, hsome, -⟩ :=
      exists_word_of_mem hc (muE_mem hcls)
    exact List.any_eq_true.mpr
      ⟨w, comps_complete r w E hlen hlet hsum, hsome⟩
  · -- every successful walk lands in the class, above its minimum
    refine List.all_eq_true.mpr fun w hw => ?_
    obtain ⟨hlen, hlet, hsum⟩ := comps_sound r E w hw
    cases hs : (walkV false w).isSome with
    | false => simp
    | true =>
      have hmem := rhoSetE_mem_of_walkV hc w hlet hs hlen hsum
      have hle := muE_le hmem
      simp only [Bool.not_true, Bool.false_or]
      exact decide_eq_true (by omega)

set_option maxRecDepth 8192 in
set_option maxHeartbeats 2000000 in
/-- The kernel census sweep: `highChk` agrees with membership in the
card's nine-entry list on every pair in the caps (6195 words walked
per scan). -/
theorem highChk_eval : ((List.range 4).all fun a =>
    (List.range 21).all fun E =>
      highChk (a + 1) E == decide ((a + 1, E) ∈ highList)) = true := by
  decide +kernel

/-- **The census part**: within the caps the HIGH classes at c = -1
are exactly the card's nine. -/
theorem highCensus_holds : highCensus := by
  intro r E hr hr4 hE
  obtain ⟨a, rfl⟩ : ∃ a, r = a + 1 := ⟨r - 1, by omega⟩
  have h1 := List.all_eq_true.mp highChk_eval a
    (List.mem_range.mpr (by omega))
  have h2 := List.all_eq_true.mp h1 E (List.mem_range.mpr (by omega))
  rw [beq_iff_eq] at h2
  by_cases hmem : (a + 1, E) ∈ highList
  · rw [decide_eq_true hmem] at h2
    exact iff_of_true (high_of_highChk h2) hmem
  · rw [decide_eq_false hmem] at h2
    exact iff_of_false (not_high_of_highChk h2) hmem

end L213

end Collatz
