/-
Collatz/G2Divergence/L582_FiniteWordConvergentCompletion/Content.lean
-- plain kernel content for L582 (finite-word convergent completion).

The parity-word, affine-carry, integer-map, and realization vocabulary is
reused from L260.  These declarations intentionally live in plain
`namespace Collatz`: the L582 claim-surface triple is staged separately.
-/
import Collatz.Wall.L260_ScheduleRigidity.Proof
import Mathlib.RingTheory.ZMod.UnitsCyclic
import Mathlib.Tactic

namespace Collatz

set_option maxHeartbeats 1000000

theorem l582_three_not_dvd_wordC :
    ∀ (u : List Bool), 1 ≤ wordK u → ¬ (3 : ℤ) ∣ wordC 3 u
  | [], h => by simp at h
  | false :: v, h => by
      have hv : 1 ≤ wordK v := by simpa using h
      intro hd
      rw [wordC_cons_false] at hd
      rcases (show Prime (3 : ℤ) by norm_num).dvd_mul.mp hd with h32 | hcv
      · norm_num at h32
      · exact l582_three_not_dvd_wordC v hv hcv
  | true :: v, h => by
      by_cases hv0 : wordK v = 0
      · rw [wordC_cons_true, hv0, pow_zero,
          wordC_eq_zero_of_wordK_eq_zero 3 hv0]
        norm_num
      · have hv : 1 ≤ wordK v := Nat.one_le_iff_ne_zero.mpr hv0
        intro hd
        have hp : (3 : ℤ) ∣ (3 : ℤ) ^ wordK v :=
          dvd_pow_self 3 (Nat.ne_zero_of_lt hv)
        have h2c : (3 : ℤ) ∣ 2 * wordC 3 v := by
          rw [wordC_cons_true] at hd
          simpa using dvd_sub hd hp
        rcases (show Prime (3 : ℤ) by norm_num).dvd_mul.mp h2c with h32 | hcv
        · norm_num at h32
        · exact l582_three_not_dvd_wordC v hv hcv

theorem l582_wordC_coprime_three (u : List Bool) (h : 1 ≤ wordK u) :
    IsCoprime (wordC 3 u) (3 : ℤ) := by
  exact ((show Prime (3 : ℤ) by norm_num).coprime_iff_not_dvd.mpr
    (l582_three_not_dvd_wordC u h)).symm

/-- Clause (i), in the page's literal gcd form. -/
theorem l582_wordC_gcd_three (u : List Bool) (h : 1 ≤ wordK u) :
    Int.gcd (wordC 3 u) 3 = 1 :=
  Int.isCoprime_iff_gcd_eq_one.mp (l582_wordC_coprime_three u h)

/-- Bridge between L260's suffix-count exponent in `wordC_eq_sum`
and the page's `O - O(j) - 1` exponent at a one-position `j`. -/
theorem l582_suffix_ones_eq_total_sub_prefix {u : List Bool} {j : ℕ}
    (hj : j < u.length) (hodd : u.getD j false = true) :
    (u.drop (j + 1)).count true =
      wordK u - (u.take j).count true - 1 := by
  have hget : u[j] = true := by
    rw [List.getElem_eq_getD (l := u) (i := j) false]
    exact hodd
  have hdecomp :
      u.take j ++ true :: u.drop (j + 1) = u := by
    rw [← hget, ← List.drop_eq_getElem_cons hj,
      List.take_append_drop]
  have hcount := congrArg (fun w : List Bool => w.count true) hdecomp
  simp [List.count_append] at hcount
  unfold wordK
  omega

theorem l582_orderOf_two_mod_three_pow (O : ℕ) (hO : 1 ≤ O) :
    orderOf (2 : ZMod (3 ^ O)) = 2 * 3 ^ (O - 1) := by
  obtain ⟨n, rfl⟩ := Nat.exists_eq_add_of_le hO
  simp only [Nat.add_sub_cancel_left]
  have hfour :
      orderOf (4 : ZMod (3 ^ (1 + n))) = 3 ^ n := by
    rw [Nat.add_comm 1 n]
    rw [show (4 : ZMod (3 ^ (n + 1))) = 1 + 3 by ring]
    exact ZMod.orderOf_one_add_prime Nat.prime_three (by norm_num) n
  have hdiv : 3 ∣ 3 ^ (1 + n) := dvd_pow_self 3 (by omega)
  let f : ZMod (3 ^ (1 + n)) →* ZMod 3 :=
    (ZMod.castHom hdiv (ZMod 3)).toMonoidHom
  have hbase : orderOf (2 : ZMod 3) = 2 := by
    letI : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
    apply orderOf_eq_prime
    · decide
    · decide
  have heven : 2 ∣ orderOf (2 : ZMod (3 ^ (1 + n))) := by
    have hm := orderOf_map_dvd f (2 : ZMod (3 ^ (1 + n)))
    have hmap : f (2 : ZMod (3 ^ (1 + n))) = (2 : ZMod 3) := by
      change ZMod.cast (2 : ZMod (3 ^ (1 + n))) = (2 : ZMod 3)
      simpa using
        (ZMod.cast_natCast (R := ZMod 3) hdiv 2)
    rw [hmap, hbase] at hm
    exact hm
  have hsq :
      orderOf ((2 : ZMod (3 ^ (1 + n))) ^ 2) =
        orderOf (2 : ZMod (3 ^ (1 + n))) /
          Nat.gcd (orderOf (2 : ZMod (3 ^ (1 + n)))) 2 :=
    orderOf_pow' (2 : ZMod (3 ^ (1 + n))) (by norm_num)
  have hgcd :
      Nat.gcd (orderOf (2 : ZMod (3 ^ (1 + n)))) 2 = 2 :=
    Nat.gcd_eq_right heven
  have hhalf :
      orderOf (2 : ZMod (3 ^ (1 + n))) / 2 = 3 ^ n := by
    rw [← hgcd, ← hsq]
    norm_num at hfour ⊢
    exact hfour
  omega

/-- The second equality in clause (ii):
`2 * 3^(O-1) = phi(3^O)`, including `O = 1`. -/
theorem l582_two_mul_three_pow_eq_totient (O : ℕ) (hO : 1 ≤ O) :
    2 * 3 ^ (O - 1) = Nat.totient (3 ^ O) := by
  rw [Nat.totient_prime_pow Nat.prime_three hO]
  norm_num
  ring

theorem l582_exists_power_two_eq_wordC (u : List Bool) (hu : 1 ≤ wordK u) :
    ∃ e : ℕ,
      (2 : ZMod (3 ^ wordK u)) ^ e =
        (wordC 3 u : ZMod (3 ^ wordK u)) := by
  let O := wordK u
  have hO : 0 < O := hu
  letI : NeZero (3 ^ O) := ⟨pow_ne_zero O (by norm_num)⟩
  have hc3 : IsCoprime (wordC 3 u) (3 : ℤ) :=
    l582_wordC_coprime_three u hu
  have hcpow : IsCoprime (wordC 3 u) ((3 ^ O : ℕ) : ℤ) := by
    simpa using hc3.pow_right (n := O)
  have hcu : IsUnit (wordC 3 u : ZMod (3 ^ O)) := by
    rw [isUnit_iff_exists_inv]
    exact ⟨(wordC 3 u : ZMod (3 ^ O))⁻¹,
      ZMod.coe_int_mul_inv_eq_one hcpow⟩
  let cu : (ZMod (3 ^ O))ˣ := hcu.unit
  have h2cop : Nat.Coprime 2 (3 ^ O) :=
    (show Nat.Coprime 2 3 by decide).pow_right (n := O)
  let g : (ZMod (3 ^ O))ˣ := ZMod.unitOfCoprime 2 h2cop
  have hgorder : orderOf g = 2 * 3 ^ (O - 1) := by
    calc
      orderOf g = orderOf (g : ZMod (3 ^ O)) := orderOf_units.symm
      _ = orderOf (2 : ZMod (3 ^ O)) := by
        congr 1
      _ = 2 * 3 ^ (O - 1) := l582_orderOf_two_mod_three_pow O hO
  have hcard : Nat.card (ZMod (3 ^ O))ˣ = 2 * 3 ^ (O - 1) := by
    rw [Nat.card_eq_fintype_card, ZMod.card_units_eq_totient,
      Nat.totient_prime_pow Nat.prime_three hO]
    norm_num
    ring
  have hz : Subgroup.zpowers g = ⊤ := by
    apply (Subgroup.card_eq_iff_eq_top _).mp
    rw [Nat.card_zpowers, hgorder, hcard]
  have hmz : cu ∈ Subgroup.zpowers g := by
    rw [hz]
    trivial
  have hfin : IsOfFinOrder g := isOfFinOrder_of_finite g
  have hmp : cu ∈ Submonoid.powers g :=
    hfin.mem_powers_iff_mem_zpowers.mpr hmz
  rw [Submonoid.mem_powers_iff] at hmp
  obtain ⟨e, he⟩ := hmp
  refine ⟨e, ?_⟩
  have hev := congrArg Units.val he
  simpa [g, cu, IsUnit.unit_spec] using hev

/-- The page's explicit realizer `(2^E-c_u)/3^O`, on the integer
version of the positive shortcut map used by L260. -/
def l582CompletionN (u : List Bool) (E : ℕ) : ℤ :=
  ((2 : ℤ) ^ E - wordC 3 u) / (3 : ℤ) ^ wordK u

theorem l582_exists_large_power_two_eq_wordC
    (u : List Bool) (hu : 1 ≤ wordK u) (B : ℕ) :
    ∃ E : ℕ, B ≤ E ∧
      (2 : ZMod (3 ^ wordK u)) ^ E =
        (wordC 3 u : ZMod (3 ^ wordK u)) := by
  obtain ⟨e, he⟩ := l582_exists_power_two_eq_wordC u hu
  let M := orderOf (2 : ZMod (3 ^ wordK u))
  have hM : 0 < M := by
    rw [show M = 2 * 3 ^ (wordK u - 1) by
      exact l582_orderOf_two_mod_three_pow (wordK u) hu]
    positivity
  refine ⟨e + M * B, ?_, ?_⟩
  · have hBM : B ≤ M * B := Nat.le_mul_of_pos_left B hM
    omega
  · calc
      (2 : ZMod (3 ^ wordK u)) ^ (e + M * B) =
          2 ^ e * (2 ^ M) ^ B := by rw [pow_add, pow_mul]
      _ = 2 ^ e := by rw [pow_orderOf_eq_one, one_pow, mul_one]
      _ = wordC 3 u := he

theorem l582_completion_num_identity {u : List Bool} {E : ℕ}
    (hcong :
      (2 : ZMod (3 ^ wordK u)) ^ E =
        (wordC 3 u : ZMod (3 ^ wordK u))) :
    (3 : ℤ) ^ wordK u * l582CompletionN u E + wordC 3 u = (2 : ℤ) ^ E := by
  have hcast :
      (wordC 3 u : ZMod (3 ^ wordK u)) =
        (↑((2 : ℤ) ^ E) : ZMod (3 ^ wordK u)) := by
    calc
      (wordC 3 u : ZMod (3 ^ wordK u)) =
          (2 : ZMod (3 ^ wordK u)) ^ E := hcong.symm
      _ = (↑((2 : ℤ) ^ E) : ZMod (3 ^ wordK u)) := by norm_cast
  have hdvd :
      ((3 ^ wordK u : ℕ) : ℤ) ∣ (2 : ℤ) ^ E - wordC 3 u :=
    (ZMod.intCast_eq_intCast_iff_dvd_sub
      (wordC 3 u) ((2 : ℤ) ^ E) (3 ^ wordK u)).mp hcast
  rw [l582CompletionN]
  have hcancel := Int.mul_ediv_cancel' hdvd
  norm_num at hcancel ⊢
  linarith

theorem l582_completion_positive {u : List Bool} {E : ℕ}
    (hcong :
      (2 : ZMod (3 ^ wordK u)) ^ E =
        (wordC 3 u : ZMod (3 ^ wordK u)))
    (hgt : wordC 3 u < (2 : ℤ) ^ E) :
    1 ≤ l582CompletionN u E := by
  have hnum := l582_completion_num_identity hcong
  have hdpos : 0 < (3 : ℤ) ^ wordK u := by positivity
  have hprod :
      0 < (3 : ℤ) ^ wordK u * l582CompletionN u E := by
    linarith
  have hnpos : 0 < l582CompletionN u E := by nlinarith
  omega

theorem l582_completion_realizes {u : List Bool} {E : ℕ}
    (hEN : u.length ≤ E)
    (hcong :
      (2 : ZMod (3 ^ wordK u)) ^ E =
        (wordC 3 u : ZMod (3 ^ wordK u))) :
    RealizesWord 3 1 (l582CompletionN u E) u := by
  let n := l582CompletionN u E
  have hnum :
      (3 : ℤ) ^ wordK u * n + wordC 3 u = (2 : ℤ) ^ E :=
    l582_completion_num_identity hcong
  -- This is the filed L260(T1) citation site.  We consume its packaged
  -- existence and affine-composite legs rather than silently reproving
  -- the finite parity-cylinder bijection.
  have h260 : L260.statement := L260.claim
  have hcomposite : L260.compositeIdentity := h260.1
  have hrealizer : L260.realizerExists := h260.2.2.2.1
  obtain ⟨x, hx⟩ :=
    hrealizer (3 : ℤ) (1 : ℤ)
      (by exact ⟨1, by norm_num⟩) (by exact ⟨0, by norm_num⟩) u
  have hxcomp :=
    hcomposite (3 : ℤ) (1 : ℤ)
      (by exact ⟨1, by norm_num⟩) (by exact ⟨0, by norm_num⟩) u x hx
  have hdn :
      (2 : ℤ) ^ u.length ∣
        (3 : ℤ) ^ wordK u * n + wordC 3 u := by
    rw [hnum]
    exact pow_dvd_pow 2 hEN
  have hdx :
      (2 : ℤ) ^ u.length ∣
        (3 : ℤ) ^ wordK u * x + wordC 3 u := by
    refine ⟨(TInt 3 1)^[u.length] x, ?_⟩
    simpa using hxcomp.symm
  have hdd :
      (2 : ℤ) ^ u.length ∣
        (3 : ℤ) ^ wordK u * (n - x) := by
    simpa [mul_sub] using dvd_sub hdn hdx
  have hnx : (2 : ℤ) ^ u.length ∣ n - x :=
    odd_dvd_transfer (show Odd ((3 : ℤ) ^ wordK u) by
      exact (show Odd (3 : ℤ) by exact ⟨1, by norm_num⟩).pow)
      u.length hdd
  obtain ⟨t, ht⟩ := hnx
  have hn : n = x + (2 : ℤ) ^ u.length * t := by omega
  change RealizesWord 3 1 n u
  rw [hn]
  exact realizes_add_two_pow
    (show Odd (3 : ℤ) by exact ⟨1, by norm_num⟩)
    (show Odd (1 : ℤ) by exact ⟨0, by norm_num⟩) u x t hx

theorem l582_completion_endpoint {u : List Bool} {E : ℕ}
    (hEN : u.length ≤ E)
    (hcong :
      (2 : ZMod (3 ^ wordK u)) ^ E =
        (wordC 3 u : ZMod (3 ^ wordK u))) :
    (TInt 3 1)^[u.length] (l582CompletionN u E) =
      (2 : ℤ) ^ (E - u.length) := by
  have hreal := l582_completion_realizes hEN hcong
  have hcomp :=
    composite_identity (q := (3 : ℤ)) (c := (1 : ℤ))
      (show Odd (3 : ℤ) by exact ⟨1, by norm_num⟩)
      (show Odd (1 : ℤ) by exact ⟨0, by norm_num⟩)
      u (l582CompletionN u E) hreal
  have hnum := l582_completion_num_identity hcong
  apply mul_left_cancel₀ (pow_ne_zero _ (by norm_num : (2 : ℤ) ≠ 0))
  calc
    (2 : ℤ) ^ u.length *
          (TInt 3 1)^[u.length] (l582CompletionN u E) =
        (3 : ℤ) ^ wordK u * l582CompletionN u E + wordC 3 u := by
          simpa using hcomp
    _ = (2 : ℤ) ^ E := hnum
    _ = (2 : ℤ) ^ u.length * (2 : ℤ) ^ (E - u.length) := by
          rw [← pow_add, Nat.add_sub_of_le hEN]

theorem l582_TInt_iterate_two_pow :
    ∀ r : ℕ, (TInt 3 1)^[r] ((2 : ℤ) ^ r) = 1
  | 0 => by simp
  | r + 1 => by
      rw [Function.iterate_succ_apply]
      have heven : ¬ Odd ((2 : ℤ) ^ (r + 1)) := by
        rw [Int.not_odd_iff_even]
        exact ⟨(2 : ℤ) ^ r, by rw [pow_succ]; ring⟩
      have hs := TInt_of_even (q := (3 : ℤ)) (c := (1 : ℤ)) heven
      have hstep : TInt 3 1 ((2 : ℤ) ^ (r + 1)) = (2 : ℤ) ^ r := by
        apply mul_left_cancel₀ (by norm_num : (2 : ℤ) ≠ 0)
        calc
          2 * TInt 3 1 ((2 : ℤ) ^ (r + 1)) =
              (2 : ℤ) ^ (r + 1) := hs
          _ = 2 * (2 : ℤ) ^ r := by rw [pow_succ]; ring
      rw [hstep]
      exact l582_TInt_iterate_two_pow r

theorem l582_completion_reaches_one {u : List Bool} {E : ℕ}
    (hEN : u.length ≤ E)
    (hcong :
      (2 : ZMod (3 ^ wordK u)) ^ E =
        (wordC 3 u : ZMod (3 ^ wordK u))) :
    ∃ k : ℕ, (TInt 3 1)^[k] (l582CompletionN u E) = 1 := by
  refine ⟨(E - u.length) + u.length, ?_⟩
  rw [Function.iterate_add_apply,
    l582_completion_endpoint hEN hcong,
    l582_TInt_iterate_two_pow]

theorem l582_nat_lt_two_pow_succ : ∀ n : ℕ, n < 2 ^ (n + 1)
  | 0 => by norm_num
  | n + 1 => by
      have ih := l582_nat_lt_two_pow_succ n
      rw [show n + 1 + 1 = (n + 1) + 1 by omega, pow_succ]
      omega

theorem l582_exists_admissible_exponent
    (u : List Bool) (hu : 1 ≤ wordK u) :
    ∃ E : ℕ,
      u.length + 2 ≤ E ∧
      wordC 3 u < (2 : ℤ) ^ E ∧
      (2 : ZMod (3 ^ wordK u)) ^ E =
        (wordC 3 u : ZMod (3 ^ wordK u)) := by
  let c := wordC 3 u
  let B := max (u.length + 2) (c.natAbs + 1)
  obtain ⟨E, hBE, hcong⟩ := l582_exists_large_power_two_eq_wordC u hu B
  have hEN : u.length + 2 ≤ E :=
    le_trans (le_max_left _ _) hBE
  have habsE : c.natAbs + 1 ≤ E :=
    le_trans (le_max_right _ _) hBE
  have hc0 : 0 ≤ c := wordC_nonneg (by norm_num) u
  have habslt : c.natAbs < 2 ^ (c.natAbs + 1) :=
    l582_nat_lt_two_pow_succ c.natAbs
  have hpows :
      2 ^ (c.natAbs + 1) ≤ 2 ^ E :=
    Nat.pow_le_pow_right (by norm_num) habsE
  have hgt : c < (2 : ℤ) ^ E := by
    calc
      c = (c.natAbs : ℤ) := (Int.natAbs_of_nonneg hc0).symm
      _ < (2 ^ (c.natAbs + 1) : ℕ) := by exact_mod_cast habslt
      _ ≤ (2 ^ E : ℕ) := by exact_mod_cast hpows
      _ = (2 : ℤ) ^ E := by norm_num
  exact ⟨E, hEN, hgt, hcong⟩

/-- Natural representative of the positive integer completion. -/
def l582CompletionNat (u : List Bool) (E : ℕ) : ℕ :=
  (l582CompletionN u E).toNat

theorem l582_TInt_iterate_natCast (n k : ℕ) :
    (TInt 3 1)^[k] (n : ℤ) = ((collatzT^[k] n : ℕ) : ℤ) := by
  induction k with
  | zero => simp
  | succ k ih =>
      rw [Function.iterate_succ_apply', Function.iterate_succ_apply', ih,
        TInt_three_one_eq_collatzT]

theorem l582_completionNat_cast {u : List Bool} {E : ℕ}
    (hcong :
      (2 : ZMod (3 ^ wordK u)) ^ E =
        (wordC 3 u : ZMod (3 ^ wordK u)))
    (hgt : wordC 3 u < (2 : ℤ) ^ E) :
    (l582CompletionNat u E : ℤ) = l582CompletionN u E := by
  exact Int.toNat_of_nonneg (by
    have hp := l582_completion_positive hcong hgt
    omega)

theorem l582_completionNat_endpoint {u : List Bool} {E : ℕ}
    (hEN : u.length ≤ E)
    (hcong :
      (2 : ZMod (3 ^ wordK u)) ^ E =
        (wordC 3 u : ZMod (3 ^ wordK u)))
    (hgt : wordC 3 u < (2 : ℤ) ^ E) :
    collatzT^[u.length] (l582CompletionNat u E) = 2 ^ (E - u.length) := by
  have h := l582_completion_endpoint hEN hcong
  rw [← l582_completionNat_cast hcong hgt,
    l582_TInt_iterate_natCast] at h
  exact_mod_cast h

theorem l582_collatzT_two_pow_succ (r : ℕ) :
    collatzT (2 ^ (r + 1)) = 2 ^ r := by
  have he : 2 ^ (r + 1) % 2 = 0 :=
    Nat.mod_eq_zero_of_dvd (dvd_pow_self 2 (by omega))
  rw [collatzT_of_even he, pow_succ]
  omega

theorem l582_collatzT_iterate_two_pow_sub :
    ∀ {r s : ℕ}, s ≤ r →
      collatzT^[s] (2 ^ r) = 2 ^ (r - s)
  | r, 0, _ => by simp
  | 0, s + 1, h => by omega
  | r + 1, s + 1, h => by
      rw [Function.iterate_succ_apply, l582_collatzT_two_pow_succ]
      simpa using l582_collatzT_iterate_two_pow_sub (r := r) (s := s) (by omega)

theorem l582_collatzT_iterate_one_mem :
    ∀ t : ℕ, collatzT^[t] 1 = 1 ∨ collatzT^[t] 1 = 2
  | 0 => by simp
  | t + 1 => by
      rw [Function.iterate_succ_apply']
      rcases l582_collatzT_iterate_one_mem t with h | h <;>
        rw [h] <;> norm_num [collatzT]

theorem l582_completion_tail_before_terminal {u : List Bool} {E s : ℕ}
    (hEN : u.length ≤ E)
    (hNs : u.length ≤ s) (hsE : s < E)
    (hcong :
      (2 : ZMod (3 ^ wordK u)) ^ E =
        (wordC 3 u : ZMod (3 ^ wordK u)))
    (hgt : wordC 3 u < (2 : ℤ) ^ E) :
    collatzT^[s] (l582CompletionNat u E) = 2 ^ (E - s) := by
  have hsplit :
      collatzT^[s] (l582CompletionNat u E) =
        collatzT^[s - u.length]
          (collatzT^[u.length] (l582CompletionNat u E)) := by
    rw [← Function.iterate_add_apply]
    congr 2
    omega
  rw [hsplit, l582_completionNat_endpoint hEN hcong hgt]
  have hle : s - u.length ≤ E - u.length := by omega
  rw [l582_collatzT_iterate_two_pow_sub hle]
  congr 1
  omega

theorem l582_completion_tail_after_terminal {u : List Bool} {E s : ℕ}
    (hEN : u.length ≤ E)
    (hEs : E ≤ s)
    (hcong :
      (2 : ZMod (3 ^ wordK u)) ^ E =
        (wordC 3 u : ZMod (3 ^ wordK u)))
    (hgt : wordC 3 u < (2 : ℤ) ^ E) :
    collatzT^[s] (l582CompletionNat u E) = 1 ∨
      collatzT^[s] (l582CompletionNat u E) = 2 := by
  have hsplit :
      collatzT^[s] (l582CompletionNat u E) =
        collatzT^[s - u.length]
          (collatzT^[u.length] (l582CompletionNat u E)) := by
    rw [← Function.iterate_add_apply]
    congr 2
    omega
  rw [hsplit, l582_completionNat_endpoint hEN hcong hgt]
  have hrle : E - u.length ≤ s - u.length := by omega
  have hsplit2 :
      collatzT^[s - u.length] (2 ^ (E - u.length)) =
        collatzT^[(s - u.length) - (E - u.length)]
          (collatzT^[E - u.length] (2 ^ (E - u.length))) := by
    rw [← Function.iterate_add_apply]
    congr 2
    omega
  rw [hsplit2, l582_collatzT_iterate_two_pow_sub (le_refl _)]
  simpa using
    l582_collatzT_iterate_one_mem ((s - u.length) - (E - u.length))

/-- At the terminal time `E`, the completed natural orbit is exactly `1`. -/
theorem l582_completion_terminal_one {u : List Bool} {E : ℕ}
    (hEN : u.length ≤ E)
    (hcong :
      (2 : ZMod (3 ^ wordK u)) ^ E =
        (wordC 3 u : ZMod (3 ^ wordK u)))
    (hgt : wordC 3 u < (2 : ℤ) ^ E) :
    collatzT^[E] (l582CompletionNat u E) = 1 := by
  have hsplit :
      collatzT^[E] (l582CompletionNat u E) =
        collatzT^[E - u.length]
          (collatzT^[u.length] (l582CompletionNat u E)) := by
    rw [← Function.iterate_add_apply]
    congr 2
    omega
  rw [hsplit, l582_completionNat_endpoint hEN hcong hgt,
    l582_collatzT_iterate_two_pow_sub (le_refl _)]
  simp

/-- The even positions of the terminal `(10)∞` cycle are the odd value `1`. -/
theorem l582_collatzT_iterate_one_even :
    ∀ t : ℕ, collatzT^[2 * t] 1 = 1
  | 0 => by simp
  | t + 1 => by
      rw [show 2 * (t + 1) = 2 + 2 * t by omega,
        Function.iterate_add_apply, l582_collatzT_iterate_one_even t]
      norm_num [Function.iterate_succ_apply, collatzT]

/-- The odd positions of the terminal `(10)∞` cycle are the even value `2`. -/
theorem l582_collatzT_iterate_one_odd (t : ℕ) :
    collatzT^[2 * t + 1] 1 = 2 := by
  rw [show 2 * t + 1 = 1 + 2 * t by omega,
    Function.iterate_add_apply, l582_collatzT_iterate_one_even t]
  norm_num [collatzT]

/-- Exact odd-value half of the filed completion tail:
`T^(E+2t)(n_E) = 1`. -/
theorem l582_completion_tail_one {u : List Bool} {E : ℕ}
    (hEN : u.length ≤ E)
    (hcong :
      (2 : ZMod (3 ^ wordK u)) ^ E =
        (wordC 3 u : ZMod (3 ^ wordK u)))
    (hgt : wordC 3 u < (2 : ℤ) ^ E) (t : ℕ) :
    collatzT^[E + 2 * t] (l582CompletionNat u E) = 1 := by
  rw [show E + 2 * t = 2 * t + E by omega,
    Function.iterate_add_apply,
    l582_completion_terminal_one hEN hcong hgt,
    l582_collatzT_iterate_one_even]

/-- Exact even-value half of the filed completion tail:
`T^(E+2t+1)(n_E) = 2`. -/
theorem l582_completion_tail_two {u : List Bool} {E : ℕ}
    (hEN : u.length ≤ E)
    (hcong :
      (2 : ZMod (3 ^ wordK u)) ^ E =
        (wordC 3 u : ZMod (3 ^ wordK u)))
    (hgt : wordC 3 u < (2 : ℤ) ^ E) (t : ℕ) :
    collatzT^[E + 2 * t + 1] (l582CompletionNat u E) = 2 := by
  rw [show E + 2 * t + 1 = (2 * t + 1) + E by omega,
    Function.iterate_add_apply,
    l582_completion_terminal_one hEN hcong hgt,
    l582_collatzT_iterate_one_odd]

theorem l582_padicValNat_two_pow_add_one_eq_zero {a : ℕ} (ha : 1 ≤ a) :
    padicValNat 2 (2 ^ a + 1) = 0 := by
  apply padicValNat.eq_zero_of_not_dvd
  intro hd
  obtain ⟨p, hp⟩ : 2 ∣ 2 ^ a := dvd_pow_self 2 (by omega)
  obtain ⟨q, hq⟩ := hd
  omega

/-- The D3 term based at absolute orbit position `j`, at future
offset `k`: `3 v₂(T^{j+k}(n)+1)-2k`. -/
def l582D3TermAt (n j k : ℕ) : ℤ :=
  3 * (padicValNat 2 (collatzT^[j + k] n + 1) : ℤ) - 2 * k

/-- A displayed D3-value certificate: `M` is attained and dominates
all D3 terms that are visible before cutoff `N`. -/
def L582DisplayedD3Certificate (n j N : ℕ) (M : ℤ) : Prop :=
  (∃ k : ℕ, j + k < N ∧ l582D3TermAt n j k = M) ∧
    ∀ k : ℕ, j + k < N → l582D3TermAt n j k ≤ M

/-- A full-orbit D3-value certificate: `M` is attained and dominates
every future D3 term based at `j`. -/
def L582D3CertificateAt (n j : ℕ) (M : ℤ) : Prop :=
  (∃ k : ℕ, l582D3TermAt n j k = M) ∧
    ∀ k : ℕ, l582D3TermAt n j k ≤ M

/-- A pd certificate "displayed inside" a prefix of length `N`: all
terms whose absolute positions remain before the cutoff are at most
the present (`k=0`) term. -/
def L582DisplayedPdInside (n j N : ℕ) : Prop :=
  ∀ k : ℕ, j + k < N → l582D3TermAt n j k ≤ l582D3TermAt n j 0

/-- The corresponding full-orbit D3/pd certificate. -/
def L582PdCertificateAt (n j : ℕ) : Prop :=
  ∀ k : ℕ, l582D3TermAt n j k ≤ l582D3TermAt n j 0

/-- Every D3 term beyond the displayed prefix is strictly negative.
Before terminal time the orbit point is a positive power of two, so
the valuation term is zero.  From terminal time onward the orbit point
is `1` or `2`, so the valuation is at most one, while the two-zero fence
forces the offset to be at least three. -/
theorem l582_completion_tail_d3_neg {u : List Bool} {E j k : ℕ}
    (hEN2 : u.length + 2 ≤ E)
    (hj : j < u.length) (hNk : u.length ≤ j + k)
    (hcong :
      (2 : ZMod (3 ^ wordK u)) ^ E =
        (wordC 3 u : ZMod (3 ^ wordK u)))
    (hgt : wordC 3 u < (2 : ℤ) ^ E) :
    l582D3TermAt (l582CompletionNat u E) j k < 0 := by
  by_cases hbefore : j + k < E
  · have horbit :=
      l582_completion_tail_before_terminal
        (u := u) (E := E) (s := j + k)
        (by omega) hNk hbefore hcong hgt
    have ha : 1 ≤ E - (j + k) := by omega
    have hval :
        padicValNat 2
          (collatzT^[j + k] (l582CompletionNat u E) + 1) = 0 := by
      rw [horbit]
      exact l582_padicValNat_two_pow_add_one_eq_zero ha
    rw [l582D3TermAt, hval]
    push_cast
    have hk : 1 ≤ k := by omega
    omega
  · have horbit :=
      l582_completion_tail_after_terminal
        (u := u) (E := E) (s := j + k)
        (by omega) (by omega) hcong hgt
    have hval :
        padicValNat 2
          (collatzT^[j + k] (l582CompletionNat u E) + 1) ≤ 1 := by
      rcases horbit with h | h
      · rw [h]
        norm_num
      · rw [h]
        rw [padicValNat.eq_zero_of_not_dvd (by norm_num : ¬2 ∣ 3)]
        norm_num
    have hvalZ :
        (padicValNat 2
          (collatzT^[j + k] (l582CompletionNat u E) + 1) : ℤ) ≤ 1 := by
      exact_mod_cast hval
    have hk : 3 ≤ k := by omega
    rw [l582D3TermAt]
    omega

/-- Every D3 maximum certified entirely inside the displayed word
remains the same maximum on the completed infinite orbit. -/
theorem l582_completion_preserves_displayed_d3 {u : List Bool} {E : ℕ}
    (hEN2 : u.length + 2 ≤ E)
    (hcong :
      (2 : ZMod (3 ^ wordK u)) ^ E =
        (wordC 3 u : ZMod (3 ^ wordK u)))
    (hgt : wordC 3 u < (2 : ℤ) ^ E) :
    ∀ j < u.length, ∀ M : ℤ,
      L582DisplayedD3Certificate
          (l582CompletionNat u E) j u.length M →
        L582D3CertificateAt (l582CompletionNat u E) j M := by
  intro j hj M hdisplay
  rcases hdisplay with ⟨⟨w, hwN, hwM⟩, hupper⟩
  refine ⟨⟨w, hwM⟩, ?_⟩
  have hpresent : 0 ≤ l582D3TermAt (l582CompletionNat u E) j 0 := by
    rw [l582D3TermAt]
    have hv :
        (0 : ℤ) ≤
          (padicValNat 2
            (collatzT^[j + 0] (l582CompletionNat u E) + 1) : ℤ) :=
      Int.natCast_nonneg _
    omega
  have hM : 0 ≤ M := by
    exact hpresent.trans (hupper 0 (by omega))
  intro k
  by_cases hins : j + k < u.length
  · exact hupper k hins
  · have htail :=
      l582_completion_tail_d3_neg
        (u := u) (E := E) (j := j) (k := k)
        hEN2 hj (by omega) hcong hgt
    exact htail.le.trans hM

/-- In particular, every displayed present-dominated (pd) certificate
remains a full-orbit pd certificate. -/
theorem l582_completion_preserves_displayed_pd {u : List Bool} {E : ℕ}
    (hEN2 : u.length + 2 ≤ E)
    (hcong :
      (2 : ZMod (3 ^ wordK u)) ^ E =
        (wordC 3 u : ZMod (3 ^ wordK u)))
    (hgt : wordC 3 u < (2 : ℤ) ^ E) :
    ∀ j < u.length,
      L582DisplayedPdInside (l582CompletionNat u E) j u.length →
        L582PdCertificateAt (l582CompletionNat u E) j := by
  intro j hj hdisplay k
  by_cases hins : j + k < u.length
  · exact hdisplay k hins
  have hpresent : 0 ≤ l582D3TermAt (l582CompletionNat u E) j 0 := by
    rw [l582D3TermAt]
    have hv :
        (0 : ℤ) ≤
          (padicValNat 2
            (collatzT^[j + 0] (l582CompletionNat u E) + 1) : ℤ) :=
      Int.natCast_nonneg _
    omega
  have htail :=
    l582_completion_tail_d3_neg
      (u := u) (E := E) (j := j) (k := k)
      hEN2 hj (by omega) hcong hgt
  exact htail.le.trans hpresent

/-- Direct rendering of the page's tail-one arithmetic: a terminal
one at time `E+2t`, viewed from `j<N`, contributes
`3-2(E+2t-j)<0` when `E≥N+2`. -/
theorem l582_terminal_one_contribution_neg {N E j t : ℕ}
    (hj : j < N) (hEN2 : N + 2 ≤ E) :
    (3 : ℤ) - 2 * ((E + 2 * t - j : ℕ) : ℤ) < 0 := by
  omega

theorem l582_completion_package {u : List Bool} {E : ℕ}
    (hEN2 : u.length + 2 ≤ E)
    (hgt : wordC 3 u < (2 : ℤ) ^ E)
    (hcong :
      (2 : ZMod (3 ^ wordK u)) ^ E =
        (wordC 3 u : ZMod (3 ^ wordK u))) :
    1 ≤ l582CompletionN u E ∧
      RealizesWord 3 1 (l582CompletionN u E) u ∧
      (TInt 3 1)^[u.length] (l582CompletionN u E) =
        (2 : ℤ) ^ (E - u.length) ∧
      ∃ k : ℕ, (TInt 3 1)^[k] (l582CompletionN u E) = 1 := by
  have hEN : u.length ≤ E := by omega
  exact ⟨l582_completion_positive hcong hgt,
    l582_completion_realizes hEN hcong,
    l582_completion_endpoint hEN hcong,
    l582_completion_reaches_one hEN hcong⟩

theorem l582_every_nonzero_word_has_convergent_completion
    (u : List Bool) (hu : 1 ≤ wordK u) :
    ∃ n : ℤ, 1 ≤ n ∧ RealizesWord 3 1 n u ∧
      ∃ k : ℕ, (TInt 3 1)^[k] n = 1 := by
  obtain ⟨E, hEN2, hgt, hcong⟩ := l582_exists_admissible_exponent u hu
  have hp := l582_completion_package hEN2 hgt hcong
  exact ⟨l582CompletionN u E, hp.1, hp.2.1, hp.2.2.2⟩

end Collatz
