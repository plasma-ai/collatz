/-
Collatz/G0Cycles/L7863_EndpointContraction/Proof.lean -- proof of claim
L7863.

Wiki claim: wiki/theory/g0_cycles/unit_support/L7863_endpoint_contraction
(see Statement.lean for the statement transcription; the card's
_proof.md page carries the prose proof this module renders).

Proof route:

* Endpoint contraction: write `n = g x`, `t = g y` and cancel `g` in
  `2^e t - m n = c g`; the quotients are positive odd and divide the
  endpoints (`endpoint_contraction`).
* Natural matching: `y_i = x_{σ i}` iff `g_i = g_{σ i}`, since both
  gcds divide `n (σ i) > 0` (`join_iff`).
* Transitive case: the joined gcds are one common divisor of all states
  (`gcd_const`); consecutive states are coprime because a common divisor
  divides `c = ±1` (`step_coprime`); an accepted row with gcd `1` has the
  unique odd successor (`odd_pow_mul_inj`), hence `σ` is the successor
  (`transitive_case`).
-/
import Collatz.G0Cycles.L7863_EndpointContraction.Statement

namespace Collatz.L7863

/-- `m x + c` is nonzero and the step exhibits its dyadic factorization. -/
theorem step_spec {m : ℕ} {c : ℤ} (hm : 3 ≤ m) (hc : c = -1 ∨ c = 1) {x : ℤ}
    (hx : 1 ≤ x) : ∃ v : ℕ, (m : ℤ) * x + c = 2 ^ v * step m c x := by
  have hm' : (3 : ℤ) ≤ m := by exact_mod_cast hm
  have hne : (m : ℤ) * x + c ≠ 0 := by
    rcases hc with rfl | rfl <;> nlinarith
  refine ⟨padicValInt 2 ((m : ℤ) * x + c), ?_⟩
  unfold step oddpart
  have hd : ((2 : ℕ) : ℤ) ^ padicValInt 2 ((m : ℤ) * x + c) ∣ (m : ℤ) * x + c :=
    padicValInt_dvd _
  push_cast at hd
  exact (Int.mul_ediv_cancel' hd).symm

theorem odd_pow_mul_inj {a b : ℕ} {e v : ℕ} (ha : Odd a) (hb : Odd b)
    (h : (2 : ℕ) ^ e * a = 2 ^ v * b) : a = b := by
  have ha0 : a ≠ 0 := ha.pos.ne'
  have hb0 : b ≠ 0 := hb.pos.ne'
  have h2a : padicValNat 2 a = 0 := padicValNat.eq_zero_of_not_dvd (by simpa [← even_iff_two_dvd] using ha)
  have h2b : padicValNat 2 b = 0 := padicValNat.eq_zero_of_not_dvd (by simpa [← even_iff_two_dvd] using hb)
  have hv := congrArg (padicValNat 2) h
  have : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
  rw [padicValNat.mul (by positivity) ha0, padicValNat.mul (by positivity) hb0,
    padicValNat.prime_pow, padicValNat.prime_pow, h2a, h2b] at hv
  have hev : e = v := by simpa using hv
  subst hev
  exact Nat.eq_of_mul_eq_mul_left (by positivity) h

theorem endpoint_contraction {m : ℕ} {c : ℤ} {n t e : ℕ} (hn : 0 < n) (hno : Odd n)
    (ht : 0 < t) (hto : Odd t)
    (h : (2 : ℤ) ^ e * t - m * n = c * (Nat.gcd n t : ℤ)) :
    IsUnitRow m c e (n / Nat.gcd n t) (t / Nat.gcd n t) ∧
      PrimeSupported (n / Nat.gcd n t) (t / Nat.gcd n t) n t := by
  obtain ⟨x, hx⟩ := Nat.gcd_dvd_left n t
  obtain ⟨y, hy⟩ := Nat.gcd_dvd_right n t
  have hg : 0 < Nat.gcd n t := Nat.gcd_pos_of_pos_left _ hn
  have hxd : n / Nat.gcd n t = x := by
    exact Nat.div_eq_of_eq_mul_right hg hx
  have hyd : t / Nat.gcd n t = y := by
    exact Nat.div_eq_of_eq_mul_right hg hy
  rw [hxd, hyd]
  have hgz : (0 : ℤ) < Nat.gcd n t := by exact_mod_cast hg
  have hx' : (n : ℤ) = Nat.gcd n t * x := by exact_mod_cast hx
  have hy' : (t : ℤ) = Nat.gcd n t * y := by exact_mod_cast hy
  refine ⟨⟨?_, ?_, ?_, ?_, ?_⟩, ?_⟩
  · rcases Nat.eq_zero_or_pos x with h0 | h0
    · rw [h0] at hx; omega
    · exact h0
  · rw [hx] at hno; exact (Nat.odd_mul.mp hno).2
  · rcases Nat.eq_zero_or_pos y with h0 | h0
    · rw [h0] at hy; omega
    · exact h0
  · rw [hy] at hto; exact (Nat.odd_mul.mp hto).2
  · rw [hx', hy'] at h
    have : (Nat.gcd n t : ℤ) * ((m : ℤ) * x + c - 2 ^ e * y) = 0 := by linarith
    rcases mul_eq_zero.mp this with h0 | h0
    · omega
    · linarith
  · intro p _ hp
    rcases hp with hp | hp
    · left; rw [hx]; exact Dvd.dvd.mul_left hp _
    · right; rw [hy]; exact Dvd.dvd.mul_left hp _

theorem join_iff {a b N : ℕ} (hN : 0 < N) (ha : a ∣ N) (hb : b ∣ N) :
    N / a = N / b ↔ a = b := by
  refine ⟨fun h => ?_, fun h => by rw [h]⟩
  have h1 := Nat.div_div_self ha hN.ne'
  have h2 := Nat.div_div_self hb hN.ne'
  rw [← h1, ← h2, h]

theorem step_coprime {m : ℕ} {c : ℤ} (hc : c = -1 ∨ c = 1) {a b : ℕ}
    {v : ℕ} (hv : (m : ℤ) * a + c = 2 ^ v * b) {d : ℕ} (hda : d ∣ a)
    (hdb : d ∣ b) : d = 1 := by
  have h1 : (d : ℤ) ∣ (m : ℤ) * a := Dvd.dvd.mul_left (by exact_mod_cast hda) _
  have h2 : (d : ℤ) ∣ 2 ^ v * (b : ℤ) := Dvd.dvd.mul_left (by exact_mod_cast hdb) _
  have h3 : (d : ℤ) ∣ c := by
    have := dvd_sub h2 h1
    rwa [← hv, add_sub_cancel_left] at this
  have h4 : (d : ℤ) ∣ 1 := by
    rcases hc with rfl | rfl
    · simpa using h3
    · exact h3
  exact_mod_cast Int.eq_one_of_dvd_one (by positivity) h4

theorem gcd_const {k : ℕ} (n : Fin k → ℕ) (σ : Equiv.Perm (Fin k))
    (hj : ∀ i, Nat.gcd (n i) (n (σ i)) = Nat.gcd (n (σ i)) (n (σ (σ i))))
    (ht : ∀ i j, ∃ r : ℕ, (σ ^ r) i = j) (i j : Fin k) :
    Nat.gcd (n i) (n (σ i)) = Nat.gcd (n j) (n (σ j)) := by
  obtain ⟨r, hr⟩ := ht i j
  subst hr
  induction r with
  | zero => simp
  | succ r ih =>
    rw [ih, pow_succ', Equiv.Perm.mul_apply]
    exact hj _

theorem transitive_case {m : ℕ} {c : ℤ} (hm : 3 ≤ m) (hc : c = -1 ∨ c = 1) {k : ℕ}
    {n : Fin k → ℕ} (hk : 0 < k) (hcyc : IsPrimitiveCycle m c k n)
    (σ : Equiv.Perm (Fin k))
    (hacc : ∀ i, ∃ e : ℕ, 1 ≤ e ∧
      (2 : ℤ) ^ e * n (σ i) - m * n i = c * (Nat.gcd (n i) (n (σ i)) : ℤ))
    (hj : ∀ i, Nat.gcd (n i) (n (σ i)) = Nat.gcd (n (σ i)) (n (σ (σ i))))
    (ht : ∀ i j, ∃ r : ℕ, (σ ^ r) i = j) :
    (∀ i, Nat.gcd (n i) (n (σ i)) = 1) ∧ σ = finRotate k := by
  obtain ⟨hpos, hinj, hstep⟩ := hcyc
  have hconst := gcd_const n σ hj ht
  -- the common value divides every state
  set i0 : Fin k := ⟨0, hk⟩ with hi0
  have hdvd : ∀ j, Nat.gcd (n i0) (n (σ i0)) ∣ n j := fun j => by
    rw [hconst i0 j]; exact Nat.gcd_dvd_left _ _
  have hg1 : Nat.gcd (n i0) (n (σ i0)) = 1 := by
    obtain ⟨v, hv⟩ := step_spec hm hc (x := (n i0 : ℤ)) (by exact_mod_cast (hpos i0).1)
    rw [hstep i0] at hv
    exact step_coprime hc hv (hdvd i0) (hdvd _)
  have hall : ∀ i, Nat.gcd (n i) (n (σ i)) = 1 := fun i => (hconst i0 i).symm.trans hg1
  refine ⟨hall, ?_⟩
  ext i
  obtain ⟨e, -, he⟩ := hacc i
  rw [hall i] at he
  obtain ⟨v, hv⟩ := step_spec hm hc (x := (n i : ℤ)) (by exact_mod_cast (hpos i).1)
  rw [hstep i] at hv
  have heq : (2 : ℤ) ^ e * n (σ i) = 2 ^ v * n (finRotate k i) := by
    push_cast at he; linarith
  have heq' : (2 : ℕ) ^ e * n (σ i) = 2 ^ v * n (finRotate k i) := by exact_mod_cast heq
  have := odd_pow_mul_inj (hpos _).2 (hpos _).2 heq'
  exact congrArg Fin.val (hinj this)

theorem claim : statement := by
  intro m c hmo hm hc
  refine ⟨?_, ?_⟩
  · intro n t hn hno ht hto _ e _ h
    exact endpoint_contraction hn hno ht hto h
  · intro k n hk hcyc σ hacc
    refine ⟨fun i => ?_, fun hj ht => transitive_case hm hc hk hcyc σ hacc hj ht⟩
    exact join_iff (hcyc.1 _).1 (Nat.gcd_dvd_right _ _) (Nat.gcd_dvd_left _ _)

end Collatz.L7863
