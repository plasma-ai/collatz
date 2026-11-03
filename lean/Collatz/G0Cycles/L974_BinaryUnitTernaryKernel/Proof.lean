/-
Collatz/G0Cycles/L974_BinaryUnitTernaryKernel/Proof.lean -- proof of
claim L974.

Wiki claim: wiki/theory/g0_cycles/L974_binary_unit_ternary_kernel (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Shortcut invariance: `f ∘ collatzT = f` (`fT`), hence
  `f ∘ collatzT^[A] = f` (`fI`).
* Inverse construction: `choose_step` picks, for `3 ∤ r`, one of the
  at most four shortcut steps `3 c + 1 = 2 ^ (d + 1) * r` with
  `d ≤ 3` and `3 ∤ c`; `G` iterates it by induction on the number of
  odd steps `k`, producing the word `w` (via `followsWord_append`,
  `followsWord_true`, `followsWord_replicate`), the residue `s` and the
  literal clock `collatzT^[A] (s + 2 ^ (i + A) * M * n) = r + 2 ^ i *
  3 ^ k * M * n` (`iterT_two_pow` handles the halving steps).
* The word-and-clock part is `G` at `M = 1`, `i = 0`; the bound
  `k ≤ A` follows from `w.count true ≤ w.length`.
* `unitTernary f ⊆ binKernel f` from the clock and `fI`.
* Closure of `unitTernaryFrom f e` under `g(2n+d)` (`closure2`, using
  `f(2n) = f(n)` and `f(2n+1) = f(3n+2)`) and under `g(3n+d)`
  (`closure3`); `kernel_closed` lifts one-step closure to all
  `b ^ a n + s`, giving `binKernel f ⊆ {f} ∪ unitTernary f`, the
  closure and finite-kernel parts.
* Level `e`: `two_pow_surj` (2 generates the units mod `3 ^ (m + 1)`,
  via `ZMod.orderOf_one_add_prime`) moves the residue `c` of
  `n ↦ f(3 ^ e n + c)` to any unit restriction at level `k ≥ e` by
  `G` with `M = 3 ^ e`; the finiteness equivalence adds the finitely
  many restrictions of level below `e`.
-/
import Collatz.G0Cycles.L974_BinaryUnitTernaryKernel.Statement
import Mathlib.RingTheory.ZMod.UnitsCyclic

namespace Collatz.L974

lemma two_pow_surj (m u c : ℕ) (hu : ¬ 3 ∣ u) (hc : ¬ 3 ∣ c) :
    ∃ t, 2 ^ t * u % 3 ^ (m + 1) = c % 3 ^ (m + 1) := by
  have hcop : ∀ x : ℕ, ¬ 3 ∣ x → IsUnit (x : ZMod (3 ^ (m + 1))) := by
    intro x hx
    rw [ZMod.isUnit_iff_coprime]
    exact Nat.Coprime.pow_right _ ((Nat.Prime.coprime_iff_not_dvd Nat.prime_three).2 hx).symm
  have h2 := hcop 2 (by norm_num)
  have hu' := hcop u hu
  have hc' := hcop c hc
  have hord4 : orderOf ((1 + 3 : ZMod (3 ^ (m + 1)))) = 3 ^ m :=
    ZMod.orderOf_one_add_prime Nat.prime_three (by norm_num) m
  have hU : ((h2.unit : (ZMod (3 ^ (m + 1)))ˣ) : ZMod (3 ^ (m + 1))) = 2 := by
    simp
  have h4 : orderOf (h2.unit ^ 2) = 3 ^ m := by
    rw [← orderOf_units, Units.val_pow_eq_pow_val, hU, ← hord4]
    norm_num
  rw [orderOf_pow' _ two_ne_zero] at h4
  have hpos := orderOf_pos h2.unit
  have hcard : Nat.card (ZMod (3 ^ (m + 1)))ˣ = 3 ^ m * 2 := by
    rw [Nat.card_eq_fintype_card, ZMod.card_units_eq_totient,
      Nat.totient_prime_pow_succ Nat.prime_three]
  have hord : orderOf h2.unit = Nat.card (ZMod (3 ^ (m + 1)))ˣ := by
    rw [hcard]
    have hg : Nat.gcd (orderOf h2.unit) 2 = 1 ∨ Nat.gcd (orderOf h2.unit) 2 = 2 := by
      have := Nat.gcd_dvd_right (orderOf h2.unit) 2
      have hle := Nat.le_of_dvd (by norm_num) this
      interval_cases h : Nat.gcd (orderOf h2.unit) 2 <;> simp_all
    rcases hg with hg | hg
    · exfalso
      rw [hg, Nat.div_one] at h4
      have hpow := pow_orderOf_eq_one h2.unit
      rw [h4] at hpow
      have hpow' : (2 : ZMod (3 ^ (m + 1))) ^ (3 ^ m) = 1 := by
        have := congrArg (fun x : (ZMod (3 ^ (m + 1)))ˣ => (x : ZMod (3 ^ (m + 1)))) hpow
        simpa using this
      have h3 := congrArg (ZMod.castHom (dvd_pow_self 3 (Nat.succ_ne_zero m)) (ZMod 3)) hpow'
      rw [map_pow, map_one, map_ofNat] at h3
      rw [show (2 : ZMod 3) = -1 from by decide, Odd.neg_one_pow (Odd.pow (by decide))] at h3
      exact absurd h3 (by decide)
    · rw [hg] at h4
      have h2d := Nat.gcd_dvd_left (orderOf h2.unit) 2
      rw [hg] at h2d
      omega
  have htop : Subgroup.zpowers h2.unit = ⊤ := by
    rw [← Subgroup.card_eq_iff_eq_top, Nat.card_zpowers, hord]
  have hmem : hc'.unit * hu'.unit⁻¹ ∈ Submonoid.powers h2.unit := by
    rw [mem_powers_iff_mem_zpowers, htop]
    exact Subgroup.mem_top _
  obtain ⟨t, ht⟩ := Submonoid.mem_powers_iff _ _ |>.1 hmem
  refine ⟨t, ?_⟩
  rw [← ZMod.natCast_eq_natCast_iff']
  have ht' : h2.unit ^ t * hu'.unit = hc'.unit := by rw [ht]; group
  have := congrArg (fun x : (ZMod (3 ^ (m + 1)))ˣ => (x : ZMod (3 ^ (m + 1)))) ht'
  simpa using this

lemma iterT_two_pow : ∀ t y : ℕ, collatzT^[t] (2 ^ t * y) = y := by
  intro t
  induction t with
  | zero => intro y; simp
  | succ t ih =>
    intro y
    rw [Function.iterate_succ_apply]
    have h : 2 ^ (t + 1) * y = 2 * (2 ^ t * y) := by ring
    rw [h, collatzT_of_even (by omega), show 2 * (2 ^ t * y) / 2 = 2 ^ t * y by omega, ih]

lemma followsWord_append (w1 w2 : List Bool) (x : ℕ) (h1 : followsWord w1 x)
    (h2 : followsWord w2 (collatzT^[w1.length] x)) : followsWord (w1 ++ w2) x := by
  intro i hi
  by_cases hil : i < w1.length
  · rw [List.getElem_append_left hil]
    exact h1 i hil
  · rw [List.getElem_append_right (by omega)]
    have hj : i - w1.length < w2.length := by simp at hi; omega
    have := h2 (i - w1.length) hj
    rw [← Function.iterate_add_apply, Nat.sub_add_cancel (by omega)] at this
    exact this

lemma followsWord_true (x : ℕ) (hx : x % 2 = 1) : followsWord [true] x := by
  intro i hi
  simp at hi
  subst hi
  simpa using hx

lemma followsWord_replicate (d x : ℕ) (hx : ∀ t < d, collatzT^[t] x % 2 = 0) :
    followsWord (List.replicate d false) x := by
  intro i hi
  simp at hi
  have := hx i hi
  simp [this]

lemma choose_step (r : ℕ) (hr : ¬ 3 ∣ r) :
    ∃ d c, d ≤ 3 ∧ 3 * c + 1 = 2 ^ (d + 1) * r ∧ ¬ 3 ∣ c := by
  have : r % 9 = 1 ∨ r % 9 = 2 ∨ r % 9 = 4 ∨ r % 9 = 5 ∨ r % 9 = 7 ∨ r % 9 = 8 := by omega
  rcases this with h | h | h | h | h | h
  · exact ⟨1, (4 * r - 1) / 3, by norm_num, by norm_num; omega, by omega⟩
  · exact ⟨0, (2 * r - 1) / 3, by norm_num, by norm_num; omega, by omega⟩
  · exact ⟨1, (4 * r - 1) / 3, by norm_num, by norm_num; omega, by omega⟩
  · exact ⟨2, (8 * r - 1) / 3, by norm_num, by norm_num; omega, by omega⟩
  · exact ⟨3, (16 * r - 1) / 3, by norm_num, by norm_num; omega, by omega⟩
  · exact ⟨0, (2 * r - 1) / 3, by norm_num, by norm_num; omega, by omega⟩

lemma G (M : ℕ) : ∀ k i r : ℕ, 0 < r → r < 2 ^ i * 3 ^ k * M → ¬ 3 ∣ r →
    ∃ (A : ℕ) (w : List Bool) (s : ℕ), w.length = A ∧ w.count true = k ∧ A ≤ 4 * k ∧
      0 < s ∧ s < 2 ^ (i + A) * M ∧ ¬ 3 ∣ s ∧
      ∀ n : ℕ, followsWord w (s + 2 ^ (i + A) * M * n) ∧
        collatzT^[A] (s + 2 ^ (i + A) * M * n) = r + 2 ^ i * 3 ^ k * M * n := by
  intro k
  induction k with
  | zero =>
    intro i r hr0 hr hr3
    refine ⟨0, [], r, rfl, rfl, le_refl _, hr0, by simpa using hr, hr3, fun n => ⟨?_, by simp⟩⟩
    intro j hj; simp at hj
  | succ k ih =>
    intro i r hr0 hr hr3
    obtain ⟨d, c, hd, hc, hc3⟩ := choose_step r hr3
    have hc0 : 0 < c := by
      have : 2 ≤ 2 ^ (d + 1) := by
        calc 2 = 2 ^ 1 := by norm_num
          _ ≤ 2 ^ (d + 1) := Nat.pow_le_pow_right (by norm_num) (by omega)
      have : 2 ≤ 2 ^ (d + 1) * r := by nlinarith
      omega
    have hclt : c < 2 ^ (i + d + 1) * 3 ^ k * M := by
      have h1 : 2 ^ (d + 1) * r < 2 ^ (d + 1) * (2 ^ i * 3 ^ (k + 1) * M) :=
        Nat.mul_lt_mul_of_pos_left hr (by positivity)
      have h2 : 2 ^ (d + 1) * (2 ^ i * 3 ^ (k + 1) * M) = 3 * (2 ^ (i + d + 1) * 3 ^ k * M) := by
        ring
      omega
    obtain ⟨A', w', s, hlen, hcnt, hA, hs0, hslt, hs3, hrun⟩ := ih (i + d + 1) c hc0 hclt hc3
    have hexp : i + d + 1 + A' = i + ((d + 1) + A') := by omega
    refine ⟨(d + 1) + A', w' ++ ([true] ++ List.replicate d false), s, ?_, ?_, by omega,
      hs0, hexp ▸ hslt, hs3, fun n => ?_⟩
    · simp [hlen]; omega
    · simp [List.count_append, List.count_replicate, hcnt]
    obtain ⟨hfw, hT⟩ := hrun n
    rw [hexp] at hfw hT
    -- the family after A' steps
    set Q := 2 ^ (i + d) * 3 ^ k * M * n with hQ
    have hx : 2 ^ (i + d + 1) * 3 ^ k * M * n = 2 * Q := by rw [hQ]; ring
    have hy : 2 ^ d * (2 ^ i * 3 ^ (k + 1) * M * n) = 3 * Q := by rw [hQ]; ring
    have hR : 2 ^ (d + 1) * r = 2 * (2 ^ d * r) := by ring
    have hodd : (c + 2 * Q) % 2 = 1 := by omega
    have hstep : collatzT (c + 2 * Q) = 2 ^ d * (r + 2 ^ i * 3 ^ (k + 1) * M * n) := by
      rw [collatzT_of_odd hodd, Nat.mul_add (2 ^ d) r, hy]
      omega
    rw [hx] at hT
    constructor
    · apply followsWord_append _ _ _ hfw
      rw [hlen, hT]
      apply followsWord_append _ _ _ (followsWord_true _ hodd)
      simp only [List.length_singleton, Function.iterate_one]
      apply followsWord_replicate
      intro t ht
      rw [hstep, show d = (d - t - 1 + 1) + t by omega, pow_add, mul_comm (2 ^ (d - t - 1 + 1)),
        mul_assoc, iterT_two_pow, pow_succ]
      simp [Nat.mul_mod, Nat.mul_assoc]
    · rw [Function.iterate_add_apply, hT, Function.iterate_succ_apply, hstep, iterT_two_pow]

lemma kernel_closed {α : Type} (b : ℕ) (S : Set (ℕ → α))
    (hS : ∀ g ∈ S, ∀ d < b, (fun n => g (b * n + d)) ∈ S) (g : ℕ → α) (hg : g ∈ S) :
    ∀ a s : ℕ, s < b ^ a → (fun n => g (b ^ a * n + s)) ∈ S := by
  intro a
  induction a with
  | zero =>
    intro s hs
    obtain rfl : s = 0 := by simpa using hs
    simpa using hg
  | succ a ih =>
    intro s hs
    have hpos : 0 < b ^ a := by
      rcases Nat.eq_zero_or_pos (b ^ a) with h | h
      · rw [pow_succ, h, zero_mul] at hs; omega
      · exact h
    have hd : s / b ^ a < b := by
      rw [Nat.div_lt_iff_lt_mul hpos, mul_comm, ← pow_succ]; exact hs
    have key := hS _ (ih (s % b ^ a) (Nat.mod_lt _ hpos)) (s / b ^ a) hd
    have e : (fun n => g (b ^ (a + 1) * n + s)) =
        (fun n => (fun m => g (b ^ a * m + s % b ^ a)) (b * n + s / b ^ a)) := by
      funext n
      simp only []
      congr 1
      conv_lhs => rw [← Nat.div_add_mod s (b ^ a)]
      ring
    rw [e]
    exact key

lemma closure2 {α : Type} (f : ℕ → α)
    (hf : ∀ n : ℕ, f (2 * n) = f n ∧ f (2 * n + 1) = f (3 * n + 2)) (e : ℕ) :
    ∀ g ∈ unitTernaryFrom f e, ∀ d < 2, (fun n => g (2 * n + d)) ∈ unitTernaryFrom f e := by
  rintro g ⟨k, r, hek, hr0, hrk, hr3, rfl⟩ d hd
  have hk : k ≠ 0 := by rintro rfl; simp at hrk; omega
  have hK : 3 ∣ 3 ^ k * d := Dvd.dvd.mul_right (dvd_pow_self 3 hk) d
  have hd' : 3 ^ k * d ≤ 3 ^ k := by interval_cases d <;> simp
  obtain ⟨j, hj | hj⟩ := Nat.even_or_odd' (3 ^ k * d + r)
  · refine ⟨k, j, hek, by omega, by omega, by omega, funext fun n => ?_⟩
    show f (3 ^ k * (2 * n + d) + r) = f (3 ^ k * n + j)
    rw [show 3 ^ k * (2 * n + d) + r = 2 * (3 ^ k * n + j) by rw [mul_add, add_assoc, hj]; ring,
      (hf _).1]
  · refine ⟨k + 1, 3 * j + 2, by omega, by omega, ?_, by omega, funext fun n => ?_⟩
    · rw [pow_succ]; omega
    show f (3 ^ k * (2 * n + d) + r) = f (3 ^ (k + 1) * n + (3 * j + 2))
    rw [show 3 ^ k * (2 * n + d) + r = 2 * (3 ^ k * n + j) + 1 by
      rw [mul_add, add_assoc, hj]; ring, (hf _).2]
    congr 1
    ring

lemma closure3 {α : Type} (f : ℕ → α) (e : ℕ) :
    ∀ g ∈ unitTernaryFrom f e, ∀ d < 3, (fun n => g (3 * n + d)) ∈ unitTernaryFrom f e := by
  rintro g ⟨k, r, hek, hr0, hrk, hr3, rfl⟩ d hd
  have hk : k ≠ 0 := by rintro rfl; simp at hrk; omega
  have hK : 3 ∣ 3 ^ k * d := Dvd.dvd.mul_right (dvd_pow_self 3 hk) d
  have hd' : 3 ^ k * d ≤ 3 ^ k * 2 := Nat.mul_le_mul_left _ (by omega)
  refine ⟨k + 1, 3 ^ k * d + r, by omega, by omega, ?_, by omega, funext fun n => ?_⟩
  · rw [pow_succ]; omega
  show f (3 ^ k * (3 * n + d) + r) = f (3 ^ (k + 1) * n + (3 ^ k * d + r))
  congr 1
  ring

theorem claim : statement := by
  intro α f hf
  have fT : ∀ x, f (collatzT x) = f x := by
    intro x
    obtain ⟨m, rfl | rfl⟩ := Nat.even_or_odd' x
    · rw [collatzT_of_even (by omega), show 2 * m / 2 = m by omega, (hf m).1]
    · rw [collatzT_of_odd (by omega), show (3 * (2 * m + 1) + 1) / 2 = 3 * m + 2 by omega,
        (hf m).2]
  have fI : ∀ A x, f (collatzT^[A] x) = f x := by
    intro A
    induction A with
    | zero => intro x; rfl
    | succ A ih => intro x; rw [Function.iterate_succ_apply', fT, ih]
  have P2 : ∀ k r : ℕ, 1 ≤ k → 0 < r → r < 3 ^ k → ¬ 3 ∣ r →
      ∃ (A : ℕ) (w : List Bool) (s : ℕ), w.length = A ∧ w.count true = k ∧
        k ≤ A ∧ A ≤ 4 * k ∧ 0 < s ∧ s < 2 ^ A ∧
        ∀ n : ℕ, followsWord w (s + 2 ^ A * n) ∧
          collatzT^[A] (s + 2 ^ A * n) = r + 3 ^ k * n := by
    intro k r _ hr0 hr hr3
    obtain ⟨A, w, s, hlen, hcnt, hA, hs0, hslt, -, hrun⟩ :=
      G 1 k 0 r hr0 (by simpa using hr) hr3
    refine ⟨A, w, s, hlen, hcnt, ?_, hA, hs0, by simpa using hslt, fun n => ?_⟩
    · rw [← hcnt, ← hlen]; exact List.count_le_length
    · have := hrun n; simpa using this
  have U1sub : unitTernary f ⊆ binKernel f := by
    rintro h ⟨k, r, hk, hr0, hr, hr3, rfl⟩
    obtain ⟨A, w, s, -, -, -, -, -, hslt, hrun⟩ := P2 k r hk hr0 hr hr3
    refine ⟨A, s, hslt, funext fun n => ?_⟩
    rw [add_comm (3 ^ k * n), ← (hrun n).2, fI, add_comm]
  have hbin : binKernel f = {f} ∪ unitTernary f := by
    apply Set.Subset.antisymm
    · rintro h ⟨a, s, hs, rfl⟩
      apply kernel_closed 2 ({f} ∪ unitTernary f) ?_ f (Or.inl rfl) a s hs
      rintro g (rfl | hg) d hd
      · interval_cases d
        · exact Or.inl (funext fun n => by simp [(hf n).1])
        · exact Or.inr ⟨1, 2, le_refl _, by norm_num, by norm_num, by norm_num,
            funext fun n => by simp [(hf n).2]⟩
      · exact Or.inr (closure2 f hf 1 g hg d hd)
    · rintro h (rfl | hh)
      · exact ⟨0, 0, by norm_num, by simp⟩
      · exact U1sub hh
  refine ⟨hbin, P2, ?_, ?_, ?_⟩
  · intro g hg b d hb hd
    rcases hb with rfl | rfl
    · exact closure2 f hf 1 g hg d hd
    · exact closure3 f 1 g hg d hd
  · intro hfin g hg
    have hU : (unitTernary f).Finite := hfin.subset U1sub
    have hb : binKernel g ⊆ unitTernary f := by
      rintro h ⟨a, s, hs, rfl⟩
      exact kernel_closed 2 _ (closure2 f hf 1) g hg a s hs
    have ht : terKernel g ⊆ unitTernary f := by
      rintro h ⟨a, s, hs, rfl⟩
      exact kernel_closed 3 _ (closure3 f 1) g hg a s hs
    exact ⟨hU.subset hb, hb, hU.subset ht, ht⟩
  · intro e c he hc0 hc hc3
    have hbe : binKernel (fun n => f (3 ^ e * n + c)) = unitTernaryFrom f e := by
      apply Set.Subset.antisymm
      · rintro h ⟨a, s, hs, rfl⟩
        exact kernel_closed 2 _ (closure2 f hf e) _ ⟨e, c, le_refl _, hc0, hc, hc3, rfl⟩ a s hs
      · rintro h ⟨k, r, hek, hr0, hr, hr3, rfl⟩
        have hr' : r < 2 ^ 0 * 3 ^ (k - e) * 3 ^ e := by
          rw [pow_zero, one_mul, ← pow_add, Nat.sub_add_cancel hek]; exact hr
        obtain ⟨A, w, s', -, -, -, hs0, hslt, hs3, hrun⟩ := G (3 ^ e) (k - e) 0 r hr0 hr' hr3
        obtain ⟨m, rfl⟩ : ∃ m, e = m + 1 := ⟨e - 1, by omega⟩
        obtain ⟨t, ht⟩ := two_pow_surj m s' c hs3 hc3
        rw [Nat.mod_eq_of_lt hc] at ht
        have hyq := Nat.div_add_mod (2 ^ t * s') (3 ^ (m + 1))
        rw [ht] at hyq
        refine ⟨A + t, 2 ^ t * s' / 3 ^ (m + 1), ?_, funext fun n => ?_⟩
        · have h1 : 2 ^ t * s' < 3 ^ (m + 1) * 2 ^ (A + t) := by
            have := Nat.mul_lt_mul_of_pos_left hslt (show 0 < 2 ^ t by positivity)
            calc 2 ^ t * s' < 2 ^ t * (2 ^ (0 + A) * 3 ^ (m + 1)) := this
              _ = 3 ^ (m + 1) * 2 ^ (A + t) := by ring
          have h2 : 3 ^ (m + 1) * (2 ^ t * s' / 3 ^ (m + 1)) < 3 ^ (m + 1) * 2 ^ (A + t) := by
            omega
          exact Nat.lt_of_mul_lt_mul_left h2
        · show f (3 ^ k * n + r) =
            f (3 ^ (m + 1) * (2 ^ (A + t) * n + 2 ^ t * s' / 3 ^ (m + 1)) + c)
          have harg : 3 ^ (m + 1) * (2 ^ (A + t) * n + 2 ^ t * s' / 3 ^ (m + 1)) + c =
              2 ^ t * (s' + 2 ^ (0 + A) * 3 ^ (m + 1) * n) := by
            rw [mul_add, add_assoc, hyq]; ring
          have hco : 2 ^ 0 * 3 ^ (k - (m + 1)) * 3 ^ (m + 1) * n = 3 ^ k * n := by
            rw [pow_zero, one_mul, ← pow_add, Nat.sub_add_cancel hek]
          rw [harg]
          symm
          rw [← fI (A + t), Function.iterate_add_apply, iterT_two_pow, (hrun n).2, hco, add_comm]
    refine ⟨hbe, ?_⟩
    rw [hbe, hbin]
    constructor
    · intro hfin
      have hsub : {f} ∪ unitTernary f ⊆ {f} ∪ (unitTernaryFrom f e ∪
          (fun p : ℕ × ℕ => fun n => f (3 ^ p.1 * n + p.2)) '' (Set.Iio e ×ˢ Set.Iio (3 ^ e))) := by
        rintro h (rfl | ⟨k, r, hk, hr0, hr, hr3, rfl⟩)
        · exact Or.inl rfl
        · right
          by_cases hke : e ≤ k
          · exact Or.inl ⟨k, r, hke, hr0, hr, hr3, rfl⟩
          · right
            refine ⟨(k, r), ⟨?_, ?_⟩, rfl⟩
            · show k < e; omega
            · show r < 3 ^ e
              exact lt_of_lt_of_le hr (Nat.pow_le_pow_right (by norm_num) (by omega))
      exact ((Set.finite_singleton f).union (hfin.union
        (((Set.finite_Iio e).prod (Set.finite_Iio _)).image _))).subset hsub
    · intro hfin
      refine hfin.subset ?_
      rintro h ⟨k, r, hk, hr0, hr, hr3, rfl⟩
      exact Or.inr ⟨k, r, le_trans he hk, hr0, hr, hr3, rfl⟩

end Collatz.L974
