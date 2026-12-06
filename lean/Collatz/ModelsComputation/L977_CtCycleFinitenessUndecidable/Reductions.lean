import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.Padding

/-!
# The two reductions

Part of the L977 fragment landing, in `namespace Collatz.CtCycleFiniteness`,
not a claim surface. `compileB` compiles a two-counter machine with the primes
`2, 3`, no payload offset and copy modulus `2 ^ (s + 1)`; `compileC` pads a
three-counter machine and compiles it with the odd primes `3, 5, 7`, the odd
payload and copy modulus `2 · 2 ^ s`. For a machine in the promise class the
compiled word is a word in class transpositions with smooth moduli, and its
cycles carry the machine's periodicity (`reduction_b`, `reduction_c`).
-/

namespace Collatz.CtCycleFiniteness

/-- Part (i)'s compiler. -/
def compileB (M : Machine) : Word := compileWith [2, 3] false (2 ^ (M.1 + 1)) M

/-- Part (ii)'s compiler. -/
def compileC (M : Machine) : Word := compileWith [3, 5, 7] true (2 * (pad M).1) (pad M)

lemma setupB {M : Machine} (hM : Promise 2 M) : Setup [2, 3] false M where
  prime := by
    intro p hp
    simp only [List.mem_cons, List.mem_nil_iff, or_false] at hp
    rcases hp with rfl | rfl <;> norm_num
  nodup := by decide
  oddPrimes := by simp
  promise := hM

lemma setupC {M : Machine} (hM : Promise 3 M) : Setup [3, 5, 7] true (pad M) where
  prime := by
    intro p hp
    simp only [List.mem_cons, List.mem_nil_iff, or_false] at hp
    rcases hp with rfl | rfl | rfl <;> norm_num
  nodup := by decide
  oddPrimes := by
    intro _ p hp
    simp only [List.mem_cons, List.mem_nil_iff, or_false] at hp
    omega
  promise := promise_pad hM

lemma modOKB (M : Machine) : ModOK (2 ^ (M.1 + 1)) M.1 where
  pos := by positivity
  even := ⟨2 ^ M.1, by ring⟩
  room := by have := lt_two_pow_self' M.1; rw [pow_succ]; omega

lemma modOKC (M : Machine) : ModOK (2 * (pad M).1) (pad M).1 where
  pos := by simp only [pad]; positivity
  even := ⟨_, rfl⟩
  room := le_rfl

lemma validWord_compileWith {P : List ℕ} {odd : Bool} {M : Machine} {Mod : ℕ}
    (h : Setup P odd M) (hM : ModOK Mod M.1) : ValidWord (compileWith P odd Mod M) := by
  intro l hl
  rcases List.mem_append.mp hl with hl | hl
  · exact h.valid_A hM l hl
  · exact Setup.valid_B hM l hl

/-- A prime dividing a product of primes is one of them. -/
lemma mem_of_prime_dvd_prod {P : List ℕ} (hP : ∀ p ∈ P, p.Prime) {p : ℕ} (hp : p.Prime)
    (hd : p ∣ P.prod) : p ∈ P := by
  obtain ⟨a, ha, hpa⟩ := (Nat.Prime.prime hp).dvd_prod_iff.mp hd
  rwa [(Nat.prime_dvd_prime_iff_eq hp (hP a ha)).mp hpa]

/-- A prime dividing an instruction's multiplier is one of the counter primes. -/
lemma mem_of_prime_dvd_mulP {P : List ℕ} (hP : ∀ p ∈ P, p.Prime) {ι : Instr} {p : ℕ}
    (hp : p.Prime) (hd : p ∣ ι.mulP P) : p ∈ P := by
  have hp1 : ¬ p ∣ 1 := by simpa using hp.one_lt.ne'
  unfold Instr.mulP at hd
  split_ifs at hd
  · rcases Nat.lt_or_ge ι.ctr P.length with h | h
    · rw [List.getD_eq_getElem _ _ h] at hd
      rw [(Nat.prime_dvd_prime_iff_eq hp (hP _ (List.getElem_mem h))).mp hd]
      exact List.getElem_mem h
    · rw [List.getD_eq_default _ _ h] at hd; exact absurd hd hp1
  · exact absurd hd hp1

/-- The moduli of a compiled word have no prime factor outside the counter
primes and those of the copy modulus. -/
lemma smooth_compileWith {P : List ℕ} {odd : Bool} {M : Machine} {Mod : ℕ}
    (hP : ∀ p ∈ P, p.Prime) {Q : List ℕ} (hPQ : ∀ p ∈ P, p ∈ Q)
    (hMod : ∀ p : ℕ, p.Prime → p ∣ Mod → p ∈ Q) : Smooth Q (compileWith P odd Mod M) := by
  intro l hl p hp hd
  rcases List.mem_append.mp hl with hl | hl
  · simp only [lettersA, List.mem_flatMap, List.mem_map, List.mem_range] at hl
    obtain ⟨i, hi, r, hr, rfl⟩ := hl
    simp only [letter] at hd
    rcases hd with hd | hd
    · rcases (Nat.Prime.prime hp).dvd_or_dvd hd with hd | hd
      · exact hMod p hp hd
      · exact hPQ p (mem_of_prime_dvd_prod hP hp hd)
    · rcases (Nat.Prime.prime hp).dvd_or_dvd hd with hd | hd
      · exact hMod p hp hd
      · set ι := pick M.2 i (patN P odd r)
        have hdvd : modD P ι ∣ ι.mulP P * P.prod :=
          Nat.div_dvd_of_dvd ((divP_dvd_prod ι).mul_left _)
        rcases (Nat.Prime.prime hp).dvd_or_dvd (hd.trans hdvd) with hd | hd
        · exact hPQ p (mem_of_prime_dvd_mulP hP hp hd)
        · exact hPQ p (mem_of_prime_dvd_prod hP hp hd)
  · simp only [lettersB, List.mem_map, List.mem_range] at hl
    obtain ⟨i, hi, rfl⟩ := hl
    rcases hd with hd | hd <;> exact hMod p hp hd

/-- A prime dividing a power of two is two. -/
lemma eq_two_of_dvd_two_pow {p n : ℕ} (hp : p.Prime) (hd : p ∣ 2 ^ n) : p = 2 :=
  (Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp ((Nat.Prime.prime hp).dvd_of_dvd_pow hd)

/-- Part (i)'s reduction: for a machine in the promise class, `compileB` gives a
word in class transpositions with `{2, 3}`-smooth moduli that has only finite
cycles exactly when the machine is periodic. -/
theorem reduction_b {M : Machine} (hM : Promise 2 M) :
    ValidWord (compileB M) ∧ Smooth [2, 3] (compileB M) ∧
      (OnlyFiniteCycles (eval (compileB M)) ↔ Periodic 2 M) := by
  refine ⟨validWord_compileWith (setupB hM) (modOKB M),
    smooth_compileWith (setupB hM).prime (fun p hp => hp) (fun p hp hd => ?_),
    onlyFinite_iff_periodic (setupB hM) (modOKB M)⟩
  rw [eq_two_of_dvd_two_pow hp hd]
  simp

/-- Part (ii)'s reduction: for a machine in the promise class, `compileC` gives
a word in class transpositions with `{2, 3, 5, 7}`-smooth moduli that has a
finite cycle exactly when the machine has a periodic configuration. -/
theorem reduction_c {M : Machine} (hM : Promise 3 M) :
    ValidWord (compileC M) ∧ Smooth [2, 3, 5, 7] (compileC M) ∧
      (HasFiniteCycle (eval (compileC M)) ↔ HasPeriodicConfig 3 M) := by
  refine ⟨validWord_compileWith (setupC hM) (modOKC M),
    smooth_compileWith (setupC hM).prime (fun p hp => ?_) (fun p hp hd => ?_), ?_⟩
  · simp only [List.mem_cons, List.mem_nil_iff, or_false] at hp ⊢
    omega
  · have hd' : p ∣ 2 ^ (M.1 + 1) := by rw [pow_succ']; exact hd
    rw [eq_two_of_dvd_two_pow hp hd']
    simp
  · exact (hasFinite_iff_hasPeriodic (setupC hM) (modOKC M) rfl).trans (hasPeriodic_pad hM)

end Collatz.CtCycleFiniteness
