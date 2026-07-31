/-
CONVERGE 89.2 scratch — the scope note for the L683 GT(6) lift.

This seat's own forward work (finding F1 of `tmp/converge/CONVERGENCE.md`).
It proves the CONDITIONAL triviality of the census targets, which is what
actually fixes the scope of the unconditional lift:

  every synchronized-collision-free set of integers that reach 1 has at most
  two elements,

so under the Collatz conjecture `GT6Census` holds with `C = 2`, `r = 1/2`,
`J = 0` at every dyadic scale.

WARNING for any future reader: this REFUTES NOTHING. `GT6Census` is proved
unconditionally elsewhere in this chain, and the `≤ 2` cap below cannot be used
to prove it — the cap is conditional on the elements reaching 1, which is the
open conjecture. What the cap does establish is that the census bound's entire
content lives on sets DISJOINT from the reachers-of-1, i.e. exactly the
hypothetical divergent configurations the reduction applies it to, and that no
finite computation can ever stress it.

Plain `namespace Collatz`, scratch only. No claim-surface name appears here.
-/
import L683QualitativeTarget

namespace Collatz

/-- `1` sits on a 2-cycle: `T(1) = 2`, `T(2) = 1`. -/
theorem cvg892_iterate_two_one : collatzT^[2] 1 = 1 := by
  decide

/-- Hence every even iterate returns to `1`. -/
theorem cvg892_iterate_even_one (m : ℕ) : collatzT^[2 * m] 1 = 1 := by
  induction m with
  | zero => simp
  | succ m ih =>
      have h : 2 * (m + 1) = 2 * m + 2 := by ring
      rw [h, Function.iterate_add_apply, cvg892_iterate_two_one, ih]

/-- **Same stopping-time parity forces a synchronized collision.**  If `a`
reaches `1` at time `ra` and `b` at time `rb`, and `ra ≡ rb (mod 2)`, then the
single time `r = ra + 2 * rb` sends both to `1`. -/
theorem cvg892_synchronouslyCollides_of_parity {a b ra rb : ℕ}
    (ha : collatzT^[ra] a = 1) (hb : collatzT^[rb] b = 1)
    (hpar : ra % 2 = rb % 2) :
    SynchronouslyCollides collatzT a b := by
  refine ⟨ra + 2 * rb, ?_⟩
  obtain ⟨m, hm⟩ : ∃ m, ra + rb = 2 * m := ⟨(ra + rb) / 2, by omega⟩
  have hA : collatzT^[ra + 2 * rb] a = 1 := by
    have hsa : ra + 2 * rb = 2 * rb + ra := by ring
    rw [hsa, Function.iterate_add_apply, ha, cvg892_iterate_even_one]
  have hB : collatzT^[ra + 2 * rb] b = 1 := by
    have hsb : ra + 2 * rb = 2 * m + rb := by omega
    rw [hsb, Function.iterate_add_apply, hb, cvg892_iterate_even_one]
  rw [hA, hB]

/-- **The cap.**  A synchronized-collision-free finite set all of whose members
reach `1` has at most two elements: three members would force two of them to
share a stopping-time parity, and those two collide. -/
theorem cvg892_card_le_two (S : Finset ℕ)
    (hreach : ∀ n ∈ S, ∃ r : ℕ, collatzT^[r] n = 1)
    (hfree : (↑S : Set ℕ).Pairwise
      (fun x y => ¬ SynchronouslyCollides collatzT x y)) :
    S.card ≤ 2 := by
  by_contra hgt
  obtain ⟨a, b, c, ha, hb, hc, hab, hac, hbc⟩ :=
    Finset.two_lt_card_iff.1 (by omega : 2 < S.card)
  obtain ⟨ra, hra⟩ := hreach a ha
  obtain ⟨rb, hrb⟩ := hreach b hb
  obtain ⟨rc, hrc⟩ := hreach c hc
  -- three stopping times, two parities: some pair must agree
  have hpar : ra % 2 = rb % 2 ∨ ra % 2 = rc % 2 ∨ rb % 2 = rc % 2 := by omega
  rcases hpar with h | h | h
  · exact hfree (Finset.mem_coe.2 ha) (Finset.mem_coe.2 hb) hab
      (cvg892_synchronouslyCollides_of_parity hra hrb h)
  · exact hfree (Finset.mem_coe.2 ha) (Finset.mem_coe.2 hc) hac
      (cvg892_synchronouslyCollides_of_parity hra hrc h)
  · exact hfree (Finset.mem_coe.2 hb) (Finset.mem_coe.2 hc) hbc
      (cvg892_synchronouslyCollides_of_parity hrb hrc h)

/-- **The conditional triviality.**  If every positive integer reaches `1` — the
Collatz conjecture — then the qualitative census target holds with the explicit
witness `C = 2`, `r = 1/2`, `J = 0`, at every dyadic scale.

So the unconditional proof of `GT6Census` elsewhere in this chain buys exactly
what this hypothesis would have given away for free, and its content is located
entirely in the configurations the conjecture forbids. -/
theorem cvg892_gt6Census_of_reachesOne
    (hall : ∀ n : ℕ, 1 ≤ n → ∃ r : ℕ, collatzT^[r] n = 1) :
    GT6Census := by
  refine ⟨2, 1 / 2, 0, by norm_num, by norm_num, by norm_num,
    fun S hfree j _ F hF hblock => ?_⟩
  have hreach : ∀ n ∈ F, ∃ r : ℕ, collatzT^[r] n = 1 := by
    intro n hn
    refine hall n ?_
    have hb := (hblock n hn).1
    have : 1 ≤ (2 : ℕ) ^ j := Nat.one_le_two_pow
    omega
  have hfreeF : (↑F : Set ℕ).Pairwise
      (fun x y => ¬ SynchronouslyCollides collatzT x y) :=
    Set.Pairwise.mono hF hfree
  have hcard : F.card ≤ 2 := cvg892_card_le_two F hreach hfreeF
  have hcast : (F.card : ℝ) ≤ 2 := by exact_mod_cast hcard
  have hpow : (2 : ℝ) ^ j * (1 / 2 : ℝ) ^ j = 1 := by
    rw [← mul_pow]
    norm_num
  rw [hpow]
  linarith

#print axioms cvg892_iterate_even_one
#print axioms cvg892_synchronouslyCollides_of_parity
#print axioms cvg892_card_le_two
#print axioms cvg892_gt6Census_of_reachesOne

end Collatz
