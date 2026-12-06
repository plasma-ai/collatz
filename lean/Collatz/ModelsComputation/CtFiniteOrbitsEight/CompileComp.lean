import Collatz.ModelsComputation.CtFiniteOrbitsEight.CompileSpec
import Collatz.ModelsComputation.CtFiniteOrbitsEight.Rows
import Collatz.ModelsComputation.CtFiniteOrbitsEight.CompLib
import Collatz.ModelsComputation.CtFiniteOrbitsEight.GoodComp

/-!
# The compiled seven-row instance is primitive recursive

Part of the eight-generator package (`Statement.lean`), in
`namespace Collatz.CtFiniteOrbits`, no claim surface: the instance
`compile (rows M d) k` of the source page
`wiki/research/models_computation/ct_finite_orbits/eight_generators` is a
primitive recursive function of `(M, d)` for every fixed `k`
(`primrec_compile_rows`, `computable_compile_rows`).

The number of counters is fixed, so the counter primes `p_i` and the common
exponent `F` are constants. A row family whose guards and translation entries
are primitive recursive has a primitive recursive letter (`primrec_rowLetter`):
the products and sums over the counters unfold by induction on their number
(`primrec_fin_prod`, `primrec_fin_sum`), and the cofactor `C_i` is the
quotient `d₀ / m_i` (`guardCof_eq_div`). The seven rows' entries are literals
in `M`, `d`, `M + 1`, `d - 1` and the recharge `L`, whose `Nat.log 2 M` is a
bounded greatest-element search (`log_two_eq_findGreatest`). The bridge pieces
depend on `k` alone.
-/

namespace Collatz.CtFiniteOrbits

open Primrec

section generic

variable {α β : Type} [Primcodable α] [Primcodable β]

/-! ### Sums, products and literal vectors over the counters -/

lemma primrec_fin_prod : ∀ {n : ℕ} {g : α → Fin n → ℕ}, (∀ i, Primrec fun a => g a i) →
    Primrec fun a => ∏ i, g a i
  | 0, _, _ => (const 1).of_eq fun _ => by simp
  | _ + 1, _, h => (nat_mul.comp (h 0) (primrec_fin_prod fun i => h i.succ)).of_eq fun _ =>
      (Fin.prod_univ_succ _).symm

lemma primrec_fin_sum : ∀ {n : ℕ} {g : α → Fin n → ℕ}, (∀ i, Primrec fun a => g a i) →
    Primrec fun a => ∑ i, g a i
  | 0, _, _ => (const 0).of_eq fun _ => by simp
  | _ + 1, _, h => (nat_add.comp (h 0) (primrec_fin_sum fun i => h i.succ)).of_eq fun _ =>
      (Fin.sum_univ_succ _).symm

lemma primrec_vecCons {n : ℕ} {f : α → β} {g : α → Fin n → β} (hf : Primrec f)
    (hg : ∀ j, Primrec fun a => g a j) (i : Fin (n + 1)) :
    Primrec fun a => Matrix.vecCons (f a) (g a) i := by
  refine Fin.cases ?_ (fun j => ?_) i
  · simpa using hf
  · simpa using hg j

lemma primrec_vecEmpty (i : Fin 0) : Primrec fun _ : α => (![] : Fin 0 → β) i :=
  i.elim0

/-! ### The letter of a row family -/

variable {K : ℕ} {ρ : α → Row K}

/-- The cofactor of counter `i` is the combined modulus divided by its own
modulus. -/
lemma guardCof_eq_div (σ : Row K) (i : Fin K) : guardCof σ i = guardModulus σ / guardMod σ i := by
  classical
  rw [guardModulus, ← Finset.mul_prod_erase _ _ (Finset.mem_univ i),
    Nat.mul_div_cancel_left _ (guardMod_pos σ i), guardCof]

lemma primrec_guardExp (heqv : ∀ i, Primrec fun a => (ρ a).eqv i)
    (hlo : ∀ i, Primrec fun a => (ρ a).lo i) (i : Fin K) :
    Primrec fun a => guardExp (ρ a) i := by
  refine (option_casesOn (heqv i) (nat_mul.comp (const (ctExpo K)) (hlo i))
    (succ.comp (nat_mul.comp (const (ctExpo K)) snd)).to₂).of_eq fun a => ?_
  cases h : (ρ a).eqv i <;> simp [guardExp, h]

lemma primrec_guardRes (heqv : ∀ i, Primrec fun a => (ρ a).eqv i) (i : Fin K) :
    Primrec fun a => guardRes (ρ a) i := by
  refine (option_casesOn (heqv i) (const 0)
    (primrec_pow.comp (const (ctPrime i)) (nat_mul.comp (const (ctExpo K)) snd)).to₂).of_eq
    fun a => ?_
  cases h : (ρ a).eqv i <;> simp [guardRes, h]

lemma primrec_guardMod (heqv : ∀ i, Primrec fun a => (ρ a).eqv i)
    (hlo : ∀ i, Primrec fun a => (ρ a).lo i) (i : Fin K) :
    Primrec fun a => guardMod (ρ a) i :=
  primrec_pow.comp (const (ctPrime i)) (primrec_guardExp heqv hlo i)

lemma primrec_guardModulus (heqv : ∀ i, Primrec fun a => (ρ a).eqv i)
    (hlo : ∀ i, Primrec fun a => (ρ a).lo i) :
    Primrec fun a => guardModulus (ρ a) :=
  primrec_fin_prod (primrec_guardMod heqv hlo)

lemma primrec_guardResidue (heqv : ∀ i, Primrec fun a => (ρ a).eqv i)
    (hlo : ∀ i, Primrec fun a => (ρ a).lo i) :
    Primrec fun a => guardResidue (ρ a) := by
  have hm := primrec_guardModulus heqv hlo
  have hterm : ∀ i, Primrec fun a => guardRes (ρ a) i * guardCof (ρ a) i ^ guardEul (ρ a) i :=
    fun i => nat_mul.comp (primrec_guardRes heqv i)
      (primrec_pow.comp ((nat_div.comp hm (primrec_guardMod heqv hlo i)).of_eq fun a =>
        (guardCof_eq_div (ρ a) i).symm)
        (nat_mul.comp (const (ctPrime i - 1)) (primrec_guardMod heqv hlo i)))
  exact nat_mod.comp (primrec_fin_sum hterm) hm

lemma primrec_rowNum (hdelta : ∀ i, Primrec fun a => (ρ a).delta i) :
    Primrec fun a => rowNum (ρ a) :=
  primrec_fin_prod fun i => primrec_pow.comp (const (ctBase K i))
    (primrec_int_toNat.comp (hdelta i))

lemma primrec_rowDen (hdelta : ∀ i, Primrec fun a => (ρ a).delta i) :
    Primrec fun a => rowDen (ρ a) :=
  primrec_fin_prod fun i => primrec_pow.comp (const (ctBase K i))
    (primrec_int_negPart.comp (hdelta i))

/-- A row family with primitive recursive entries has a primitive recursive
letter. -/
theorem primrec_rowLetter (heqv : ∀ i, Primrec fun a => (ρ a).eqv i)
    (hlo : ∀ i, Primrec fun a => (ρ a).lo i) (hdelta : ∀ i, Primrec fun a => (ρ a).delta i) :
    Primrec fun a => rowLetter (ρ a) := by
  have hr := primrec_guardResidue heqv hlo
  have hm := primrec_guardModulus heqv hlo
  have hN := primrec_rowNum hdelta
  have hD := primrec_rowDen hdelta
  exact pair (nat_mul.comp (const 2) hr) (pair (nat_mul.comp (const 2) hm)
    (pair (succ.comp (nat_mul.comp (const 2) (nat_mul.comp hN (nat_div.comp hr hD))))
      (nat_mul.comp (const 2) (nat_mul.comp hN (nat_div.comp hm hD)))))

end generic

/-! ### The seven rows -/

/-- The highest set bit by bounded search: the greatest `k ≤ M` with
`2 ^ k ≤ M`. -/
lemma log_two_eq_findGreatest (M : ℕ) : Nat.log 2 M = Nat.findGreatest (fun k => 2 ^ k ≤ M) M := by
  rcases Nat.eq_zero_or_pos M with rfl | hM
  · simp
  symm
  rw [Nat.findGreatest_eq_iff]
  refine ⟨(Nat.log_lt_self 2 hM.ne').le, fun _ => Nat.pow_log_le_self 2 hM.ne',
    fun n hn _ h => ?_⟩
  exact absurd (Nat.lt_pow_of_log_lt (by norm_num) hn) (not_lt.mpr h)

lemma primrec_log_two : Primrec fun M : ℕ => Nat.log 2 M := by
  have h : PrimrecRel fun M k : ℕ => 2 ^ k ≤ M := nat_le.comp (primrec_pow.comp (const 2) snd) fst
  exact (nat_findGreatest Primrec.id h).of_eq fun M => (log_two_eq_findGreatest M).symm

open SevenRows

theorem primrec_compile_rows (k : ℕ) : Primrec fun x : ℕ × ℕ => compile (rows x.1 x.2) k := by
  have hM : Primrec fun x : ℕ × ℕ => x.1 := fst
  have hMz : Primrec fun x : ℕ × ℕ => (x.1 : ℤ) := primrec_int_natCast.comp fst
  have hdz : Primrec fun x : ℕ × ℕ => (x.2 : ℤ) := primrec_int_natCast.comp snd
  have hM1 : Primrec fun x : ℕ × ℕ => x.1 + 1 := succ.comp fst
  have hd1 : Primrec fun x : ℕ × ℕ => x.2 - 1 := nat_sub.comp snd (const 1)
  have h1 : Primrec fun x : ℕ × ℕ => some x.1 := option_some.comp hM
  have h2 : Primrec fun x : ℕ × ℕ => some (x.1 + 1) := option_some.comp hM1
  have h3 : Primrec fun x : ℕ × ℕ => some (x.2 - 1) := option_some.comp hd1
  have h4 : Primrec fun x : ℕ × ℕ => max (x.1 + 1) (x.2 - 2) :=
    nat_max.comp hM1 (nat_sub.comp snd (const 2))
  have h5 : Primrec fun x : ℕ × ℕ => 5 - x.2 := nat_sub.comp (const 5) snd
  have h6 : Primrec fun x : ℕ × ℕ => (x.2 : ℤ) - 1 := primrec_int_sub.comp hdz (const 1)
  have h7 : Primrec fun x : ℕ × ℕ => 1 - (x.2 : ℤ) := primrec_int_sub.comp (const 1) hdz
  have h8 : Primrec fun x : ℕ × ℕ => 2 - (x.2 : ℤ) := primrec_int_sub.comp (const 2) hdz
  have h9 : Primrec fun x : ℕ × ℕ => (x.2 : ℤ) - 5 := primrec_int_sub.comp hdz (const 5)
  have h10 : Primrec fun x : ℕ × ℕ => (x.1 : ℤ) + 1 := primrec_int_add.comp hMz (const 1)
  have h11 : Primrec fun x : ℕ × ℕ => -((x.1 : ℤ) + 1) := primrec_int_neg.comp h10
  have h12 : Primrec fun x : ℕ × ℕ => (recharge x.1 x.2 : ℤ) :=
    primrec_int_natCast.comp (nat_mul.comp (nat_mul.comp (nat_mul.comp (const 4)
      (nat_add.comp (primrec_log_two.comp fst) (const 2))) (nat_add.comp fst (const 2)))
      (succ.comp snd))
  have hscan : Primrec fun x : ℕ × ℕ => rowLetter (scanRow x.1) :=
    primrec_rowLetter
      (by
        intro i
        dsimp only [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow, restartRow]
        repeat' first
          | exact primrec_vecEmpty _
          | refine primrec_vecCons ?_ (fun j => ?_) _
        all_goals first
          | with_reducible exact const _
          | with_reducible assumption)
      (by
        intro i
        dsimp only [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow, restartRow]
        repeat' first
          | exact primrec_vecEmpty _
          | refine primrec_vecCons ?_ (fun j => ?_) _
        all_goals first
          | with_reducible exact const _
          | with_reducible assumption)
      (by
        intro i
        dsimp only [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow, restartRow]
        repeat' first
          | exact primrec_vecEmpty _
          | refine primrec_vecCons ?_ (fun j => ?_) _
        all_goals first
          | with_reducible exact const _
          | with_reducible assumption)
  have hwrap : Primrec fun x : ℕ × ℕ => rowLetter (wrapRow x.1 x.2) :=
    primrec_rowLetter
      (by
        intro i
        dsimp only [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow, restartRow]
        repeat' first
          | exact primrec_vecEmpty _
          | refine primrec_vecCons ?_ (fun j => ?_) _
        all_goals first
          | with_reducible exact const _
          | with_reducible assumption)
      (by
        intro i
        dsimp only [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow, restartRow]
        repeat' first
          | exact primrec_vecEmpty _
          | refine primrec_vecCons ?_ (fun j => ?_) _
        all_goals first
          | with_reducible exact const _
          | with_reducible assumption)
      (by
        intro i
        dsimp only [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow, restartRow]
        repeat' first
          | exact primrec_vecEmpty _
          | refine primrec_vecCons ?_ (fun j => ?_) _
        all_goals first
          | with_reducible exact const _
          | with_reducible assumption)
  have hgrow : Primrec fun x : ℕ × ℕ => rowLetter (growRow x.1 x.2) :=
    primrec_rowLetter
      (by
        intro i
        dsimp only [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow, restartRow]
        repeat' first
          | exact primrec_vecEmpty _
          | refine primrec_vecCons ?_ (fun j => ?_) _
        all_goals first
          | with_reducible exact const _
          | with_reducible assumption)
      (by
        intro i
        dsimp only [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow, restartRow]
        repeat' first
          | exact primrec_vecEmpty _
          | refine primrec_vecCons ?_ (fun j => ?_) _
        all_goals first
          | with_reducible exact const _
          | with_reducible assumption)
      (by
        intro i
        dsimp only [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow, restartRow]
        repeat' first
          | exact primrec_vecEmpty _
          | refine primrec_vecCons ?_ (fun j => ?_) _
        all_goals first
          | with_reducible exact const _
          | with_reducible assumption)
  have hrestart : Primrec fun x : ℕ × ℕ => rowLetter (restartRow x.1 x.2) :=
    primrec_rowLetter
      (by
        intro i
        dsimp only [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow, restartRow]
        repeat' first
          | exact primrec_vecEmpty _
          | refine primrec_vecCons ?_ (fun j => ?_) _
        all_goals first
          | with_reducible exact const _
          | with_reducible assumption)
      (by
        intro i
        dsimp only [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow, restartRow]
        repeat' first
          | exact primrec_vecEmpty _
          | refine primrec_vecCons ?_ (fun j => ?_) _
        all_goals first
          | with_reducible exact const _
          | with_reducible assumption)
      (by
        intro i
        dsimp only [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow, restartRow]
        repeat' first
          | exact primrec_vecEmpty _
          | refine primrec_vecCons ?_ (fun j => ?_) _
        all_goals first
          | with_reducible exact const _
          | with_reducible assumption)
  refine (list_cons.comp (const (rowLetter halveRow)) (list_cons.comp hscan
    (list_cons.comp hwrap (list_cons.comp (const (rowLetter maskRow))
      (list_cons.comp (const (rowLetter restoreRow)) (list_cons.comp hgrow
        (list_cons.comp hrestart (const ((List.range (k - 7)).map (bridgeLetter (k - 7)))))))))))
    |>.of_eq fun x => rfl

/-- The compiled seven-row instance is a computable function of `(M, d)`. -/
theorem computable_compile_rows (k : ℕ) :
    Computable fun x : ℕ × ℕ => compile (rows x.1 x.2) k :=
  (primrec_compile_rows k).to_comp

end Collatz.CtFiniteOrbits
