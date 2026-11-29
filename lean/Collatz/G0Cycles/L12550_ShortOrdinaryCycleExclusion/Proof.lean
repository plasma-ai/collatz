/-
Collatz/G0Cycles/L12550_ShortOrdinaryCycleExclusion/Proof.lean -- proof of
claim L12550.

Wiki claim: wiki/theory/g0_cycles/L12550_short_ordinary_cycle_exclusion (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Exact cyclic product (`cycle_step`, `cycle_prod_shift`, `cycle_prod`):
  with `e_i = v2 (3 x_i + 1)` and `A = sum e_i`,
  `prod (3 x_i + 1) = 2^A prod x_i`.
* The logarithmic inequality, in exponentiated form (`real_ineq`,
  `cycle_ineq`): `P/q <= (1 + 1/(3m))^K < exp (K/(3m))` and
  `exp ((P - q)/P) < P/q` give `3 m (2^A - 3^K) < K 2^A` with
  `3^K < 2^A`, `m = min_i x_i`.
* Monotonicity in `A` and the finite period certificate (`kOK`, `kcheck`,
  `cycle_min_bound`): reducing `A` to the bit length `a` of `3^K`, the
  exact integer test `K 2^a <= 3 * 4687853 * (2^a - 3^K)` for
  `K = 1, ..., 8191` (kernel evaluation) forces `m <= 4687852`.
* The landing certificate (`lands`, `allIn`, `landBlock*`, `landing_all`,
  `lands_spec`): every odd `n = 2 i + 3 < 4687852` reaches a smaller odd
  integer under the actual `syracuse` map, by kernel evaluation in blocks.
* Strong induction (`smaller_landing`, `reaches_one`) gives that every
  odd start up to 4687852 reaches 1; a cycle containing such a start
  contains 1 and is the fixed point 1 (`cycle_all_one`,
  `short_cycle_trivial`); `claim` composes the five parts.
-/
import Collatz.G0Cycles.L12550_ShortOrdinaryCycleExclusion.Statement
import Mathlib.Analysis.SpecialFunctions.Exponential
import Mathlib.Data.Nat.Log
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace Collatz.L12550

/-! Kernel-checked landing test -/

/-- One-start landing test: follow the odd-to-odd map from `x` for at most `f` steps,
true iff some iterate drops below `n`. The odd part of `y = 3x+1` is computed as
`z = y / g` with `g = gcd(y, 2^64)` and verified by the guard `z` odd, `z * g = y`. -/
def lands (n f : ℕ) : ℕ → Bool :=
  Nat.rec (motive := fun _ => ℕ → Bool) (fun _ => false)
    (fun _ ih x =>
      (fun y => (fun g => (fun z =>
        bif Nat.beq (Nat.mod z 2) 1 && Nat.beq (Nat.mul z g) y then
          (bif Nat.blt z n then true else ih z) else false) (Nat.div y g))
        (Nat.gcd y 18446744073709551616)) (Nat.add (Nat.mul 3 x) 1)) f

theorem syracuse_eq_of_guard {x z : ℕ} (hz : z % 2 = 1)
    (h : z * Nat.gcd (3 * x + 1) 18446744073709551616 = 3 * x + 1) : syracuse x = z := by
  have hd : Nat.gcd (3 * x + 1) 18446744073709551616 ∣ 2 ^ 64 :=
    Nat.gcd_dvd_right _ _
  obtain ⟨j, -, hj⟩ := (Nat.dvd_prime_pow Nat.prime_two).mp hd
  rw [hj] at h
  unfold syracuse
  rw [← h, mul_comm]
  exact oddPart_two_pow_mul (Nat.odd_iff.mpr hz)

theorem lands_spec (n : ℕ) : ∀ f x, lands n f x = true → ∃ j, 0 < j ∧ syracuse^[j] x < n
  | 0, x, h => by
    have : lands n 0 x = false := rfl
    rw [this] at h; exact absurd h (by decide)
  | f + 1, x, h => by
    have h' : (bif Nat.beq (Nat.mod (Nat.div (3 * x + 1) (Nat.gcd (3 * x + 1) 18446744073709551616)) 2) 1 &&
        Nat.beq (Nat.mul (Nat.div (3 * x + 1) (Nat.gcd (3 * x + 1) 18446744073709551616))
          (Nat.gcd (3 * x + 1) 18446744073709551616)) (3 * x + 1) then
          (bif Nat.blt (Nat.div (3 * x + 1) (Nat.gcd (3 * x + 1) 18446744073709551616)) n then true
            else lands n f (Nat.div (3 * x + 1) (Nat.gcd (3 * x + 1) 18446744073709551616)))
        else false) = true := h
    generalize Nat.div (3 * x + 1) (Nat.gcd (3 * x + 1) 18446744073709551616) = z at h'
    by_cases hg : (Nat.beq (Nat.mod z 2) 1 &&
        Nat.beq (Nat.mul z (Nat.gcd (3 * x + 1) 18446744073709551616)) (3 * x + 1)) = true
    · rw [hg] at h'
      simp only [Bool.and_eq_true, Nat.beq_eq] at hg
      have hsy : syracuse x = z := syracuse_eq_of_guard hg.1 hg.2
      by_cases hl : Nat.blt z n = true
      · refine ⟨1, one_pos, ?_⟩
        simp only [Function.iterate_one, hsy]
        exact Nat.blt_eq.mp hl
      · rw [Bool.not_eq_true] at hl
        simp only [Bool.cond_true, hl, Bool.cond_false] at h'
        obtain ⟨j, hj, hjn⟩ := lands_spec n f z h'
        refine ⟨j + 1, Nat.succ_pos _, ?_⟩
        rw [Function.iterate_succ_apply, hsy]
        exact hjn
    · rw [Bool.not_eq_true] at hg
      rw [hg] at h'
      simp at h'

/-! Range checker -/

/-- Balanced-tree conjunction of `p` over `[lo, lo + cnt)`; fuel bounds the tree depth. -/
def allIn (p : ℕ → Bool) (fuel : ℕ) : ℕ → ℕ → Bool :=
  Nat.rec (motive := fun _ => ℕ → ℕ → Bool) (fun _ _ => false)
    (fun _ ih lo cnt =>
      bif Nat.beq cnt 0 then true
      else bif Nat.beq cnt 1 then p lo
      else (ih lo (Nat.div cnt 2) &&
        ih (Nat.add lo (Nat.div cnt 2)) (Nat.sub cnt (Nat.div cnt 2)))) fuel

theorem allIn_spec (p : ℕ → Bool) :
    ∀ fuel lo cnt, allIn p fuel lo cnt = true → ∀ i, lo ≤ i → i < lo + cnt → p i = true
  | 0, lo, cnt, h, i, _, _ => by
    have : allIn p 0 lo cnt = false := rfl
    rw [this] at h; exact absurd h (by decide)
  | f + 1, lo, cnt, h, i, hlo, hhi => by
    have h' : (bif Nat.beq cnt 0 then true
      else bif Nat.beq cnt 1 then p lo
      else (allIn p f lo (Nat.div cnt 2) &&
        allIn p f (Nat.add lo (Nat.div cnt 2)) (Nat.sub cnt (Nat.div cnt 2)))) = true := h
    by_cases h0 : cnt = 0
    · omega
    by_cases h1 : cnt = 1
    · subst h1
      have : i = lo := by omega
      subst this
      simpa using h'
    · have e0 : Nat.beq cnt 0 = false := by
        rw [Bool.eq_false_iff]; intro hh; exact h0 (Nat.eq_of_beq_eq_true hh)
      have e1 : Nat.beq cnt 1 = false := by
        rw [Bool.eq_false_iff]; intro hh; exact h1 (Nat.eq_of_beq_eq_true hh)
      rw [e0, e1] at h'
      simp only [Bool.cond_false, Bool.and_eq_true] at h'
      simp only [Nat.add_eq, Nat.sub_eq] at h'
      by_cases hi : i < lo + cnt / 2
      · exact allIn_spec p f lo (cnt / 2) h'.1 i hlo hi
      · exact allIn_spec p f (lo + cnt / 2) (cnt - cnt / 2) h'.2 i (by omega) (by omega)

/-! The landing certificate -/

/-- The landing test at the odd start `2 i + 3`. -/
def landsAt (i : ℕ) : Bool :=
  lands (Nat.add (Nat.mul 2 i) 3) 400 (Nat.add (Nat.mul 2 i) 3)

/- The odd starts `2 i + 3`, `i < 2343925` (odd `n` from 3 through 4687851), in blocks of
25000 `i`, each checked by kernel evaluation. -/

theorem landBlock0 : allIn landsAt 16 0 25000 = true := by decide +kernel

theorem landBlock1 : allIn landsAt 16 25000 25000 = true := by decide +kernel

theorem landBlock2 : allIn landsAt 16 50000 25000 = true := by decide +kernel

theorem landBlock3 : allIn landsAt 16 75000 25000 = true := by decide +kernel

theorem landBlock4 : allIn landsAt 16 100000 25000 = true := by decide +kernel

theorem landBlock5 : allIn landsAt 16 125000 25000 = true := by decide +kernel

theorem landBlock6 : allIn landsAt 16 150000 25000 = true := by decide +kernel

theorem landBlock7 : allIn landsAt 16 175000 25000 = true := by decide +kernel

theorem landBlock8 : allIn landsAt 16 200000 25000 = true := by decide +kernel

theorem landBlock9 : allIn landsAt 16 225000 25000 = true := by decide +kernel

theorem landBlock10 : allIn landsAt 16 250000 25000 = true := by decide +kernel

theorem landBlock11 : allIn landsAt 16 275000 25000 = true := by decide +kernel

theorem landBlock12 : allIn landsAt 16 300000 25000 = true := by decide +kernel

theorem landBlock13 : allIn landsAt 16 325000 25000 = true := by decide +kernel

theorem landBlock14 : allIn landsAt 16 350000 25000 = true := by decide +kernel

theorem landBlock15 : allIn landsAt 16 375000 25000 = true := by decide +kernel

theorem landBlock16 : allIn landsAt 16 400000 25000 = true := by decide +kernel

theorem landBlock17 : allIn landsAt 16 425000 25000 = true := by decide +kernel

theorem landBlock18 : allIn landsAt 16 450000 25000 = true := by decide +kernel

theorem landBlock19 : allIn landsAt 16 475000 25000 = true := by decide +kernel

theorem landBlock20 : allIn landsAt 16 500000 25000 = true := by decide +kernel

theorem landBlock21 : allIn landsAt 16 525000 25000 = true := by decide +kernel

theorem landBlock22 : allIn landsAt 16 550000 25000 = true := by decide +kernel

theorem landBlock23 : allIn landsAt 16 575000 25000 = true := by decide +kernel

theorem landBlock24 : allIn landsAt 16 600000 25000 = true := by decide +kernel

theorem landBlock25 : allIn landsAt 16 625000 25000 = true := by decide +kernel

theorem landBlock26 : allIn landsAt 16 650000 25000 = true := by decide +kernel

theorem landBlock27 : allIn landsAt 16 675000 25000 = true := by decide +kernel

theorem landBlock28 : allIn landsAt 16 700000 25000 = true := by decide +kernel

theorem landBlock29 : allIn landsAt 16 725000 25000 = true := by decide +kernel

theorem landBlock30 : allIn landsAt 16 750000 25000 = true := by decide +kernel

theorem landBlock31 : allIn landsAt 16 775000 25000 = true := by decide +kernel

theorem landBlock32 : allIn landsAt 16 800000 25000 = true := by decide +kernel

theorem landBlock33 : allIn landsAt 16 825000 25000 = true := by decide +kernel

theorem landBlock34 : allIn landsAt 16 850000 25000 = true := by decide +kernel

theorem landBlock35 : allIn landsAt 16 875000 25000 = true := by decide +kernel

theorem landBlock36 : allIn landsAt 16 900000 25000 = true := by decide +kernel

theorem landBlock37 : allIn landsAt 16 925000 25000 = true := by decide +kernel

theorem landBlock38 : allIn landsAt 16 950000 25000 = true := by decide +kernel

theorem landBlock39 : allIn landsAt 16 975000 25000 = true := by decide +kernel

theorem landBlock40 : allIn landsAt 16 1000000 25000 = true := by decide +kernel

theorem landBlock41 : allIn landsAt 16 1025000 25000 = true := by decide +kernel

theorem landBlock42 : allIn landsAt 16 1050000 25000 = true := by decide +kernel

theorem landBlock43 : allIn landsAt 16 1075000 25000 = true := by decide +kernel

theorem landBlock44 : allIn landsAt 16 1100000 25000 = true := by decide +kernel

theorem landBlock45 : allIn landsAt 16 1125000 25000 = true := by decide +kernel

theorem landBlock46 : allIn landsAt 16 1150000 25000 = true := by decide +kernel

theorem landBlock47 : allIn landsAt 16 1175000 25000 = true := by decide +kernel

theorem landBlock48 : allIn landsAt 16 1200000 25000 = true := by decide +kernel

theorem landBlock49 : allIn landsAt 16 1225000 25000 = true := by decide +kernel

theorem landBlock50 : allIn landsAt 16 1250000 25000 = true := by decide +kernel

theorem landBlock51 : allIn landsAt 16 1275000 25000 = true := by decide +kernel

theorem landBlock52 : allIn landsAt 16 1300000 25000 = true := by decide +kernel

theorem landBlock53 : allIn landsAt 16 1325000 25000 = true := by decide +kernel

theorem landBlock54 : allIn landsAt 16 1350000 25000 = true := by decide +kernel

theorem landBlock55 : allIn landsAt 16 1375000 25000 = true := by decide +kernel

theorem landBlock56 : allIn landsAt 16 1400000 25000 = true := by decide +kernel

theorem landBlock57 : allIn landsAt 16 1425000 25000 = true := by decide +kernel

theorem landBlock58 : allIn landsAt 16 1450000 25000 = true := by decide +kernel

theorem landBlock59 : allIn landsAt 16 1475000 25000 = true := by decide +kernel

theorem landBlock60 : allIn landsAt 16 1500000 25000 = true := by decide +kernel

theorem landBlock61 : allIn landsAt 16 1525000 25000 = true := by decide +kernel

theorem landBlock62 : allIn landsAt 16 1550000 25000 = true := by decide +kernel

theorem landBlock63 : allIn landsAt 16 1575000 25000 = true := by decide +kernel

theorem landBlock64 : allIn landsAt 16 1600000 25000 = true := by decide +kernel

theorem landBlock65 : allIn landsAt 16 1625000 25000 = true := by decide +kernel

theorem landBlock66 : allIn landsAt 16 1650000 25000 = true := by decide +kernel

theorem landBlock67 : allIn landsAt 16 1675000 25000 = true := by decide +kernel

theorem landBlock68 : allIn landsAt 16 1700000 25000 = true := by decide +kernel

theorem landBlock69 : allIn landsAt 16 1725000 25000 = true := by decide +kernel

theorem landBlock70 : allIn landsAt 16 1750000 25000 = true := by decide +kernel

theorem landBlock71 : allIn landsAt 16 1775000 25000 = true := by decide +kernel

theorem landBlock72 : allIn landsAt 16 1800000 25000 = true := by decide +kernel

theorem landBlock73 : allIn landsAt 16 1825000 25000 = true := by decide +kernel

theorem landBlock74 : allIn landsAt 16 1850000 25000 = true := by decide +kernel

theorem landBlock75 : allIn landsAt 16 1875000 25000 = true := by decide +kernel

theorem landBlock76 : allIn landsAt 16 1900000 25000 = true := by decide +kernel

theorem landBlock77 : allIn landsAt 16 1925000 25000 = true := by decide +kernel

theorem landBlock78 : allIn landsAt 16 1950000 25000 = true := by decide +kernel

theorem landBlock79 : allIn landsAt 16 1975000 25000 = true := by decide +kernel

theorem landBlock80 : allIn landsAt 16 2000000 25000 = true := by decide +kernel

theorem landBlock81 : allIn landsAt 16 2025000 25000 = true := by decide +kernel

theorem landBlock82 : allIn landsAt 16 2050000 25000 = true := by decide +kernel

theorem landBlock83 : allIn landsAt 16 2075000 25000 = true := by decide +kernel

theorem landBlock84 : allIn landsAt 16 2100000 25000 = true := by decide +kernel

theorem landBlock85 : allIn landsAt 16 2125000 25000 = true := by decide +kernel

theorem landBlock86 : allIn landsAt 16 2150000 25000 = true := by decide +kernel

theorem landBlock87 : allIn landsAt 16 2175000 25000 = true := by decide +kernel

theorem landBlock88 : allIn landsAt 16 2200000 25000 = true := by decide +kernel

theorem landBlock89 : allIn landsAt 16 2225000 25000 = true := by decide +kernel

theorem landBlock90 : allIn landsAt 16 2250000 25000 = true := by decide +kernel

theorem landBlock91 : allIn landsAt 16 2275000 25000 = true := by decide +kernel

theorem landBlock92 : allIn landsAt 16 2300000 25000 = true := by decide +kernel

theorem landBlock93 : allIn landsAt 16 2325000 18925 = true := by decide +kernel

/-- The kernel certificate: every odd `n = 2i + 3` below the bound lands below itself. -/
theorem landing_all : ∀ i, i < 2343925 → lands (2 * i + 3) 400 (2 * i + 3) = true := by
  intro i hi
  show landsAt i = true
  rcases Nat.lt_or_ge i 25000 with h0 | h0
  · exact allIn_spec landsAt 16 0 25000 landBlock0 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 50000 with h1 | h1
  · exact allIn_spec landsAt 16 25000 25000 landBlock1 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 75000 with h2 | h2
  · exact allIn_spec landsAt 16 50000 25000 landBlock2 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 100000 with h3 | h3
  · exact allIn_spec landsAt 16 75000 25000 landBlock3 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 125000 with h4 | h4
  · exact allIn_spec landsAt 16 100000 25000 landBlock4 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 150000 with h5 | h5
  · exact allIn_spec landsAt 16 125000 25000 landBlock5 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 175000 with h6 | h6
  · exact allIn_spec landsAt 16 150000 25000 landBlock6 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 200000 with h7 | h7
  · exact allIn_spec landsAt 16 175000 25000 landBlock7 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 225000 with h8 | h8
  · exact allIn_spec landsAt 16 200000 25000 landBlock8 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 250000 with h9 | h9
  · exact allIn_spec landsAt 16 225000 25000 landBlock9 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 275000 with h10 | h10
  · exact allIn_spec landsAt 16 250000 25000 landBlock10 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 300000 with h11 | h11
  · exact allIn_spec landsAt 16 275000 25000 landBlock11 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 325000 with h12 | h12
  · exact allIn_spec landsAt 16 300000 25000 landBlock12 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 350000 with h13 | h13
  · exact allIn_spec landsAt 16 325000 25000 landBlock13 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 375000 with h14 | h14
  · exact allIn_spec landsAt 16 350000 25000 landBlock14 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 400000 with h15 | h15
  · exact allIn_spec landsAt 16 375000 25000 landBlock15 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 425000 with h16 | h16
  · exact allIn_spec landsAt 16 400000 25000 landBlock16 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 450000 with h17 | h17
  · exact allIn_spec landsAt 16 425000 25000 landBlock17 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 475000 with h18 | h18
  · exact allIn_spec landsAt 16 450000 25000 landBlock18 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 500000 with h19 | h19
  · exact allIn_spec landsAt 16 475000 25000 landBlock19 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 525000 with h20 | h20
  · exact allIn_spec landsAt 16 500000 25000 landBlock20 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 550000 with h21 | h21
  · exact allIn_spec landsAt 16 525000 25000 landBlock21 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 575000 with h22 | h22
  · exact allIn_spec landsAt 16 550000 25000 landBlock22 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 600000 with h23 | h23
  · exact allIn_spec landsAt 16 575000 25000 landBlock23 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 625000 with h24 | h24
  · exact allIn_spec landsAt 16 600000 25000 landBlock24 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 650000 with h25 | h25
  · exact allIn_spec landsAt 16 625000 25000 landBlock25 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 675000 with h26 | h26
  · exact allIn_spec landsAt 16 650000 25000 landBlock26 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 700000 with h27 | h27
  · exact allIn_spec landsAt 16 675000 25000 landBlock27 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 725000 with h28 | h28
  · exact allIn_spec landsAt 16 700000 25000 landBlock28 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 750000 with h29 | h29
  · exact allIn_spec landsAt 16 725000 25000 landBlock29 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 775000 with h30 | h30
  · exact allIn_spec landsAt 16 750000 25000 landBlock30 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 800000 with h31 | h31
  · exact allIn_spec landsAt 16 775000 25000 landBlock31 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 825000 with h32 | h32
  · exact allIn_spec landsAt 16 800000 25000 landBlock32 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 850000 with h33 | h33
  · exact allIn_spec landsAt 16 825000 25000 landBlock33 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 875000 with h34 | h34
  · exact allIn_spec landsAt 16 850000 25000 landBlock34 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 900000 with h35 | h35
  · exact allIn_spec landsAt 16 875000 25000 landBlock35 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 925000 with h36 | h36
  · exact allIn_spec landsAt 16 900000 25000 landBlock36 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 950000 with h37 | h37
  · exact allIn_spec landsAt 16 925000 25000 landBlock37 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 975000 with h38 | h38
  · exact allIn_spec landsAt 16 950000 25000 landBlock38 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 1000000 with h39 | h39
  · exact allIn_spec landsAt 16 975000 25000 landBlock39 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 1025000 with h40 | h40
  · exact allIn_spec landsAt 16 1000000 25000 landBlock40 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 1050000 with h41 | h41
  · exact allIn_spec landsAt 16 1025000 25000 landBlock41 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 1075000 with h42 | h42
  · exact allIn_spec landsAt 16 1050000 25000 landBlock42 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 1100000 with h43 | h43
  · exact allIn_spec landsAt 16 1075000 25000 landBlock43 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 1125000 with h44 | h44
  · exact allIn_spec landsAt 16 1100000 25000 landBlock44 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 1150000 with h45 | h45
  · exact allIn_spec landsAt 16 1125000 25000 landBlock45 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 1175000 with h46 | h46
  · exact allIn_spec landsAt 16 1150000 25000 landBlock46 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 1200000 with h47 | h47
  · exact allIn_spec landsAt 16 1175000 25000 landBlock47 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 1225000 with h48 | h48
  · exact allIn_spec landsAt 16 1200000 25000 landBlock48 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 1250000 with h49 | h49
  · exact allIn_spec landsAt 16 1225000 25000 landBlock49 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 1275000 with h50 | h50
  · exact allIn_spec landsAt 16 1250000 25000 landBlock50 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 1300000 with h51 | h51
  · exact allIn_spec landsAt 16 1275000 25000 landBlock51 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 1325000 with h52 | h52
  · exact allIn_spec landsAt 16 1300000 25000 landBlock52 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 1350000 with h53 | h53
  · exact allIn_spec landsAt 16 1325000 25000 landBlock53 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 1375000 with h54 | h54
  · exact allIn_spec landsAt 16 1350000 25000 landBlock54 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 1400000 with h55 | h55
  · exact allIn_spec landsAt 16 1375000 25000 landBlock55 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 1425000 with h56 | h56
  · exact allIn_spec landsAt 16 1400000 25000 landBlock56 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 1450000 with h57 | h57
  · exact allIn_spec landsAt 16 1425000 25000 landBlock57 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 1475000 with h58 | h58
  · exact allIn_spec landsAt 16 1450000 25000 landBlock58 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 1500000 with h59 | h59
  · exact allIn_spec landsAt 16 1475000 25000 landBlock59 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 1525000 with h60 | h60
  · exact allIn_spec landsAt 16 1500000 25000 landBlock60 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 1550000 with h61 | h61
  · exact allIn_spec landsAt 16 1525000 25000 landBlock61 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 1575000 with h62 | h62
  · exact allIn_spec landsAt 16 1550000 25000 landBlock62 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 1600000 with h63 | h63
  · exact allIn_spec landsAt 16 1575000 25000 landBlock63 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 1625000 with h64 | h64
  · exact allIn_spec landsAt 16 1600000 25000 landBlock64 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 1650000 with h65 | h65
  · exact allIn_spec landsAt 16 1625000 25000 landBlock65 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 1675000 with h66 | h66
  · exact allIn_spec landsAt 16 1650000 25000 landBlock66 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 1700000 with h67 | h67
  · exact allIn_spec landsAt 16 1675000 25000 landBlock67 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 1725000 with h68 | h68
  · exact allIn_spec landsAt 16 1700000 25000 landBlock68 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 1750000 with h69 | h69
  · exact allIn_spec landsAt 16 1725000 25000 landBlock69 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 1775000 with h70 | h70
  · exact allIn_spec landsAt 16 1750000 25000 landBlock70 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 1800000 with h71 | h71
  · exact allIn_spec landsAt 16 1775000 25000 landBlock71 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 1825000 with h72 | h72
  · exact allIn_spec landsAt 16 1800000 25000 landBlock72 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 1850000 with h73 | h73
  · exact allIn_spec landsAt 16 1825000 25000 landBlock73 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 1875000 with h74 | h74
  · exact allIn_spec landsAt 16 1850000 25000 landBlock74 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 1900000 with h75 | h75
  · exact allIn_spec landsAt 16 1875000 25000 landBlock75 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 1925000 with h76 | h76
  · exact allIn_spec landsAt 16 1900000 25000 landBlock76 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 1950000 with h77 | h77
  · exact allIn_spec landsAt 16 1925000 25000 landBlock77 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 1975000 with h78 | h78
  · exact allIn_spec landsAt 16 1950000 25000 landBlock78 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 2000000 with h79 | h79
  · exact allIn_spec landsAt 16 1975000 25000 landBlock79 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 2025000 with h80 | h80
  · exact allIn_spec landsAt 16 2000000 25000 landBlock80 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 2050000 with h81 | h81
  · exact allIn_spec landsAt 16 2025000 25000 landBlock81 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 2075000 with h82 | h82
  · exact allIn_spec landsAt 16 2050000 25000 landBlock82 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 2100000 with h83 | h83
  · exact allIn_spec landsAt 16 2075000 25000 landBlock83 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 2125000 with h84 | h84
  · exact allIn_spec landsAt 16 2100000 25000 landBlock84 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 2150000 with h85 | h85
  · exact allIn_spec landsAt 16 2125000 25000 landBlock85 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 2175000 with h86 | h86
  · exact allIn_spec landsAt 16 2150000 25000 landBlock86 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 2200000 with h87 | h87
  · exact allIn_spec landsAt 16 2175000 25000 landBlock87 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 2225000 with h88 | h88
  · exact allIn_spec landsAt 16 2200000 25000 landBlock88 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 2250000 with h89 | h89
  · exact allIn_spec landsAt 16 2225000 25000 landBlock89 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 2275000 with h90 | h90
  · exact allIn_spec landsAt 16 2250000 25000 landBlock90 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 2300000 with h91 | h91
  · exact allIn_spec landsAt 16 2275000 25000 landBlock91 i (by omega) (by omega)
  rcases Nat.lt_or_ge i 2325000 with h92 | h92
  · exact allIn_spec landsAt 16 2300000 25000 landBlock92 i (by omega) (by omega)
  exact allIn_spec landsAt 16 2325000 18925 landBlock93 i (by omega) (by omega)

/-! The finite landing certificate and strong induction -/

theorem odd_syracuse (x : ℕ) : Odd (syracuse x) := by
  obtain ⟨k, m, hm, h⟩ := Nat.exists_eq_two_pow_mul_odd (n := 3 * x + 1) (by omega)
  unfold syracuse
  rw [h, oddPart_two_pow_mul hm]
  exact hm

theorem odd_iterate (x j : ℕ) : Odd (syracuse^[j + 1] x) := by
  rw [Function.iterate_succ_apply']
  exact odd_syracuse _

theorem syracuse_one : syracuse 1 = 1 := by
  have := oddPart_two_pow_mul (k := 2) (w := 1) odd_one
  simpa [syracuse] using this

theorem smaller_landing (n : ℕ) (hn : Odd n) (h3 : 3 ≤ n) (hb : n ≤ 4687852) :
    ∃ j : ℕ, Odd (syracuse^[j] n) ∧ syracuse^[j] n < n := by
  obtain ⟨c, hc⟩ := hn
  have := landing_all (c - 1) (by omega)
  have hn' : 2 * (c - 1) + 3 = n := by omega
  rw [hn'] at this
  obtain ⟨j, hj, hjn⟩ := lands_spec n 400 n this
  obtain ⟨j', rfl⟩ := Nat.exists_eq_succ_of_ne_zero hj.ne'
  exact ⟨_, odd_iterate n j', hjn⟩

theorem reaches_one (n : ℕ) (hn : Odd n) (hb : n ≤ 4687852) : ReachesOne syracuse n := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    by_cases h1 : n = 1
    · exact ⟨0, by simp [h1]⟩
    · have h3 : 3 ≤ n := by obtain ⟨c, hc⟩ := hn; omega
      obtain ⟨j, hjo, hjn⟩ := smaller_landing n hn h3 hb
      obtain ⟨k, hk⟩ := ih _ hjn hjo (by omega)
      exact ⟨k + j, by rw [Function.iterate_add_apply]; exact hk⟩

/-! The real inequality `Lambda = A ln 2 - K ln 3 < K / (3 m)`, `Lambda > D / 2^A` -/

theorem real_ineq (K : ℕ) (hK : 1 ≤ K) (u P q : ℝ) (hu : 0 < u) (hq : 0 < q) (hqP : q < P)
    (hle : P ≤ q * (1 + 1 / u) ^ K) : u * (P - q) < K * P := by
  have hP : 0 < P := hq.trans hqP
  -- upper: (1 + 1/u)^K < exp (K / u)
  have h1 : (1 + 1 / u) ^ K < Real.exp (K / u) := by
    have hpos : (0 : ℝ) < 1 / u := by positivity
    have h2 : 1 / u + 1 < Real.exp (1 / u) := Real.add_one_lt_exp hpos.ne'
    have h3 : (1 + 1 / u) ^ K < Real.exp (1 / u) ^ K :=
      pow_lt_pow_left₀ (by linarith) (by positivity) (by omega)
    have h4 : Real.exp (K / u) = Real.exp (1 / u) ^ K := by
      rw [← Real.exp_nat_mul]; congr 1; ring
    rw [h4]; exact h3
  -- lower: exp ((P - q) / P) < P / q
  have h5 : Real.exp ((P - q) / P) < P / q := by
    have hne : (q - P) / P ≠ 0 := by
      apply div_ne_zero <;> [linarith; exact hP.ne']
    have h6 : (q - P) / P + 1 < Real.exp ((q - P) / P) := Real.add_one_lt_exp hne
    have h7 : (q - P) / P + 1 = q / P := by field_simp; ring
    have h8 : Real.exp ((P - q) / P) * Real.exp ((q - P) / P) = 1 := by
      rw [← Real.exp_add]; ring_nf; simp
    rw [h7] at h6
    rw [lt_div_iff₀ hq]
    have h9 : 0 < Real.exp ((P - q) / P) := Real.exp_pos _
    calc Real.exp ((P - q) / P) * q = Real.exp ((P - q) / P) * (q / P) * P := by field_simp
      _ < Real.exp ((P - q) / P) * Real.exp ((q - P) / P) * P := by gcongr
      _ = P := by rw [h8]; ring
  have h10 : P / q ≤ (1 + 1 / u) ^ K := by rw [div_le_iff₀ hq]; linarith
  have h11 : (P - q) / P < K / u := Real.exp_lt_exp.mp ((h5.trans_le h10).trans h1)
  rw [div_lt_div_iff₀ hP hu] at h11
  linarith

/-! The exact cyclic product -/

theorem cycle_step {K : ℕ} {x : ℕ → ℕ} (h : IsOrdinaryCycle K x) (i : ℕ) :
    x (i + 1) * 2 ^ padicValNat 2 (3 * x i + 1) = 3 * x i + 1 := by
  have h1 := two_pow_padicValNat_mul_oddPart (3 * x i + 1)
  have h2 : oddPart (3 * x i + 1) = x (i + 1) := by rw [← h.2.2.1 i]; rfl
  rw [h2] at h1
  rw [mul_comm]; exact h1

theorem cycle_pos {K : ℕ} {x : ℕ → ℕ} (h : IsOrdinaryCycle K x) (i : ℕ) : 0 < x i := by
  obtain ⟨c, hc⟩ := h.2.1 i; omega

theorem cycle_prod_shift {K : ℕ} {x : ℕ → ℕ} (h : IsOrdinaryCycle K x) :
    ∏ i ∈ Finset.range K, x (i + 1) = ∏ i ∈ Finset.range K, x i := by
  have h1 := Finset.prod_range_succ' x K
  have h2 := Finset.prod_range_succ x K
  have h3 : x K = x 0 := by simpa using h.2.2.2 0
  rw [h3] at h2
  exact Nat.eq_of_mul_eq_mul_right (cycle_pos h 0) (h1.symm.trans h2)

theorem cycle_prod {K : ℕ} {x : ℕ → ℕ} (h : IsOrdinaryCycle K x) :
    ∏ i ∈ Finset.range K, (3 * x i + 1) =
      (∏ i ∈ Finset.range K, x i) *
        2 ^ ∑ i ∈ Finset.range K, padicValNat 2 (3 * x i + 1) := by
  calc ∏ i ∈ Finset.range K, (3 * x i + 1)
      = ∏ i ∈ Finset.range K, (x (i + 1) * 2 ^ padicValNat 2 (3 * x i + 1)) :=
        Finset.prod_congr rfl fun i _ => (cycle_step h i).symm
    _ = (∏ i ∈ Finset.range K, x (i + 1)) *
          ∏ i ∈ Finset.range K, 2 ^ padicValNat 2 (3 * x i + 1) := Finset.prod_mul_distrib
    _ = _ := by rw [cycle_prod_shift h, Finset.prod_pow_eq_pow_sum]

/-- The integer form of `m < K 2^A / (3 (2^A - 3^K))` with `3^K < 2^A`. -/
theorem cycle_ineq {K : ℕ} {x : ℕ → ℕ} (h : IsOrdinaryCycle K x) (m : ℕ) (hm0 : 0 < m)
    (hm : ∀ i, i < K → m ≤ x i) :
    ∃ A : ℕ, 3 ^ K < 2 ^ A ∧ 3 * m * (2 ^ A - 3 ^ K) < K * 2 ^ A := by
  have hK : 1 ≤ K := h.1
  refine ⟨∑ i ∈ Finset.range K, padicValNat 2 (3 * x i + 1), ?_⟩
  set A := ∑ i ∈ Finset.range K, padicValNat 2 (3 * x i + 1) with hA
  have hprod := cycle_prod h
  have hxpos : ∀ i, 0 < x i := cycle_pos h
  have hPi : (0 : ℝ) < ∏ i ∈ Finset.range K, (x i : ℝ) :=
    Finset.prod_pos fun i _ => by exact_mod_cast hxpos i
  have hprodR : (∏ i ∈ Finset.range K, (3 * (x i : ℝ) + 1)) =
      (∏ i ∈ Finset.range K, (x i : ℝ)) * 2 ^ A := by exact_mod_cast hprod
  have h3 : (∏ i ∈ Finset.range K, (3 * (x i : ℝ))) =
      3 ^ K * ∏ i ∈ Finset.range K, (x i : ℝ) := by
    rw [Finset.prod_mul_distrib]; simp
  have hnonempty : (Finset.range K).Nonempty := ⟨0, Finset.mem_range.mpr hK⟩
  -- strict lower bound
  have hlt : (∏ i ∈ Finset.range K, (3 * (x i : ℝ))) < ∏ i ∈ Finset.range K, (3 * (x i : ℝ) + 1) :=
    Finset.prod_lt_prod_of_nonempty₀ (fun i _ => by have := hxpos i; positivity)
      (fun i _ => by linarith) hnonempty
  have hqP : (3 : ℝ) ^ K < 2 ^ A := by
    rw [h3, hprodR] at hlt
    nlinarith
  have hmR : (0 : ℝ) < m := by exact_mod_cast hm0
  -- upper bound
  have hle : (2 : ℝ) ^ A ≤ 3 ^ K * (1 + 1 / (3 * (m : ℝ))) ^ K := by
    have hterm : ∀ i ∈ Finset.range K,
        (3 * (x i : ℝ) + 1) ≤ 3 * (x i : ℝ) * (1 + 1 / (3 * (m : ℝ))) := by
      intro i hi
      have him : (m : ℝ) ≤ x i := by exact_mod_cast hm i (Finset.mem_range.mp hi)
      have hxi : (0 : ℝ) < x i := by exact_mod_cast hxpos i
      have : (1 : ℝ) ≤ 3 * (x i : ℝ) * (1 / (3 * (m : ℝ))) := by
        rw [mul_one_div, le_div_iff₀ (by positivity)]; nlinarith
      nlinarith
    have hP : (∏ i ∈ Finset.range K, (3 * (x i : ℝ) + 1)) ≤
        ∏ i ∈ Finset.range K, (3 * (x i : ℝ) * (1 + 1 / (3 * (m : ℝ)))) :=
      Finset.prod_le_prod₀ (fun i _ => by have := hxpos i; positivity) hterm
    rw [Finset.prod_mul_distrib, h3, hprodR, Finset.prod_const, Finset.card_range] at hP
    have : (∏ i ∈ Finset.range K, (x i : ℝ)) * 2 ^ A ≤
        (∏ i ∈ Finset.range K, (x i : ℝ)) * (3 ^ K * (1 + 1 / (3 * (m : ℝ))) ^ K) := by
      nlinarith
    exact le_of_mul_le_mul_left this hPi
  have hmain := real_ineq K hK (3 * m) _ _ (by positivity) (by positivity) hqP
    (by rw [mul_comm] at hle ⊢; simpa [mul_comm] using hle)
  have hNat : 3 ^ K < 2 ^ A := by exact_mod_cast hqP
  refine ⟨hNat, ?_⟩
  have : ((3 * m * (2 ^ A - 3 ^ K) : ℕ) : ℝ) < ((K * 2 ^ A : ℕ) : ℝ) := by
    push_cast [Nat.cast_sub hNat.le]
    linarith
  exact_mod_cast this

/-! The finite period certificate -/

/-- `a = floor (K log_2 3) + 1` from a ten-digit rational approximation of `log_2 3`;
the test below verifies that `2^(a-1) <= 3^K < 2^a` exactly. -/
def aOf (K : ℕ) : ℕ :=
  Nat.succ (Nat.div (Nat.mul K 15849625007) 10000000000)

/-- For period `K`, with `c = 2^a` the least power of two above `3^K`, the exact
integer test `K c <= 3 * 4687853 * (c - 3^K)`. -/
def kOK (K : ℕ) : Bool :=
  (fun a q => (fun c => Nat.ble (Nat.pow 2 (Nat.pred a)) q && Nat.blt q c &&
      Nat.ble (Nat.mul K c) (Nat.mul 14063559 (Nat.sub c q))) (Nat.pow 2 a))
    (aOf K) (Nat.pow 3 K)

theorem kcheck : allIn kOK 14 1 8191 = true := by decide +kernel

theorem kOK_spec {K : ℕ} (h1 : 1 ≤ K) (h2 : K ≤ 8191) :
    2 ^ (aOf K - 1) ≤ 3 ^ K ∧ 3 ^ K < 2 ^ aOf K ∧
      K * 2 ^ aOf K ≤ 14063559 * (2 ^ aOf K - 3 ^ K) := by
  have := allIn_spec kOK 14 1 8191 kcheck K h1 (by omega)
  unfold kOK at this
  simp only [Bool.and_eq_true, Nat.ble_eq, Nat.blt_eq] at this
  simpa [Nat.pred_eq_sub_one, and_assoc] using this

theorem cycle_min_bound {K : ℕ} {x : ℕ → ℕ} (h : IsOrdinaryCycle K x) (hK : K ≤ 8191) :
    ∃ i, i < K ∧ x i ≤ 4687852 := by
  have hK1 : 1 ≤ K := h.1
  obtain ⟨i0, hi0, hmin⟩ := Finset.exists_min_image (Finset.range K) x
    ⟨0, Finset.mem_range.mpr hK1⟩
  have hi0K : i0 < K := Finset.mem_range.mp hi0
  refine ⟨i0, hi0K, ?_⟩
  by_contra hcon
  rw [not_le] at hcon
  have hm0 : 0 < x i0 := cycle_pos h i0
  obtain ⟨A, hA, hineq⟩ := cycle_ineq h (x i0) hm0
    (fun i hi => hmin i (Finset.mem_range.mpr hi))
  obtain ⟨hlow, hqc, hk'⟩ := kOK_spec hK1 hK
  set m := x i0
  set q := 3 ^ K with hq
  have hq0 : q ≠ 0 := by positivity
  set a := aOf K with ha
  have haA : a ≤ A := by
    have h1 : a - 1 < A := (Nat.pow_lt_pow_iff_right (by norm_num : 1 < 2)).mp (hlow.trans_lt hA)
    have h2 : 1 ≤ a := Nat.succ_pos _
    omega
  obtain ⟨t, ht⟩ : ∃ t, 2 ^ A = 2 ^ a * t := ⟨2 ^ (A - a), by rw [← pow_add]; congr 1; omega⟩
  have ht1 : 1 ≤ t := by
    rcases Nat.eq_zero_or_pos t with h0 | h0
    · rw [h0] at ht; simp at ht
    · exact h0
  set c := 2 ^ a with hc
  rw [ht] at hineq hA
  have hcz : (q : ℤ) < c := by exact_mod_cast hqc
  have hz1 : 3 * (m : ℤ) * (c * t - q) < K * (c * t) := by
    have := hineq
    have h2 : (q : ℤ) < c * t := by exact_mod_cast hA
    zify [hA.le] at this
    exact this
  have hz2 : (K : ℤ) * c ≤ 14063559 * (c - q) := by
    zify [hqc.le] at hk'
    exact hk'
  have hm : (4687853 : ℤ) ≤ m := by exact_mod_cast hcon
  have hcq : (0 : ℤ) < c - q := by linarith
  have htz : (1 : ℤ) ≤ t := by exact_mod_cast ht1
  have hqpos : (0 : ℤ) < q := by exact_mod_cast Nat.pos_of_ne_zero hq0
  have h3 : (K : ℤ) * c ≤ 3 * m * (c - q) := by nlinarith
  have h4 : (K : ℤ) * c * t ≤ 3 * m * (c - q) * t := by nlinarith
  have hmz : (0 : ℤ) < m := by linarith
  nlinarith

/-! The claim -/

theorem cycle_iterate {K : ℕ} {x : ℕ → ℕ} (h : IsOrdinaryCycle K x) (i k : ℕ) :
    syracuse^[k] (x i) = x (i + k) := by
  induction k with
  | zero => rfl
  | succ k ih => rw [Function.iterate_succ_apply', ih, h.2.2.1, Nat.add_assoc]

theorem cycle_periodic_mul {K : ℕ} {x : ℕ → ℕ} (h : IsOrdinaryCycle K x) (j n : ℕ) :
    x (j + n * K) = x j := by
  induction n with
  | zero => simp
  | succ n ih => rw [Nat.succ_mul, ← Nat.add_assoc, h.2.2.2, ih]

theorem cycle_all_one {K : ℕ} {x : ℕ → ℕ} (h : IsOrdinaryCycle K x) (s : ℕ) (hs : x s = 1) :
    ∀ j, x j = 1 := by
  have hfwd : ∀ d, x (s + d) = 1 := by
    intro d
    induction d with
    | zero => simpa using hs
    | succ d ih => rw [← Nat.add_assoc, ← h.2.2.1, ih, syracuse_one]
  intro j
  have hK : 1 ≤ K := h.1
  have hle : s ≤ j + s * K := by nlinarith
  obtain ⟨d, hd⟩ := Nat.exists_eq_add_of_le hle
  rw [← cycle_periodic_mul h j s, hd]
  exact hfwd d

theorem short_cycle_trivial {K : ℕ} {x : ℕ → ℕ} (h : IsOrdinaryCycle K x) (hK : K ≤ 8191) :
    ∀ j, x j = 1 := by
  obtain ⟨i, _, hi⟩ := cycle_min_bound h hK
  obtain ⟨k, hk⟩ := reaches_one (x i) (h.2.1 i) hi
  rw [cycle_iterate h] at hk
  exact cycle_all_one h _ hk

theorem claim : statement := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro K x h _ hnt
    by_contra hlt
    obtain ⟨i, hi⟩ := hnt
    exact hi (short_cycle_trivial h (by omega) i)
  · intro K x _ hK h
    exact cycle_min_bound h hK
  · exact fun n hn h3 hb => smaller_landing n hn h3 hb
  · exact fun n hn hb => reaches_one n hn hb
  · intro K x _ hK h _ hnt
    obtain ⟨i, hi⟩ := hnt
    exact hi (short_cycle_trivial h hK i)

end Collatz.L12550
