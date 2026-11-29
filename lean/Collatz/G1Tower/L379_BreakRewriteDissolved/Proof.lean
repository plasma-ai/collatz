/-
Collatz/G1Tower/L379_BreakRewriteDissolved/Proof.lean -- proof of claim L379.

Wiki claim: wiki/theory/g1_tower/L379_break_rewrite_dissolved (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Hop calculus (THEOREM U): `T^k(2^k m - 1) = 3^k m - 1` (`T_odd_run`) and
  `T^k(2^k u) = u` (`T_even_run`) give the hop facts (`hop_facts`), the
  identity `m' 2^(d'+v) = 3^d m + (2^v - 1)` and the factor window
  (`thmU_holds`); the twin lane is the mirror (`twinU_holds`).
* Telescope (LEMMA A-dagger): induction on the chain length for the carry
  pile (`chainC_succ`, `telescope_nat`), the index identity
  (`index_identity`) and the real product form (`telescope_real`), with
  `P > 1` and the per-hop carry ratio from the window.
* Returns and cycles: on a mantissa return `2^A = 3^D P`, so
  `A - D L3 = log2 P` (`return_eq`, `return_ledger`); this gives K-dagger
  (`kDagger_holds`) and, with `2 W <= D + n_1` and the product shift along a
  cycle, S-dagger including deficit pinning (`sDagger_holds`).
* Archimedean side: `log P < sum (f_i - 1) < sum 1/x_{i+1}`
  (`log_chainP_lt_sum`, `cycle_upper`); Diophantine side: the L376 fenced
  measure `kappa = 57` and the L328 measure EIM(14.3, 360, 1), read at
  `p = A`, `q = D` (`logP_lower_fenced`, `logP_lower_unfenced`). Together
  they give the fenced thresholds 80 and 662 (`thresholds_holds`, the
  numerics by `decide +kernel` on integers), E1 (`eimE1_holds`) and E3
  (`eimE3_holds`).
* Steering read (`rDagger_holds`): the logarithm of the telescope at each
  cut with the tight/break budget.
* Realization (LEMMA L-dagger): the converse hop (`hop_conv`) gives the
  last-hop peel (`realizes_succ`); induction on the word length shows the
  realizing mantissas are exactly the odd members of one class mod `3^D`
  (`realizes_class`, `step_class`, `modeq_inv`), and the Chinese remainder
  theorem gives the odd class mod `2 * 3^D` (`lDagger_holds`).
* Census: a kernel-computable hop (`v2c`, `hopC`) is proved equal to
  `hopNext` on odd points, a fuelled search is proved sound for the
  all-deep first return (`srch_spec`), and the search over every
  `x_0 = 4i + 3 < 2*10^6` is a block of kernel checks (`chunk_0` to
  `chunk_30`, combined in `chk_all`); the
  four witnesses are checked directly (`census_holds`).
-/
import Collatz.G1Tower.L379_BreakRewriteDissolved.Statement
import Collatz.G1Tower.L328_Rhin87EffectiveMeasure.Proof
import Collatz.G1Tower.L376_NoU1ReturnPw.Proof

namespace Collatz.L379

open Collatz

/-! ## Elementary facts on `T` runs and 2-adic cofactors -/

theorem T_odd_run (k m y : ℕ) (h : y + 1 = 2 ^ k * m) : collatzT^[k] y + 1 = 3 ^ k * m := by
  induction k generalizing m y with
  | zero => simpa using h
  | succ k ih =>
    have h2 : y + 1 = 2 * (2 ^ k * m) := by rw [h]; ring
    have hodd : y % 2 = 1 := by omega
    rw [Function.iterate_succ_apply, collatzT_of_odd hodd]
    have h3 : (3 * y + 1) / 2 + 1 = 2 ^ k * (3 * m) := by
      have : 2 ^ k * (3 * m) = 3 * (2 ^ k * m) := by ring
      rw [this]; omega
    rw [ih (3 * m) _ h3]; ring

theorem T_even_run (k u : ℕ) : collatzT^[k] (2 ^ k * u) = u := by
  induction k generalizing u with
  | zero => simp
  | succ k ih =>
    rw [Function.iterate_succ_apply]
    have h2 : 2 ^ (k + 1) * u = 2 * (2 ^ k * u) := by ring
    have : collatzT (2 ^ (k + 1) * u) = 2 ^ k * u := by
      rw [h2, collatzT_of_even (by omega)]; omega
    rw [this, ih]

theorem two_pow_mul_cofactor (n : ℕ) : 2 ^ padicValNat 2 n * (n / 2 ^ padicValNat 2 n) = n := by
  rw [Nat.mul_div_cancel' pow_padicValNat_dvd]

theorem cofactor_odd (n : ℕ) (hn : n ≠ 0) : n / 2 ^ padicValNat 2 n % 2 = 1 := by
  by_contra hcon
  have hev : 2 ∣ n / 2 ^ padicValNat 2 n := by omega
  have h := two_pow_mul_cofactor n
  obtain ⟨c, hc⟩ := hev
  have hdvd : 2 ^ (padicValNat 2 n + 1) ∣ n := by
    refine ⟨c, ?_⟩
    calc n = 2 ^ padicValNat 2 n * (n / 2 ^ padicValNat 2 n) := h.symm
      _ = 2 ^ padicValNat 2 n * (2 * c) := by rw [hc]
      _ = 2 ^ (padicValNat 2 n + 1) * c := by ring
  exact pow_succ_padicValNat_not_dvd hn hdvd

theorem one_le_padicValNat_two (n : ℕ) (hn : n ≠ 0) (h2 : n % 2 = 0) : 1 ≤ padicValNat 2 n :=
  one_le_padicValNat_of_dvd hn (by omega)

/-! ## THEOREM U, plus lane -/

theorem depth_facts (x : ℕ) (hx : x % 2 = 1) :
    1 ≤ depth x ∧ x + 1 = 2 ^ depth x * mantissa x ∧ mantissa x % 2 = 1 := by
  refine ⟨one_le_padicValNat_two (x + 1) (by omega) (by omega), ?_, ?_⟩
  · exact (two_pow_mul_cofactor (x + 1)).symm
  · exact cofactor_odd (x + 1) (by omega)

theorem hop_facts (x : ℕ) (hx : x % 2 = 1) :
    collatzT^[depth x] x + 1 = 3 ^ depth x * mantissa x ∧ 1 ≤ hopV x ∧
      2 ^ hopV x * hopNext x + 1 = 3 ^ depth x * mantissa x ∧ hopNext x % 2 = 1 := by
  obtain ⟨hd, hxm, hmodd⟩ := depth_facts x hx
  have hz : collatzT^[depth x] x + 1 = 3 ^ depth x * mantissa x := T_odd_run _ _ _ hxm
  have hodd3 : (3 ^ depth x * mantissa x) % 2 = 1 := by
    rw [Nat.mul_mod, Nat.pow_mod]; simp [hmodd]
  have hzev : collatzT^[depth x] x % 2 = 0 := by omega
  have h3 : 3 ≤ 3 ^ depth x * mantissa x := by
    have h1 : 3 ≤ 3 ^ depth x := by
      calc 3 = 3 ^ 1 := by norm_num
        _ ≤ 3 ^ depth x := Nat.pow_le_pow_right (by norm_num) hd
    have h2 : 1 ≤ mantissa x := by omega
    nlinarith
  have hz0 : collatzT^[depth x] x ≠ 0 := by omega
  have hv : 1 ≤ hopV x := one_le_padicValNat_two _ hz0 hzev
  have hnext : hopNext x = collatzT^[depth x] x / 2 ^ hopV x := by
    unfold hopNext
    rw [add_comm, Function.iterate_add_apply]
    have := two_pow_mul_cofactor (collatzT^[depth x] x)
    have h2 : collatzT^[depth x] x = 2 ^ hopV x * (collatzT^[depth x] x / 2 ^ hopV x) := this.symm
    have key := T_even_run (hopV x) (collatzT^[depth x] x / 2 ^ hopV x)
    rw [← h2] at key
    exact key
  have hodd' : hopNext x % 2 = 1 := by rw [hnext]; exact cofactor_odd _ hz0
  have hmul : 2 ^ hopV x * hopNext x = collatzT^[depth x] x := by
    rw [hnext]; exact two_pow_mul_cofactor _
  exact ⟨hz, hv, by omega, hodd'⟩

theorem thmU_holds : thmU := by
  intro x hx
  obtain ⟨hd, hxm, hmodd⟩ := depth_facts x hx
  obtain ⟨hz, hv, hrel, hodd'⟩ := hop_facts x hx
  obtain ⟨hd', hxm', hmodd'⟩ := depth_facts (hopNext x) hodd'
  refine ⟨hd, hmodd, hxm, hv, hz, hodd', ?_, ?_⟩
  · -- the hop identity
    have h1 : mantissa (hopNext x) * 2 ^ (depth (hopNext x) + hopV x) =
        2 ^ hopV x * (hopNext x + 1) := by
      rw [pow_add, hxm']; ring
    rw [h1]
    have h2 : 1 ≤ 2 ^ hopV x := Nat.one_le_two_pow
    zify [h2] at hrel ⊢
    linarith
  · -- the window
    set x' := hopNext x with hx'
    set p : ℝ := (2 : ℝ) ^ hopV x with hp
    have hp2 : 2 ≤ p := by
      calc (2 : ℝ) = 2 ^ 1 := by norm_num
        _ ≤ 2 ^ hopV x := pow_le_pow_right₀ (by norm_num) hv
    clear_value p
    have hN : (3 : ℝ) ^ depth x * (mantissa x : ℝ) = p * x' + 1 := by
      have : ((2 ^ hopV x * x' + 1 : ℕ) : ℝ) = ((3 ^ depth x * mantissa x : ℕ) : ℝ) := by rw [hrel]
      push_cast at this
      rw [← hp] at this
      linarith
    have hx1 : (1 : ℝ) ≤ x' := by
      have : 1 ≤ x' := by omega
      exact_mod_cast this
    have hpos : 0 < p * x' + 1 := by positivity
    unfold hopFactor
    rw [← hp, hN]
    refine ⟨?_, ?_, ?_⟩
    · have : 1 / (2 * (x' : ℝ) + 1) ≤ (p - 1) / (p * x' + 1) := by
        rw [div_le_div_iff₀ (by positivity) hpos]
        nlinarith
      linarith
    · have : (p - 1) / (p * x' + 1) < 1 / (x' : ℝ) := by
        rw [div_lt_div_iff₀ hpos (by positivity)]
        nlinarith
      linarith
    · constructor
      · intro h
        have h' : (p - 1) / (p * x' + 1) = 1 / (2 * (x' : ℝ) + 1) := by linarith
        rw [div_eq_div_iff hpos.ne' (by positivity)] at h'
        have hp2' : p = 2 := by nlinarith
        have : (2 : ℝ) ^ hopV x = 2 ^ 1 := by rw [← hp, hp2']; norm_num
        have := Nat.pow_right_injective (le_refl 2) (by exact_mod_cast this : 2 ^ hopV x = 2 ^ 1)
        exact this
      · intro h
        have : p = 2 := by rw [hp, h]; norm_num
        rw [this]
        have hx0 : (x' : ℝ) ≠ 0 := by positivity
        field_simp
        ring

/-! ## THEOREM U, twin lane -/

theorem twinT_of_even {n : ℕ} (h : n % 2 = 0) : twinT n = n / 2 := by
  simp [twinT, h]

theorem twinT_of_odd {n : ℕ} (h : n % 2 = 1) : twinT n = (3 * n - 1) / 2 := by
  simp [twinT, h]

theorem twinT_odd_run (k m y : ℕ) (h : y = 2 ^ k * m + 1) : twinT^[k] y = 3 ^ k * m + 1 := by
  induction k generalizing m y with
  | zero => simpa using h
  | succ k ih =>
    have h2 : y = 2 * (2 ^ k * m) + 1 := by rw [h]; ring
    have hodd : y % 2 = 1 := by omega
    rw [Function.iterate_succ_apply]
    have hT : twinT y = 2 ^ k * (3 * m) + 1 := by
      have : 2 ^ k * (3 * m) = 3 * (2 ^ k * m) := by ring
      rw [this]
      rw [twinT_of_odd hodd]; omega
    rw [hT, ih (3 * m) _ rfl]; ring

theorem twinT_even_run (k u : ℕ) : twinT^[k] (2 ^ k * u) = u := by
  induction k generalizing u with
  | zero => simp
  | succ k ih =>
    rw [Function.iterate_succ_apply]
    have h2 : 2 ^ (k + 1) * u = 2 * (2 ^ k * u) := by ring
    have : twinT (2 ^ (k + 1) * u) = 2 ^ k * u := by
      rw [twinT_of_even (by omega)]; omega
    rw [this, ih]

theorem twinU_holds : twinU := by
  intro x hx hx1
  have hx0 : x - 1 ≠ 0 := by omega
  have hd : 1 ≤ twinDepth x := one_le_padicValNat_two (x - 1) hx0 (by omega)
  have hxm : x - 1 = 2 ^ twinDepth x * twinMantissa x := (two_pow_mul_cofactor (x - 1)).symm
  have hmodd : twinMantissa x % 2 = 1 := cofactor_odd (x - 1) hx0
  have hz : twinT^[twinDepth x] x = 3 ^ twinDepth x * twinMantissa x + 1 :=
    twinT_odd_run _ _ _ (by omega)
  have hodd3 : (3 ^ twinDepth x * twinMantissa x) % 2 = 1 := by
    rw [Nat.mul_mod, Nat.pow_mod]; simp [hmodd]
  have hzev : twinT^[twinDepth x] x % 2 = 0 := by omega
  have hz0 : twinT^[twinDepth x] x ≠ 0 := by omega
  have hv : 1 ≤ twinHopV x := one_le_padicValNat_two _ hz0 hzev
  have hnext : twinHopNext x = twinT^[twinDepth x] x / 2 ^ twinHopV x := by
    unfold twinHopNext
    rw [add_comm, Function.iterate_add_apply]
    have := two_pow_mul_cofactor (twinT^[twinDepth x] x)
    have h2 : twinT^[twinDepth x] x =
        2 ^ twinHopV x * (twinT^[twinDepth x] x / 2 ^ twinHopV x) := this.symm
    have key := twinT_even_run (twinHopV x) (twinT^[twinDepth x] x / 2 ^ twinHopV x)
    rw [← h2] at key
    exact key
  have hodd' : twinHopNext x % 2 = 1 := by rw [hnext]; exact cofactor_odd _ hz0
  have hmul : 2 ^ twinHopV x * twinHopNext x = twinT^[twinDepth x] x := by
    rw [hnext]; exact two_pow_mul_cofactor _
  have hxm' : twinHopNext x - 1 = 2 ^ twinDepth (twinHopNext x) * twinMantissa (twinHopNext x) :=
    (two_pow_mul_cofactor _).symm
  have h1 : twinMantissa (twinHopNext x) * 2 ^ (twinDepth (twinHopNext x) + twinHopV x) =
      2 ^ twinHopV x * (twinHopNext x - 1) := by
    rw [pow_add, hxm']; ring
  rw [h1]
  have hx'1 : 1 ≤ twinHopNext x := by omega
  have h2 : 1 ≤ 2 ^ twinHopV x := Nat.one_le_two_pow
  have h3 : 2 ^ twinHopV x * (twinHopNext x - 1) + 2 ^ twinHopV x =
      2 ^ twinHopV x * twinHopNext x := by
    rw [← Nat.mul_succ]; congr 1; omega
  omega

/-! ## Chains: the general telescope (LEMMA A-dagger) -/

theorem IsChain.mono {a : ℕ → ℕ} {W V : ℕ} (h : IsChain a W) (hV : V ≤ W) : IsChain a V :=
  ⟨h.1, fun i hi => h.2 i (by omega)⟩

theorem chain_odd {a : ℕ → ℕ} {W : ℕ} (h : IsChain a W) : ∀ i ≤ W, a i % 2 = 1 := by
  intro i
  induction i with
  | zero => intro _; exact h.1
  | succ i ih =>
    intro hi
    rw [h.2 i (by omega)]
    exact (hop_facts (a i) (ih (by omega))).2.2.2

theorem mantissa_pos {x : ℕ} (hx : x % 2 = 1) : 1 ≤ mantissa x := by
  obtain ⟨hd, hxm, hmodd⟩ := depth_facts x hx
  omega

theorem hopV_pos {x : ℕ} (hx : x % 2 = 1) : 1 ≤ hopV x := (hop_facts x hx).2.1

theorem depth_pos {x : ℕ} (hx : x % 2 = 1) : 1 ≤ depth x := (depth_facts x hx).1

theorem chainD_succ (a : ℕ → ℕ) (W : ℕ) : chainD a (W + 1) = chainD a W + depth (a W) := by
  unfold chainD; rw [Finset.sum_range_succ]

theorem chainA_succ (a : ℕ → ℕ) (W : ℕ) :
    chainA a (W + 1) = chainA a W + (depth (a (W + 1)) + hopV (a W)) := by
  unfold chainA; rw [Finset.sum_range_succ]

theorem chainX_succ (a : ℕ → ℕ) (W : ℕ) :
    chainX a (W + 1) = chainX a W + (hopV (a W) - 1) := by
  unfold chainX; rw [Finset.sum_range_succ]

theorem chainP_succ (a : ℕ → ℕ) (W : ℕ) :
    chainP a (W + 1) = chainP a W * hopFactor (a W) := by
  unfold chainP; rw [Finset.prod_range_succ]

theorem chainD_mono (a : ℕ → ℕ) {i W : ℕ} (h : i ≤ W) : chainD a i ≤ chainD a W := by
  unfold chainD
  exact Finset.sum_le_sum_of_subset (Finset.range_mono h)

theorem chainC_succ (a : ℕ → ℕ) (W : ℕ) :
    chainC a (W + 1) =
      3 ^ depth (a W) * chainC a W + 2 ^ chainA a W * (2 ^ hopV (a W) - 1) := by
  unfold chainC
  rw [Finset.sum_range_succ, Finset.mul_sum]
  have hsub : ∀ i ∈ Finset.range W,
      3 ^ (chainD a (W + 1) - chainD a (i + 1)) * 2 ^ chainA a i * (2 ^ hopV (a i) - 1) =
        3 ^ depth (a W) * (3 ^ (chainD a W - chainD a (i + 1)) * 2 ^ chainA a i *
          (2 ^ hopV (a i) - 1)) := by
    intro i hi
    have hle : chainD a (i + 1) ≤ chainD a W := chainD_mono a (by simpa using hi)
    have : chainD a (W + 1) - chainD a (i + 1) =
        depth (a W) + (chainD a W - chainD a (i + 1)) := by
      rw [chainD_succ]; omega
    rw [this, pow_add]; ring
  rw [Finset.sum_congr rfl hsub]
  simp

theorem hop_ident_nat {x : ℕ} (hx : x % 2 = 1) :
    mantissa (hopNext x) * 2 ^ (depth (hopNext x) + hopV x) =
      3 ^ depth x * mantissa x + (2 ^ hopV x - 1) := by
  obtain ⟨_, _, _, _, _, _, h, _⟩ := thmU_holds x hx
  exact h

theorem hopFactor_gt {x : ℕ} (hx : x % 2 = 1) : 1 < hopFactor x := by
  have hv := hopV_pos hx
  have hm : (1 : ℝ) ≤ mantissa x := by exact_mod_cast mantissa_pos hx
  have hp : (2 : ℝ) ≤ 2 ^ hopV x := by
    calc (2 : ℝ) = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ hopV x := pow_le_pow_right₀ (by norm_num) hv
  unfold hopFactor
  have : 0 < ((2 : ℝ) ^ hopV x - 1) / ((3 : ℝ) ^ depth x * (mantissa x : ℝ)) := by
    apply div_pos <;> [linarith; positivity]
  linarith

theorem hop_real {x : ℕ} (hx : x % 2 = 1) :
    (mantissa (hopNext x) : ℝ) * 2 ^ (depth (hopNext x) + hopV x) =
      3 ^ depth x * (mantissa x : ℝ) * hopFactor x := by
  have h := hop_ident_nat hx
  have h1 : 1 ≤ 2 ^ hopV x := Nat.one_le_two_pow
  have hm : (1 : ℝ) ≤ mantissa x := by exact_mod_cast mantissa_pos hx
  have hr : ((mantissa (hopNext x) * 2 ^ (depth (hopNext x) + hopV x) : ℕ) : ℝ) =
      ((3 ^ depth x * mantissa x + (2 ^ hopV x - 1) : ℕ) : ℝ) := by rw [h]
  push_cast [Nat.cast_sub h1] at hr
  rw [hr]
  unfold hopFactor
  have : (3 : ℝ) ^ depth x * (mantissa x : ℝ) ≠ 0 := by positivity
  field_simp

theorem telescope_nat {a : ℕ → ℕ} {W : ℕ} (h : IsChain a W) :
    mantissa (a W) * 2 ^ chainA a W = 3 ^ chainD a W * mantissa (a 0) + chainC a W := by
  induction W with
  | zero => simp [chainA, chainD, chainC]
  | succ W ih =>
    have ih := ih (h.mono (by omega))
    have hodd := chain_odd h W (by omega)
    have hid := hop_ident_nat hodd
    rw [← h.2 W (by omega)] at hid
    rw [chainA_succ, chainD_succ, chainC_succ,
      pow_add (2 : ℕ) (chainA a W), pow_add (3 : ℕ) (chainD a W)]
    calc mantissa (a (W + 1)) * (2 ^ chainA a W * 2 ^ (depth (a (W + 1)) + hopV (a W)))
        = 2 ^ chainA a W * (mantissa (a (W + 1)) * 2 ^ (depth (a (W + 1)) + hopV (a W))) := by
          ring
      _ = 2 ^ chainA a W * (3 ^ depth (a W) * mantissa (a W) + (2 ^ hopV (a W) - 1)) := by
          rw [hid]
      _ = 3 ^ depth (a W) * (mantissa (a W) * 2 ^ chainA a W) +
            2 ^ chainA a W * (2 ^ hopV (a W) - 1) := by ring
      _ = _ := by rw [ih]; ring

theorem index_identity {a : ℕ → ℕ} {W : ℕ} (h : IsChain a W) :
    chainA a W + depth (a 0) = chainD a W + depth (a W) + W + chainX a W := by
  induction W with
  | zero => simp [chainA, chainD, chainX]
  | succ W ih =>
    have ih := ih (h.mono (by omega))
    have hv := hopV_pos (chain_odd h W (by omega))
    rw [chainA_succ, chainD_succ, chainX_succ]
    omega

theorem telescope_real {a : ℕ → ℕ} {W : ℕ} (h : IsChain a W) :
    (mantissa (a W) : ℝ) * 2 ^ chainA a W = 3 ^ chainD a W * (mantissa (a 0) : ℝ) * chainP a W := by
  induction W with
  | zero => simp [chainA, chainD, chainP]
  | succ W ih =>
    have ih := ih (h.mono (by omega))
    have hodd := chain_odd h W (by omega)
    have hr := hop_real hodd
    rw [← h.2 W (by omega)] at hr
    rw [chainA_succ, chainD_succ, chainP_succ,
      pow_add (2 : ℝ) (chainA a W), pow_add (3 : ℝ) (chainD a W)]
    calc (mantissa (a (W + 1)) : ℝ) * (2 ^ chainA a W * 2 ^ (depth (a (W + 1)) + hopV (a W)))
        = 2 ^ chainA a W * ((mantissa (a (W + 1)) : ℝ) *
            2 ^ (depth (a (W + 1)) + hopV (a W))) := by ring
      _ = 2 ^ chainA a W * (3 ^ depth (a W) * (mantissa (a W) : ℝ) * hopFactor (a W)) := by
          rw [hr]
      _ = 3 ^ depth (a W) * ((mantissa (a W) : ℝ) * 2 ^ chainA a W) * hopFactor (a W) := by ring
      _ = _ := by rw [ih]; ring

theorem one_le_chainP {a : ℕ → ℕ} {W : ℕ} (h : IsChain a W) : 1 ≤ chainP a W := by
  induction W with
  | zero => simp [chainP]
  | succ W ih =>
    have ih := ih (h.mono (by omega))
    have hf := hopFactor_gt (chain_odd h W (by omega))
    rw [chainP_succ]
    nlinarith

theorem one_lt_chainP {a : ℕ → ℕ} {W : ℕ} (h : IsChain a W) (hW : 1 ≤ W) : 1 < chainP a W := by
  obtain ⟨V, rfl⟩ : ∃ V, W = V + 1 := ⟨W - 1, by omega⟩
  have h1 := one_le_chainP (h.mono (by omega : V ≤ V + 1))
  have hf := hopFactor_gt (chain_odd h V (by omega))
  rw [chainP_succ]
  nlinarith

theorem chainC_pos {a : ℕ → ℕ} {W : ℕ} (h : IsChain a W) (hW : 1 ≤ W) : 0 < chainC a W := by
  obtain ⟨V, rfl⟩ : ∃ V, W = V + 1 := ⟨W - 1, by omega⟩
  have hv := hopV_pos (chain_odd h V (by omega))
  rw [chainC_succ]
  have : 2 ≤ 2 ^ hopV (a V) := by
    calc 2 = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ hopV (a V) := Nat.pow_le_pow_right (by norm_num) hv
  have : 0 < 2 ^ chainA a V * (2 ^ hopV (a V) - 1) := by
    apply Nat.mul_pos (by positivity); omega
  omega

theorem carry_ratio_lt {x : ℕ} (hx : x % 2 = 1) :
    ((2 : ℝ) ^ hopV x - 1) / ((3 : ℝ) ^ depth x * (mantissa x : ℝ)) < 1 / (hopNext x : ℝ) := by
  obtain ⟨_, _, _, _, _, _, _, _, h2, _⟩ := thmU_holds x hx
  unfold hopFactor at h2
  linarith

theorem aDagger_holds : aDagger := by
  intro a W h hW
  refine ⟨⟨telescope_nat h, chainC_pos h hW⟩, index_identity h, ⟨?_, one_lt_chainP h hW⟩, ?_⟩
  · have := telescope_real h
    have h2 : (0 : ℝ) < 2 ^ chainA a W := by positivity
    field_simp
    linarith
  · intro i hi
    rw [h.2 i hi]
    exact carry_ratio_lt (chain_odd h i (by omega))

/-! ## Inputs from L328 and L376 -/

theorem L3_gt : (79 : ℝ) / 50 < L3 := by
  have h : Collatz.L328.window := Collatz.L328.claim.2.1
  have h1 := h.1
  unfold Collatz.L328.L3 at h1
  unfold L3
  linarith

theorem eim_L328 : ∀ p q : ℤ, 1 ≤ q → 1 / (360 * (q : ℝ) ^ (143 / 10 : ℝ)) < |L3 - (p : ℝ) / q| := by
  have h : Collatz.L328.measure := Collatz.L328.claim.1
  exact h

theorem fenced_L376 :
    ∀ p q : ℤ, 1 ≤ q → (q : ℝ) ≤ Collatz.L376.Q57 → 1 / (57 * (q : ℝ) ^ 2) < |L3 - (p : ℝ) / q| := by
  have h : Collatz.L376.fencedMeasure 57 := Collatz.L376.claim.2.2.2.2.1.1
  exact h

theorem fence_L376 : (10 : ℝ) ^ 100 < Collatz.L376.Q57 := by
  have h : Collatz.L376.fence := Collatz.L376.claim.1
  exact h.2.2

/-! ## Mantissa returns, K-dagger, S-dagger -/

theorem chainP_pos {a : ℕ → ℕ} {W : ℕ} (h : IsChain a W) : 0 < chainP a W :=
  lt_of_lt_of_le one_pos (one_le_chainP h)

theorem logb_two_pow (n : ℕ) : Real.logb 2 ((2 : ℝ) ^ n) = n := by
  rw [Real.logb_pow, Real.logb_self_eq_one (by norm_num)]; simp

theorem logb_three_pow (n : ℕ) : Real.logb 2 ((3 : ℝ) ^ n) = n * L3 := by
  rw [Real.logb_pow]; rfl

theorem return_eq {a : ℕ → ℕ} {W : ℕ} (h : IsChain a W) (hm : mantissa (a W) = mantissa (a 0)) :
    (chainA a W : ℝ) = chainD a W * L3 + Real.logb 2 (chainP a W) := by
  have h1 := telescope_real h
  rw [hm] at h1
  have hm0 : (0 : ℝ) < mantissa (a 0) := by exact_mod_cast mantissa_pos (chain_odd h 0 (by omega))
  have h2 : (2 : ℝ) ^ chainA a W = 3 ^ chainD a W * chainP a W := by
    have : (mantissa (a 0) : ℝ) * 2 ^ chainA a W = (mantissa (a 0) : ℝ) * (3 ^ chainD a W * chainP a W) := by
      rw [h1]; ring
    exact mul_left_cancel₀ hm0.ne' this
  have h3 := congrArg (Real.logb 2) h2
  rw [logb_two_pow, Real.logb_mul (by positivity) (chainP_pos h).ne', logb_three_pow] at h3
  exact h3

theorem return_ledger {a : ℕ → ℕ} {W : ℕ} (h : IsChain a W) (hm : mantissa (a W) = mantissa (a 0)) :
    (depth (a W) : ℝ) - depth (a 0) + W + chainX a W =
      chainD a W * (L3 - 1) + Real.logb 2 (chainP a W) := by
  have h1 := return_eq h hm
  have h2 : (chainA a W : ℝ) + depth (a 0) = chainD a W + depth (a W) + W + chainX a W := by
    exact_mod_cast index_identity h
  linarith

theorem chainD_ge {a : ℕ → ℕ} {W k : ℕ} (hk : ∀ i < W, k ≤ depth (a i)) : W * k ≤ chainD a W := by
  unfold chainD
  calc W * k = ∑ _i ∈ Finset.range W, k := by simp
    _ ≤ _ := Finset.sum_le_sum (fun i hi => hk i (Finset.mem_range.mp hi))

theorem chainD_pos {a : ℕ → ℕ} {W : ℕ} (h : IsChain a W) (hW : 1 ≤ W) : 1 ≤ chainD a W := by
  have := chainD_ge (a := a) (W := W) (k := 1) (fun i hi => depth_pos (chain_odd h i (by omega)))
  omega

theorem logb_chainP_pos {a : ℕ → ℕ} {W : ℕ} (h : IsChain a W) (hW : 1 ≤ W) :
    0 < Real.logb 2 (chainP a W) :=
  Real.logb_pos (by norm_num) (one_lt_chainP h hW)

theorem kDagger_holds : kDagger := by
  intro a W hr
  obtain ⟨h, hW, hm⟩ := hr
  have hl := return_ledger h hm
  have hp := logb_chainP_pos h hW
  have hD : (1 : ℝ) ≤ chainD a W := by exact_mod_cast chainD_pos h hW
  refine ⟨by linarith, fun hdeep => ?_⟩
  have h2 : 2 * W ≤ chainD a W := by
    have := chainD_ge (a := a) (W := W) (k := 2) hdeep
    omega
  have h2' : 2 * (W : ℝ) ≤ chainD a W := by exact_mod_cast h2
  have hL := L3_gt
  refine ⟨by nlinarith, by nlinarith⟩

theorem two_W_le {a : ℕ → ℕ} {W : ℕ} (h : IsChain a W) : 2 * W ≤ chainD a W + chainN1 a W := by
  unfold chainN1 chainD
  rw [Finset.card_filter]
  have : ∑ _i ∈ Finset.range W, 2 ≤
      ∑ i ∈ Finset.range W, (depth (a i) + if depth (a i) = 1 then 1 else 0) := by
    apply Finset.sum_le_sum
    intro i hi
    have := depth_pos (chain_odd h i (by have := Finset.mem_range.mp hi; omega))
    split_ifs <;> omega
  rw [Finset.sum_add_distrib] at this
  simpa [mul_comm] using this

theorem cycle_shift {a : ℕ → ℕ} {W : ℕ} (hc : a W = a 0) (g : ℕ → ℝ) :
    ∑ i ∈ Finset.range W, g (a (i + 1)) = ∑ i ∈ Finset.range W, g (a i) := by
  have h1 := Finset.sum_range_succ (fun i => g (a i)) W
  have h2 := Finset.sum_range_succ' (fun i => g (a i)) W
  rw [hc] at h1
  linarith

theorem sDagger_main {a : ℕ → ℕ} {W : ℕ} (hcy : IsCycle a W) :
    (W : ℝ) + chainX a W - chainD a W * (L3 - 1) = Real.logb 2 (chainP a W) := by
  obtain ⟨h, hW, hc⟩ := hcy
  have hm : mantissa (a W) = mantissa (a 0) := by rw [hc]
  have hl := return_ledger h hm
  rw [hc] at hl
  linarith

/-! ## The Archimedean side: bounds on `log P` -/

theorem hopFactor_sub_one_lt {x : ℕ} (hx : x % 2 = 1) :
    hopFactor x - 1 < 1 / (hopNext x : ℝ) := by
  have := carry_ratio_lt hx
  unfold hopFactor
  linarith

theorem hopFactor_tight {x : ℕ} (h : hopV x = 1) :
    hopFactor x - 1 = 1 / ((3 : ℝ) ^ depth x * (mantissa x : ℝ)) := by
  unfold hopFactor
  rw [h]; norm_num

theorem log_hopFactor_lt {x : ℕ} (hx : x % 2 = 1) : Real.log (hopFactor x) < hopFactor x - 1 := by
  have h := hopFactor_gt hx
  exact Real.log_lt_sub_one_of_pos (by linarith) h.ne'

theorem log_chainP {a : ℕ → ℕ} {W : ℕ} (h : IsChain a W) :
    Real.log (chainP a W) = ∑ i ∈ Finset.range W, Real.log (hopFactor (a i)) := by
  unfold chainP
  apply Real.log_prod
  intro i hi
  have := hopFactor_gt (chain_odd h i (by have := Finset.mem_range.mp hi; omega))
  linarith

theorem log_chainP_lt_sum {a : ℕ → ℕ} {W : ℕ} (h : IsChain a W) (hW : 1 ≤ W) :
    Real.log (chainP a W) < ∑ i ∈ Finset.range W, 1 / (a (i + 1) : ℝ) := by
  rw [log_chainP h]
  apply Finset.sum_lt_sum_of_nonempty (Finset.nonempty_range_iff.mpr (by omega))
  intro i hi
  have hi' := Finset.mem_range.mp hi
  have hodd := chain_odd h i (by omega)
  have h1 := log_hopFactor_lt hodd
  have h2 := hopFactor_sub_one_lt hodd
  rw [h.2 i hi']
  linarith

theorem logb_chainP_lt {a : ℕ → ℕ} {W : ℕ} (h : IsChain a W) (hW : 1 ≤ W) :
    Real.logb 2 (chainP a W) < (∑ i ∈ Finset.range W, 1 / (a (i + 1) : ℝ)) / Real.log 2 := by
  unfold Real.logb
  exact div_lt_div_of_pos_right (log_chainP_lt_sum h hW) (Real.log_pos (by norm_num))

theorem cycle_prod_shift {a : ℕ → ℕ} {W : ℕ} (hc : a W = a 0) (g : ℕ → ℝ) (hg : g (a 0) ≠ 0) :
    ∏ i ∈ Finset.range W, g (a (i + 1)) = ∏ i ∈ Finset.range W, g (a i) := by
  have h1 := Finset.prod_range_succ (fun i => g (a i)) W
  have h2 := Finset.prod_range_succ' (fun i => g (a i)) W
  rw [hc] at h1
  have : (∏ i ∈ Finset.range W, g (a (i + 1))) * g (a 0) = (∏ i ∈ Finset.range W, g (a i)) * g (a 0) := by
    rw [← h2, h1]
  exact mul_right_cancel₀ hg this

theorem chainP_lt_prod {a : ℕ → ℕ} {W : ℕ} (hcy : IsCycle a W) :
    chainP a W < ∏ i ∈ Finset.range W, (1 + 1 / (a i : ℝ)) := by
  obtain ⟨h, hW, hc⟩ := hcy
  have hpos : ∀ i, i ≤ W → (0 : ℝ) < a i := by
    intro i hi
    have := chain_odd h i hi
    have : 1 ≤ a i := by omega
    exact_mod_cast this
  have hg : (1 + 1 / (a 0 : ℝ)) ≠ 0 := by
    have := hpos 0 (by omega); positivity
  have hshift := cycle_prod_shift hc (fun x => 1 + 1 / (x : ℝ)) hg
  rw [← hshift]
  unfold chainP
  apply Finset.prod_lt_prod₀
  · intro i hi
    have := hopFactor_gt (chain_odd h i (by have := Finset.mem_range.mp hi; omega))
    linarith
  · intro i hi
    have hi' := Finset.mem_range.mp hi
    have := hopFactor_sub_one_lt (chain_odd h i (by omega))
    rw [← h.2 i hi'] at this
    show hopFactor (a i) ≤ 1 + 1 / (a (i + 1) : ℝ)
    linarith
  · refine ⟨0, Finset.mem_range.mpr (by omega), ?_⟩
    have := hopFactor_sub_one_lt (chain_odd h 0 (by omega))
    rw [← h.2 0 (by omega)] at this
    show hopFactor (a 0) < 1 + 1 / (a (0 + 1) : ℝ)
    linarith

theorem sum_inv_le_one {a : ℕ → ℕ} {W : ℕ} (hcy : IsCycle a W)
    (hx : ∀ i < W, (W : ℝ) / Real.log 2 ≤ (a i : ℝ)) :
    ∑ i ∈ Finset.range W, 1 / (a (i + 1) : ℝ) ≤ Real.log 2 := by
  obtain ⟨h, hW, hc⟩ := hcy
  rw [cycle_shift hc (fun x => 1 / (x : ℝ))]
  have hl2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hW' : (0 : ℝ) < W := by exact_mod_cast hW
  calc ∑ i ∈ Finset.range W, 1 / (a i : ℝ) ≤ ∑ _i ∈ Finset.range W, Real.log 2 / W := by
        apply Finset.sum_le_sum
        intro i hi
        have hi' := Finset.mem_range.mp hi
        have hai : (0 : ℝ) < a i := by
          have := chain_odd h i (by omega)
          have : 1 ≤ a i := by omega
          exact_mod_cast this
        have := hx i hi'
        rw [div_le_iff₀ hl2] at this
        rw [div_le_div_iff₀ hai hW']
        nlinarith
    _ = Real.log 2 := by
        simp; field_simp

theorem sDagger_holds : sDagger := by
  intro a W hcy
  have hmain := sDagger_main hcy
  obtain ⟨h, hW, hc⟩ := hcy
  have hcy' : IsCycle a W := ⟨h, hW, hc⟩
  have hp := logb_chainP_pos h hW
  have hD : (1 : ℝ) ≤ chainD a W := by exact_mod_cast chainD_pos h hW
  have hL := L3_gt
  have h2 : (2 : ℝ) * W ≤ chainD a W + chainN1 a W := by exact_mod_cast two_W_le h
  have hX : (chainD a W : ℝ) * (L3 - 1) < (W : ℝ) + chainX a W := by linarith
  have hn : (2 * L3 - 3) * (chainD a W : ℝ) < (chainN1 a W : ℝ) + 2 * chainX a W := by
    nlinarith
  refine ⟨⟨hmain, one_lt_chainP h hW, chainP_lt_prod hcy'⟩, hX, hn, by nlinarith, ?_, ?_⟩
  · intro hdeep
    have hn0 : chainN1 a W = 0 := by
      unfold chainN1
      rw [Finset.card_eq_zero, Finset.filter_eq_empty_iff]
      intro i hi
      have := hdeep i (Finset.mem_range.mp hi)
      omega
    rw [hn0] at hn
    push_cast at hn
    refine ⟨hn0, by nlinarith, by nlinarith⟩
  · intro hx
    have hs := sum_inv_le_one hcy' hx
    have hl2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
    have h1 := logb_chainP_lt h hW
    have h3 : (∑ i ∈ Finset.range W, 1 / (a (i + 1) : ℝ)) / Real.log 2 ≤ 1 := by
      rw [div_le_one hl2]; exact hs
    have hlt : Real.logb 2 (chainP a W) < 1 := lt_of_lt_of_le h1 h3
    symm
    rw [Int.ceil_eq_iff]
    constructor
    · push_cast; linarith
    · push_cast; linarith

/-! ## The Diophantine side and the cycle kills -/

theorem logP_gap {a : ℕ → ℕ} {W : ℕ} (hr : IsMantissaReturn a W) :
    (chainA a W : ℝ) - chainD a W * L3 = Real.logb 2 (chainP a W) := by
  have := return_eq hr.1 hr.2.2
  linarith

theorem logP_lower_unfenced {a : ℕ → ℕ} {W : ℕ} (hr : IsMantissaReturn a W) :
    (chainD a W : ℝ) / (360 * (chainD a W : ℝ) ^ (143 / 10 : ℝ)) < Real.logb 2 (chainP a W) := by
  have hD1 : 1 ≤ chainD a W := chainD_pos hr.1 hr.2.1
  have hD : (1 : ℝ) ≤ chainD a W := by exact_mod_cast hD1
  have hgap := logP_gap hr
  have hpos := logb_chainP_pos hr.1 hr.2.1
  have h := eim_L328 (chainA a W) (chainD a W) (by exact_mod_cast hD1)
  push_cast at h
  have hD0 : (0 : ℝ) < chainD a W := by linarith
  have habs : |L3 - (chainA a W : ℝ) / chainD a W| = (Real.logb 2 (chainP a W)) / chainD a W := by
    rw [abs_sub_comm, abs_of_pos]
    · rw [← hgap]; field_simp
    · have hnum : 0 < (chainA a W : ℝ) - chainD a W * L3 := by rw [hgap]; exact hpos
      have h3 := div_pos hnum hD0
      have h4 : ((chainA a W : ℝ) - chainD a W * L3) / chainD a W = (chainA a W : ℝ) / chainD a W - L3 := by
        field_simp
      linarith
  rw [habs] at h
  rw [lt_div_iff₀ hD0] at h
  have : (chainD a W : ℝ) / (360 * (chainD a W : ℝ) ^ (143 / 10 : ℝ)) =
      1 / (360 * (chainD a W : ℝ) ^ (143 / 10 : ℝ)) * chainD a W := by ring
  rw [this]
  exact h

theorem logP_lower_fenced {a : ℕ → ℕ} {W : ℕ} (hr : IsMantissaReturn a W)
    (hQ : (chainD a W : ℝ) ≤ Collatz.L376.Q57) :
    1 / (57 * (chainD a W : ℝ)) < Real.logb 2 (chainP a W) := by
  have hD1 : 1 ≤ chainD a W := chainD_pos hr.1 hr.2.1
  have hD : (1 : ℝ) ≤ chainD a W := by exact_mod_cast hD1
  have hgap := logP_gap hr
  have hpos := logb_chainP_pos hr.1 hr.2.1
  have h := fenced_L376 (chainA a W) (chainD a W) (by exact_mod_cast hD1) (by exact_mod_cast hQ)
  push_cast at h
  have hD0 : (0 : ℝ) < chainD a W := by linarith
  have habs : |L3 - (chainA a W : ℝ) / chainD a W| = (Real.logb 2 (chainP a W)) / chainD a W := by
    rw [abs_sub_comm, abs_of_pos]
    · rw [← hgap]; field_simp
    · have hnum : 0 < (chainA a W : ℝ) - chainD a W * L3 := by rw [hgap]; exact hpos
      have h3 := div_pos hnum hD0
      have h4 : ((chainA a W : ℝ) - chainD a W * L3) / chainD a W = (chainA a W : ℝ) / chainD a W - L3 := by
        field_simp
      linarith
  rw [habs] at h
  rw [lt_div_iff₀ hD0] at h
  have : 1 / (57 * (chainD a W : ℝ)) = 1 / (57 * (chainD a W : ℝ) ^ 2) * chainD a W := by
    field_simp
  rw [this]
  exact h

/-! ## Deep-top kills: thresholds, E1, E2, E3 -/

theorem two_pow_depth_le {x : ℕ} (hx : x % 2 = 1) : 2 ^ depth x ≤ x + 1 := by
  obtain ⟨hd, hxm, hmodd⟩ := depth_facts x hx
  have := mantissa_pos hx
  calc 2 ^ depth x = 2 ^ depth x * 1 := by ring
    _ ≤ 2 ^ depth x * mantissa x := Nat.mul_le_mul_left _ this
    _ = x + 1 := hxm.symm

theorem cycle_upper {a : ℕ → ℕ} {W : ℕ} (hcy : IsCycle a W) (δ : ℝ) (hδ : 0 < δ)
    (hd : ∀ i < W, δ ≤ (depth (a i) : ℝ)) :
    Real.logb 2 (chainP a W) <
      (chainD a W : ℝ) / (δ * ((2 : ℝ) ^ δ - 1) * Real.log 2) := by
  have hcy' := hcy
  obtain ⟨h, hW, hc⟩ := hcy
  have hl2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hK1 : (1 : ℝ) < (2 : ℝ) ^ δ := Real.one_lt_rpow (by norm_num) hδ
  have hK : 0 < (2 : ℝ) ^ δ - 1 := by linarith
  have hxi : ∀ i < W, (2 : ℝ) ^ δ - 1 ≤ (a i : ℝ) := by
    intro i hi
    have h1 : (2 : ℝ) ^ δ ≤ (2 : ℝ) ^ ((depth (a i) : ℕ) : ℝ) :=
      Real.rpow_le_rpow_of_exponent_le (by norm_num) (hd i hi)
    rw [Real.rpow_natCast] at h1
    have h2 : (2 : ℝ) ^ depth (a i) ≤ (a i : ℝ) + 1 := by exact_mod_cast two_pow_depth_le (chain_odd h i (by omega))
    linarith
  have hsum : ∑ i ∈ Finset.range W, 1 / (a (i + 1) : ℝ) ≤ W / ((2 : ℝ) ^ δ - 1) := by
    rw [cycle_shift hc (fun x => 1 / (x : ℝ))]
    calc ∑ i ∈ Finset.range W, 1 / (a i : ℝ) ≤ ∑ _i ∈ Finset.range W, 1 / ((2 : ℝ) ^ δ - 1) := by
          apply Finset.sum_le_sum
          intro i hi
          exact one_div_le_one_div_of_le hK (hxi i (Finset.mem_range.mp hi))
      _ = W / ((2 : ℝ) ^ δ - 1) := by simp [div_eq_mul_inv]
  have hWD : (W : ℝ) * δ ≤ chainD a W := by
    unfold chainD
    push_cast
    calc (W : ℝ) * δ = ∑ _i ∈ Finset.range W, δ := by simp
      _ ≤ _ := Finset.sum_le_sum (fun i hi => hd i (Finset.mem_range.mp hi))
  have h1 := logb_chainP_lt h hW
  refine lt_of_lt_of_le h1 ?_
  rw [div_le_div_iff₀ hl2 (by positivity)]
  have hW' : 0 ≤ (W : ℝ) := by positivity
  calc (∑ i ∈ Finset.range W, 1 / (a (i + 1) : ℝ)) * (δ * ((2 : ℝ) ^ δ - 1) * Real.log 2)
      ≤ (W / ((2 : ℝ) ^ δ - 1)) * (δ * ((2 : ℝ) ^ δ - 1) * Real.log 2) := by
        apply mul_le_mul_of_nonneg_right hsum; positivity
    _ = (W * δ) * Real.log 2 := by field_simp
    _ ≤ chainD a W * Real.log 2 := by apply mul_le_mul_of_nonneg_right hWD hl2.le

theorem noDeepCycle_of_crit (Q : ℝ) (hQ : Q ≤ 10 ^ 100) (d : ℕ) (hc : thresholdCrit Q d) :
    noDeepCycle Q d := by
  rintro ⟨a, W, hcy, hDQ, hd⟩
  have hr : IsMantissaReturn a W := ⟨hcy.1, hcy.2.1, by rw [hcy.2.2]⟩
  have hD1 : (1 : ℝ) ≤ chainD a W := by exact_mod_cast chainD_pos hcy.1 hcy.2.1
  have hQ1 : (1 : ℝ) ≤ Q := le_trans hD1 hDQ
  have hd1 : 1 ≤ d := by
    by_contra hd0
    have : d = 0 := by omega
    subst this
    unfold thresholdCrit at hc
    simp at hc
    nlinarith
  have hdR : (0 : ℝ) < d := by exact_mod_cast hd1
  have hfence : (chainD a W : ℝ) ≤ Collatz.L376.Q57 :=
    le_trans hDQ (le_trans hQ fence_L376.le)
  have hlo := logP_lower_fenced hr hfence
  have hup := cycle_upper hcy (d : ℝ) hdR (fun i hi => Nat.cast_le.mpr (hd i hi))
  rw [Real.rpow_natCast] at hup
  have hl2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hK : (0 : ℝ) < (2 : ℝ) ^ d - 1 := by
    have : (2 : ℝ) ^ 1 ≤ 2 ^ d := pow_le_pow_right₀ (by norm_num) hd1
    linarith
  have hpos : 0 < (d : ℝ) * ((2 : ℝ) ^ d - 1) * Real.log 2 := mul_pos (mul_pos hdR hK) hl2
  have hcomb := lt_trans hlo hup
  rw [div_lt_div_iff₀ (by positivity) hpos] at hcomb
  unfold thresholdCrit at hc
  have hD2 : (chainD a W : ℝ) ^ 2 ≤ Q ^ 2 := by nlinarith
  nlinarith

theorem crit_mono {Q : ℝ} {d e : ℕ} (hde : d ≤ e) (h : thresholdCrit Q d) : thresholdCrit Q e := by
  unfold thresholdCrit at *
  have h1 : (2 : ℝ) ^ d ≤ 2 ^ e := pow_le_pow_right₀ (by norm_num) hde
  have h2 : (d : ℝ) ≤ e := by exact_mod_cast hde
  have h3 : (0 : ℝ) ≤ (2 : ℝ) ^ d - 1 := by
    have : (1 : ℝ) ≤ 2 ^ d := one_le_pow₀ (by norm_num)
    linarith
  have hl2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have h4 : ((2 : ℝ) ^ d - 1) * d ≤ ((2 : ℝ) ^ e - 1) * e := by
    apply mul_le_mul (by linarith) h2 (by positivity) (by linarith)
  nlinarith

theorem crit_intro {Q : ℝ} {d : ℕ}
    (h : 57 * Q ^ 2 * 10000000000 + d * 6931471803 ≤ (2 : ℝ) ^ d * d * 6931471803) :
    thresholdCrit Q d := by
  unfold thresholdCrit
  have hl := Real.log_two_gt_d9
  have hN : (1 : ℝ) ≤ 2 ^ d := one_le_pow₀ (by norm_num)
  have h1 : ((2 : ℝ) ^ d - 1) * d * 0.6931471803 ≤ ((2 : ℝ) ^ d - 1) * d * Real.log 2 :=
    mul_le_mul_of_nonneg_left hl.le (mul_nonneg (sub_nonneg.2 hN) (Nat.cast_nonneg _))
  nlinarith

theorem crit_fail {Q : ℝ} {d : ℕ}
    (h : (2 : ℝ) ^ d * d * 6931471808 < 57 * Q ^ 2 * 10000000000 + d * 6931471808) :
    ¬ thresholdCrit Q d := by
  unfold thresholdCrit
  have hu := Real.log_two_lt_d9
  have hN : (1 : ℝ) ≤ 2 ^ d := one_le_pow₀ (by norm_num)
  have h1 : ((2 : ℝ) ^ d - 1) * d * Real.log 2 ≤ ((2 : ℝ) ^ d - 1) * d * 0.6931471808 :=
    mul_le_mul_of_nonneg_left hu.le (mul_nonneg (sub_nonneg.2 hN) (Nat.cast_nonneg _))
  intro hc
  nlinarith

theorem thresholds_holds : thresholds := by
  have h12 : thresholdCrit (10 ^ 12) 80 := by
    apply crit_intro
    have hn : 57 * (10 ^ 12) ^ 2 * 10000000000 + 80 * 6931471803 ≤ 2 ^ 80 * 80 * 6931471803 := by
      decide +kernel
    exact_mod_cast hn
  have h100 : thresholdCrit (10 ^ 100) 662 := by
    apply crit_intro
    have hn : 57 * (10 ^ 100) ^ 2 * 10000000000 + 662 * 6931471803 ≤
        2 ^ 662 * 662 * 6931471803 := by
      decide +kernel
    exact_mod_cast hn
  have n12 : ¬ thresholdCrit (10 ^ 12) 79 := by
    apply crit_fail
    have hn : 2 ^ 79 * 79 * 6931471808 < 57 * (10 ^ 12) ^ 2 * 10000000000 + 79 * 6931471808 := by
      decide +kernel
    exact_mod_cast hn
  have n100 : ¬ thresholdCrit (10 ^ 100) 661 := by
    apply crit_fail
    have hn : 2 ^ 661 * 661 * 6931471808 < 57 * (10 ^ 100) ^ 2 * 10000000000 + 661 * 6931471808 := by
      decide +kernel
    exact_mod_cast hn
  refine ⟨fun Q hQ d hc => noDeepCycle_of_crit Q hQ d hc, ⟨h12, ?_⟩, ⟨h100, ?_⟩,
    noDeepCycle_of_crit _ (by norm_num) 80 h12, noDeepCycle_of_crit _ le_rfl 662 h100⟩
  · intro d hd
    by_contra hlt
    exact n12 (crit_mono (by omega) hd)
  · intro d hd
    by_contra hlt
    exact n100 (crit_mono (by omega) hd)

/-! ## E1, E3, and the steering read -/

theorem log_chainP_lt_sumf {a : ℕ → ℕ} {W : ℕ} (h : IsChain a W) (hW : 1 ≤ W) :
    Real.log (chainP a W) < ∑ i ∈ Finset.range W, (hopFactor (a i) - 1) := by
  rw [log_chainP h]
  apply Finset.sum_lt_sum_of_nonempty (Finset.nonempty_range_iff.mpr (by omega))
  intro i hi
  exact log_hopFactor_lt (chain_odd h i (by have := Finset.mem_range.mp hi; omega))

theorem one_le_rpow_D {D : ℝ} (hD : 1 ≤ D) : (1 : ℝ) ≤ D ^ (143 / 10 : ℝ) :=
  Real.one_le_rpow hD (by norm_num)

theorem eimE1_holds : eimE1 := by
  rintro ⟨a, W, hcy, hd⟩
  have hr : IsMantissaReturn a W := ⟨hcy.1, hcy.2.1, by rw [hcy.2.2]⟩
  have hD : (1 : ℝ) ≤ chainD a W := by exact_mod_cast chainD_pos hcy.1 hcy.2.1
  set D : ℝ := (chainD a W : ℝ) with hDdef
  have hlog0 : 0 ≤ Real.logb 2 D := Real.logb_nonneg (by norm_num) hD
  have hδ9 : (9 : ℝ) ≤ 143 / 10 * Real.logb 2 D + 9 := by linarith
  have hupper := cycle_upper hcy (143 / 10 * Real.logb 2 D + 9) (by linarith) hd
  have hlower := logP_lower_unfenced hr
  have hG := one_le_rpow_D hD
  set G : ℝ := D ^ (143 / 10 : ℝ) with hGdef
  have h2δ : (2 : ℝ) ^ (143 / 10 * Real.logb 2 D + 9) = 512 * G := by
    rw [Real.rpow_add (by norm_num), mul_comm (143 / 10 : ℝ), Real.rpow_mul (by norm_num),
      Real.rpow_logb (by norm_num) (by norm_num) (by linarith)]
    have : (2 : ℝ) ^ (9 : ℝ) = 512 := by norm_num
    rw [this]; ring
  rw [h2δ] at hupper
  have hl2 := Real.log_two_gt_d9
  have hkey : 360 * G ≤ (143 / 10 * Real.logb 2 D + 9) * (512 * G - 1) * Real.log 2 := by
    have h1 : 511 * G ≤ 512 * G - 1 := by linarith
    have h2 : (9 : ℝ) * (511 * G) ≤ (143 / 10 * Real.logb 2 D + 9) * (512 * G - 1) := by
      apply mul_le_mul hδ9 h1 (by positivity) (by linarith)
    nlinarith
  have hpos : 0 < 360 * G := by positivity
  have hle : D / ((143 / 10 * Real.logb 2 D + 9) * (512 * G - 1) * Real.log 2) ≤ D / (360 * G) :=
    div_le_div_of_nonneg_left (by linarith) hpos hkey
  linarith

theorem eimE3_holds : eimE3 := by
  rintro ⟨a, W, hr, htight, hd⟩
  have hD : (1 : ℝ) ≤ chainD a W := by exact_mod_cast chainD_pos hr.1 hr.2.1
  set D : ℝ := (chainD a W : ℝ) with hDdef
  have hlog0 : 0 ≤ Real.logb 3 D := Real.logb_nonneg (by norm_num) hD
  set δ : ℝ := 143 / 10 * Real.logb 3 D + 6 with hδdef
  have hδ6 : (6 : ℝ) ≤ δ := by linarith
  have hG := one_le_rpow_D hD
  set G : ℝ := D ^ (143 / 10 : ℝ) with hGdef
  have h3δ : (3 : ℝ) ^ δ = 729 * G := by
    rw [hδdef, Real.rpow_add (by norm_num), mul_comm (143 / 10 : ℝ), Real.rpow_mul (by norm_num),
      Real.rpow_logb (by norm_num) (by norm_num) (by linarith)]
    have : (3 : ℝ) ^ (6 : ℝ) = 729 := by norm_num
    rw [this]; ring
  have hl2 := Real.log_two_gt_d9
  have hl2p : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have h3pos : (0 : ℝ) < 3 ^ δ := by positivity
  -- upper bound on log P
  have hsum : ∑ i ∈ Finset.range W, (hopFactor (a i) - 1) ≤ W / (3 : ℝ) ^ δ := by
    calc ∑ i ∈ Finset.range W, (hopFactor (a i) - 1) ≤ ∑ _i ∈ Finset.range W, 1 / (3 : ℝ) ^ δ := by
          apply Finset.sum_le_sum
          intro i hi
          have hi' := Finset.mem_range.mp hi
          rw [hopFactor_tight (htight i hi')]
          have hm : (1 : ℝ) ≤ mantissa (a i) := by
            exact_mod_cast mantissa_pos (chain_odd hr.1 i (by omega))
          have h1 : (3 : ℝ) ^ δ ≤ (3 : ℝ) ^ ((depth (a i) : ℕ) : ℝ) :=
            Real.rpow_le_rpow_of_exponent_le (by norm_num) (hd i hi')
          rw [Real.rpow_natCast] at h1
          apply one_div_le_one_div_of_le h3pos
          nlinarith
      _ = W / (3 : ℝ) ^ δ := by simp [div_eq_mul_inv]
  have hWD : (W : ℝ) * δ ≤ D := by
    rw [hDdef]
    unfold chainD
    push_cast
    calc (W : ℝ) * δ = ∑ _i ∈ Finset.range W, δ := by simp
      _ ≤ _ := Finset.sum_le_sum (fun i hi => hd i (Finset.mem_range.mp hi))
  have hlogP : Real.log (chainP a W) < W / (3 : ℝ) ^ δ :=
    lt_of_lt_of_le (log_chainP_lt_sumf hr.1 hr.2.1) hsum
  have hupper : Real.logb 2 (chainP a W) < D / (δ * 3 ^ δ * Real.log 2) := by
    unfold Real.logb
    rw [div_lt_div_iff₀ hl2p (by positivity)]
    have hW' : (0 : ℝ) ≤ W := by positivity
    calc Real.log (chainP a W) * (δ * 3 ^ δ * Real.log 2)
        < (W / (3 : ℝ) ^ δ) * (δ * 3 ^ δ * Real.log 2) := by
          apply mul_lt_mul_of_pos_right hlogP; positivity
      _ = (W * δ) * Real.log 2 := by field_simp
      _ ≤ D * Real.log 2 := by apply mul_le_mul_of_nonneg_right hWD hl2p.le
  have hlower := logP_lower_unfenced hr
  rw [h3δ] at hupper
  have hkey : 360 * G ≤ δ * (729 * G) * Real.log 2 := by
    have h2 : (6 : ℝ) * (729 * G) ≤ δ * (729 * G) := by
      apply mul_le_mul_of_nonneg_right hδ6 (by positivity)
    nlinarith
  have hpos : 0 < 360 * G := by positivity
  have hle : D / (δ * (729 * G) * Real.log 2) ≤ D / (360 * G) :=
    div_le_div_of_nonneg_left (by linarith) hpos hkey
  linarith

theorem rDagger_holds : rDagger := by
  intro a W h i hi1 hiW
  have hc : IsChain a i := h.mono hiW
  have htel := telescope_real hc
  have hm0 : (0 : ℝ) < mantissa (a 0) := by
    exact_mod_cast mantissa_pos (chain_odd h 0 (by omega))
  have hmi : (0 : ℝ) < mantissa (a i) := by
    exact_mod_cast mantissa_pos (chain_odd h i hiW)
  have hP := chainP_pos hc
  have hq : (mantissa (a i) : ℝ) / mantissa (a 0) = 3 ^ chainD a i * chainP a i / 2 ^ chainA a i := by
    rw [div_eq_div_iff hm0.ne' (by positivity)]
    linarith
  have hpos := logb_chainP_pos hc hi1
  refine ⟨?_, hpos, ?_⟩
  · rw [hq, Real.logb_div (by positivity) (by positivity), Real.logb_mul (by positivity) hP.ne',
      logb_three_pow, logb_two_pow]
    ring
  · have hl2p : 0 < Real.log 2 := Real.log_pos (by norm_num)
    have h1 := log_chainP_lt_sumf hc hi1
    have hb : ∀ k ∈ Finset.range i, hopFactor (a k) - 1 ≤
        (if hopV (a k) = 1 then 1 / ((3 : ℝ) ^ depth (a k) * (mantissa (a k) : ℝ))
          else 1 / (a (k + 1) : ℝ)) := by
      intro k hk
      have hk' := Finset.mem_range.mp hk
      split_ifs with hv
      · rw [hopFactor_tight hv]
      · have := hopFactor_sub_one_lt (chain_odd h k (by omega))
        rw [← h.2 k (by omega)] at this
        exact this.le
    have h2 := lt_of_lt_of_le h1 (Finset.sum_le_sum hb)
    have hsplit : ∑ k ∈ Finset.range i,
          (if hopV (a k) = 1 then 1 / ((3 : ℝ) ^ depth (a k) * (mantissa (a k) : ℝ))
            else 1 / (a (k + 1) : ℝ)) =
        ∑ k ∈ (Finset.range i).filter (fun k => hopV (a k) = 1),
            1 / ((3 : ℝ) ^ depth (a k) * (mantissa (a k) : ℝ)) +
          ∑ k ∈ (Finset.range i).filter (fun k => 2 ≤ hopV (a k)), 1 / (a (k + 1) : ℝ) := by
      rw [Finset.sum_ite]
      congr 1
      apply Finset.sum_congr _ (fun _ _ => rfl)
      ext k
      simp only [Finset.mem_filter, Finset.mem_range]
      constructor
      · rintro ⟨hk, hv⟩
        have := hopV_pos (chain_odd h k (by omega))
        exact ⟨hk, by omega⟩
      · rintro ⟨hk, hv⟩
        exact ⟨hk, by omega⟩
    rw [hsplit] at h2
    unfold Real.logb
    rw [div_lt_iff₀ hl2p]
    have : 1 / Real.log 2 * (∑ k ∈ (Finset.range i).filter (fun k => hopV (a k) = 1),
            1 / ((3 : ℝ) ^ depth (a k) * (mantissa (a k) : ℝ)) +
          ∑ k ∈ (Finset.range i).filter (fun k => 2 ≤ hopV (a k)), 1 / (a (k + 1) : ℝ)) *
        Real.log 2 = ∑ k ∈ (Finset.range i).filter (fun k => hopV (a k) = 1),
            1 / ((3 : ℝ) ^ depth (a k) * (mantissa (a k) : ℝ)) +
          ∑ k ∈ (Finset.range i).filter (fun k => 2 ≤ hopV (a k)), 1 / (a (k + 1) : ℝ) := by
      field_simp
    rw [this]
    exact h2

/-! ## The census: kernel-computable hop and search -/

/-- Fuelled 2-adic valuation, for kernel evaluation. -/
def v2c : ℕ → ℕ → ℕ
  | 0, _ => 0
  | k + 1, n => bif Nat.beq (Nat.mod n 2) 0 && !Nat.beq n 0 then v2c k (Nat.div n 2) + 1 else 0

theorem v2c_cond (n : ℕ) :
    (Nat.beq (Nat.mod n 2) 0 && !Nat.beq n 0) = true ↔ (n % 2 = 0 ∧ n ≠ 0) := by
  have e1 : Nat.beq n 0 = true ↔ n = 0 := by simp [Nat.beq_eq]
  have e2 : Nat.beq (Nat.mod n 2) 0 = true ↔ n % 2 = 0 := by simp [Nat.beq_eq]; rfl
  cases h1 : Nat.beq n 0 <;> cases h2 : Nat.beq (Nat.mod n 2) 0 <;> simp_all

theorem v2c_eq : ∀ k n : ℕ, n ≤ k → v2c k n = padicValNat 2 n := by
  intro k
  induction k with
  | zero =>
    intro n hn
    have : n = 0 := by omega
    subst this
    simp [v2c]
  | succ k ih =>
    intro n hn
    unfold v2c
    by_cases h : n % 2 = 0 ∧ n ≠ 0
    · rw [(v2c_cond n).mpr h, Bool.cond_true]
      show v2c k (n / 2) + 1 = _
      have hn2 : n / 2 ≤ k := by omega
      rw [ih (n / 2) hn2]
      have hn0 : n / 2 ≠ 0 := by omega
      have : n = 2 * (n / 2) := by omega
      conv_rhs => rw [this]
      rw [padicValNat.mul (by norm_num) hn0, padicValNat_self]
      omega
    · have hc : (Nat.beq (Nat.mod n 2) 0 && !Nat.beq n 0) = false := by
        cases hh : (Nat.beq (Nat.mod n 2) 0 && !Nat.beq n 0)
        · rfl
        · exact absurd ((v2c_cond n).mp hh) h
      rw [hc, Bool.cond_false]
      by_cases h0 : n = 0
      · subst h0; simp
      · have : n % 2 = 1 := by omega
        rw [padicValNat.eq_zero_of_not_dvd (by omega)]

/-- Computable depth. -/
def depthC (x : ℕ) : ℕ := v2c (x + 1) (x + 1)

/-- Computable mantissa. -/
def mantC (x : ℕ) : ℕ := Nat.div (x + 1) (Nat.pow 2 (depthC x))

/-- Computable even value `3^d m - 1` of the hop out of `x`. -/
def hopZ (x : ℕ) : ℕ := Nat.sub (Nat.mul (Nat.pow 3 (depthC x)) (mantC x)) 1

/-- Computable `v`. -/
def hopVC (x : ℕ) : ℕ := v2c (hopZ x) (hopZ x)

/-- Computable hop target. -/
def hopC (x : ℕ) : ℕ := Nat.div (hopZ x) (Nat.pow 2 (hopVC x))

theorem depth_eq_C (x : ℕ) : depth x = depthC x := by
  unfold depth depthC
  rw [v2c_eq _ _ le_rfl]

theorem mantissa_eq_C (x : ℕ) : mantissa x = mantC x := by
  unfold mantissa mantC
  rw [depth_eq_C]; rfl

theorem hopV_eq_C {x : ℕ} (hx : x % 2 = 1) : hopV x = hopVC x := by
  obtain ⟨hz, _, _, _⟩ := hop_facts x hx
  have hZ : collatzT^[depth x] x = hopZ x := by
    unfold hopZ
    rw [← mantissa_eq_C, ← depth_eq_C]
    show _ = 3 ^ depth x * mantissa x - 1
    omega
  unfold hopV hopVC
  rw [hZ, v2c_eq _ _ le_rfl]

theorem hopNext_eq_C {x : ℕ} (hx : x % 2 = 1) : hopNext x = hopC x := by
  obtain ⟨hz, hv, hrel, hodd⟩ := hop_facts x hx
  have hZ : hopZ x = 2 ^ hopV x * hopNext x := by
    unfold hopZ
    rw [← mantissa_eq_C, ← depth_eq_C]
    show 3 ^ depth x * mantissa x - 1 = _
    omega
  unfold hopC
  rw [← hopV_eq_C hx, hZ]
  show hopNext x = 2 ^ hopV x * hopNext x / 2 ^ hopV x
  rw [Nat.mul_div_cancel_left _ (by positivity)]

theorem iter_hop_eq_C {x : ℕ} (hx : x % 2 = 1) : ∀ i, hopNext^[i] x = hopC^[i] x ∧ hopNext^[i] x % 2 = 1 := by
  intro i
  induction i with
  | zero => exact ⟨rfl, hx⟩
  | succ i ih =>
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply', ih.1,
      ← hopNext_eq_C (by rw [← ih.1]; exact ih.2)]
    exact ⟨rfl, by rw [← ih.1]; exact (hop_facts _ ih.2).2.2.2⟩

/-! ## The census search -/

/-- All-deep first return of `x` to the mantissa `m0`. -/
def RetFrom (m0 x : ℕ) : Prop :=
  ∃ W, 1 ≤ W ∧ (∀ i < W, 2 ≤ depth (hopNext^[i] x)) ∧ mantissa (hopNext^[W] x) = m0 ∧
    ∀ j, 1 ≤ j → j < W → mantissa (hopNext^[j] x) ≠ m0

theorem retFrom_iff (m0 x : ℕ) :
    RetFrom m0 x ↔ 2 ≤ depth x ∧
      (mantissa (hopNext x) = m0 ∨ (mantissa (hopNext x) ≠ m0 ∧ RetFrom m0 (hopNext x))) := by
  constructor
  · rintro ⟨W, hW, hd, hm, hj⟩
    have hd0 : 2 ≤ depth x := by simpa using hd 0 (by omega)
    refine ⟨hd0, ?_⟩
    by_cases hW1 : W = 1
    · subst hW1
      left
      simpa using hm
    · right
      have hne : mantissa (hopNext x) ≠ m0 := by
        have := hj 1 le_rfl (by omega)
        simpa using this
      refine ⟨hne, W - 1, by omega, ?_, ?_, ?_⟩
      · intro i hi
        have := hd (i + 1) (by omega)
        rwa [Function.iterate_succ_apply] at this
      · have : W = (W - 1) + 1 := by omega
        rw [this, Function.iterate_succ_apply] at hm
        exact hm
      · intro j hj1 hj2
        have := hj (j + 1) (by omega) (by omega)
        rwa [Function.iterate_succ_apply] at this
  · rintro ⟨hd0, h | ⟨hne, W, hW, hd, hm, hj⟩⟩
    · refine ⟨1, le_rfl, ?_, by simpa using h, ?_⟩
      · intro i hi
        have : i = 0 := by omega
        subst this
        simpa using hd0
      · intro j hj1 hj2; omega
    · refine ⟨W + 1, by omega, ?_, ?_, ?_⟩
      · intro i hi
        cases i with
        | zero => simpa using hd0
        | succ i =>
          rw [Function.iterate_succ_apply]
          exact hd i (by omega)
      · rw [Function.iterate_succ_apply]; exact hm
      · intro j hj1 hj2
        cases j with
        | zero => omega
        | succ j =>
          rw [Function.iterate_succ_apply]
          by_cases hj0 : j = 0
          · subst hj0; simpa using hne
          · exact hj j (by omega) (by omega)

/-- Fuelled all-deep first-return search; `none` is out of fuel. -/
def srch (m0 : ℕ) : ℕ → ℕ → Option Bool
  | 0, _ => none
  | k + 1, x =>
    bif Nat.ble 2 (depthC x) then
      (bif Nat.beq (mantC (hopC x)) m0 then some true else srch m0 k (hopC x))
    else some false

theorem srch_spec (m0 : ℕ) : ∀ k x, x % 2 = 1 → ∀ b, srch m0 k x = some b →
    (b = true ↔ RetFrom m0 x) := by
  intro k
  induction k with
  | zero => intro x hx b h; simp [srch] at h
  | succ k ih =>
    intro x hx b h
    unfold srch at h
    have hn : hopNext x = hopC x := hopNext_eq_C hx
    have hodd : hopNext x % 2 = 1 := (hop_facts x hx).2.2.2
    rw [← hn] at h
    rw [retFrom_iff, depth_eq_C]
    cases h1 : Nat.ble 2 (depthC x)
    · rw [h1, Bool.cond_false] at h
      injection h with h; subst h
      have : ¬ 2 ≤ depthC x := by
        intro hh
        have h3 : Nat.ble 2 (depthC x) = true := by simpa [Nat.ble_eq] using hh
        rw [h1] at h3; exact Bool.false_ne_true h3
      simp only [Bool.false_eq_true, false_iff]
      intro hc; exact this hc.1
    · have h1' : 2 ≤ depthC x := by simpa [Nat.ble_eq] using h1
      rw [h1, Bool.cond_true] at h
      cases h2 : Nat.beq (mantC (hopNext x)) m0
      · rw [h2, Bool.cond_false] at h
        have h2' : ¬ mantissa (hopNext x) = m0 := by
          rw [mantissa_eq_C]; intro hh; simp [hh] at h2
        have := ih (hopNext x) hodd b h
        rw [this]
        constructor
        · intro hr; exact ⟨h1', Or.inr ⟨h2', hr⟩⟩
        · rintro ⟨_, h3 | ⟨_, h3⟩⟩
          · exact absurd h3 h2'
          · exact h3
      · rw [h2, Bool.cond_true] at h
        injection h with h; subst h
        have h2' : mantissa (hopNext x) = m0 := by
          rw [mantissa_eq_C]; simpa [Nat.beq_eq] using h2
        simp only [true_iff]
        exact ⟨h1', Or.inl h2'⟩

/-! ## The census computation -/

def inSetB (x : ℕ) : Bool := Nat.beq x 3 || Nat.beq x 23 || Nat.beq x 39 || Nat.beq x 5631

theorem inSetB_iff (x : ℕ) : inSetB x = true ↔ (x = 3 ∨ x = 23 ∨ x = 39 ∨ x = 5631) := by
  simp [inSetB, Nat.beq_eq, or_assoc]

def chk (x : ℕ) : Bool :=
  match srch (mantC x) 64 x with
  | some b => bif b then inSetB x else !inSetB x
  | none => false

def chkI (i : ℕ) : Bool := Nat.ble 500000 i || chk (Nat.add (Nat.mul 4 i) 3)

def allChk : ℕ → ℕ → Bool
  | 0, lo => chkI lo
  | k + 1, lo => allChk k lo && allChk k (Nat.add lo (Nat.pow 2 k))

theorem allChk_spec : ∀ k lo, allChk k lo = true → ∀ i, lo ≤ i → i < lo + 2 ^ k → chkI i = true := by
  intro k
  induction k with
  | zero =>
    intro lo h i h1 h2
    have : i = lo := by simp at h2; omega
    subst this; exact h
  | succ k ih =>
    intro lo h i h1 h2
    unfold allChk at h
    rw [Bool.and_eq_true] at h
    by_cases hi : i < lo + 2 ^ k
    · exact ih lo h.1 i h1 hi
    · have h3 := ih (Nat.add lo (Nat.pow 2 k)) h.2 i (by show lo + 2 ^ k ≤ i; omega)
        (by show i < lo + 2 ^ k + 2 ^ k; rw [pow_succ] at h2; omega)
      exact h3

theorem chk_spec {x : ℕ} (hx : x % 2 = 1) (h : chk x = true) :
    RetFrom (mantissa x) x ↔ (x = 3 ∨ x = 23 ∨ x = 39 ∨ x = 5631) := by
  unfold chk at h
  cases hs : srch (mantC x) 64 x with
  | none => rw [hs] at h; simp at h
  | some b =>
    rw [hs] at h
    have hspec := srch_spec (mantC x) 64 x hx b hs
    rw [← mantissa_eq_C] at hspec
    rw [← hspec, ← inSetB_iff]
    cases b <;> simp_all

/-! The kernel check of the census, in 31 blocks of `2^14` starts `x_0 = 4i + 3`. -/

theorem chunk_0 : allChk 14 (0 * 16384) = true := by decide +kernel

theorem chunk_1 : allChk 14 (1 * 16384) = true := by decide +kernel

theorem chunk_2 : allChk 14 (2 * 16384) = true := by decide +kernel

theorem chunk_3 : allChk 14 (3 * 16384) = true := by decide +kernel

theorem chunk_4 : allChk 14 (4 * 16384) = true := by decide +kernel

theorem chunk_5 : allChk 14 (5 * 16384) = true := by decide +kernel

theorem chunk_6 : allChk 14 (6 * 16384) = true := by decide +kernel

theorem chunk_7 : allChk 14 (7 * 16384) = true := by decide +kernel

theorem chunk_8 : allChk 14 (8 * 16384) = true := by decide +kernel

theorem chunk_9 : allChk 14 (9 * 16384) = true := by decide +kernel

theorem chunk_10 : allChk 14 (10 * 16384) = true := by decide +kernel

theorem chunk_11 : allChk 14 (11 * 16384) = true := by decide +kernel

theorem chunk_12 : allChk 14 (12 * 16384) = true := by decide +kernel

theorem chunk_13 : allChk 14 (13 * 16384) = true := by decide +kernel

theorem chunk_14 : allChk 14 (14 * 16384) = true := by decide +kernel

theorem chunk_15 : allChk 14 (15 * 16384) = true := by decide +kernel

theorem chunk_16 : allChk 14 (16 * 16384) = true := by decide +kernel

theorem chunk_17 : allChk 14 (17 * 16384) = true := by decide +kernel

theorem chunk_18 : allChk 14 (18 * 16384) = true := by decide +kernel

theorem chunk_19 : allChk 14 (19 * 16384) = true := by decide +kernel

theorem chunk_20 : allChk 14 (20 * 16384) = true := by decide +kernel

theorem chunk_21 : allChk 14 (21 * 16384) = true := by decide +kernel

theorem chunk_22 : allChk 14 (22 * 16384) = true := by decide +kernel

theorem chunk_23 : allChk 14 (23 * 16384) = true := by decide +kernel

theorem chunk_24 : allChk 14 (24 * 16384) = true := by decide +kernel

theorem chunk_25 : allChk 14 (25 * 16384) = true := by decide +kernel

theorem chunk_26 : allChk 14 (26 * 16384) = true := by decide +kernel

theorem chunk_27 : allChk 14 (27 * 16384) = true := by decide +kernel

theorem chunk_28 : allChk 14 (28 * 16384) = true := by decide +kernel

theorem chunk_29 : allChk 14 (29 * 16384) = true := by decide +kernel

theorem chunk_30 : allChk 14 (30 * 16384) = true := by decide +kernel

theorem chk_all : ∀ i, i < 500000 → chkI i = true := by
  intro i hi
  have hj : i / 16384 < 31 := by omega
  have h : allChk 14 (i / 16384 * 16384) = true := by
    generalize i / 16384 = j at hj ⊢
    interval_cases j
    exacts [chunk_0, chunk_1, chunk_2, chunk_3, chunk_4, chunk_5, chunk_6, chunk_7, chunk_8, chunk_9, chunk_10, chunk_11, chunk_12, chunk_13, chunk_14, chunk_15, chunk_16, chunk_17, chunk_18, chunk_19, chunk_20, chunk_21, chunk_22, chunk_23, chunk_24, chunk_25, chunk_26, chunk_27, chunk_28, chunk_29, chunk_30]
  exact allChk_spec 14 _ h i (by omega) (by omega)

theorem FirstDeepReturn_unique {x0 W1 W2 : ℕ} (h1 : FirstDeepReturn x0 W1)
    (h2 : FirstDeepReturn x0 W2) : W1 = W2 := by
  by_contra hne
  rcases Nat.lt_or_gt_of_ne hne with hlt | hlt
  · exact h2.2.2.2 W1 h1.1 hlt h1.2.2.1
  · exact h1.2.2.2 W2 h2.1 hlt h2.2.2.1

theorem anchors_chain {x0 : ℕ} (hx : x0 % 2 = 1) (W : ℕ) : IsChain (anchors x0) W := by
  refine ⟨hx, fun i _ => ?_⟩
  unfold anchors
  rw [Function.iterate_succ_apply']

theorem fdr_of_check {x0 W : ℕ} (hx0 : x0 % 2 = 1) (h1 : 1 ≤ W)
    (h2 : ∀ i < W, 2 ≤ depthC (hopC^[i] x0)) (h3 : mantC (hopC^[W] x0) = mantC x0)
    (h4 : ∀ j < W, 1 ≤ j → mantC (hopC^[j] x0) ≠ mantC x0) : FirstDeepReturn x0 W := by
  have e : ∀ i, anchors x0 i = hopC^[i] x0 := fun i => (iter_hop_eq_C hx0 i).1
  refine ⟨h1, fun i hi => ?_, ?_, fun j hj1 hj2 => ?_⟩
  · rw [e, depth_eq_C]; exact h2 i hi
  · rw [e, mantissa_eq_C, mantissa_eq_C]; exact h3
  · rw [e, mantissa_eq_C, mantissa_eq_C]; exact h4 j hj2 hj1

theorem spike_of_check {x0 W : ℕ} (hx0 : x0 % 2 = 1) (hF : FirstDeepReturn x0 W)
    (hs : depthC (hopC^[W] x0) < depthC x0)
    (hX : 0 < ∑ i ∈ Finset.range W, (hopVC (hopC^[i] x0) - 1)) :
    ∀ W', FirstDeepReturn x0 W' →
      depth (anchors x0 W') < depth x0 ∧ 0 < chainX (anchors x0) W' := by
  intro W' hF'
  have hW : W' = W := FirstDeepReturn_unique hF' hF
  subst hW
  have e : ∀ i, anchors x0 i = hopC^[i] x0 := fun i => (iter_hop_eq_C hx0 i).1
  refine ⟨?_, ?_⟩
  · rw [e, depth_eq_C, depth_eq_C]; exact hs
  · unfold chainX
    have : ∀ i ∈ Finset.range W', hopV (anchors x0 i) - 1 = hopVC (hopC^[i] x0) - 1 := by
      intro i _
      have hodd_i : anchors x0 i % 2 = 1 := (iter_hop_eq_C hx0 i).2
      have : hopV (anchors x0 i) = hopVC (hopC^[i] x0) := by
        rw [← e i]; exact hopV_eq_C hodd_i
      rw [this]
    rw [Finset.sum_congr rfl this]
    exact hX

theorem census_holds : census := by
  intro x0 hlt hodd
  have hK : ∀ W, FirstDeepReturn x0 W →
      (chainD (anchors x0) W : ℝ) * (L3 - 3 / 2) <
        (depth (anchors x0 W) : ℝ) - depth x0 + chainX (anchors x0) W := by
    intro W hF
    have hr : IsMantissaReturn (anchors x0) W :=
      ⟨anchors_chain hodd W, hF.1, hF.2.2.1⟩
    exact (kDagger_holds (anchors x0) W hr).2 hF.2.1 |>.1
  have hiff : (∃ W, FirstDeepReturn x0 W) ↔ RetFrom (mantissa x0) x0 := Iff.rfl
  by_cases h4 : x0 % 4 = 3
  · obtain ⟨i, rfl⟩ : ∃ i, x0 = 4 * i + 3 := ⟨x0 / 4, by omega⟩
    have hi : i < 500000 := by omega
    have hc : chkI i = true := chk_all i hi
    have hc' : chk (4 * i + 3) = true := by
      unfold chkI at hc
      have : Nat.ble 500000 i = false := by
        cases h : Nat.ble 500000 i
        · rfl
        · simp [Nat.ble_eq] at h; omega
      rw [this, Bool.false_or] at hc
      exact hc
    have hspec := chk_spec hodd hc'
    refine ⟨by rw [hiff]; exact hspec, ?_⟩
    intro W hF
    by_cases hS : 4 * i + 3 = 3 ∨ 4 * i + 3 = 23 ∨ 4 * i + 3 = 39 ∨ 4 * i + 3 = 5631
    · obtain ⟨hsp, hX⟩ : depth (anchors (4 * i + 3) W) < depth (4 * i + 3) ∧
          0 < chainX (anchors (4 * i + 3)) W := by
        rcases hS with h | h | h | h
        · rw [h] at hF ⊢
          exact spike_of_check (by norm_num) (fdr_of_check (W := 1) (by norm_num) (by norm_num)
            (by decide +kernel) (by decide +kernel) (by decide +kernel))
            (by decide +kernel) (by decide +kernel) W hF
        · rw [h] at hF ⊢
          exact spike_of_check (by norm_num) (fdr_of_check (W := 1) (by norm_num) (by norm_num)
            (by decide +kernel) (by decide +kernel) (by decide +kernel))
            (by decide +kernel) (by decide +kernel) W hF
        · rw [h] at hF ⊢
          exact spike_of_check (by norm_num) (fdr_of_check (W := 2) (by norm_num) (by norm_num)
            (by decide +kernel) (by decide +kernel) (by decide +kernel))
            (by decide +kernel) (by decide +kernel) W hF
        · rw [h] at hF ⊢
          exact spike_of_check (by norm_num) (fdr_of_check (W := 8) (by norm_num) (by norm_num)
            (by decide +kernel) (by decide +kernel) (by decide +kernel))
            (by decide +kernel) (by decide +kernel) W hF
      exact ⟨hsp, hX, hK W hF⟩
    · exfalso
      have : RetFrom (mantissa (4 * i + 3)) (4 * i + 3) := hiff.mp ⟨W, hF⟩
      exact hS (hspec.mp this)
  · have hd1 : depth x0 < 2 := by
      obtain ⟨hd, hxm, hmodd⟩ := depth_facts x0 hodd
      by_contra hcon
      have h2 : 4 ∣ 2 ^ depth x0 := by
        have : 2 ^ 2 ∣ 2 ^ depth x0 := pow_dvd_pow 2 (by omega)
        simpa using this
      have : 4 ∣ x0 + 1 := by rw [hxm]; exact Dvd.dvd.mul_right h2 _
      omega
    have hnR : ¬ RetFrom (mantissa x0) x0 := fun h => by
      have := ((retFrom_iff _ _).mp h).1; omega
    refine ⟨?_, fun W hF => absurd (hiff.mp ⟨W, hF⟩) hnR⟩
    rw [hiff]
    constructor
    · intro h; exact absurd h hnR
    · intro h; omega

/-! ## LEMMA L-dagger: realization with prescribed deficits -/

theorem anchor_data {d m : ℕ} (hd : 1 ≤ d) (hm : m % 2 = 1) :
    (2 ^ d * m - 1) % 2 = 1 ∧ depth (2 ^ d * m - 1) = d ∧ mantissa (2 ^ d * m - 1) = m := by
  have hm1 : 1 ≤ m := by omega
  have h2 : 2 ≤ 2 ^ d := by
    calc 2 = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ d := Nat.pow_le_pow_right (by norm_num) hd
  have hev : (2 ^ d * m) % 2 = 0 := by
    obtain ⟨e, rfl⟩ : ∃ e, d = e + 1 := ⟨d - 1, by omega⟩
    have : 2 ^ (e + 1) * m = 2 * (2 ^ e * m) := by ring
    rw [this]; omega
  have hpos : 2 ≤ 2 ^ d * m := by nlinarith
  have hx1 : 2 ^ d * m - 1 + 1 = 2 ^ d * m := by omega
  have hdep : depth (2 ^ d * m - 1) = d := by
    unfold depth
    rw [hx1, padicValNat.mul (by positivity) (by omega), padicValNat.prime_pow,
      padicValNat.eq_zero_of_not_dvd (by omega), add_zero]
  refine ⟨by omega, hdep, ?_⟩
  unfold mantissa
  rw [hdep, hx1, Nat.mul_div_cancel_left _ (by positivity)]

theorem hop_conv {d v d' m m' : ℕ} (hd : 1 ≤ d) (hd' : 1 ≤ d')
    (hm : m % 2 = 1) (hm' : m' % 2 = 1)
    (h : 3 ^ d * m + (2 ^ v - 1) = 2 ^ (d' + v) * m') :
    hopV (2 ^ d * m - 1) = v ∧ hopNext (2 ^ d * m - 1) = 2 ^ d' * m' - 1 := by
  obtain ⟨hxo, hxd, hxm⟩ := anchor_data hd hm
  obtain ⟨hyo, hyd, hym⟩ := anchor_data hd' hm'
  have hm1 : 1 ≤ m := by omega
  have hm1' : 1 ≤ m' := by omega
  have h2d : 2 ≤ 2 ^ d := by
    calc 2 = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ d := Nat.pow_le_pow_right (by norm_num) hd
  have h2d' : 2 ≤ 2 ^ d' := by
    calc 2 = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ d' := Nat.pow_le_pow_right (by norm_num) hd'
  have h3 : 1 ≤ 3 ^ d * m := Nat.mul_pos (by positivity) hm1
  have h2v : 1 ≤ 2 ^ v := Nat.one_le_two_pow
  have hx1 : 2 ^ d * m - 1 + 1 = 2 ^ d * m := by
    have : 2 ≤ 2 ^ d * m := by nlinarith
    omega
  have hz : collatzT^[d] (2 ^ d * m - 1) + 1 = 3 ^ d * m := T_odd_run _ _ _ hx1
  have hy1 : 2 ^ d' * m' - 1 + 1 = 2 ^ d' * m' := by
    have : 2 ≤ 2 ^ d' * m' := by nlinarith
    omega
  have hzy : collatzT^[d] (2 ^ d * m - 1) = 2 ^ v * (2 ^ d' * m' - 1) := by
    have e : 2 ^ (d' + v) * m' = 2 ^ v * (2 ^ d' * m') := by rw [pow_add]; ring
    have e2 : 2 ^ v * (2 ^ d' * m' - 1) + 2 ^ v = 2 ^ v * (2 ^ d' * m') := by
      rw [← Nat.mul_succ]; congr 1
    omega
  refine ⟨?_, ?_⟩
  · unfold hopV
    rw [hxd, hzy, padicValNat.mul (by positivity) (by omega), padicValNat.prime_pow,
      padicValNat.eq_zero_of_not_dvd (by omega), add_zero]
  · unfold hopNext
    have hv' : hopV (2 ^ d * m - 1) = v := by
      unfold hopV
      rw [hxd, hzy, padicValNat.mul (by positivity) (by omega), padicValNat.prime_pow,
        padicValNat.eq_zero_of_not_dvd (by omega), add_zero]
    rw [hxd, hv']
    rw [add_comm, Function.iterate_add_apply, hzy]
    exact T_even_run _ _

theorem realizes_succ {W : ℕ} {d v : ℕ → ℕ} (hd : ∀ i ≤ W + 1, 1 ≤ d i) {m : ℕ} :
    Realizes (W + 1) d v m ↔
      m % 2 = 1 ∧ ∃ m', Realizes W d v m' ∧
        3 ^ d W * m' + (2 ^ v W - 1) = 2 ^ (d (W + 1) + v W) * m := by
  constructor
  · rintro ⟨a, hc, hm, hdep, hv⟩
    have hodd := chain_odd hc W (by omega)
    have hodd' := chain_odd hc (W + 1) le_rfl
    refine ⟨?_, mantissa (a W), ⟨a, hc.mono (by omega), rfl, fun i hi => hdep i (by omega),
      fun i hi => hv i (by omega)⟩, ?_⟩
    · rw [← hm]; exact (depth_facts _ hodd').2.2
    · have := hop_ident_nat hodd
      rw [← hc.2 W (by omega), hdep (W + 1) le_rfl, hv W (by omega), hm, hdep W (by omega)] at this
      exact this.symm.trans (mul_comm _ _)
  · rintro ⟨hmodd, m', ⟨a, hc, hm', hdep, hv⟩, h⟩
    have hodd := chain_odd hc W le_rfl
    obtain ⟨_, hdW, hmW⟩ : True ∧ depth (a W) = d W ∧ mantissa (a W) = m' :=
      ⟨trivial, hdep W le_rfl, hm'⟩
    have hm'odd : m' % 2 = 1 := by rw [← hm']; exact (depth_facts _ hodd).2.2
    have haW : a W = 2 ^ d W * m' - 1 := by
      have := (depth_facts _ hodd).2.1
      rw [hdW, hmW] at this
      omega
    obtain ⟨hvW, hnext⟩ := hop_conv (d := d W) (v := v W) (d' := d (W + 1)) (m := m') (m' := m)
      (hd W (by omega)) (hd (W + 1) le_rfl) hm'odd hmodd h
    obtain ⟨hyo, hyd, hym⟩ := anchor_data (hd (W + 1) le_rfl) hmodd
    rw [← haW] at hvW hnext
    refine ⟨fun i => if i ≤ W then a i else 2 ^ d (W + 1) * m - 1, ⟨?_, ?_⟩, ?_, ?_, ?_⟩
    · simpa using hc.1
    · intro i hi
      by_cases hiW : i < W
      · simp only [show i + 1 ≤ W by omega, show i ≤ W by omega, ite_true]
        exact hc.2 i hiW
      · have hiW' : i = W := by omega
        subst hiW'
        simp only [show ¬ (i + 1 ≤ i) by omega, le_refl, ite_true, ite_false]
        exact hnext.symm
    · simpa using hym
    · intro i hi
      by_cases hiW : i ≤ W
      · simp only [hiW, ite_true]; exact hdep i hiW
      · have : i = W + 1 := by omega
        subst this
        simpa using hyd
    · intro i hi
      have hiW : i ≤ W := by omega
      simp only [hiW, ite_true]
      by_cases hiW2 : i < W
      · exact hv i hiW2
      · have : i = W := by omega
        subst this
        rw [hvW]

theorem modeq_inv {α E β : ℕ} (hE : 1 < E) (hβ : α * β % E = 1) (m q : ℕ) :
    α * m ≡ q [MOD E] ↔ m ≡ β * q [MOD E] := by
  have h1 : α * β ≡ 1 [MOD E] := by
    unfold Nat.ModEq; rw [hβ, Nat.mod_eq_of_lt hE]
  constructor
  · intro h
    calc m = 1 * m := (one_mul m).symm
      _ ≡ (β * α) * m [MOD E] := Nat.ModEq.mul_right m (by rw [mul_comm]; exact h1.symm)
      _ = β * (α * m) := by ring
      _ ≡ β * q [MOD E] := Nat.ModEq.mul_left β h
  · intro h
    calc α * m ≡ α * (β * q) [MOD E] := Nat.ModEq.mul_left α h
      _ = (α * β) * q := by ring
      _ ≡ 1 * q [MOD E] := Nat.ModEq.mul_right q h1
      _ = q := one_mul q

theorem step_class {e D α0 c s m : ℕ} (hm : 1 ≤ m) (hc : c < 2 * α0) (hco : c % 2 = 1) :
    (∃ m', (m' % 2 = 1 ∧ m' ≡ s [MOD 3 ^ D]) ∧ 3 ^ e * m' + c = 2 * α0 * m) ↔
      2 * α0 * m ≡ c + 3 ^ e * s [MOD 3 ^ e * 3 ^ D] := by
  have hα : 2 ≤ 2 * α0 := by omega
  have hcm : c ≤ 2 * α0 * m := by nlinarith
  constructor
  · rintro ⟨m', ⟨_, h1⟩, h2⟩
    rw [← h2]
    have := Nat.ModEq.mul_left' (3 ^ e) h1
    rw [add_comm c (3 ^ e * s)]
    exact Nat.ModEq.add_right c this
  · intro h
    have hN : 3 ^ e ∣ 2 * α0 * m - c := by
      have h1 : 2 * α0 * m ≡ c + 3 ^ e * s [MOD 3 ^ e] := Nat.ModEq.of_mul_right _ h
      have h2 : c + 3 ^ e * s ≡ c [MOD 3 ^ e] := by
        unfold Nat.ModEq; simp
      exact (Nat.modEq_iff_dvd' hcm).mp (h2.symm.trans h1.symm |>.symm |>.symm) |> fun h => by
        exact h
    obtain ⟨m', hm'⟩ := hN
    have hsum : 3 ^ e * m' + c = 2 * α0 * m := by omega
    refine ⟨m', ⟨?_, ?_⟩, hsum⟩
    · have hNodd : 3 ^ e % 2 = 1 := by rw [Nat.pow_mod]; simp
      by_contra hcon
      have hev : m' % 2 = 0 := by omega
      have : (3 ^ e * m') % 2 = 0 := by rw [Nat.mul_mod, hev]; simp
      have he : 2 * α0 * m = 2 * (α0 * m) := by ring
      omega
    · have h3 : 3 ^ e * m' + c ≡ c + 3 ^ e * s [MOD 3 ^ e * 3 ^ D] := by rw [hsum]; exact h
      have h4 : 3 ^ e * m' ≡ 3 ^ e * s [MOD 3 ^ e * 3 ^ D] := by
        have : c + 3 ^ e * m' ≡ c + 3 ^ e * s [MOD 3 ^ e * 3 ^ D] := by rw [add_comm]; exact h3
        exact Nat.ModEq.add_left_cancel' c this
      exact Nat.ModEq.mul_left_cancel' (by positivity) h4

theorem realizes_class : ∀ (W : ℕ) (d v : ℕ → ℕ), (∀ i ≤ W, 1 ≤ d i) → (∀ i < W, 1 ≤ v i) →
    ∃ s : ℕ, ∀ m : ℕ,
      Realizes W d v m ↔ (m % 2 = 1 ∧ m ≡ s [MOD 3 ^ ∑ i ∈ Finset.range W, d i]) := by
  intro W
  induction W with
  | zero =>
    intro d v hd hv
    refine ⟨0, fun m => ?_⟩
    simp only [Finset.range_zero, Finset.sum_empty, pow_zero]
    constructor
    · rintro ⟨a, hc, hm, hdep, _⟩
      refine ⟨?_, Nat.modEq_one⟩
      rw [← hm]; exact (depth_facts _ hc.1).2.2
    · rintro ⟨hm, _⟩
      obtain ⟨ho, hdp, hmm⟩ := anchor_data (hd 0 le_rfl) hm
      refine ⟨fun _ => 2 ^ d 0 * m - 1, ⟨ho, fun i hi => by omega⟩, hmm, ?_, fun i hi => by omega⟩
      intro i hi
      have : i = 0 := by omega
      subst this; exact hdp
  | succ W ih =>
    intro d v hd hv
    obtain ⟨s, hs⟩ := ih d v (fun i hi => hd i (by omega)) (fun i hi => hv i (by omega))
    have hvW : 1 ≤ v W := hv W (by omega)
    have hdW : 1 ≤ d W := hd W (by omega)
    have hdW1 : 1 ≤ d (W + 1) := hd (W + 1) le_rfl
    set D : ℕ := ∑ i ∈ Finset.range W, d i with hD
    have hsum : ∑ i ∈ Finset.range (W + 1), d i = D + d W := Finset.sum_range_succ _ _
    rw [hsum]
    -- the constants
    have hc2 : 2 ≤ 2 ^ v W := by
      calc 2 = 2 ^ 1 := by norm_num
        _ ≤ 2 ^ v W := Nat.pow_le_pow_right (by norm_num) hvW
    obtain ⟨α0, hα0⟩ : ∃ α0, 2 ^ (d (W + 1) + v W) = 2 * α0 :=
      ⟨2 ^ (d (W + 1) + v W - 1), by
        rw [← pow_succ']; congr 1; omega⟩
    have hcα : 2 ^ v W - 1 < 2 * α0 := by
      rw [← hα0]
      have : 2 ^ v W ≤ 2 ^ (d (W + 1) + v W) := Nat.pow_le_pow_right (by norm_num) (by omega)
      omega
    have hco : (2 ^ v W - 1) % 2 = 1 := by
      obtain ⟨e, he⟩ : ∃ e, v W = e + 1 := ⟨v W - 1, by omega⟩
      have := @Nat.one_le_two_pow e
      rw [he, pow_succ]; omega
    have hE : 1 < 3 ^ (D + d W) := by
      calc 1 < 3 := by norm_num
        _ = 3 ^ 1 := by norm_num
        _ ≤ 3 ^ (D + d W) := Nat.pow_le_pow_right (by norm_num) (by omega)
    have hcop : Nat.Coprime (2 ^ (d (W + 1) + v W)) (3 ^ (D + d W)) :=
      Nat.Coprime.pow _ _ (by norm_num)
    obtain ⟨β, -, hβ⟩ := Nat.exists_mul_mod_eq_one_of_coprime hcop hE
    have hmod : 3 ^ (D + d W) = 3 ^ d W * 3 ^ D := by rw [add_comm, pow_add]
    refine ⟨β * ((2 ^ v W - 1) + 3 ^ d W * s), fun m => ?_⟩
    rw [realizes_succ hd]
    constructor
    · rintro ⟨hmodd, m', hr, hh⟩
      refine ⟨hmodd, ?_⟩
      have hm1 : 1 ≤ m := by omega
      have hh' : 3 ^ d W * m' + (2 ^ v W - 1) = 2 * α0 * m := by rw [← hα0]; exact hh
      have hcls := (step_class (e := d W) (D := D) (s := s) hm1 hcα hco).mp
        ⟨m', ((hs m').mp hr), hh'⟩
      rw [← hmod, ← hα0] at hcls
      exact (modeq_inv hE hβ m _).mp hcls
    · rintro ⟨hmodd, hmc⟩
      refine ⟨hmodd, ?_⟩
      have hm1 : 1 ≤ m := by omega
      have h1 := (modeq_inv hE hβ m ((2 ^ v W - 1) + 3 ^ d W * s)).mpr hmc
      rw [hα0, hmod] at h1
      obtain ⟨m', hm', heq⟩ := (step_class (e := d W) (D := D) (s := s) hm1 hcα hco).mpr h1
      refine ⟨m', (hs m').mpr hm', ?_⟩
      rw [hα0]; exact heq

theorem lDagger_holds : lDagger := by
  intro W d v hd hv
  obtain ⟨s, hs⟩ := realizes_class W d v hd hv
  set D : ℕ := ∑ i ∈ Finset.range W, d i with hD
  have hM : 1 < 3 ^ D ∨ D = 0 := by
    rcases Nat.eq_zero_or_pos D with h | h
    · exact Or.inr h
    · exact Or.inl (Nat.one_lt_pow h.ne' (by norm_num))
  have hcop : Nat.Coprime 2 (3 ^ D) := Nat.Coprime.pow_right _ (by norm_num)
  -- CRT: an `x` that is odd and congruent to `s` mod `3^D`
  obtain ⟨x, hx2, hx3⟩ : ∃ x, x ≡ 1 [MOD 2] ∧ x ≡ s [MOD 3 ^ D] :=
    ⟨_, (Nat.chineseRemainder hcop 1 s).2⟩
  have hMpos : 0 < 2 * 3 ^ D := by positivity
  have key : ∀ m : ℕ, m % (2 * 3 ^ D) = x % (2 * 3 ^ D) ↔ (m % 2 = 1 ∧ m ≡ s [MOD 3 ^ D]) := by
    intro m
    have : m ≡ x [MOD 2 * 3 ^ D] ↔ (m ≡ x [MOD 2] ∧ m ≡ x [MOD 3 ^ D]) :=
      (Nat.modEq_and_modEq_iff_modEq_mul hcop).symm
    unfold Nat.ModEq at this
    rw [this]
    constructor
    · rintro ⟨h1, h2⟩
      refine ⟨?_, ?_⟩
      · have : x % 2 = 1 := by unfold Nat.ModEq at hx2; simpa using hx2
        omega
      · exact h2.trans hx3
    · rintro ⟨h1, h2⟩
      refine ⟨?_, ?_⟩
      · have : x % 2 = 1 := by unfold Nat.ModEq at hx2; simpa using hx2
        omega
      · exact h2.trans hx3.symm
  refine ⟨x % (2 * 3 ^ D), ⟨Nat.mod_lt _ hMpos, ?_, ?_⟩, ?_⟩
  · have hx : x % 2 = 1 := by unfold Nat.ModEq at hx2; simpa using hx2
    have : x % (2 * 3 ^ D) % 2 = x % 2 := Nat.mod_mod_of_dvd _ (dvd_mul_right 2 _)
    omega
  · intro m
    rw [key, hs]
  · rintro r ⟨hr1, hr2, hr3⟩
    have hrodd : r % (2 * 3 ^ D) = r := Nat.mod_eq_of_lt hr1
    have h1 : r % (2 * 3 ^ D) = x % (2 * 3 ^ D) := (key r).mpr ((hs r).mp ((hr3 r).mp hrodd))
    rw [← h1, hrodd]

theorem claim : statement :=
  ⟨thmU_holds, twinU_holds, aDagger_holds, sDagger_holds, kDagger_holds, census_holds,
    thresholds_holds, eimE1_holds, eimE3_holds, lDagger_holds, rDagger_holds⟩

end Collatz.L379
