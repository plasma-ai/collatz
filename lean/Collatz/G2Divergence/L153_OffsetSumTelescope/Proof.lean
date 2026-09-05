/-
Collatz/G2Divergence/L153_OffsetSumTelescope/Proof.lean -- the proof
of claim L153, following the wiki proof page
(collatz/theory/g2_divergence/c1/L153_offset_sum_telescope/_proof.md): (a) is
the termwise identity `(1 − eps·2^{−m}/u) = 3u'/(2^m·u)` telescoped
(§2); (b) exponentiates the lattice relation and uses parity/unique
factorization -- no irrationality of `log₂3` is consumed anywhere
(§3); the (c) relations and both-sign tail witnesses are
kernel-checked integer arithmetic on the displayed chains (§4); (d)
reads +1 chains backwards as orbits of the frozen core's `syracuse`
(§5).

The forward odd map of the +1 family named by the page
(`f_{+1}(w) = (3w+1)/2^{v2(3w+1)}`) is the frozen core's `syracuse`;
(d) is stated against it. The −1 forward odd map has no core decl and
(c) needs none: the −1 relations are stated as chain facts. The
`oddPart` exact-division helpers used by §5 are Core's
(`two_pow_padicValNat_mul_oddPart`, `oddPart_two_pow_mul`); oddness
of `syracuse` values is `L25.syracuse_odd`.
-/
import Collatz.G2Divergence.L153_OffsetSumTelescope.Statement
import Collatz.SpinePotential.L25_ReachingOneEquivalence.Statement
import Mathlib.NumberTheory.Padics.PadicVal.Basic

namespace Collatz

namespace IsBackwardChain

variable {eps : ℤ} {L : ℕ} {u : Fin (L + 1) → ℕ} {m : Fin L → ℕ}

/-- All chain members are odd (first component of
`IsBackwardChain`). -/
theorem odd (hc : IsBackwardChain eps u m) (i : Fin (L + 1)) : Odd (u i) :=
  hc.1 i

/-- All chain members are positive (ℕ-oddness forces `1 ≤ u i`). -/
theorem pos (hc : IsBackwardChain eps u m) (i : Fin (L + 1)) : 1 ≤ u i := by
  rcases hc.1 i with ⟨k, hk⟩; omega

/-- All chain exponents satisfy `m_i ≥ 1` (second component of
`IsBackwardChain`). -/
theorem one_le_m (hc : IsBackwardChain eps u m) (i : Fin L) : 1 ≤ m i :=
  hc.2.1 i

/-- The chain step equation `3·u_{i+1} = 2^{m_i}·u_i − eps` over ℤ
(third component of `IsBackwardChain`). -/
theorem step (hc : IsBackwardChain eps u m) (i : Fin L) :
    3 * (u i.succ : ℤ) = 2 ^ m i * (u i.castSucc : ℤ) - eps :=
  hc.2.2 i

/-! ## (a) The chain identity (_proof.md §2) -/

/-- Each chain factor is `3·u_{i+1}/(2^{m_i}·u_i)` -- the termwise
form of (a)'s proof ("3 u_{i+1} = 2^{m_i} u_i − eps gives
(1 − eps·2^{−m_i}/u_i) = 3 u_{i+1}/(2^{m_i} u_i)"). -/
theorem factor_eq (hc : IsBackwardChain eps u m) (i : Fin L) :
    1 - (eps : ℝ) / (2 ^ m i * (u i.castSucc : ℝ)) =
      3 * (u i.succ : ℝ) / (2 ^ m i * (u i.castSucc : ℝ)) := by
  have hu : (0 : ℝ) < (u i.castSucc : ℝ) := by exact_mod_cast hc.pos i.castSucc
  have hstep : 3 * (u i.succ : ℝ) = 2 ^ m i * (u i.castSucc : ℝ) - (eps : ℝ) := by
    exact_mod_cast hc.step i
  have h2 : (0 : ℝ) < (2 : ℝ) ^ m i := by positivity
  field_simp
  linarith [hstep]

/-- Every chain factor `1 − eps/(2^{m_i}·u_i)` is positive (it
equals `3·u_{i+1}/(2^{m_i}·u_i)` by `factor_eq`). -/
theorem factor_pos (hc : IsBackwardChain eps u m) (i : Fin L) :
    0 < 1 - (eps : ℝ) / (2 ^ m i * (u i.castSucc : ℝ)) := by
  rw [hc.factor_eq i]
  have h1 : (0 : ℝ) < (u i.succ : ℝ) := by exact_mod_cast hc.pos i.succ
  have h2 : (0 : ℝ) < (u i.castSucc : ℝ) := by exact_mod_cast hc.pos i.castSucc
  positivity

/-- **(a), product form** (_proof.md §2): along any backward chain,
`Π (1 − eps·2^{−m_i}/u_i) = 3^L·u_{L+1}/(2^A·u_1)`. -/
theorem chainProd_eq (hc : IsBackwardChain eps u m) :
    chainProd eps u m =
      3 ^ L * (u (Fin.last L) : ℝ) / (2 ^ chainHeight m * (u 0 : ℝ)) := by
  have htel : (u 0 : ℝ) * ∏ i : Fin L, (u i.succ : ℝ) =
      (∏ i : Fin L, (u i.castSucc : ℝ)) * (u (Fin.last L) : ℝ) := by
    rw [← Fin.prod_univ_succ (fun i => (u i : ℝ))]
    exact Fin.prod_univ_castSucc (fun i => (u i : ℝ))
  have hcastpos : ∀ i : Fin L, (0 : ℝ) < (u i.castSucc : ℝ) := fun i => by
    exact_mod_cast hc.pos i.castSucc
  have hprodcast : (0 : ℝ) < ∏ i : Fin L, (u i.castSucc : ℝ) :=
    Finset.prod_pos fun i _ => hcastpos i
  have h0 : (0 : ℝ) < (u 0 : ℝ) := by exact_mod_cast hc.pos 0
  calc chainProd eps u m
      = ∏ i : Fin L, (3 * (u i.succ : ℝ) / (2 ^ m i * (u i.castSucc : ℝ))) :=
        Finset.prod_congr rfl fun i _ => hc.factor_eq i
    _ = (∏ i : Fin L, 3 * (u i.succ : ℝ)) / ∏ i : Fin L, (2 ^ m i * (u i.castSucc : ℝ)) := by
        rw [Finset.prod_div_distrib]
    _ = (3 ^ L * ∏ i : Fin L, (u i.succ : ℝ)) /
          (2 ^ chainHeight m * ∏ i : Fin L, (u i.castSucc : ℝ)) := by
        rw [Finset.prod_mul_distrib, Finset.prod_mul_distrib, Finset.prod_const,
          Finset.card_univ, Fintype.card_fin, Finset.prod_pow_eq_pow_sum, chainHeight]
    _ = 3 ^ L * (u (Fin.last L) : ℝ) / (2 ^ chainHeight m * (u 0 : ℝ)) := by
        rw [div_eq_div_iff (by positivity) (by positivity)]
        linear_combination (3 ^ L * 2 ^ chainHeight m : ℝ) * htel

/-- The offset sum is the base-2 logarithm of the chain product
(the "Equivalently" sentence of (a)). -/
theorem chainOffsetSum_eq_logb_chainProd (hc : IsBackwardChain eps u m) :
    chainOffsetSum eps u m = Real.logb 2 (chainProd eps u m) := by
  unfold chainOffsetSum chainProd
  exact (Real.logb_prod Finset.univ _ (fun i _ => (hc.factor_pos i).ne')).symm

/-- **(a), offset-sum form** (_proof.md §2):
`Σ θ_eps(u_i, m_i) = L·log₂3 − A + log₂(u_{L+1}/u_1)`. -/
theorem chainOffsetSum_eq (hc : IsBackwardChain eps u m) :
    chainOffsetSum eps u m =
      L * Real.logb 2 3 - chainHeight m +
        Real.logb 2 ((u (Fin.last L) : ℝ) / (u 0 : ℝ)) := by
  have hlast : (0 : ℝ) < (u (Fin.last L) : ℝ) := by exact_mod_cast hc.pos (Fin.last L)
  have h0 : (0 : ℝ) < (u 0 : ℝ) := by exact_mod_cast hc.pos 0
  rw [hc.chainOffsetSum_eq_logb_chainProd, hc.chainProd_eq,
    Real.logb_div (by positivity) (by positivity),
    Real.logb_div hlast.ne' h0.ne',
    Real.logb_mul (by positivity) hlast.ne',
    Real.logb_mul (by positivity) h0.ne',
    Real.logb_pow, Real.logb_pow, Real.logb_self_eq_one (by norm_num)]
  ring

/-! ## (b) Relations = cycles or 3-power tails (_proof.md §3) -/

/-- `3 ∤ u_1` for every chain with at least one step: "u_1 has a
child, so 3 does not divide u_1" (_proof.md §3); the step equation
forces `3 ∣ eps` otherwise. -/
theorem three_not_dvd_head (heps : eps = 1 ∨ eps = -1) (hL : 0 < L)
    (hc : IsBackwardChain eps u m) : ¬ 3 ∣ u 0 := by
  intro hdvd
  have hstep := hc.step ⟨0, hL⟩
  have hcast : ((⟨0, hL⟩ : Fin L).castSucc : Fin (L + 1)) = 0 := by
    ext; simp
  rw [hcast] at hstep
  have h1 : (3 : ℤ) ∣ (u 0 : ℤ) := Int.natCast_dvd_natCast.mpr hdvd
  have h3 : (3 : ℤ) ∣ eps := by
    have heq : eps = 2 ^ m ⟨0, hL⟩ * (u 0 : ℤ) - 3 * (u (⟨0, hL⟩ : Fin L).succ : ℤ) := by
      linarith [hstep]
    rw [heq]
    exact dvd_sub (h1.mul_left _) (dvd_mul_right 3 _)
  rcases heps with rfl | rfl <;> omega

end IsBackwardChain

/-- **Sterile endpoints terminate chains** ((b), tail case): a member
divisible by 3 has no odd child of the displayed form, since
`2^m·u − eps ≡ −eps (mod 3) ≠ 0`. -/
theorem sterile_no_step {eps : ℤ} (heps : eps = 1 ∨ eps = -1) {v : ℕ} (h3 : 3 ∣ v) :
    ¬ ∃ (w k : ℕ), Odd w ∧ 1 ≤ k ∧ 3 * (w : ℤ) = 2 ^ k * (v : ℤ) - eps := by
  rintro ⟨w, k, -, -, hstep⟩
  have h1 : (3 : ℤ) ∣ (v : ℤ) := Int.natCast_dvd_natCast.mpr h3
  have hdvd : (3 : ℤ) ∣ eps := by
    have heq : eps = 2 ^ k * (v : ℤ) - 3 * (w : ℤ) := by linarith [hstep]
    rw [heq]
    exact dvd_sub (h1.mul_left _) (dvd_mul_right 3 _)
  rcases heps with rfl | rfl <;> omega

/-- Unique-factorization engine for (b)'s backward direction: an odd
positive natural equal (over ℝ) to `2^s·3^t` times an odd positive
natural not divisible by 3, with `s t : ℤ`, is a plain `3^a`
multiple of it. Parity kills every `s ≠ 0` case; `3 ∤ y` kills
`t < 0`. No irrationality of `log₂3` is consumed anywhere. -/
theorem odd_eq_three_pow_of_eq_zpow {x y : ℕ} (hx : Odd x) (hy : Odd y)
    (h3 : ¬ 3 ∣ y) {s t : ℤ} (h : (x : ℝ) = 2 ^ s * 3 ^ t * (y : ℝ)) :
    ∃ a : ℕ, x = 3 ^ a * y := by
  have hxodd : x % 2 = 1 := Nat.odd_iff.mp hx
  have hyodd : y % 2 = 1 := Nat.odd_iff.mp hy
  by_cases hs : 0 ≤ s <;> by_cases ht : 0 ≤ t
  · -- s ≥ 0, t ≥ 0: x = 2^a·3^b·y in ℕ; parity forces a = 0.
    lift s to ℕ using hs with a
    lift t to ℕ using ht with b
    rw [zpow_natCast, zpow_natCast] at h
    have hnat : x = 2 ^ a * 3 ^ b * y := by exact_mod_cast h
    match a, hnat with
    | 0, hnat => exact ⟨b, by simpa using hnat⟩
    | a + 1, hnat =>
        exfalso
        have h2 : 2 ∣ x := ⟨2 ^ a * 3 ^ b * y, by rw [hnat]; ring⟩
        omega
  · -- s ≥ 0, t < 0: x·3^c = 2^a·y; parity forces a = 0, then 3 ∣ y.
    lift s to ℕ using hs with a
    have htc : t = -(((-t).toNat : ℕ) : ℤ) := by omega
    rw [zpow_natCast, htc, zpow_neg, zpow_natCast] at h
    field_simp at h
    have hnat : x * 3 ^ (-t).toNat = 2 ^ a * y := by exact_mod_cast h
    have hc1 : 1 ≤ (-t).toNat := by omega
    match a, hnat with
    | 0, hnat =>
        exfalso
        apply h3
        have hdvd3 : (3 : ℕ) ∣ x * 3 ^ (-t).toNat :=
          Dvd.dvd.mul_left (dvd_pow_self 3 (by omega)) x
        rw [hnat] at hdvd3
        simpa using hdvd3
    | a + 1, hnat =>
        exfalso
        have h3odd : (3 : ℕ) ^ (-t).toNat % 2 = 1 :=
          Nat.odd_iff.mp (Odd.pow (by decide))
        have hprododd : (x * 3 ^ (-t).toNat) % 2 = 1 := by
          rw [Nat.mul_mod, hxodd, h3odd]
        have h2 : 2 ∣ x * 3 ^ (-t).toNat := by
          rw [hnat]
          exact ⟨2 ^ a * y, by ring⟩
        omega
  · -- s < 0, t ≥ 0: x·2^c = 3^b·y; LHS even, RHS odd.
    lift t to ℕ using ht with b
    have hsc : s = -(((-s).toNat : ℕ) : ℤ) := by omega
    rw [zpow_natCast, hsc, zpow_neg, zpow_natCast] at h
    field_simp at h
    have hnat : x * 2 ^ (-s).toNat = 3 ^ b * y := by exact_mod_cast h
    have hc1 : 1 ≤ (-s).toNat := by omega
    exfalso
    have h3odd : (3 : ℕ) ^ b % 2 = 1 := Nat.odd_iff.mp (Odd.pow (by decide))
    have hprododd : (3 ^ b * y) % 2 = 1 := by
      rw [Nat.mul_mod, h3odd, hyodd]
    have h2 : 2 ∣ x * 2 ^ (-s).toNat :=
      Dvd.dvd.mul_left (dvd_pow_self 2 (by omega)) x
    rw [hnat] at h2
    omega
  · -- s < 0, t < 0: 2^c·3^d·x = y; y odd.
    have hsc : s = -(((-s).toNat : ℕ) : ℤ) := by omega
    have htc : t = -(((-t).toNat : ℕ) : ℤ) := by omega
    rw [hsc, htc, zpow_neg, zpow_neg, zpow_natCast, zpow_natCast] at h
    field_simp at h
    have hnat : x * 2 ^ (-s).toNat * 3 ^ (-t).toNat = y := by exact_mod_cast h
    have hc1 : 1 ≤ (-s).toNat := by omega
    exfalso
    have h2 : 2 ∣ y := by
      rw [← hnat]
      exact ((dvd_pow_self 2 (by omega : (-s).toNat ≠ 0)).mul_left x).mul_right _
    omega

namespace IsBackwardChain

variable {eps : ℤ} {L : ℕ} {u : Fin (L + 1) → ℕ} {m : Fin L → ℕ}

/-- Easy half of (b): a `3^a` endpoint ratio puts the offset sum on
the lattice (`s = −A`, `t = L + a`). -/
theorem onLattice_of_three_pow (hc : IsBackwardChain eps u m)
    {a : ℕ} (ha : u (Fin.last L) = 3 ^ a * u 0) :
    OnLattice (chainOffsetSum eps u m) := by
  refine ⟨-(chainHeight m : ℤ), (L : ℤ) + (a : ℤ), ?_⟩
  have h0 : (0 : ℝ) < (u 0 : ℝ) := by exact_mod_cast hc.pos 0
  have hdiv : ((u (Fin.last L) : ℕ) : ℝ) / (u 0 : ℝ) = 3 ^ a := by
    rw [ha]; push_cast; field_simp
  rw [hc.chainOffsetSum_eq, hdiv, Real.logb_pow]
  push_cast
  ring

/-- **(b), main dichotomy** (_proof.md §3): the offset sum of a
backward chain lies on the 2-3 lattice iff `u_{L+1} = 3^a·u_1` for
some `a ≥ 0`. -/
theorem onLattice_iff_three_pow (heps : eps = 1 ∨ eps = -1)
    (hc : IsBackwardChain eps u m) :
    OnLattice (chainOffsetSum eps u m) ↔ ∃ a : ℕ, u (Fin.last L) = 3 ^ a * u 0 := by
  constructor
  · intro hlat
    rcases Nat.eq_zero_or_pos L with hL | hL
    · subst hL
      exact ⟨0, by rw [show (Fin.last 0 : Fin 1) = 0 from rfl, pow_zero, one_mul]⟩
    · obtain ⟨s, t, hst⟩ := hlat
      rw [hc.chainOffsetSum_eq] at hst
      have hlast : (0 : ℝ) < (u (Fin.last L) : ℝ) := by exact_mod_cast hc.pos (Fin.last L)
      have h0 : (0 : ℝ) < (u 0 : ℝ) := by exact_mod_cast hc.pos 0
      have hlogb : Real.logb 2 ((u (Fin.last L) : ℝ) / (u 0 : ℝ)) =
          ((s + chainHeight m : ℤ) : ℝ) + ((t - L : ℤ) : ℝ) * Real.logb 2 3 := by
        push_cast
        linarith [hst]
      have hrpow : (2 : ℝ) ^ (Real.logb 2 ((u (Fin.last L) : ℝ) / (u 0 : ℝ))) =
          (2 : ℝ) ^ (((s + chainHeight m : ℤ) : ℝ) + ((t - L : ℤ) : ℝ) * Real.logb 2 3) := by
        rw [hlogb]
      rw [Real.rpow_logb (by norm_num) (by norm_num) (by positivity),
        Real.rpow_add (by norm_num), Real.rpow_intCast,
        mul_comm (((t - L : ℤ) : ℝ)) (Real.logb 2 3),
        Real.rpow_mul (by norm_num),
        Real.rpow_logb (by norm_num) (by norm_num) (by norm_num),
        Real.rpow_intCast] at hrpow
      have hratio : ((u (Fin.last L) : ℕ) : ℝ) =
          2 ^ (s + (chainHeight m : ℤ)) * 3 ^ (t - (L : ℤ)) * ((u 0 : ℕ) : ℝ) := by
        rw [div_eq_iff h0.ne'] at hrpow
        linear_combination hrpow
      exact odd_eq_three_pow_of_eq_zpow (hc.odd _) (hc.odd 0)
        (hc.three_not_dvd_head heps hL) hratio
  · rintro ⟨a, ha⟩
    exact hc.onLattice_of_three_pow ha

/-- The tail exponent is forced: `a = v3(u_{L+1})` whenever `3 ∤ u_1`
(the card's "necessarily a = v3(u_{L+1})"; the hypothesis holds for
every `L ≥ 1` chain by `three_not_dvd_head`). -/
theorem tail_exponent_eq_padicValNat (hc : IsBackwardChain eps u m)
    (h3 : ¬ 3 ∣ u 0) {a : ℕ} (ha : u (Fin.last L) = 3 ^ a * u 0) :
    a = padicValNat 3 (u (Fin.last L)) := by
  haveI : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
  have h0 : u 0 ≠ 0 := by have := hc.pos 0; omega
  rw [ha, padicValNat.mul (pow_ne_zero _ (by norm_num)) h0,
    padicValNat.prime_pow, padicValNat.eq_zero_of_not_dvd h3, add_zero]

/-- **(b), fertile case**: if `3 ∤ u_{L+1}` (the chain is
extendable), on-lattice iff CLOSED (`u_{L+1} = u_1`). -/
theorem onLattice_iff_closed (heps : eps = 1 ∨ eps = -1)
    (hc : IsBackwardChain eps u m) (hf : ¬ 3 ∣ u (Fin.last L)) :
    OnLattice (chainOffsetSum eps u m) ↔ u (Fin.last L) = u 0 := by
  rw [hc.onLattice_iff_three_pow heps]
  constructor
  · rintro ⟨a, ha⟩
    match a, ha with
    | 0, ha => simpa using ha
    | a + 1, ha =>
        exact absurd ⟨3 ^ a * u 0, by rw [ha]; ring⟩ hf
  · intro hclosed
    exact ⟨0, by simpa using hclosed⟩

/-- **(b), tail case**: on-lattice non-closed chains are exactly the
chains ending at `u_{L+1} = 3^a·u_1`, `a ≥ 1` (a sterile endpoint,
which terminates the chain by `sterile_no_step`). -/
theorem onLattice_ne_iff_tail (heps : eps = 1 ∨ eps = -1)
    (hc : IsBackwardChain eps u m) :
    (OnLattice (chainOffsetSum eps u m) ∧ u (Fin.last L) ≠ u 0) ↔
      ∃ a : ℕ, 1 ≤ a ∧ u (Fin.last L) = 3 ^ a * u 0 := by
  rw [hc.onLattice_iff_three_pow heps]
  constructor
  · rintro ⟨⟨a, ha⟩, hne⟩
    match a, ha with
    | 0, ha => exact absurd (by simpa using ha) hne
    | a + 1, ha => exact ⟨a + 1, by omega, ha⟩
  · rintro ⟨a, ha1, ha⟩
    have h0 := hc.pos 0
    refine ⟨⟨a, ha⟩, ?_⟩
    rw [ha]
    have h3a : 3 ≤ 3 ^ a := by
      calc (3 : ℕ) = 3 ^ 1 := (pow_one 3).symm
      _ ≤ 3 ^ a := Nat.pow_le_pow_right (by norm_num) ha1
    nlinarith [h0, h3a]

end IsBackwardChain

/-! ## (d) Chains read backwards are Syracuse orbits (_proof.md §5)

The forward odd map of the +1 family, `f_{+1}(w) = (3w+1)/2^{v2(3w+1)}`,
is the frozen core's `syracuse`. Reading a +1 backward chain
backwards is a Syracuse orbit; closed chains are Syracuse cycles. -/

namespace IsBackwardChain

variable {L : ℕ} {u : Fin (L + 1) → ℕ} {m : Fin L → ℕ}

/-- Chain steps of the +1 system, read backwards, are Syracuse
steps: `syracuse (u_{i+1}) = u_i` ("closed chains are exactly the
cycles of the forward odd map … read the chain backwards", +1
case). -/
theorem syracuse_succ (hc : IsBackwardChain 1 u m) (i : Fin L) :
    syracuse (u i.succ) = u i.castSucc := by
  have hstep := hc.step i
  have hnat : 3 * u i.succ + 1 = 2 ^ m i * u i.castSucc := by
    have hZ : (3 * (u i.succ : ℤ) + 1 : ℤ) = 2 ^ m i * (u i.castSucc : ℤ) := by
      linarith [hstep]
    exact_mod_cast hZ
  rw [syracuse, hnat, oddPart_two_pow_mul (hc.odd i.castSucc)]

/-- Iterating `syracuse` down a +1 chain: `syracuse^[j]` carries
position `i + j` to position `i`. -/
theorem syracuse_iterate (hc : IsBackwardChain 1 u m) :
    ∀ (j i : ℕ) (h : i + j ≤ L),
      syracuse^[j] (u ⟨i + j, by omega⟩) = u ⟨i, by omega⟩ := by
  intro j
  induction j with
  | zero => intro i h; simp
  | succ j ih =>
      intro i h
      have hstep : syracuse (u ⟨i + j + 1, by omega⟩) = u ⟨i + j, by omega⟩ :=
        hc.syracuse_succ ⟨i + j, by omega⟩
      rw [Function.iterate_succ_apply]
      have hidx : (⟨i + (j + 1), by omega⟩ : Fin (L + 1)) = ⟨i + j + 1, by omega⟩ := rfl
      rw [hidx, hstep]
      exact ih i (by omega)

end IsBackwardChain

/-- **(d)** (_proof.md §5): a non-root CLOSED on-lattice relation in
the +1 cut family exists iff the `3n+1` odd map (the frozen core's
`syracuse`) has a nontrivial cycle -- an odd `x > 1` with
`syracuse^[p] x = x` for some `p ≥ 1`. (`OnLattice` on the left is
redundant given closedness, by (b); it is kept because the prose
quantifies over "closed ON-LATTICE relations".) -/
theorem closed_nonroot_iff_syracuse_cycle :
    (∃ (L : ℕ) (u : Fin (L + 1) → ℕ) (m : Fin L → ℕ),
        1 ≤ L ∧ IsBackwardChain 1 u m ∧ u (Fin.last L) = u 0 ∧ u 0 ≠ 1 ∧
          OnLattice (chainOffsetSum 1 u m)) ↔
      ∃ x : ℕ, Odd x ∧ 1 < x ∧ ∃ p : ℕ, 1 ≤ p ∧ syracuse^[p] x = x := by
  constructor
  · rintro ⟨L, u, m, hL, hc, hclosed, hroot, -⟩
    refine ⟨u 0, hc.odd 0, ?_, L, hL, ?_⟩
    · have := hc.pos 0
      omega
    · have hiter := hc.syracuse_iterate L 0 (by omega)
      have hidx : (⟨0 + L, by omega⟩ : Fin (L + 1)) = Fin.last L := by
        ext; simp [Fin.last]
      have hidx0 : (⟨0, by omega⟩ : Fin (L + 1)) = 0 := by
        ext; simp
      rw [hidx, hidx0, hclosed] at hiter
      exact hiter
  · rintro ⟨x, hodd, hx1, p, hp, hcyc⟩
    have hoddit : ∀ k, Odd (syracuse^[k] x) := by
      intro k
      cases k with
      | zero => simpa using hodd
      | succ k => rw [Function.iterate_succ_apply']; exact L25.syracuse_odd _
    set u : Fin (p + 1) → ℕ := fun i => syracuse^[p - i.val] x with hu
    set m : Fin p → ℕ :=
      fun i => padicValNat 2 (3 * syracuse^[p - i.val - 1] x + 1) with hm
    have hchain : IsBackwardChain 1 u m := by
      refine ⟨fun i => hoddit _, fun i => ?_, fun i => ?_⟩
      · -- m i ≥ 1: 3w + 1 is even for odd w
        have hwodd : Odd (syracuse^[p - i.val - 1] x) := hoddit _
        have hdvd : 2 ∣ 3 * syracuse^[p - i.val - 1] x + 1 := by
          rcases hwodd with ⟨j, hj⟩
          exact ⟨3 * j + 2, by omega⟩
        exact one_le_padicValNat_of_dvd (by omega) hdvd
      · -- the step equation, from 2^{v2(3w+1)}·oddPart(3w+1) = 3w+1
        have hwodd : Odd (syracuse^[p - i.val - 1] x) := hoddit _
        have hsucc_val : syracuse^[p - (i.val + 1)] x = syracuse^[p - i.val - 1] x := rfl
        have hpi : p - i.val = (p - i.val - 1) + 1 := by
          have := i.isLt
          omega
        have hcast_val : syracuse^[p - i.val] x =
            syracuse (syracuse^[p - i.val - 1] x) := by
          conv_lhs => rw [hpi]
          rw [Function.iterate_succ_apply']
        have hexact : 2 ^ padicValNat 2 (3 * syracuse^[p - i.val - 1] x + 1) *
            syracuse (syracuse^[p - i.val - 1] x) =
              3 * syracuse^[p - i.val - 1] x + 1 := by
          rw [syracuse]
          exact two_pow_padicValNat_mul_oddPart _
        show 3 * ((syracuse^[p - (i.val + 1)] x : ℕ) : ℤ) =
            2 ^ padicValNat 2 (3 * syracuse^[p - i.val - 1] x + 1) *
              ((syracuse^[p - i.val] x : ℕ) : ℤ) - 1
        rw [hsucc_val, hcast_val]
        have hZ : (2 ^ padicValNat 2 (3 * syracuse^[p - i.val - 1] x + 1) *
            syracuse (syracuse^[p - i.val - 1] x) : ℤ) =
              3 * (syracuse^[p - i.val - 1] x : ℤ) + 1 := by
          exact_mod_cast hexact
        linarith [hZ]
    have hclosed : u (Fin.last p) = u 0 := by
      show syracuse^[p - p] x = syracuse^[p - 0] x
      rw [Nat.sub_self, Nat.sub_zero]
      simpa using hcyc.symm
    refine ⟨p, u, m, hp, hchain, hclosed, ?_, ?_⟩
    · show syracuse^[p - 0] x ≠ 1
      rw [Nat.sub_zero, hcyc]
      omega
    · exact hchain.onLattice_of_three_pow (a := 0)
        (by rw [hclosed, pow_zero, one_mul])

namespace L153

/-! ## Tail witnesses on both signs (_proof.md §4) -/

/-- The +1-side 3-power tail `1 → 5 → 3` (m = 4, 1): a genuine
backward chain of the `3n+1` system. -/
theorem tailWitnessPos_isChain : IsBackwardChain 1 ![1, 5, 3] ![4, 1] :=
  ⟨by decide, by decide, by decide⟩

/-- `1 → 5 → 3` ends at `3 = 3^1·1`: an on-lattice NON-CLOSED chain
(the counterexample that rescoped the pre-audit "on-lattice iff
closed" headline; product `27/32 = 3^3·2^{−5}`). -/
theorem tailWitnessPos_tail :
    (![1, 5, 3] : Fin 3 → ℕ) (Fin.last 2) = 3 ^ 1 * (![1, 5, 3] : Fin 3 → ℕ) 0 ∧
      (![1, 5, 3] : Fin 3 → ℕ) (Fin.last 2) ≠ (![1, 5, 3] : Fin 3 → ℕ) 0 := by
  constructor <;> decide

/-- The `1 → 5 → 3` tail's product is `27/32 = 3^3·2^{−5}` exactly. -/
theorem tailWitnessPos_prod : chainProd 1 ![1, 5, 3] ![4, 1] = 27 / 32 := by
  rw [tailWitnessPos_isChain.chainProd_eq,
    show (![1, 5, 3] : Fin 3 → ℕ) (Fin.last 2) = 3 from rfl,
    show (![1, 5, 3] : Fin 3 → ℕ) 0 = 1 from rfl,
    show chainHeight ![4, 1] = 5 from by decide]
  norm_num

/-- The −1-side 3-power tail `1 → 3` (m = 3): product `9/8`, the
same lattice value as the `{5,7}` closed relation -- lattice VALUES
do not distinguish closed from tail relations. -/
theorem tailWitnessNeg_isChain : IsBackwardChain (-1) ![1, 3] ![3] :=
  ⟨by decide, by decide, by decide⟩

/-- `1 → 3` ends at `3 = 3^1·1`: an on-lattice NON-CLOSED chain on
the −1 side. -/
theorem tailWitnessNeg_tail :
    (![1, 3] : Fin 2 → ℕ) (Fin.last 1) = 3 ^ 1 * (![1, 3] : Fin 2 → ℕ) 0 ∧
      (![1, 3] : Fin 2 → ℕ) (Fin.last 1) ≠ (![1, 3] : Fin 2 → ℕ) 0 := by
  constructor <;> decide

/-- The `1 → 3` tail's product is `9/8` exactly. -/
theorem tailWitnessNeg_prod : chainProd (-1) ![1, 3] ![3] = 9 / 8 := by
  rw [tailWitnessNeg_isChain.chainProd_eq,
    show (![1, 3] : Fin 2 → ℕ) (Fin.last 1) = 3 from rfl,
    show (![1, 3] : Fin 2 → ℕ) 0 = 1 from rfl,
    show chainHeight ![3] = 3 from by decide]
  norm_num

/-! ## (c) The explicit relations (_proof.md §4) -/

/-- −1 root relation `1 → 1` (m = 1). -/
theorem negRoot_isChain : IsBackwardChain (-1) ![1, 1] ![1] :=
  ⟨by decide, by decide, by decide⟩

/-- The −1 root relation `1 → 1` is CLOSED (`u_end = u_1 = 1`). -/
theorem negRoot_closed :
    (![1, 1] : Fin 2 → ℕ) (Fin.last 1) = (![1, 1] : Fin 2 → ℕ) 0 := by
  decide

/-- −1 root offset `log₂(3/2) = log₂3 − 1` ((c)). -/
theorem negRoot_offset : chainOffsetSum (-1) ![1, 1] ![1] = Real.logb 2 3 - 1 := by
  rw [negRoot_isChain.chainOffsetSum_eq,
    show (![1, 1] : Fin 2 → ℕ) (Fin.last 1) = 1 from rfl,
    show (![1, 1] : Fin 2 → ℕ) 0 = 1 from rfl,
    show chainHeight ![1] = 1 from by decide]
  norm_num [Real.logb_one]

/-- +1 mirror root relation `1 → 1` (m = 2): the value-pin at 1
exists on BOTH signs ((c)). -/
theorem posRoot_isChain : IsBackwardChain 1 ![1, 1] ![2] :=
  ⟨by decide, by decide, by decide⟩

/-- The +1 mirror root relation `1 → 1` is CLOSED. -/
theorem posRoot_closed :
    (![1, 1] : Fin 2 → ℕ) (Fin.last 1) = (![1, 1] : Fin 2 → ℕ) 0 := by
  decide

/-- +1 root offset `log₂(3/4) = log₂3 − 2` ((c)). -/
theorem posRoot_offset : chainOffsetSum 1 ![1, 1] ![2] = Real.logb 2 3 - 2 := by
  rw [posRoot_isChain.chainOffsetSum_eq,
    show (![1, 1] : Fin 2 → ℕ) (Fin.last 1) = 1 from rfl,
    show (![1, 1] : Fin 2 → ℕ) 0 = 1 from rfl,
    show chainHeight ![2] = 2 from by decide]
  norm_num [Real.logb_one]

/-- −1 non-root closed relation `5 → 7 → 5` (m = 2, 1). -/
theorem fiveSeven_isChain : IsBackwardChain (-1) ![5, 7, 5] ![2, 1] :=
  ⟨by decide, by decide, by decide⟩

/-- `5 → 7 → 5` is CLOSED (`u_end = u_1 = 5`). -/
theorem fiveSeven_closed :
    (![5, 7, 5] : Fin 3 → ℕ) (Fin.last 2) = (![5, 7, 5] : Fin 3 → ℕ) 0 := by
  decide

/-- `(1 + 1/20)(1 + 1/14) = 9/8` exactly ((c)). -/
theorem fiveSeven_prod : chainProd (-1) ![5, 7, 5] ![2, 1] = 9 / 8 := by
  rw [fiveSeven_isChain.chainProd_eq,
    show (![5, 7, 5] : Fin 3 → ℕ) (Fin.last 2) = 5 from rfl,
    show (![5, 7, 5] : Fin 3 → ℕ) 0 = 5 from rfl,
    show chainHeight ![2, 1] = 3 from by decide]
  norm_num

/-- `5 → 7 → 5` offset sum `2·log₂3 − 3` ((c)). -/
theorem fiveSeven_offset :
    chainOffsetSum (-1) ![5, 7, 5] ![2, 1] = 2 * Real.logb 2 3 - 3 := by
  rw [fiveSeven_isChain.chainOffsetSum_eq,
    show (![5, 7, 5] : Fin 3 → ℕ) (Fin.last 2) = 5 from rfl,
    show (![5, 7, 5] : Fin 3 → ℕ) 0 = 5 from rfl,
    show chainHeight ![2, 1] = 3 from by decide]
  norm_num [Real.logb_one]

/-- The −1 17-cycle as a backward chain: odd members
`17, 91, 61, 41, 55, 37, 25`, heights `4, 1, 1, 2, 1, 1, 1`
(A = 11). -/
theorem seventeenCycle_isChain :
    IsBackwardChain (-1) ![17, 91, 61, 41, 55, 37, 25, 17] ![4, 1, 1, 2, 1, 1, 1] :=
  ⟨by decide, by decide, by decide⟩

/-- The 17-cycle chain is CLOSED (`u_end = u_1 = 17`). -/
theorem seventeenCycle_closed :
    (![17, 91, 61, 41, 55, 37, 25, 17] : Fin 8 → ℕ) (Fin.last 7) =
      (![17, 91, 61, 41, 55, 37, 25, 17] : Fin 8 → ℕ) 0 := by
  decide

/-- 17-cycle product `2187/2048 = 3^7·2^{−11}` exactly ((c)). -/
theorem seventeenCycle_prod :
    chainProd (-1) ![17, 91, 61, 41, 55, 37, 25, 17] ![4, 1, 1, 2, 1, 1, 1] =
      2187 / 2048 := by
  rw [seventeenCycle_isChain.chainProd_eq,
    show (![17, 91, 61, 41, 55, 37, 25, 17] : Fin 8 → ℕ) (Fin.last 7) = 17 from rfl,
    show (![17, 91, 61, 41, 55, 37, 25, 17] : Fin 8 → ℕ) 0 = 17 from rfl,
    show chainHeight ![4, 1, 1, 2, 1, 1, 1] = 11 from by decide]
  norm_num

/-- 17-cycle offset sum `7·log₂3 − 11` ((c)). -/
theorem seventeenCycle_offset :
    chainOffsetSum (-1) ![17, 91, 61, 41, 55, 37, 25, 17] ![4, 1, 1, 2, 1, 1, 1] =
      7 * Real.logb 2 3 - 11 := by
  rw [seventeenCycle_isChain.chainOffsetSum_eq,
    show (![17, 91, 61, 41, 55, 37, 25, 17] : Fin 8 → ℕ) (Fin.last 7) = 17 from rfl,
    show (![17, 91, 61, 41, 55, 37, 25, 17] : Fin 8 → ℕ) 0 = 17 from rfl,
    show chainHeight ![4, 1, 1, 2, 1, 1, 1] = 11 from by decide]
  norm_num [Real.logb_one]

/-! ## The claim -/

/-- **Claim L153 (offset sum telescope)**: every named statement part
delivered -- (a) by `chainProd_eq`/`chainOffsetSum_eq`, (b) by the
`onLattice_*` dichotomy family and `sterile_no_step`, (c) by the
kernel-checked relation pins above, (d) by
`closed_nonroot_iff_syracuse_cycle`, and the both-sign tails by the
two tail witnesses. -/
theorem claim : statement :=
  ⟨fun _ _ _ _ hc => ⟨hc.chainProd_eq, hc.chainOffsetSum_eq⟩,
    fun _ _ _ _ heps hc =>
      ⟨hc.onLattice_iff_three_pow heps, hc.onLattice_iff_closed heps,
        hc.onLattice_ne_iff_tail heps⟩,
    fun _ heps _ h3 => sterile_no_step heps h3,
    ⟨⟨negRoot_isChain, negRoot_closed, negRoot_offset⟩,
      ⟨posRoot_isChain, posRoot_closed, posRoot_offset⟩,
      ⟨fiveSeven_isChain, fiveSeven_closed, fiveSeven_prod, fiveSeven_offset⟩,
      ⟨seventeenCycle_isChain, seventeenCycle_closed, seventeenCycle_prod,
        seventeenCycle_offset⟩,
      ⟨tailWitnessNeg_isChain, tailWitnessNeg_tail.2, tailWitnessNeg_prod⟩⟩,
    closed_nonroot_iff_syracuse_cycle,
    ⟨2, ![1, 5, 3], ![4, 1], tailWitnessPos_isChain, 1, le_rfl,
        tailWitnessPos_tail.1⟩,
    ⟨1, ![1, 3], ![3], tailWitnessNeg_isChain, 1, le_rfl,
        tailWitnessNeg_tail.1⟩⟩

end L153

end Collatz
