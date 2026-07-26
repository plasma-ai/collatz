/-
Collatz/ModelsComputation/L347_AutomaticCertificateKills/Proof.lean --
proof of claim L347 (automatic-certificate uniform kills, kernel
scope).

Proof shape (mirrors the card's _proof.md):

* `walkPeriodicity`: pigeonhole on the N+1 walk states s_0..s_N of an
  N-state space forces a collision s_i = s_j (i < j <= N); the walk is
  then eventually periodic with preperiod i <= N-1 and period
  j - i in [1, N], which divides lcm(1..N).
* `blockSplitting` (Lemma 1.1): induction on l, splitting on the
  parity of T^l(delta); the inductive parity agreement makes the
  threshold summand 3^{a_l}·2^{m-l} ride along under both branches of
  the shortcut map (the odd branch's +1 carry is absorbed by the low
  block exactly).
* `windowTransfer` (THEOREM P): the run on u ++ 0^t ++ v factors
  through the 0-run walk from the state reached on u; for
  t >= N-1 the walk repeats with period lcm(1..N), so machine
  verdicts at exponents m and m - lcm(1..N) coincide once both zero
  runs are >= N long. Strong induction descends any m >= m1 into the
  window.
* `thresholdMonotonicity` (Lemma 0.4): D_{>=N0'} is contained in
  D_{>=N0}, so seed containment and inductivity restrict; the
  diagonal condition does not mention the threshold.
-/
import Collatz.ModelsComputation.L347_AutomaticCertificateKills.Statement

namespace Collatz.L347

/-! ## lcm(1..N) facts -/

theorem dvd_lcmUpTo {k N : ℕ} (h1 : 1 ≤ k) (h2 : k ≤ N) :
    k ∣ lcmUpTo N :=
  Finset.dvd_lcm (Finset.mem_Icc.mpr ⟨h1, h2⟩)

theorem lcmUpTo_pos (N : ℕ) : 0 < lcmUpTo N := by
  rw [Nat.pos_iff_ne_zero]
  intro h
  rw [lcmUpTo, Finset.lcm_eq_zero_iff] at h
  obtain ⟨k, hk, hk0⟩ := h
  rw [Finset.mem_Icc] at hk
  simp only [id] at hk0
  omega

/-! ## Part 1: walk periodicity -/

theorem walkPeriodicity_proof : walkPeriodicity := by
  intro N hN step s
  -- pigeonhole: the N+1 walk states s_0, …, s_N live on N states
  obtain ⟨a, b, hab, heq⟩ :=
    Fintype.exists_ne_map_eq_of_card_lt
      (fun i : Fin (N + 1) => step^[(i : ℕ)] s) (by simp)
  have key : ∃ i j : ℕ, i < j ∧ j ≤ N ∧ step^[j] s = step^[i] s := by
    rcases lt_trichotomy (a : ℕ) (b : ℕ) with h | h | h
    · exact ⟨a, b, h, b.is_le, heq.symm⟩
    · exact absurd (Fin.ext h) hab
    · exact ⟨b, a, h, a.is_le, heq⟩
  obtain ⟨i, j, hij, hjN, hcol⟩ := key
  refine ⟨i, j - i, by omega, by omega,
    dvd_lcmUpTo (by omega) (by omega), ?_⟩
  intro t ht
  rw [show t + (j - i) = (t - i) + j by omega,
    Function.iterate_add_apply, hcol, ← Function.iterate_add_apply,
    show t - i + i = t by omega]

/-- Iterated form: past the preperiod the walk repeats with any
multiple of the period, in particular with lcm(1..N) itself. -/
theorem iterate_add_lcmUpTo {N : ℕ} (hN : 1 ≤ N)
    (step : Fin N → Fin N) (s : Fin N) {t : ℕ} (ht : N - 1 ≤ t) :
    step^[t + lcmUpTo N] s = step^[t] s := by
  obtain ⟨ρ, π, hρ, hπ1, hπdvd, hper⟩ := walkPeriodicity_proof N hN step s
  obtain ⟨k, hk⟩ := hπdvd
  have hmul : ∀ n : ℕ, step^[t + π * n] s = step^[t] s := by
    intro n
    induction n with
    | zero => simp
    | succ n ihn =>
        rw [show t + π * (n + 1) = t + π * n + π by ring,
          hper (t + π * n) (by omega)]
        exact ihn
  rw [hk]
  exact hmul k

/-! ## Part 2: block splitting -/

theorem oddStepCount_succ (n l : ℕ) :
    oddStepCount n (l + 1) =
      oddStepCount n l + if collatzT^[l] n % 2 = 1 then 1 else 0 := by
  by_cases h : collatzT^[l] n % 2 = 1
  · rw [oddStepCount, oddStepCount, Finset.range_add_one,
      Finset.filter_insert, if_pos h, if_pos h,
      Finset.card_insert_of_notMem (fun hmem =>
        absurd (Finset.mem_range.mp (Finset.mem_filter.mp hmem).1)
          (lt_irrefl l))]
  · rw [oddStepCount, oddStepCount, Finset.range_add_one,
      Finset.filter_insert, if_neg h, if_neg h, Nat.add_zero]

theorem blockSplitting_proof : blockSplitting := by
  intro δ m l
  induction l with
  | zero =>
      intro h1m
      have h2m : 2 ^ m % 2 = 0 := by
        have : (2 : ℕ) ∣ 2 ^ m := dvd_pow_self 2 (by omega)
        omega
      constructor
      · simp [oddStepCount]
      · simp only [Function.iterate_zero_apply]
        omega
  | succ l ihl =>
      intro hm
      obtain ⟨hval, hpar⟩ := ihl (by omega)
      -- the split value, rebalanced to expose one factor of 2 on the
      -- threshold summand; `y` is the halved summand, the omega atom
      have hval2 : collatzT^[l] (2 ^ m + δ) =
          2 * (3 ^ oddStepCount δ l * 2 ^ (m - (l + 1))) +
            collatzT^[l] δ := by
        rw [hval, show m - l = (m - (l + 1)) + 1 by omega]
        ring
      have hQ : (2 : ℕ) ∣ 2 ^ (m - (l + 1)) := dvd_pow_self 2 (by omega)
      have hy2 : (2 : ℕ) ∣ 3 ^ oddStepCount δ l * 2 ^ (m - (l + 1)) :=
        hQ.mul_left _
      rw [Function.iterate_succ_apply', Function.iterate_succ_apply']
      by_cases h : collatzT^[l] δ % 2 = 1
      · -- odd step: the +1 carry is absorbed by the low block
        have hcnt : oddStepCount δ (l + 1) = oddStepCount δ l + 1 := by
          rw [oddStepCount_succ, if_pos h]
        have hxodd : collatzT^[l] (2 ^ m + δ) % 2 = 1 := by omega
        rw [collatzT_of_odd hxodd, collatzT_of_odd h, hcnt]
        have hkey : (3 : ℕ) ^ (oddStepCount δ l + 1) * 2 ^ (m - (l + 1)) =
            3 * (3 ^ oddStepCount δ l * 2 ^ (m - (l + 1))) := by
          rw [pow_succ]; ring
        rw [hkey]
        constructor
        · omega
        · omega
      · -- even step: both summands halve
        have hcnt : oddStepCount δ (l + 1) = oddStepCount δ l := by
          rw [oddStepCount_succ, if_neg h, Nat.add_zero]
        have hxeven : collatzT^[l] (2 ^ m + δ) % 2 = 0 := by omega
        rw [collatzT_of_even hxeven, collatzT_of_even (by omega), hcnt]
        constructor
        · omega
        · omega

/-! ## Part 3: window transfer (THEOREM P) -/

theorem runFrom_append {N : ℕ} (M : CompleteDFA N) (q : Fin N)
    (w₁ w₂ : List (Fin 4)) :
    M.runFrom q (w₁ ++ w₂) = M.runFrom (M.runFrom q w₁) w₂ :=
  List.foldl_append

theorem runFrom_replicate_zero {N : ℕ} (M : CompleteDFA N) (q : Fin N)
    (t : ℕ) :
    M.runFrom q (List.replicate t (0 : Fin 4)) =
      (fun p => M.step p 0)^[t] q := by
  induction t generalizing q with
  | zero => rfl
  | succ t iht =>
      rw [List.replicate_succ, Function.iterate_succ_apply]
      exact iht (M.step q 0)

/-- The pumping step: once both zero runs are at least `N` long, the
machine's verdict on a block word is unchanged by shortening the run
by `lcm(1..N)`. -/
theorem verdictOn_wordAt_sub_lcm {N : ℕ} (hN : 1 ≤ N)
    (M : CompleteDFA N) (b : BlockWord) {m₁ m : ℕ}
    (hc : b.c + N ≤ m₁) (hm : m₁ + lcmUpTo N ≤ m) (hm₁ : m₁ ≤ m) :
    M.verdictOn (b.wordAt (m - lcmUpTo N)) = M.verdictOn (b.wordAt m) := by
  have hpos : 0 < lcmUpTo N := lcmUpTo_pos N
  unfold CompleteDFA.verdictOn BlockWord.wordAt
  rw [runFrom_append, runFrom_append, runFrom_append, runFrom_append,
    runFrom_replicate_zero, runFrom_replicate_zero]
  congr 2
  rw [show m - b.c = ((m - lcmUpTo N) - b.c) + lcmUpTo N by omega]
  exact (iterate_add_lcmUpTo hN _ _ (by omega)).symm

theorem windowTransfer_proof : windowTransfer := by
  intro N hN obs m₁ hobs B hwindow m
  induction m using Nat.strong_induction_on with
  | _ m ihm =>
      intro hm hex
      obtain ⟨M, hB, hsat⟩ := hex
      rcases Nat.lt_or_ge m (m₁ + lcmUpTo N) with hlt | hge
      · exact hwindow m hm hlt ⟨M, hB, hsat⟩
      · have hpos : 0 < lcmUpTo N := lcmUpTo_pos N
        refine ihm (m - lcmUpTo N) (by omega) (by omega) ⟨M, hB, ?_⟩
        intro b hb
        rw [verdictOn_wordAt_sub_lcm hN M b (hobs b hb) hge (by omega)]
        exact hsat b hb

/-! ## Part 4: threshold monotonicity -/

theorem thresholdMonotonicity_proof : thresholdMonotonicity := by
  intro U N₀ N₀' _ hle hcert
  obtain ⟨hseed, hcomp, hdiag⟩ := hcert
  refine ⟨?_, ?_, hdiag⟩
  · intro p hp
    obtain ⟨n, hn, rfl⟩ := hp
    exact hseed ⟨n, by omega, rfl⟩
  · intro x y z hxy hyz
    obtain ⟨n, hn, heq⟩ := hyz
    exact hcomp x y z hxy ⟨n, by omega, heq⟩

/-! ## The claim -/

theorem claim : statement :=
  ⟨walkPeriodicity_proof, blockSplitting_proof, windowTransfer_proof,
    thresholdMonotonicity_proof⟩

end Collatz.L347
