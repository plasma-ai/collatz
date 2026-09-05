/-
Collatz/SpinePotential/L142_SyracuseWedgePrice/Proof.lean -- the
proof of claim L142, following the wiki proof page
(collatz/theory/spine_potential/L142_syracuse_wedge_price/_proof.md): (i) by
multiplying the block relations and telescoping (the ℤ-typed form by
the identical ring argument -- the identity uses no ordering), (ii)
and (iii-ceiling) through the shared rate engine `c^p·2^e ≤ d^p` with
the page's per-factor bounds and one strict integer certificate each
(`10^4 < 3^4·2^7` and `16^2 < 3^2·2^5`), (iii-growth) by dropping the
`+b` per factor and comparing `4^p` with `2^e`; the orbit-of-7
witnesses are kernel-checked literals; (iv) by composing the L112
charge inequality (per-episode `d − r ≤ consumed` from the exit
dichotomy, block-disjoint episode sums bounded by the span total)
with the (ii) cap.
-/
import Collatz.SpinePotential.L142_SyracuseWedgePrice.Statement
import Mathlib.NumberTheory.Padics.PadicVal.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset
import Mathlib.Data.Fin.VecNotation

namespace Collatz.L142

/-! ### The two integer certificates ((ii)/(iii)) -/

/-- The (ii) certificate: `10^4 = 10000 < 10368 = 3^4 · 2^7`. -/
theorem cert_wedge : 10 ^ 4 < 3 ^ 4 * 2 ^ 7 := by norm_num

/-- The (iii) ceiling certificate: `16^2 = 256 < 288 = 3^2 · 2^5`. -/
theorem cert_five : 16 ^ 2 < 3 ^ 2 * 2 ^ 5 := by norm_num

/-- Power step of the rate engine: a global rate bound
`c^p · 2^e ≤ d^p` plus a one-integer certificate `d^k < c^k · 2^q`
yield the linear halving bound `e·k < q·p` (raise to the `k`-th
power, compare, cancel `c^{pk}`, compare powers of 2 -- the "between
powers of 2" sentence of the proof page's (ii)). -/
theorem rate_to_linear {c d e k q p : ℕ} (hp : 1 ≤ p)
    (hrate : c ^ p * 2 ^ e ≤ d ^ p) (hcert : d ^ k < c ^ k * 2 ^ q) :
    e * k < q * p := by
  have h1 : (c ^ p * 2 ^ e) ^ k ≤ (d ^ p) ^ k := Nat.pow_le_pow_left hrate k
  have h2 : (d ^ k) ^ p < (c ^ k * 2 ^ q) ^ p :=
    Nat.pow_lt_pow_left hcert (by omega)
  have e1 : (c ^ p * 2 ^ e) ^ k = c ^ (p * k) * 2 ^ (e * k) := by
    rw [mul_pow, ← pow_mul, ← pow_mul]
  have e2 : (d ^ p) ^ k = (d ^ k) ^ p := by
    rw [← pow_mul, ← pow_mul, Nat.mul_comm]
  have e3 : (c ^ k * 2 ^ q) ^ p = c ^ (p * k) * 2 ^ (q * p) := by
    rw [mul_pow, ← pow_mul, ← pow_mul, Nat.mul_comm k p]
  have hchain : c ^ (p * k) * 2 ^ (e * k) < c ^ (p * k) * 2 ^ (q * p) := by
    calc c ^ (p * k) * 2 ^ (e * k) = (c ^ p * 2 ^ e) ^ k := e1.symm
      _ ≤ (d ^ p) ^ k := h1
      _ = (d ^ k) ^ p := e2
      _ < (c ^ k * 2 ^ q) ^ p := h2
      _ = c ^ (p * k) * 2 ^ (q * p) := e3
  exact (Nat.pow_lt_pow_iff_right (by norm_num)).mp
    (Nat.lt_of_mul_lt_mul_left hchain)

namespace IsSpan

variable {a b p : ℕ} {x : Fin (p + 1) → ℕ} {v : Fin p → ℕ}

/-- All span values are odd (first component of `IsSpan`). -/
theorem odd (hs : IsSpan a b x v) (i : Fin (p + 1)) : Odd (x i) :=
  hs.1 i

/-- All span values are positive (ℕ-oddness forces `1 ≤ x i`). -/
theorem pos (hs : IsSpan a b x v) (i : Fin (p + 1)) : 1 ≤ x i := by
  rcases hs.1 i with ⟨k, hk⟩; omega

/-- The block equation `2^{v_j}·x_{j+1} = a·x_j + b` (second
component of `IsSpan`). -/
theorem step (hs : IsSpan a b x v) (j : Fin p) :
    2 ^ v j * x j.succ = a * x j.castSucc + b :=
  hs.2 j

/-- Oddness of the successor value pins each `v j` as the exact
2-adic valuation of `a · x_j + b` -- spans are Syr-faithful
("`2^{v}` the exact power of 2 dividing"). -/
theorem halvings_eq_padicValNat (hs : IsSpan a b x v) (j : Fin p) :
    v j = padicValNat 2 (a * x j.castSucc + b) := by
  have hodd := hs.odd j.succ
  have hne : x j.succ ≠ 0 := by rcases hodd with ⟨k, hk⟩; omega
  have hnd : ¬ 2 ∣ x j.succ := by
    have := Nat.odd_iff.mp hodd; omega
  rw [← hs.step j, padicValNat.mul (pow_ne_zero _ (by norm_num)) hne,
    padicValNat.prime_pow, padicValNat.eq_zero_of_not_dvd hnd, add_zero]

/-! ### (i) The cleared span identity -/

/-- **(i), cleared span identity**: over any span of any `(a, b)`
block map, exactly and in integers,
`2^e · x_p · Π_{j<p} x_j = x_0 · Π_{j<p} (a·x_j + b)`. Proof as on
the page: multiply the block equations over `j < p` and multiply
both sides by `x_0` (the product `Π x_{j+1} · x_0` telescopes to
`x_p · Π x_j`). -/
theorem span_identity (hs : IsSpan a b x v) :
    2 ^ spanHalvings v * x (Fin.last p) * ∏ j : Fin p, x j.castSucc
      = x 0 * ∏ j : Fin p, (a * x j.castSucc + b) := by
  have hstep : ∏ j : Fin p, (2 ^ v j * x j.succ)
      = ∏ j : Fin p, (a * x j.castSucc + b) :=
    Finset.prod_congr rfl fun j _ => hs.step j
  have hsplit : ∏ j : Fin p, (2 ^ v j * x j.succ)
      = 2 ^ spanHalvings v * ∏ j : Fin p, x j.succ := by
    unfold spanHalvings
    rw [Finset.prod_mul_distrib, Finset.prod_pow_eq_pow_sum]
  have htel : x 0 * ∏ j : Fin p, x j.succ
      = x (Fin.last p) * ∏ j : Fin p, x j.castSucc := by
    rw [← Fin.prod_univ_succ x, Fin.prod_univ_castSucc x, mul_comm]
  calc 2 ^ spanHalvings v * x (Fin.last p) * ∏ j : Fin p, x j.castSucc
      = 2 ^ spanHalvings v * (x (Fin.last p) * ∏ j : Fin p, x j.castSucc) := by
        rw [mul_assoc]
    _ = 2 ^ spanHalvings v * (x 0 * ∏ j : Fin p, x j.succ) := by rw [← htel]
    _ = x 0 * (2 ^ spanHalvings v * ∏ j : Fin p, x j.succ) := by ring
    _ = x 0 * ∏ j : Fin p, (2 ^ v j * x j.succ) := by rw [← hsplit]
    _ = x 0 * ∏ j : Fin p, (a * x j.castSucc + b) := by rw [hstep]

/-! ### The shared rate engine ((ii), reused by (iii)) -/

/-- Rate engine: an off-base per-factor bound `c·(a·n + b) ≤ d·n`
(for `n ≥ 3`) turns the span identity into the global rate bound
`c^p · 2^e ≤ d^p` on off-base non-descending spans -- the
`2^e ≤ (x_0/x_p)·(d/c)^p ≤ (d/c)^p` step of the page's (ii), kept in
cleared integer form. (True for `p = 0` as well: both sides are 1.) -/
theorem rate_bound (hs : IsSpan a b x v) (hoff : OffBase x)
    (hnd : NonDescending x) (c d : ℕ)
    (hfac : ∀ n : ℕ, 3 ≤ n → c * (a * n + b) ≤ d * n) :
    c ^ p * 2 ^ spanHalvings v ≤ d ^ p := by
  have hx0 : 0 < x 0 := hs.pos 0
  have hP : 0 < ∏ j : Fin p, x j.castSucc :=
    Finset.prod_pos fun j _ => hs.pos j.castSucc
  have hQP : c ^ p * ∏ j : Fin p, (a * x j.castSucc + b)
      ≤ d ^ p * ∏ j : Fin p, x j.castSucc := by
    have h1 : ∏ j : Fin p, (c * (a * x j.castSucc + b))
        ≤ ∏ j : Fin p, (d * x j.castSucc) :=
      Finset.prod_le_prod (fun j _ => Nat.zero_le _)
        (fun j _ => hfac _ (hoff j.castSucc (by simp)))
    calc c ^ p * ∏ j : Fin p, (a * x j.castSucc + b)
        = ∏ j : Fin p, (c * (a * x j.castSucc + b)) := by
          rw [Finset.prod_mul_distrib, Finset.prod_const, Finset.card_univ,
            Fintype.card_fin]
      _ ≤ ∏ j : Fin p, (d * x j.castSucc) := h1
      _ = d ^ p * ∏ j : Fin p, x j.castSucc := by
          rw [Finset.prod_mul_distrib, Finset.prod_const, Finset.card_univ,
            Fintype.card_fin]
  have hmain : (c ^ p * 2 ^ spanHalvings v) * (x 0 * ∏ j : Fin p, x j.castSucc)
      ≤ d ^ p * (x 0 * ∏ j : Fin p, x j.castSucc) := by
    calc (c ^ p * 2 ^ spanHalvings v) * (x 0 * ∏ j : Fin p, x j.castSucc)
        ≤ (c ^ p * 2 ^ spanHalvings v)
            * (x (Fin.last p) * ∏ j : Fin p, x j.castSucc) :=
          Nat.mul_le_mul le_rfl (Nat.mul_le_mul hnd le_rfl)
      _ = c ^ p * (2 ^ spanHalvings v * x (Fin.last p)
            * ∏ j : Fin p, x j.castSucc) := by ring
      _ = c ^ p * (x 0 * ∏ j : Fin p, (a * x j.castSucc + b)) := by
          rw [hs.span_identity]
      _ = x 0 * (c ^ p * ∏ j : Fin p, (a * x j.castSucc + b)) := by ring
      _ ≤ x 0 * (d ^ p * ∏ j : Fin p, x j.castSucc) :=
          Nat.mul_le_mul le_rfl hQP
      _ = d ^ p * (x 0 * ∏ j : Fin p, x j.castSucc) := by ring
  exact Nat.le_of_mul_le_mul_right hmain (Nat.mul_pos hx0 hP)

/-! ### (ii) The quarter-bit deficit, (a, b) = (3, 1) -/

/-- **(ii)**, ℕ-safe form: every off-base non-descending `(3, 1)`
span with `p ≥ 1` satisfies `4e + 1 ≤ 7p` (the page's
`4e ≤ 7p − 1`), certified by `cert_wedge`. The off-base factor bound
is `3·(3n + 1) ≤ 10·n` for `n ≥ 3` (the page's
`3x + 1 ≤ (10/3)·x`). -/
theorem wedge_deficit (hs : IsSpan 3 1 x v) (hp : 1 ≤ p) (hoff : OffBase x)
    (hnd : NonDescending x) : 4 * spanHalvings v + 1 ≤ 7 * p := by
  have hrate := hs.rate_bound hoff hnd 3 10 (fun n hn => by omega)
  have := rate_to_linear hp hrate cert_wedge
  omega

/-- **(ii)** in the page's display form `4e ≤ 7p − 1`
(ℕ-subtraction; safe since `p ≥ 1`). -/
theorem wedge_deficit_sub (hs : IsSpan 3 1 x v) (hp : 1 ≤ p)
    (hoff : OffBase x) (hnd : NonDescending x) :
    4 * spanHalvings v ≤ 7 * p - 1 := by
  have := hs.wedge_deficit hp hoff hnd
  omega

/-- Off-base non-descending `(3, 1)` spans run strictly below the
natural 2-bits-per-step line: `e < 2p`. -/
theorem halvings_lt_natural (hs : IsSpan 3 1 x v) (hp : 1 ≤ p)
    (hoff : OffBase x) (hnd : NonDescending x) :
    spanHalvings v < 2 * p := by
  have := hs.wedge_deficit hp hoff hnd
  omega

/-- **(ii), deficit form**: the halving deficit below the 2-bit line
is at least a quarter bit per odd step -- `2p − e ≥ (p + 1)/4` stated
in the ℕ-exact form `p + 1 ≤ 4·(2p − e)` (no rounding; `e < 2p` by
`halvings_lt_natural`, so the subtraction is honest). -/
theorem deficit_quarter_bit (hs : IsSpan 3 1 x v) (hp : 1 ≤ p)
    (hoff : OffBase x) (hnd : NonDescending x) :
    p + 1 ≤ 4 * (2 * p - spanHalvings v) := by
  have := hs.wedge_deficit hp hoff hnd
  omega

/-- **(ii), contrapositive**: an off-base `(3, 1)` span at or above
the natural halving rate (`e ≥ 2p`) descends STRICTLY (`x_p < x_0`)
-- "at or above natural rate descent is forced"; equivalently,
`e ≥ 2p` never coexists with `x_p ≥ x_0` on off-base spans. -/
theorem natural_rate_descends (hs : IsSpan 3 1 x v) (hp : 1 ≤ p)
    (hoff : OffBase x) (hnat : 2 * p ≤ spanHalvings v) :
    x (Fin.last p) < x 0 := by
  by_contra h
  have hnd : NonDescending x := not_lt.mp h
  have := hs.wedge_deficit hp hoff hnd
  omega

/-! ### (iii) The 5x+1 reversal, (a, b) = (5, 1) -/

/-- **(iii), growth**: every `(5, 1)` span with `e ≤ 2p` grows
geometrically -- `4^p · x_p > 5^p · x_0` (page proof: drop the `+1`
per factor for `2^e · x_p > 5^p · x_0`, then `2^e ≤ 4^p`). No
off-base or non-descending hypothesis. -/
theorem five_growth (hs : IsSpan 5 1 x v) (hp : 1 ≤ p)
    (hle : spanHalvings v ≤ 2 * p) :
    5 ^ p * x 0 < 4 ^ p * x (Fin.last p) := by
  have hne : (Finset.univ : Finset (Fin p)).Nonempty :=
    ⟨⟨0, hp⟩, Finset.mem_univ _⟩
  have hQ : 5 ^ p * ∏ j : Fin p, x j.castSucc
      < ∏ j : Fin p, (5 * x j.castSucc + 1) := by
    calc 5 ^ p * ∏ j : Fin p, x j.castSucc
        = ∏ j : Fin p, 5 * x j.castSucc := by
          rw [Finset.prod_mul_distrib, Finset.prod_const, Finset.card_univ,
            Fintype.card_fin]
      _ < ∏ j : Fin p, (5 * x j.castSucc + 1) :=
          Finset.prod_lt_prod_of_nonempty
            (fun j _ => Nat.mul_pos (by norm_num) (hs.pos j.castSucc))
            (fun j _ => Nat.lt_succ_self _) hne
  have h1 : x 0 * (5 ^ p * ∏ j : Fin p, x j.castSucc)
      < 2 ^ spanHalvings v * x (Fin.last p) * ∏ j : Fin p, x j.castSucc := by
    rw [hs.span_identity]
    exact mul_lt_mul_of_pos_left hQ (hs.pos 0)
  have h2 : 2 ^ spanHalvings v ≤ 4 ^ p := by
    calc 2 ^ spanHalvings v ≤ 2 ^ (2 * p) :=
          Nat.pow_le_pow_right (by norm_num) hle
      _ = 4 ^ p := by rw [pow_mul]; norm_num
  have h3 : 5 ^ p * x 0 * ∏ j : Fin p, x j.castSucc
      < 4 ^ p * x (Fin.last p) * ∏ j : Fin p, x j.castSucc := by
    calc 5 ^ p * x 0 * ∏ j : Fin p, x j.castSucc
        = x 0 * (5 ^ p * ∏ j : Fin p, x j.castSucc) := by ring
      _ < 2 ^ spanHalvings v * x (Fin.last p) * ∏ j : Fin p, x j.castSucc := h1
      _ ≤ 4 ^ p * x (Fin.last p) * ∏ j : Fin p, x j.castSucc :=
          Nat.mul_le_mul (Nat.mul_le_mul h2 le_rfl) le_rfl
  exact lt_of_mul_lt_mul_right h3 (Nat.zero_le _)

/-- **(iii)**, "in particular `x_p > x_0`": at-or-below natural
halving on `(5, 1)` forces strict GROWTH of the span. -/
theorem five_growth_gt (hs : IsSpan 5 1 x v) (hp : 1 ≤ p)
    (hle : spanHalvings v ≤ 2 * p) : x 0 < x (Fin.last p) := by
  have hg := hs.five_growth hp hle
  by_contra h
  have h54 : 4 ^ p * x (Fin.last p) ≤ 5 ^ p * x 0 :=
    Nat.mul_le_mul (Nat.pow_le_pow_left (by norm_num) p) (by omega)
  omega

/-- **(iii)**, descent reading: descent (or mere non-ascent) on a
`(5, 1)` span REQUIRES above-natural halving, `e > 2p` -- the exact
reversal of the `(3, 1)` line. -/
theorem five_descent_above_natural (hs : IsSpan 5 1 x v) (hp : 1 ≤ p)
    (hdesc : x (Fin.last p) ≤ x 0) : 2 * p < spanHalvings v := by
  by_contra h
  have := hs.five_growth_gt hp (by omega)
  omega

/-- **(iii), ceiling**, ℕ-safe form: off-base non-descending `(5, 1)`
spans allow halvings up to `2e + 1 ≤ 5p` (the page's `2e ≤ 5p − 1`),
certified by `cert_five` -- a 5/2-bits-per-step ceiling strictly
ABOVE the natural line, so no deficit is forced on `(5, 1)`: the (ii)
mechanism is 6-specific. Off-base factor bound: `3·(5n + 1) ≤ 16·n`
for `n ≥ 3` (the page's `5x + 1 ≤ (16/3)·x`). -/
theorem five_ceiling (hs : IsSpan 5 1 x v) (hp : 1 ≤ p) (hoff : OffBase x)
    (hnd : NonDescending x) : 2 * spanHalvings v + 1 ≤ 5 * p := by
  have hrate := hs.rate_bound hoff hnd 3 16 (fun n hn => by omega)
  have := rate_to_linear hp hrate cert_five
  omega

/-- **(iii), ceiling** in the page's display form `2e ≤ 5p − 1`. -/
theorem five_ceiling_sub (hs : IsSpan 5 1 x v) (hp : 1 ≤ p)
    (hoff : OffBase x) (hnd : NonDescending x) :
    2 * spanHalvings v ≤ 5 * p - 1 := by
  have := hs.five_ceiling hp hoff hnd
  omega

end IsSpan

namespace IsSpanZ

variable {a b : ℤ} {p : ℕ} {x : Fin (p + 1) → ℤ} {v : Fin p → ℕ}

/-- All ℤ-span values are odd (first component of `IsSpanZ`). -/
theorem odd (hs : IsSpanZ a b x v) (i : Fin (p + 1)) : Odd (x i) :=
  hs.1 i

/-- The block equation `2^{v_j}·x_{j+1} = a·x_j + b` (second
component of `IsSpanZ`). -/
theorem step (hs : IsSpanZ a b x v) (j : Fin p) :
    2 ^ v j * x j.succ = a * x j.castSucc + b :=
  hs.2 j

/-- **(i), cleared span identity, ℤ-typed**: over any span of any
`(a, b)` block map with `a b : ℤ`, exactly and in integers,
`2^e · x_p · Π_{j<p} x_j = x_0 · Π_{j<p} (a·x_j + b)`. The proof is
the ℕ proof verbatim -- multiply the block equations over `j < p`,
multiply both sides by `x_0`, telescope -- because the identity is
pure ring algebra: no ordering, positivity, or oddness enters. -/
theorem span_identity (hs : IsSpanZ a b x v) :
    2 ^ spanHalvings v * x (Fin.last p) * ∏ j : Fin p, x j.castSucc
      = x 0 * ∏ j : Fin p, (a * x j.castSucc + b) := by
  have hstep : ∏ j : Fin p, ((2 : ℤ) ^ v j * x j.succ)
      = ∏ j : Fin p, (a * x j.castSucc + b) :=
    Finset.prod_congr rfl fun j _ => hs.step j
  have hsplit : ∏ j : Fin p, ((2 : ℤ) ^ v j * x j.succ)
      = 2 ^ spanHalvings v * ∏ j : Fin p, x j.succ := by
    unfold spanHalvings
    rw [Finset.prod_mul_distrib, Finset.prod_pow_eq_pow_sum]
  have htel : x 0 * ∏ j : Fin p, x j.succ
      = x (Fin.last p) * ∏ j : Fin p, x j.castSucc := by
    rw [← Fin.prod_univ_succ x, Fin.prod_univ_castSucc x, mul_comm]
  calc 2 ^ spanHalvings v * x (Fin.last p) * ∏ j : Fin p, x j.castSucc
      = 2 ^ spanHalvings v * (x (Fin.last p) * ∏ j : Fin p, x j.castSucc) := by
        rw [mul_assoc]
    _ = 2 ^ spanHalvings v * (x 0 * ∏ j : Fin p, x j.succ) := by rw [← htel]
    _ = x 0 * (2 ^ spanHalvings v * ∏ j : Fin p, x j.succ) := by ring
    _ = x 0 * ∏ j : Fin p, ((2 : ℤ) ^ v j * x j.succ) := by rw [← hsplit]
    _ = x 0 * ∏ j : Fin p, (a * x j.castSucc + b) := by rw [hstep]

end IsSpanZ

/-! ### (iv) The episode-budget composition -- the L112 charge
inequality on the span's own ledger, chained with the (ii) cap -/

/-- Exit residuals never exceed entry depths (`r ≤ d`; divergence
exits have `r = 0`, tie exits have `d = consumed + r`), so the charge
`d − r` is honest ℕ subtraction. -/
theorem IsCompletedEpisode.residual_le_depth {p : ℕ} {v : Fin p → ℕ}
    {lo hi d r : ℕ} (h : IsCompletedEpisode v lo hi d r) : r ≤ d := by
  rcases h with ⟨-, -, hd, hexit | hexit⟩ <;> omega

/-- **The per-episode charge bound** (L112 (iv)'s bookkeeping): a
completed episode's charge `d − r` is at most the halvings its own
blocks consume -- a divergence exit charges `d ≤ consumed`, a tie
exit charges `d − r = consumed` exactly. -/
theorem IsCompletedEpisode.charge_le_consumed {p : ℕ} {v : Fin p → ℕ}
    {lo hi d r : ℕ} (h : IsCompletedEpisode v lo hi d r) :
    d - r ≤ episodeConsumed v lo hi := by
  rcases h with ⟨-, -, hd, hexit | hexit⟩ <;> omega

/-- **Block-disjoint episode sums are span-bounded**: episodes consume
only their own blocks' halvings and the block ranges are pairwise
disjoint, so the total consumed is at most the span total `e`. -/
theorem consumed_sum_le_halvings {p m : ℕ} {v : Fin p → ℕ}
    {lo hi : Fin m → ℕ} (hdisj : BlockDisjoint lo hi) :
    (∑ i, episodeConsumed v (lo i) (hi i)) ≤ spanHalvings v := by
  have hpair : Set.PairwiseDisjoint ↑(Finset.univ : Finset (Fin m))
      fun i => episodeBlocks p (lo i) (hi i) := by
    intro i _ i' _ hne
    refine Finset.disjoint_left.mpr fun j hj hj' => ?_
    simp only [episodeBlocks, Finset.mem_filter] at hj hj'
    rcases hdisj i i' hne with h | h <;> omega
  calc (∑ i, episodeConsumed v (lo i) (hi i))
      = ∑ j ∈ Finset.univ.biUnion fun i => episodeBlocks p (lo i) (hi i),
          v j := (Finset.sum_biUnion hpair).symm
    _ ≤ ∑ j, v j := Finset.sum_le_sum_of_subset (Finset.subset_univ _)
    _ = spanHalvings v := rfl

/-- **(iv), episode-budget composition**: on an off-base
non-descending `(3, 1)` span carrying block-disjoint completed
episodes, the total charge obeys `∑ᵢ (dᵢ − rᵢ) ≤ e` (the L112 charge
inequality on the span's own ledger -- window-safe, per-episode
bookkeeping) and `e` obeys the (ii) cap `4e + 1 ≤ 7p`: the page's
chain `∑ᵢ (dᵢ − rᵢ) ≤ e ≤ (7p − 1)/4`. -/
theorem episode_budget {p : ℕ} {x : Fin (p + 1) → ℕ} {v : Fin p → ℕ}
    (hs : IsSpan 3 1 x v) (hp : 1 ≤ p) (hoff : OffBase x)
    (hnd : NonDescending x) {m : ℕ} {lo hi d r : Fin m → ℕ}
    (heps : ∀ i, IsCompletedEpisode v (lo i) (hi i) (d i) (r i))
    (hdisj : BlockDisjoint lo hi) :
    (∑ i, (d i - r i)) ≤ spanHalvings v ∧
      4 * spanHalvings v + 1 ≤ 7 * p := by
  constructor
  · calc (∑ i, (d i - r i))
        ≤ ∑ i, episodeConsumed v (lo i) (hi i) :=
          Finset.sum_le_sum fun i _ => (heps i).charge_le_consumed
      _ ≤ spanHalvings v := consumed_sum_le_halvings hdisj
  · exact hs.wedge_deficit hp hoff hnd

/-! ### The 5x+1 orbit-of-7 witness ((iii), machine demo made
lemma-grade; every equation kernel-checked here) -/

/-- The realizing span (p = 4): `21873 → 54683 → 34177 → 85443 →
26701` with halvings `v = (1, 3, 1, 4)`, a genuine `(5, 1)` span. -/
theorem fiveWitnessSpan_isSpan :
    IsSpan 5 1 ![21873, 54683, 34177, 85443, 26701] ![1, 3, 1, 4] :=
  ⟨by decide, by decide⟩

/-- The witness span's halvings: `e = 9 = 2·4 + 1` -- strictly ABOVE
the natural rate (`e ≥ 2p + 1`). -/
theorem fiveWitnessSpan_above_natural :
    2 * 4 + 1 ≤ spanHalvings (![1, 3, 1, 4] : Fin 4 → ℕ) := by
  decide

/-- The witness span is non-descending (`26701 ≥ 21873`). -/
theorem fiveWitnessSpan_nonDescending :
    NonDescending (![21873, 54683, 34177, 85443, 26701] : Fin 5 → ℕ) := by
  unfold NonDescending; decide

/-- ALL values of the witness span are `≥ 3` (the page's "min value
≥ 3" -- stronger than `OffBase`, whose last value is exempt). -/
theorem fiveWitnessSpan_all_ge_three :
    ∀ i, 3 ≤ (![21873, 54683, 34177, 85443, 26701] : Fin 5 → ℕ) i := by
  decide

/-- The path tying the witness to the orbit of 7: fourteen `(5, 1)`
blocks `7 → 9 → 23 → 29 → 73 → 183 → 229 → 573 → 1433 → 3583 →
4479 → 5599 → 6999 → 8749 → 21873`. -/
theorem fiveWitnessPath_isSpan :
    IsSpan 5 1
      ![7, 9, 23, 29, 73, 183, 229, 573, 1433, 3583, 4479, 5599, 6999,
        8749, 21873]
      ![2, 1, 2, 1, 1, 2, 1, 1, 1, 2, 2, 2, 2, 1] :=
  ⟨by decide, by decide⟩

/-- The path starts at 7. -/
theorem fiveWitnessPath_starts_at_seven :
    (![7, 9, 23, 29, 73, 183, 229, 573, 1433, 3583, 4479, 5599, 6999,
        8749, 21873] : Fin 15 → ℕ) 0 = 7 := rfl

/-- The path ends at the witness span's head. -/
theorem fiveWitnessPath_ends_at_witness :
    (![7, 9, 23, 29, 73, 183, 229, 573, 1433, 3583, 4479, 5599, 6999,
        8749, 21873] : Fin 15 → ℕ) (Fin.last 14)
      = (![21873, 54683, 34177, 85443, 26701] : Fin 5 → ℕ) 0 := rfl

/-- **(iii), the orbit-of-7 realization, packaged**: the 5x+1 odd-map
orbit of 7 realizes an above-natural (`e ≥ 2p + 1`) non-descending
span with all values ≥ 3 -- a `(5, 1)` span from 7 reaches the
witness head, and the witness span sits there. "No deficit is forced"
is INHABITED on `(5, 1)`. -/
theorem five_orbit_witness : fiveOrbitWitness :=
  ⟨14, _, _, fiveWitnessPath_isSpan, fiveWitnessPath_starts_at_seven,
    4, _, _, fiveWitnessSpan_isSpan, fiveWitnessPath_ends_at_witness.symm,
    fiveWitnessSpan_above_natural, fiveWitnessSpan_nonDescending,
    fiveWitnessSpan_all_ge_three⟩

/-! ### Why off-base is necessary (the page's Remark 1) -/

/-- The base value 1 as a `p`-step `(3, 1)` span: the trivial cycle
`1 → 1 → …` with every block halving exactly `v = 2`. -/
theorem base_span_isSpan (p : ℕ) :
    IsSpan 3 1 (fun _ : Fin (p + 1) => 1) (fun _ : Fin p => 2) :=
  ⟨fun _ => ⟨0, rfl⟩, fun _ => rfl⟩

/-- The base span halves at EXACTLY the natural rate: `e = 2p`. -/
theorem base_span_halvings (p : ℕ) :
    spanHalvings (fun _ : Fin p => 2) = 2 * p := by
  have h : spanHalvings (fun _ : Fin p => 2) = p * 2 := by
    simp [spanHalvings, Finset.sum_const, Finset.card_univ, smul_eq_mul]
  omega

/-- The base span is a non-descending span with `e = 2p` on which the
(ii) conclusion FAILS (`4·(2p) + 1 > 7p`): the floor-3 hypothesis
excludes exactly this, and no positive odd value other than 1 lies
below 3 (the page's Remark 1). -/
theorem base_span_no_deficit (p : ℕ) :
    NonDescending (fun _ : Fin (p + 1) => 1) ∧
      ¬ (4 * spanHalvings (fun _ : Fin p => 2) + 1 ≤ 7 * p) := by
  constructor
  · exact le_rfl
  · have := base_span_halvings p
    omega

/-! ### The packaged claim -/

/-- **Claim L142**: the eight named parts, each delivered by its
theorem above. -/
theorem claim : L142.statement :=
  ⟨fun _ _ _ _ _ hs => hs.span_identity,
    fun _ _ _ _ _ hs => hs.span_identity,
    fun _ _ _ hp hs hoff hnd => hs.wedge_deficit hp hoff hnd,
    fun _ _ _ hp hs hoff hnat => hs.natural_rate_descends hp hoff hnat,
    fun _ _ _ hp hs hle => hs.five_growth hp hle,
    fun _ _ _ hp hs hoff hnd => hs.five_ceiling hp hoff hnd,
    five_orbit_witness,
    fun _ _ _ hp hs hoff hnd _ _ _ _ _ heps hdisj =>
      episode_budget hs hp hoff hnd heps hdisj⟩

end Collatz.L142
