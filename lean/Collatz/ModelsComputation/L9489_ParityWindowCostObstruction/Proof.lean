/-
Collatz/ModelsComputation/L9489_ParityWindowCostObstruction/Proof.lean -- proof of claim L9489.

Wiki claim: wiki/theory/models_computation/L9489_parity_window_cost_obstruction (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Periodic digit runs: one exponent `N` (even, positive) makes reading
  `N` more copies of either digit after `N` copies change no state
  (`exists_idem_readout`); the one-run rate of a state is the cost
  `cyc N true q` of one such period after the transient, and a run of
  `N(m+1)` copies costs a constant plus `m` periods (`rep_mul`).
* Parity windows: the first `L` parities split along iterates
  (`pw_add`); literal runs `x + 1 = 2^a c` and `x = 2^a z` give `a`
  ones and `a` zeros (`T_ones`, `T_zeros`, `pw_ones`, `pw_zeros`); a
  parity word fixes a residue class modulo `2^S` on which `T^S` is
  affine with slope `3^o` (`shift`, `exists_pw`).
* Section 1 (every reachable state has at least the initial one-tail
  rate): for each word `w` and large `R`, a unit source reading
  `w 1^R` joins by whole odd-to-odd steps (`next_odd`, `chain`), with
  every vertex above the orbit of 31 and so outside `W` (L9488's
  `not_mem_W`), to a target `2^R t - 1` reading `1^(R-1)`
  (`pred_family`); the weak payments, divided by `R`, give
  `cyc q0 <= cyc (run q0 w)` (`rate_le`).
* Section 2 (literal same-length edges): `2^N = 1 + 3^h e` with
  `3 ∤ e` (`two_pow_eq`); the powers of `2^N` reach every residue
  `≡ 1 (mod 3^h)` modulo every higher power of 3 (`pow_three_pow`,
  `lift`, `lift_large`); with `y = 3^(a+1) - 3^h`,
  `z = 2^(s+1) y - 1` and `2^E z ≡ -1 (mod 3^(a+3))`, the source
  `x = 2^(a+2) k - 1` and `T(x) = A(x)` share the binary length
  `a + 2 + E + s` (`size_lo`, `size_hi`) and read `1^(a+2) 0^E 1^s`
  and `1^(a+1) 0^E 1^(s+1)` (`edge_family`), for an unbounded set of
  `E` divisible by `N`.
* Section 3: the readout of `1^a 0^(N(m+1)) 1^b` is affine in `m`
  (`total_zero_block`), so each strict edge inequality holds for all
  large `m` (`eventually_pos`, `common_bound`); with `B = N + h + 1`,
  the `N` inequalities between the windows `1^(B+N-j) 0^E 1^(N+j)`,
  `j < N`, telescope to `cyc q0 - cyc qE > 0` with `qE` reachable,
  against Section 1 (`no_readout`).
-/
import Collatz.ModelsComputation.L9489_ParityWindowCostObstruction.Statement
import Collatz.ModelsComputation.L9488_AdditiveBinaryCostObstruction.Proof

namespace Collatz.L9489

/-! ### Readout basics -/

namespace Readout

variable {Q : Type} (M : Readout Q)

theorem run_append (q : Q) (w1 w2 : List Bool) :
    M.run q (w1 ++ w2) = M.run (M.run q w1) w2 := by
  induction w1 generalizing q with
  | nil => rfl
  | cons b w ih => exact ih _

theorem cost_append (q : Q) (w1 w2 : List Bool) :
    M.cost q (w1 ++ w2) = M.cost q w1 + M.cost (M.run q w1) w2 := by
  induction w1 generalizing q with
  | nil => simp [cost, run]
  | cons b w ih =>
    simp only [List.cons_append, cost, run, ih]; ring

theorem abs_cost_le (K : ℝ) (hK : ∀ q b, |M.weight q b| ≤ K) (q : Q) (w : List Bool) :
    |M.cost q w| ≤ w.length * K := by
  induction w generalizing q with
  | nil => simp [cost]
  | cons b w ih =>
    simp only [cost, List.length_cons, Nat.cast_add, Nat.cast_one]
    have h1 := ih (M.step q b)
    have h2 := hK q b
    calc |M.weight q b + M.cost (M.step q b) w|
        ≤ |M.weight q b| + |M.cost (M.step q b) w| := abs_add_le _ _
      _ ≤ _ := by linarith

/-- Cost plus terminal weight of a word read from `q`. -/
def total (q : Q) (w : List Bool) : ℝ :=
  M.cost q w + M.final (M.run q w)

theorem total_append (q : Q) (w1 w2 : List Bool) :
    M.total q (w1 ++ w2) = M.cost q w1 + M.total (M.run q w1) w2 := by
  simp only [total, cost_append, run_append]; ring

theorem value_eq (n : ℕ) : M.value n = M.total M.start (parityWindow n).tail := rfl

theorem run_replicate (q : Q) (b : Bool) (n : ℕ) :
    M.run q (List.replicate n b) = (fun p => M.step p b)^[n] q := by
  induction n generalizing q with
  | zero => rfl
  | succ n ih => simp only [List.replicate_succ, run, ih, Function.iterate_succ_apply]

theorem cost_replicate_succ (q : Q) (b : Bool) (n : ℕ) :
    M.cost (M.step q b) (List.replicate n b) =
      M.cost q (List.replicate n b) + M.weight (M.run q (List.replicate n b)) b -
        M.weight q b := by
  have h1 : M.cost q (List.replicate (n + 1) b) =
      M.weight q b + M.cost (M.step q b) (List.replicate n b) := by
    rw [List.replicate_succ]; rfl
  have h2 : M.cost q (List.replicate (n + 1) b) =
      M.cost q (List.replicate n b) + M.weight (M.run q (List.replicate n b)) b := by
    rw [List.replicate_succ', cost_append]; simp [cost]
  linarith

end Readout

/-! ### Idempotent periods -/

theorem iter_period {α : Type} (F : α → α) (a p : ℕ) (h : F^[a + p] = F^[a]) :
    ∀ i n, a ≤ n → F^[n + p * i] = F^[n] := by
  intro i
  induction i with
  | zero => intro n _; simp
  | succ i ih =>
    intro n hn
    have hm : a ≤ n + p * i := le_trans hn (Nat.le_add_right _ _)
    have e : n + p * (i + 1) = (n + p * i - a) + (a + p) := by
      rw [mul_add, mul_one]; omega
    rw [e, Function.iterate_add, h, ← Function.iterate_add, Nat.sub_add_cancel hm, ih n hn]

theorem exists_idem {α : Type} [Finite α] (F : α → α) :
    ∃ N, 1 ≤ N ∧ F^[N + N] = F^[N] := by
  obtain ⟨a, b, hab, he⟩ := Finite.exists_ne_map_eq_of_infinite (fun n : ℕ => F^[n])
  have key : ∀ a b : ℕ, a < b → F^[a] = F^[b] → ∃ N, 1 ≤ N ∧ F^[N + N] = F^[N] := by
    intro a b hlt he
    have hp : F^[a + (b - a)] = F^[a] := by rw [Nat.add_sub_cancel' hlt.le]; exact he.symm
    refine ⟨(b - a) * (a + 1), ?_, ?_⟩
    · exact Nat.one_le_iff_ne_zero.mpr (Nat.mul_ne_zero (by omega) (by omega))
    · exact iter_period F a (b - a) hp (a + 1) _ (by nlinarith [Nat.sub_pos_of_lt hlt])
  rcases Nat.lt_or_gt_of_ne hab with h | h
  · exact key a b h he
  · exact key b a h he.symm

theorem idem_mul {α : Type} (F : α → α) (N : ℕ) (h : F^[N + N] = F^[N]) :
    ∀ m, 1 ≤ m → F^[N * m] = F^[N] := by
  intro m hm
  induction m with
  | zero => omega
  | succ m ih =>
    rcases Nat.eq_zero_or_pos m with h0 | h0
    · subst h0; simp
    · rw [Nat.mul_succ, Function.iterate_add, ih h0, ← Function.iterate_add, h]

/-! ### Parity windows of the shortcut trajectory -/

theorem parity_succ (n i : ℕ) : parity n (i + 1) = parity (collatzT n) i := rfl

/-- The first `L` parities of the trajectory of `x`. -/
def pw (x L : ℕ) : List Bool :=
  (List.range L).map (parity x)

theorem pw_length (x L : ℕ) : (pw x L).length = L := by
  simp [pw]

theorem parityWindow_eq (n : ℕ) : parityWindow n = pw n (Nat.size n) := rfl

theorem pw_zero (x : ℕ) : pw x 0 = [] := rfl

theorem pw_succ (x L : ℕ) : pw x (L + 1) = parity x 0 :: pw (collatzT x) L := by
  simp only [pw, List.range_succ_eq_map, List.map_cons, List.map_map]
  rfl

theorem pw_add (x a b : ℕ) : pw x (a + b) = pw x a ++ pw (collatzT^[a] x) b := by
  simp only [pw, List.range_add, List.map_append, List.map_map]
  congr 1
  apply List.map_congr_left
  intro i _
  simp only [Function.comp, parity, ← Function.iterate_add_apply, add_comm]

/-! ### Literal runs of odd and even steps -/

theorem T_ones (j : ℕ) : ∀ i x c : ℕ, x + 1 = 2 ^ (i + j) * c →
    collatzT^[i] x + 1 = 2 ^ j * 3 ^ i * c := by
  intro i
  induction i with
  | zero => intro x c h; simpa using h
  | succ i ih =>
    intro x c h
    have hP : x + 1 = 2 * (2 ^ (i + j) * c) := by
      rw [h, show i + 1 + j = (i + j) + 1 by omega, pow_succ]; ring
    have hT : collatzT x + 1 = 2 ^ (i + j) * (3 * c) := by
      rw [collatzT_of_odd (by omega)]
      have : 2 ^ (i + j) * (3 * c) = 3 * (2 ^ (i + j) * c) := by ring
      rw [this]; omega
    rw [Function.iterate_succ_apply, ih _ _ hT]
    ring

theorem T_zeros (j : ℕ) : ∀ i x z : ℕ, x = 2 ^ (i + j) * z → collatzT^[i] x = 2 ^ j * z := by
  intro i
  induction i with
  | zero => intro x z h; simpa using h
  | succ i ih =>
    intro x z h
    have hP : x = 2 * (2 ^ (i + j) * z) := by
      rw [h, show i + 1 + j = (i + j) + 1 by omega, pow_succ]; ring
    have hT : collatzT x = 2 ^ (i + j) * z := by
      rw [collatzT_of_even (by omega)]; omega
    rw [Function.iterate_succ_apply, ih _ _ hT]

theorem pw_ones {x a c : ℕ} (h : x + 1 = 2 ^ a * c) : pw x a = List.replicate a true := by
  rw [List.eq_replicate_iff]
  refine ⟨pw_length _ _, ?_⟩
  intro b hb
  simp only [pw, List.mem_map, List.mem_range] at hb
  obtain ⟨i, hi, rfl⟩ := hb
  have e := T_ones (a - i) i x c (by rw [show i + (a - i) = a by omega]; exact h)
  have h2 : 2 ^ (a - i) = 2 * 2 ^ (a - i - 1) := by
    rw [← pow_succ']; congr 1; omega
  rw [h2] at e
  simp only [parity, decide_eq_true_eq]
  have : collatzT^[i] x + 1 = 2 * (2 ^ (a - i - 1) * 3 ^ i * c) := by rw [e]; ring
  omega

theorem pw_zeros {x a z : ℕ} (h : x = 2 ^ a * z) : pw x a = List.replicate a false := by
  rw [List.eq_replicate_iff]
  refine ⟨pw_length _ _, ?_⟩
  intro b hb
  simp only [pw, List.mem_map, List.mem_range] at hb
  obtain ⟨i, hi, rfl⟩ := hb
  have e := T_zeros (a - i) i x z (by rw [show i + (a - i) = a by omega]; exact h)
  have h2 : 2 ^ (a - i) = 2 * 2 ^ (a - i - 1) := by
    rw [← pow_succ']; congr 1; omega
  rw [h2] at e
  simp only [parity, decide_eq_false_iff_not]
  have : collatzT^[i] x = 2 * (2 ^ (a - i - 1) * z) := by rw [e]; ring
  omega

/-! ### The cylinder of a parity word -/

theorem parity_zero (n : ℕ) : parity n 0 = decide (n % 2 = 1) := rfl

theorem shift (S : ℕ) : ∀ x : ℕ, ∃ a : ℕ, ∀ k : ℕ,
    pw (x + 2 ^ S * k) S = pw x S ∧
      collatzT^[S] (x + 2 ^ S * k) = collatzT^[S] x + 3 ^ a * k := by
  induction S with
  | zero => intro x; exact ⟨0, fun k => ⟨rfl, by simp⟩⟩
  | succ S ih =>
    intro x
    rcases Nat.mod_two_eq_zero_or_one x with hx | hx
    · obtain ⟨a, ha⟩ := ih (collatzT x)
      refine ⟨a, fun k => ?_⟩
      have hT : collatzT (x + 2 ^ (S + 1) * k) = collatzT x + 2 ^ S * k := by
        have e : 2 ^ (S + 1) * k = 2 * (2 ^ S * k) := by rw [pow_succ]; ring
        rw [e, collatzT_of_even (by omega), collatzT_of_even hx]; omega
      have hp : parity (x + 2 ^ (S + 1) * k) 0 = parity x 0 := by
        have e : 2 ^ (S + 1) * k = 2 * (2 ^ S * k) := by rw [pow_succ]; ring
        simp only [parity_zero, e]; congr 1; apply propext; omega
      refine ⟨?_, ?_⟩
      · rw [pw_succ, pw_succ, hp, hT, (ha k).1]
      · rw [Function.iterate_succ_apply, Function.iterate_succ_apply, hT, (ha k).2]
    · obtain ⟨a, ha⟩ := ih (collatzT x)
      refine ⟨a + 1, fun k => ?_⟩
      have hT : collatzT (x + 2 ^ (S + 1) * k) = collatzT x + 2 ^ S * (3 * k) := by
        have e : 2 ^ (S + 1) * k = 2 * (2 ^ S * k) := by rw [pow_succ]; ring
        have e2 : 2 ^ S * (3 * k) = 3 * (2 ^ S * k) := by ring
        rw [e, e2, collatzT_of_odd (by omega), collatzT_of_odd hx]; omega
      have hp : parity (x + 2 ^ (S + 1) * k) 0 = parity x 0 := by
        have e : 2 ^ (S + 1) * k = 2 * (2 ^ S * k) := by rw [pow_succ]; ring
        simp only [parity_zero, e]; congr 1; apply propext; omega
      refine ⟨?_, ?_⟩
      · rw [pw_succ, pw_succ, hp, hT, (ha (3 * k)).1]
      · rw [Function.iterate_succ_apply, Function.iterate_succ_apply, hT, (ha (3 * k)).2]
        ring

theorem exists_pw (v : List Bool) : ∃ x : ℕ, pw x v.length = v := by
  induction v with
  | nil => exact ⟨0, rfl⟩
  | cons b v ih =>
    obtain ⟨x', hx'⟩ := ih
    obtain ⟨a, ha⟩ := shift v.length x'
    have key : ∃ x k : ℕ, parity x 0 = b ∧ collatzT x = x' + 2 ^ v.length * k := by
      cases b
      · refine ⟨2 * x', 0, ?_, ?_⟩
        · simp [parity_zero]
        · rw [collatzT_of_even (by omega)]; omega
      · have h3 : ¬ 3 ∣ 2 ^ v.length := fun h =>
          absurd (Nat.Prime.dvd_of_dvd_pow Nat.prime_three h) (by norm_num)
        obtain ⟨k, hk⟩ : ∃ k, (2 * x' + 2 * (2 ^ v.length * k)) % 3 = 1 := by
          rcases (by omega : (2 * x' + 2 * (2 ^ v.length * 1)) % 3 = 1 ∨
              (2 * x' + 2 * (2 ^ v.length * 2)) % 3 = 1 ∨
              (2 * x' + 2 * (2 ^ v.length * 3)) % 3 = 1) with h | h | h
          · exact ⟨1, h⟩
          · exact ⟨2, h⟩
          · exact ⟨3, h⟩
        generalize hQ : 2 ^ v.length * k = Q at hk
        refine ⟨(2 * x' + 2 * Q - 1) / 3, k, ?_, ?_⟩
        · simp only [parity_zero, decide_eq_true_eq]; omega
        · rw [collatzT_of_odd (by omega), hQ]; omega
    obtain ⟨x, k, h0, hT⟩ := key
    refine ⟨x, ?_⟩
    rw [List.length_cons, pw_succ, h0, hT, (ha k).1, hx']

/-! ### Size and units along the trajectory -/

theorem le_two_mul_T (n : ℕ) : n ≤ 2 * collatzT n := by
  rcases Nat.mod_two_eq_zero_or_one n with h | h
  · rw [collatzT_of_even h]; omega
  · rw [collatzT_of_odd h]; omega

theorem le_iter (n : ℕ) : ∀ i, n ≤ 2 ^ i * collatzT^[i] n := by
  intro i
  induction i generalizing n with
  | zero => simp
  | succ i ih =>
    rw [Function.iterate_succ_apply, pow_succ']
    calc n ≤ 2 * collatzT n := le_two_mul_T n
      _ ≤ 2 * (2 ^ i * collatzT^[i] (collatzT n)) := Nat.mul_le_mul_left _ (ih _)
      _ = _ := by ring

theorem unit_T {n : ℕ} (h : ¬ 3 ∣ n) : ¬ 3 ∣ collatzT n := by
  rcases Nat.mod_two_eq_zero_or_one n with h2 | h2
  · rw [collatzT_of_even h2]; omega
  · rw [collatzT_of_odd h2]; omega

theorem unit_iter {n : ℕ} (h : ¬ 3 ∣ n) : ∀ i, ¬ 3 ∣ collatzT^[i] n := by
  intro i
  induction i generalizing n with
  | zero => simpa using h
  | succ i ih => rw [Function.iterate_succ_apply]; exact ih (unit_T h)

/-! ### Odd-to-odd steps along the trajectory -/

theorem three_mul_add_one_eq (x : ℕ) (hx : x % 2 = 1) :
    ∀ j, 1 ≤ j → (∀ i, 0 < i → i < j → collatzT^[i] x % 2 = 0) →
      3 * x + 1 = 2 ^ j * collatzT^[j] x := by
  intro j hj
  induction j, hj using Nat.le_induction with
  | base =>
    intro _
    simp only [Function.iterate_one, pow_one]
    rw [collatzT_of_odd hx]; omega
  | succ j hj ih =>
    intro hev
    have e := ih (fun i hi0 hij => hev i hi0 (by omega))
    have hj2 := hev j (by omega) (by omega)
    rw [Function.iterate_succ_apply', collatzT_of_even hj2, e, pow_succ]
    have : collatzT^[j] x = 2 * (collatzT^[j] x / 2) := by omega
    conv_lhs => rw [this]
    ring

theorem next_odd (x S : ℕ) (hx : x % 2 = 1) (hS : collatzT^[S] x % 2 = 1) (h0 : 0 < S) :
    ∃ j, 0 < j ∧ j ≤ S ∧ collatzT^[j] x % 2 = 1 ∧ syracuse x = collatzT^[j] x := by
  classical
  have hP : ∃ i, 0 < i ∧ collatzT^[i] x % 2 = 1 := ⟨S, h0, hS⟩
  refine ⟨Nat.find hP, (Nat.find_spec hP).1, Nat.find_min' hP ⟨h0, hS⟩,
    (Nat.find_spec hP).2, ?_⟩
  refine L9488.syracuse_of_step (three_mul_add_one_eq x hx _ (Nat.find_spec hP).1 ?_)
    (Nat.find_spec hP).2
  intro i hi0 hij
  have := Nat.find_min hP hij
  simp only [not_and] at this
  have := this hi0
  omega

namespace Readout

variable {Q : Type} (M : Readout Q)

/-! ### Periodic digit runs -/

/-- Reading `N` further copies of a digit after `N` copies changes no
state. -/
def Idem (N : ℕ) : Prop :=
  ∀ (q : Q) (b : Bool), M.run q (List.replicate (N + N) b) = M.run q (List.replicate N b)

theorem exists_idem_readout [Finite Q] : ∃ N, 1 ≤ N ∧ 2 ∣ N ∧ M.Idem N := by
  obtain ⟨N0, h0, e0⟩ := exists_idem (fun p => M.step p false)
  obtain ⟨N1, h1, e1⟩ := exists_idem (fun p => M.step p true)
  refine ⟨N0 * (2 * N1), Nat.mul_pos h0 (by omega),
    dvd_mul_of_dvd_right (dvd_mul_right 2 N1) N0, ?_⟩
  intro q b
  rw [run_replicate, run_replicate]
  cases b
  · rw [show N0 * (2 * N1) + N0 * (2 * N1) = N0 * (2 * N1 * 2) by ring,
      idem_mul _ N0 e0 _ (by omega), idem_mul _ N0 e0 _ (by omega)]
  · rw [show N0 * (2 * N1) + N0 * (2 * N1) = N1 * (2 * N0 * 2) by ring,
      show N0 * (2 * N1) = N1 * (2 * N0) by ring,
      idem_mul _ N1 e1 _ (by omega), idem_mul _ N1 e1 _ (by omega)]

variable {M} {N : ℕ}

theorem run_rep_add (hI : M.Idem N) {a : ℕ} (ha : N ≤ a) (q : Q) (b : Bool) :
    M.run q (List.replicate (a + N) b) = M.run q (List.replicate a b) := by
  obtain ⟨c, rfl⟩ := Nat.exists_eq_add_of_le ha
  rw [show N + c + N = c + (N + N) by ring, List.replicate_add, run_append, hI,
    ← run_append, ← List.replicate_add, add_comm c N]

variable (M) in
/-- The cost of one period of `N` copies of digit `b`, read after the
first `N` copies from `q`. -/
def cyc (N : ℕ) (b : Bool) (q : Q) : ℝ :=
  M.cost (M.run q (List.replicate N b)) (List.replicate N b)

theorem cost_shift (hI : M.Idem N) : ∀ a, N ≤ a → ∀ (q : Q) (b : Bool),
    M.cost (M.run q (List.replicate a b)) (List.replicate N b) = M.cyc N b q := by
  intro a ha
  induction a, ha using Nat.le_induction with
  | base => intro q b; rfl
  | succ a ha ih =>
    intro q b
    have e : M.run q (List.replicate (a + 1) b) = M.step (M.run q (List.replicate a b)) b := by
      rw [List.replicate_succ', run_append]; rfl
    rw [e, cost_replicate_succ, ← run_append, ← List.replicate_add, run_rep_add hI ha, ih]
    ring

theorem cost_rep_add (hI : M.Idem N) {a : ℕ} (ha : N ≤ a) (q : Q) (b : Bool) :
    M.cost q (List.replicate (a + N) b) = M.cost q (List.replicate a b) + M.cyc N b q := by
  rw [List.replicate_add, cost_append, cost_shift hI a ha]

theorem rep_mul (hI : M.Idem N) (q : Q) (b : Bool) : ∀ m : ℕ,
    M.run q (List.replicate (N * (m + 1)) b) = M.run q (List.replicate N b) ∧
      M.cost q (List.replicate (N * (m + 1)) b) =
        M.cost q (List.replicate N b) + m * M.cyc N b q := by
  intro m
  induction m with
  | zero => simp
  | succ m ih =>
    have hle : N ≤ N * (m + 1) := Nat.le_mul_of_pos_right _ (by omega)
    rw [show N * (m + 1 + 1) = N * (m + 1) + N by ring, run_rep_add hI hle,
      cost_rep_add hI hle, ih.1, ih.2]
    refine ⟨rfl, ?_⟩
    push_cast; ring

/-! ### Uniform weight bounds -/

variable (M)

/-- The sum of all absolute transition weights. -/
def wsum [Fintype Q] : ℝ :=
  ∑ q, ∑ b, |M.weight q b|

/-- The sum of all absolute terminal weights. -/
def fsum [Fintype Q] : ℝ :=
  ∑ q, |M.final q|

theorem weight_le [Fintype Q] (q : Q) (b : Bool) : |M.weight q b| ≤ M.wsum :=
  (Finset.single_le_sum (f := fun b => |M.weight q b|) (fun _ _ => abs_nonneg _)
      (Finset.mem_univ b)).trans
    (Finset.single_le_sum (f := fun q => ∑ b, |M.weight q b|)
      (fun _ _ => Finset.sum_nonneg (fun _ _ => abs_nonneg _)) (Finset.mem_univ q))

theorem final_le [Fintype Q] (q : Q) : |M.final q| ≤ M.fsum :=
  Finset.single_le_sum (f := fun q => |M.final q|) (fun _ _ => abs_nonneg _)
    (Finset.mem_univ q)

theorem abs_total_le [Fintype Q] (q : Q) (w : List Bool) :
    |M.total q w| ≤ w.length * M.wsum + M.fsum := by
  have h1 := M.abs_cost_le M.wsum (M.weight_le) q w
  have h2 := M.final_le (M.run q w)
  calc |M.total q w| ≤ |M.cost q w| + |M.final (M.run q w)| := abs_add_le _ _
    _ ≤ _ := by linarith

/-! ### The certificate hypothesis and its chains -/

/-- The certificate property of the readout that `statement` refutes. -/
def Hyp : Prop :=
  ∀ n : ℕ, Odd n → 1 < n → ¬ 3 ∣ n → n ∉ L9488.resolvedW →
    syracuse n ∉ L9488.resolvedW →
    M.value (syracuse n) ≤ M.value n ∧ (n % 4 = 3 → M.value (syracuse n) < M.value n)

theorem chain (hyp : M.Hyp) : ∀ S x : ℕ, x % 2 = 1 → collatzT^[S] x % 2 = 1 → ¬ 3 ∣ x →
    (∀ i ≤ S, 4616 < collatzT^[i] x) → 17 < syracuse (collatzT^[S] x) →
    M.value (collatzT^[S] x) ≤ M.value x := by
  intro S
  induction S using Nat.strong_induction_on with
  | _ S ih =>
    intro x hx hS h3 hbig hlast
    rcases Nat.eq_zero_or_pos S with rfl | hS0
    · simp
    obtain ⟨j, hj0, hjS, hjodd, hsyr⟩ := next_odd x S hx hS hS0
    have hx0 : 4616 < x := by simpa using hbig 0 (Nat.zero_le _)
    have hjbig := hbig j hjS
    have hW1 : x ∉ L9488.resolvedW := L9488.not_mem_W hx hx0 (by rw [hsyr]; omega)
    have hSj : collatzT^[S - j] (collatzT^[j] x) = collatzT^[S] x := by
      rw [← Function.iterate_add_apply, Nat.sub_add_cancel hjS]
    have hsyr2 : 17 < syracuse (collatzT^[j] x) := by
      rcases eq_or_lt_of_le hjS with rfl | hlt
      · exact hlast
      · obtain ⟨j2, _, h2S, _, hs2⟩ :=
          next_odd (collatzT^[j] x) (S - j) hjodd (by rw [hSj]; exact hS) (by omega)
        rw [hs2, ← Function.iterate_add_apply]
        have := hbig (j2 + j) (by omega)
        omega
    have hW2 : syracuse x ∉ L9488.resolvedW := by
      rw [hsyr]; exact L9488.not_mem_W hjodd hjbig hsyr2
    have hstep := (hyp x (Nat.odd_iff.mpr hx) (by omega) h3 hW1 hW2).1
    rw [hsyr] at hstep
    have hrest := ih (S - j) (by omega) (collatzT^[j] x) hjodd (by rw [hSj]; exact hS)
      (unit_iter h3 j)
      (fun i hi => by rw [← Function.iterate_add_apply]; exact hbig _ (by omega))
      (by rw [hSj]; exact hlast)
    rw [hSj] at hrest
    linarith

end Readout

/-! ### Section 1: predecessor families -/

theorem size_window {x L d : ℕ} (h1 : 2 ^ L ≤ x) (h2 : x < 2 ^ (L + d)) :
    ∃ δ, 1 ≤ δ ∧ δ ≤ d ∧ Nat.size x = L + δ := by
  have a1 : L < Nat.size x := Nat.lt_size.mpr h1
  have a2 : Nat.size x ≤ L + d := Nat.size_le.mpr h2
  exact ⟨Nat.size x - L, by omega, by omega, by omega⟩

theorem not_three_dvd_two_pow (n : ℕ) : ¬ 3 ∣ 2 ^ n := fun h =>
  absurd (Nat.Prime.dvd_of_dvd_pow Nat.prime_three h) (by norm_num)

/-- For every word `w` and every large `R`, an integer `x` whose window
reads `w` then `R` ones, joined by whole odd-to-odd steps to an odd `y`
whose window starts with `R - 1` ones after its initial one. -/
theorem pred_family (w : List Bool) : ∃ C0 U : ℕ, ∀ R, C0 ≤ R → ∃ x y : ℕ,
    ∃ u u' : List Bool,
    x % 2 = 1 ∧ ¬ 3 ∣ x ∧ collatzT^[w.length + 1] x = y ∧ y % 4 = 3 ∧
    (∀ i ≤ w.length + 1, 4616 < collatzT^[i] x) ∧
    (parityWindow x).tail = w ++ (List.replicate R true ++ u) ∧ u.length ≤ U ∧
    (parityWindow y).tail = List.replicate (R - 1) true ++ u' ∧ u'.length ≤ U := by
  obtain ⟨x0, hx0⟩ := exists_pw (true :: w)
  rw [List.length_cons] at hx0
  obtain ⟨a, ha⟩ := shift (w.length + 1) x0
  obtain ⟨kk, hkk1, hkk⟩ : ∃ kk, kk ≤ 1 ∧ ¬ 3 ∣ x0 + 2 ^ (w.length + 1) * kk := by
    by_cases h : 3 ∣ x0
    · refine ⟨1, le_refl _, ?_⟩
      have h3 := not_three_dvd_two_pow (w.length + 1)
      omega
    · exact ⟨0, by omega, by simpa using h⟩
  refine ⟨collatzT^[w.length + 1] x0 + x0 + 3 ^ a + 14, 2 * a + 4, fun R hR => ?_⟩
  set S := w.length + 1 with hSdef
  set Y0 := collatzT^[S] x0 with hY0
  have hA1 : 1 ≤ 3 ^ a := Nat.one_le_pow _ _ (by norm_num)
  have hR2 : Y0 + x0 + 3 ^ a + 14 < 2 ^ R := lt_of_le_of_lt hR Nat.lt_two_pow_self
  have hR14 : 14 ≤ R := by omega
  have h2R : 16384 ≤ 2 ^ R := by
    calc 16384 = 2 ^ 14 := by norm_num
      _ ≤ 2 ^ R := Nat.pow_le_pow_right (by norm_num) hR14
  set M3 := 3 ^ (a + 1) with hM3
  have hM3pos : 0 < M3 := by positivity
  obtain ⟨i, hi⟩ := L9488.exists_inv (2 ^ R) M3 (Nat.Coprime.pow _ _ (by norm_num))
  set V := Y0 + 1 + 3 ^ a * kk with hV
  set t := M3 + (i * V) % M3 with ht
  have htmod : 2 ^ R * t ≡ V [MOD M3] := by
    have e1 : 2 ^ R * t ≡ 2 ^ R * (i * V) [MOD M3] := by
      rw [ht, mul_add]
      calc 2 ^ R * M3 + 2 ^ R * (i * V % M3) ≡ 0 + 2 ^ R * (i * V % M3) [MOD M3] :=
            Nat.ModEq.add_right _ (Nat.modEq_zero_iff_dvd.mpr (dvd_mul_left _ _))
        _ = 2 ^ R * (i * V % M3) := by ring
        _ ≡ 2 ^ R * (i * V) [MOD M3] := Nat.ModEq.mul_left _ (Nat.mod_modEq _ _)
    have e2 : 2 ^ R * (i * V) ≡ 1 * V [MOD M3] := by
      rw [← mul_assoc]; exact Nat.ModEq.mul_right _ hi
    simpa using e1.trans e2
  have hk3 : 3 ^ a * kk ≤ 3 ^ a := by
    calc 3 ^ a * kk ≤ 3 ^ a * 1 := Nat.mul_le_mul_left _ hkk1
      _ = 3 ^ a := by ring
  have hM3e : M3 = 3 * 3 ^ a := by rw [hM3, pow_succ]; ring
  have htlo : 3 * 3 ^ a ≤ t := by rw [ht, hM3e]; omega
  have hthi : t < 6 * 3 ^ a := by
    have := Nat.mod_lt (i * V) hM3pos
    rw [hM3e] at this
    rw [ht, hM3e]; omega
  have hVle : V ≤ 2 ^ R * t := by
    calc V ≤ 2 ^ R * 1 := by omega
      _ ≤ 2 ^ R * t := Nat.mul_le_mul_left _ (by omega)
  obtain ⟨j, hj⟩ := (Nat.modEq_iff_dvd' hVle).mp htmod.symm
  set k := kk + 3 * j with hk
  have key : Y0 + 3 ^ a * k + 1 = 2 ^ R * t := by
    have : 3 ^ a * k = 3 ^ a * kk + M3 * j := by rw [hk, hM3e]; ring
    omega
  set x := x0 + 2 ^ S * k with hx
  set y := Y0 + 3 ^ a * k with hy
  have hTx : collatzT^[S] x = y := (ha k).2
  have hpwx : pw x S = true :: w := (ha k).1.trans hx0
  have hy1 : y + 1 = 2 ^ R * t := by omega
  have hklo : 2 ^ R ≤ k := by
    by_contra hcon
    push Not at hcon
    have c1 : 3 ^ a * k < 3 ^ a * 2 ^ R := Nat.mul_lt_mul_of_pos_left hcon (by positivity)
    have c2 : 2 ^ R * (3 * 3 ^ a) ≤ 2 ^ R * t := Nat.mul_le_mul_left _ htlo
    have c3 : 2 ^ R ≤ 3 ^ a * 2 ^ R := Nat.le_mul_of_pos_left _ (by positivity)
    nlinarith
  have hkhi : k < 6 * 2 ^ R := by
    have c1 : 2 ^ R * t < 2 ^ R * (6 * 3 ^ a) := Nat.mul_lt_mul_of_pos_left hthi (by positivity)
    have c2 : 3 ^ a * k < 3 ^ a * (6 * 2 ^ R) := by nlinarith
    exact Nat.lt_of_mul_lt_mul_left c2
  have hS1 : 1 ≤ 2 ^ S := Nat.one_le_two_pow
  have hSR : 2 ^ (S + R) = 2 ^ S * 2 ^ R := pow_add _ _ _
  have hxlo : 2 ^ (S + R) ≤ x := by
    rw [hSR, hx]
    have := Nat.mul_le_mul_left (2 ^ S) hklo
    omega
  have hxhi : x < 2 ^ (S + R + 3) := by
    have e : 2 ^ (S + R + 3) = 8 * (2 ^ S * 2 ^ R) := by rw [pow_add, hSR]; ring
    rw [e, hx]
    have c2 : 2 ^ R ≤ 2 ^ S * 2 ^ R := Nat.le_mul_of_pos_left _ (by positivity)
    have c3 : 2 ^ S * k < 2 ^ S * (6 * 2 ^ R) := Nat.mul_lt_mul_of_pos_left hkhi (by positivity)
    have c4 : 2 ^ S * (6 * 2 ^ R) = 6 * (2 ^ S * 2 ^ R) := by ring
    omega
  have hylo : 2 ^ R ≤ y := by
    have := Nat.mul_le_mul_left (2 ^ R) (show 3 ≤ t by omega)
    omega
  have hyhi : y < 2 ^ (R + (2 * a + 3)) := by
    have c0 : 3 ^ a ≤ 4 ^ a := Nat.pow_le_pow_left (by norm_num) a
    have c1 : 2 ^ (R + (2 * a + 3)) = 2 ^ R * (8 * 4 ^ a) := by
      rw [pow_add, pow_add, pow_mul]; norm_num; ring
    have c2 : 2 ^ R * t < 2 ^ R * (6 * 3 ^ a) := Nat.mul_lt_mul_of_pos_left hthi (by positivity)
    have c3 : 2 ^ R * (6 * 3 ^ a) ≤ 2 ^ R * (8 * 4 ^ a) := Nat.mul_le_mul_left _ (by omega)
    rw [c1]; omega
  obtain ⟨δ, -, hδ3, hsx⟩ := size_window hxlo hxhi
  obtain ⟨δ', -, hδ'3, hsy⟩ := size_window hylo hyhi
  have hyR : pw y R = List.replicate R true := pw_ones hy1
  have hx0' : parity x 0 = true := by
    rw [hSdef, pw_succ] at hpwx
    exact (List.cons.inj hpwx).1
  refine ⟨x, y, pw (collatzT^[R] y) δ, pw (collatzT^[R] y) δ', ?_, ?_, hTx, ?_, ?_, ?_, ?_,
    ?_, ?_⟩
  · simpa [parity_zero] using hx0'
  · have e : x = (x0 + 2 ^ S * kk) + 3 * (2 ^ S * j) := by rw [hx, hk]; ring
    omega
  · have e : y + 1 = 4 * (2 ^ (R - 2) * t) := by
      rw [hy1, ← mul_assoc, show (4 : ℕ) = 2 ^ 2 by norm_num, ← pow_add,
        Nat.add_sub_cancel' (by omega)]
    omega
  · intro i hi
    have c1 := le_iter x i
    have c2 : 2 ^ i ≤ 2 ^ S := Nat.pow_le_pow_right (by norm_num) hi
    by_contra hcon
    push Not at hcon
    have c3 : 2 ^ i * collatzT^[i] x ≤ 2 ^ S * 4616 := Nat.mul_le_mul c2 hcon
    have c4 : 2 ^ S * 4616 < 2 ^ S * 2 ^ R := Nat.mul_lt_mul_of_pos_left (by omega) (by positivity)
    omega
  · rw [parityWindow_eq, hsx, show S + R + δ = S + (R + δ) by ring, pw_add, hpwx, hTx, pw_add,
      hyR]
    rfl
  · rw [pw_length]; omega
  · rw [parityWindow_eq, hsy, pw_add, hyR]
    obtain ⟨R', rfl⟩ : ∃ R', R = R' + 1 := ⟨R - 1, by omega⟩
    rw [List.replicate_succ]
    rfl
  · rw [pw_length]; omega

theorem le_of_frequent (c0 cq C : ℝ)
    (h : ∀ M0 : ℕ, ∃ m : ℕ, M0 ≤ m ∧ (m : ℝ) * c0 ≤ m * cq + C) : c0 ≤ cq := by
  by_contra hcon
  push Not at hcon
  obtain ⟨M0, hM0⟩ := exists_nat_gt (C / (c0 - cq))
  obtain ⟨m, hm, hle⟩ := h M0
  have hpos : 0 < c0 - cq := by linarith
  have h1 : C / (c0 - cq) < m := lt_of_lt_of_le hM0 (by exact_mod_cast hm)
  rw [div_lt_iff₀ hpos] at h1
  nlinarith

namespace Readout

variable {Q : Type} {M : Readout Q} {N : ℕ}

theorem total_rep (hI : M.Idem N) (q : Q) (m : ℕ) (v : List Bool) :
    M.total q (List.replicate (N * (m + 1)) true ++ v) =
      M.cost q (List.replicate N true) + m * M.cyc N true q +
        M.total (M.run q (List.replicate N true)) v := by
  rw [total_append, (rep_mul hI q true m).1, (rep_mul hI q true m).2]

/-- Section 1: every reachable state has at least the initial one-run
rate. -/
theorem rate_le [Fintype Q] (hyp : M.Hyp) (hI : M.Idem N) (hN : 1 ≤ N) (w : List Bool) :
    M.cyc N true M.start ≤ M.cyc N true (M.run M.start w) := by
  obtain ⟨C0, U, hfam⟩ := pred_family w
  set q := M.run M.start w
  set B := ((U : ℝ) + 1) * M.wsum + M.fsum with hB
  have hW0 : 0 ≤ M.wsum := le_trans (abs_nonneg _) (M.weight_le M.start true)
  apply le_of_frequent _ _ (M.cost M.start w + M.cost q (List.replicate N true) -
    M.cost M.start (List.replicate N true) + 2 * B)
  intro M0
  refine ⟨M0 + C0, by omega, ?_⟩
  set m := M0 + C0
  have hR : C0 ≤ N * (m + 1) + 1 := by
    have : m + 1 ≤ N * (m + 1) := Nat.le_mul_of_pos_left _ hN
    omega
  obtain ⟨x, y, u, u', hx, h3, hTx, hy4, hbig, hwx, hu, hwy, hu'⟩ := hfam _ hR
  have hyodd : collatzT^[w.length + 1] x % 2 = 1 := by rw [hTx]; omega
  have hlast : 17 < syracuse (collatzT^[w.length + 1] x) := by
    rw [hTx, L9488.syracuse_three_mod_four hy4]
    have := hbig (w.length + 1) le_rfl
    rw [hTx] at this
    omega
  have hle := M.chain hyp _ x hx hyodd h3 hbig hlast
  rw [hTx, value_eq, value_eq, hwx, hwy, Nat.add_sub_cancel, total_rep hI, total_append]
    at hle
  rw [show List.replicate (N * (m + 1) + 1) true ++ u =
      List.replicate (N * (m + 1)) true ++ (true :: u) by
    rw [List.replicate_succ', List.append_assoc]; rfl, total_rep hI] at hle
  have b1 := M.abs_total_le (M.run M.start (List.replicate N true)) u'
  have b2 := M.abs_total_le (M.run q (List.replicate N true)) (true :: u)
  have l1 : (u'.length : ℝ) ≤ U := by exact_mod_cast hu'
  have l2 : ((true :: u).length : ℝ) ≤ U + 1 := by
    have : (true :: u).length ≤ U + 1 := by simp; omega
    exact_mod_cast this
  have e1 : (u'.length : ℝ) * M.wsum ≤ (U + 1) * M.wsum :=
    mul_le_mul_of_nonneg_right (by linarith) hW0
  have e2 : ((true :: u).length : ℝ) * M.wsum ≤ (U + 1) * M.wsum :=
    mul_le_mul_of_nonneg_right l2 hW0
  rw [abs_le] at b1 b2
  linarith [b1.1, b2.2]

end Readout

/-! ### Section 2: powers of `2^N` modulo powers of 3 -/

theorem pow_three_pow (g h e : ℕ) (hg : g = 1 + 3 ^ h * e) (he : ¬ 3 ∣ e) (h1 : 1 ≤ h) :
    ∀ n, ∃ e', g ^ (3 ^ n) = 1 + 3 ^ (h + n) * e' ∧ ¬ 3 ∣ e' := by
  intro n
  induction n with
  | zero => exact ⟨e, by simpa using hg, he⟩
  | succ n ih =>
    obtain ⟨e', he1, he2⟩ := ih
    obtain ⟨T3, hT3⟩ : ∃ T3, 3 ^ (h + n) = 3 * T3 :=
      ⟨3 ^ (h + n - 1), by rw [← pow_succ']; congr 1; omega⟩
    refine ⟨e' + 3 * (T3 * e' ^ 2 + T3 ^ 2 * e' ^ 3), ?_, ?_⟩
    · have e2 : 3 ^ (h + (n + 1)) = 9 * T3 := by
        rw [show h + (n + 1) = (h + n) + 1 by ring, pow_succ, hT3]; ring
      rw [e2, pow_succ 3 n, pow_mul, he1, hT3]
      ring
    · omega

theorem binom_two (X : ℤ) (i : ℕ) : ∃ B : ℤ, (1 + X) ^ i = 1 + i * X + X ^ 2 * B := by
  induction i with
  | zero => exact ⟨0, by simp⟩
  | succ i ih =>
    obtain ⟨B, hB⟩ := ih
    refine ⟨i + B + B * X, ?_⟩
    rw [pow_succ, hB]; push_cast; ring

/-- Every unit congruent to 1 modulo `3^h` is a power of `g = 1 + 3^h e`
modulo every higher power of 3. -/
theorem lift (g h e : ℕ) (hg : g = 1 + 3 ^ h * e) (he : ¬ 3 ∣ e) (h1 : 1 ≤ h) :
    ∀ m, h ≤ m → ∀ u : ℕ, u ≡ 1 [MOD 3 ^ h] → ∃ j, g ^ j ≡ u [MOD 3 ^ m] := by
  intro m hm
  induction m, hm using Nat.le_induction with
  | base => intro u hu; exact ⟨0, by simpa using hu.symm⟩
  | succ m hm ih =>
    intro u hu
    obtain ⟨j, hj⟩ := ih u hu
    obtain ⟨e', he1, he2⟩ := pow_three_pow g h e hg he h1 (m - h)
    rw [Nat.add_sub_cancel' hm] at he1
    have hu3 : u % 3 = 1 := by
      have := Nat.ModEq.of_dvd (dvd_pow_self 3 (by omega : h ≠ 0)) hu
      exact this
    have hw : ¬ 3 ∣ u * e' := by
      intro hd
      rcases (Nat.Prime.dvd_mul Nat.prime_three).mp hd with h' | h'
      · omega
      · exact he2 h'
    obtain ⟨c, hc⟩ := (Nat.modEq_iff_dvd.mp hj.symm)
    obtain ⟨i, c', hi⟩ : ∃ i : ℕ, ∃ c' : ℤ, c + i * ((u * e' : ℕ) : ℤ) = 3 * c' := by
      have hw' : ¬ (3 : ℤ) ∣ ((u * e' : ℕ) : ℤ) := by exact_mod_cast hw
      generalize ((u * e' : ℕ) : ℤ) = W at hw' ⊢
      have hW3 : W % 3 = 1 ∨ W % 3 = 2 := by omega
      have hc3 : c % 3 = 0 ∨ c % 3 = 1 ∨ c % 3 = 2 := by omega
      rcases hc3 with h' | h' | h'
      · exact ⟨0, c / 3, by push_cast; omega⟩
      · rcases hW3 with h'' | h''
        · exact ⟨2, (c + 2 * W) / 3, by push_cast; omega⟩
        · exact ⟨1, (c + W) / 3, by push_cast; omega⟩
      · rcases hW3 with h'' | h''
        · exact ⟨1, (c + W) / 3, by push_cast; omega⟩
        · exact ⟨2, (c + 2 * W) / 3, by push_cast; omega⟩
    refine ⟨j + 3 ^ (m - h) * i, ?_⟩
    rw [Nat.modEq_iff_dvd]
    obtain ⟨B, hB⟩ := binom_two ((3 : ℤ) ^ m * e') i
    obtain ⟨T3, hT3⟩ : ∃ T3 : ℤ, (3 : ℤ) ^ m = 3 * T3 :=
      ⟨3 ^ (m - 1), by rw [← pow_succ']; congr 1; omega⟩
    have hgj : ((g ^ j : ℕ) : ℤ) = u + 3 ^ m * c := by
      push_cast at hc ⊢; linarith
    have hpow : ((g ^ (j + 3 ^ (m - h) * i) : ℕ) : ℤ) =
        (u + 3 ^ m * c) * (1 + (3 : ℤ) ^ m * e') ^ i := by
      rw [pow_add, pow_mul, Nat.cast_mul, hgj, Nat.cast_pow, he1]; push_cast; ring
    rw [hpow, hB]
    push_cast
    rw [pow_succ, hT3]
    refine ⟨-(c' + T3 * (u * e' ^ 2 * B + i * c * e' + 3 * T3 * c * e' ^ 2 * B)), ?_⟩
    push_cast at hi
    linear_combination (-(3 * T3)) * hi

theorem lift_large (g h e : ℕ) (hg : g = 1 + 3 ^ h * e) (he : ¬ 3 ∣ e) (h1 : 1 ≤ h)
    (m : ℕ) (hm : h ≤ m) (u : ℕ) (hu : u ≡ 1 [MOD 3 ^ h]) (J : ℕ) :
    ∃ j, J ≤ j ∧ g ^ j ≡ u [MOD 3 ^ m] := by
  obtain ⟨j, hj⟩ := lift g h e hg he h1 m hm u hu
  obtain ⟨e', he1, -⟩ := pow_three_pow g h e hg he h1 (m - h)
  rw [Nat.add_sub_cancel' hm] at he1
  refine ⟨j + 3 ^ (m - h) * J, ?_, ?_⟩
  · have : J ≤ 3 ^ (m - h) * J := Nat.le_mul_of_pos_left _ (by positivity)
    omega
  · have hp : g ^ (3 ^ (m - h)) ≡ 1 [MOD 3 ^ m] := by
      rw [he1]
      calc 1 + 3 ^ m * e' ≡ 1 + 0 [MOD 3 ^ m] :=
            Nat.ModEq.add_left _ (Nat.modEq_zero_iff_dvd.mpr (dvd_mul_right _ _))
        _ = 1 := by ring
    calc g ^ (j + 3 ^ (m - h) * J) = g ^ j * (g ^ (3 ^ (m - h))) ^ J := by
          rw [pow_add, pow_mul]
      _ ≡ u * 1 ^ J [MOD 3 ^ m] := Nat.ModEq.mul hj (Nat.ModEq.pow _ hp)
      _ = u := by simp

theorem two_pow_eq (N : ℕ) (hN : 1 ≤ N) (h2N : 2 ∣ N) :
    ∃ h e, 1 ≤ h ∧ ¬ 3 ∣ e ∧ 2 ^ N = 1 + 3 ^ h * e := by
  have hfact : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
  obtain ⟨N', rfl⟩ := h2N
  have h4 : 2 ^ (2 * N') % 3 = 1 := by rw [pow_mul, Nat.pow_mod]; norm_num
  have hpos : 4 ≤ 2 ^ (2 * N') := by
    calc 4 = 2 ^ 2 := by norm_num
      _ ≤ 2 ^ (2 * N') := Nat.pow_le_pow_right (by norm_num) (by omega)
  set n := 2 ^ (2 * N') - 1 with hn
  have hn0 : n ≠ 0 := by omega
  have h3 : 3 ∣ n := by omega
  have hdc := Nat.mul_div_cancel' (pow_padicValNat_dvd (p := 3) (n := n))
  refine ⟨padicValNat 3 n, n / 3 ^ padicValNat 3 n, one_le_padicValNat_of_dvd hn0 h3, ?_, ?_⟩
  · rintro ⟨d, hd⟩
    apply pow_succ_padicValNat_not_dvd (p := 3) hn0
    refine ⟨d, ?_⟩
    rw [pow_succ, mul_assoc, ← hd, hdc]
  · rw [hdc]; omega

theorem size_lo (A P σ x y R2 : ℕ) (key : A * (x + 1) + P = P * (4 * σ * y) + R2)
    (f1 : A + 3 ≤ 4 * y) (hPσ : P ≤ P * σ) : P * σ ≤ x := by
  by_contra hcon
  push Not at hcon
  have c1 : A * (x + 1) ≤ A * (P * σ) := Nat.mul_le_mul_left _ hcon
  have c2 : (P * σ) * (A + 3) ≤ (P * σ) * (4 * y) := Nat.mul_le_mul_left _ f1
  have e1 : P * (4 * σ * y) = (P * σ) * (4 * y) := by ring
  have e2 : (P * σ) * (A + 3) = A * (P * σ) + 3 * (P * σ) := by ring
  omega

theorem size_hi (A P σ x y R2 : ℕ) (key : A * (x + 1) + P = P * (4 * σ * y) + R2)
    (f2 : 3 * y + 3 ≤ A) (hR2P : R2 ≤ P) : 3 * x + 1 < 4 * (P * σ) := by
  have c1 : (4 * (P * σ)) * (3 * y + 3) ≤ (4 * (P * σ)) * A := Nat.mul_le_mul_left _ f2
  have e1 : (4 * (P * σ)) * (3 * y + 3) = 3 * (P * (4 * σ * y)) + 12 * (P * σ) := by ring
  have e2 : A * (3 * x + 1) + 2 * A = 3 * (A * (x + 1)) := by ring
  have c2 : A * (3 * x + 1) < A * (4 * (P * σ)) := by
    have e3 : (4 * (P * σ)) * A = A * (4 * (P * σ)) := by ring
    omega
  exact Nat.lt_of_mul_lt_mul_left c2

/-- Section 2: for every `a > h` and `s ≥ 1`, literal edges `x → A(x) = T(x)`
with `x ≡ 3 (mod 4)` whose windows are `1^(a+2) 0^E 1^s` and
`1^(a+1) 0^E 1^(s+1)`, for an unbounded set of `E` divisible by `N`. -/
theorem edge_family (N h e : ℕ) (hNe : 2 ^ N = 1 + 3 ^ h * e) (he : ¬ 3 ∣ e) (h1 : 1 ≤ h)
    (a s : ℕ) (ha : h + 1 ≤ a) (hs : 1 ≤ s) (J : ℕ) :
    ∃ j, J ≤ j ∧ ∃ x : ℕ, Odd x ∧ 1 < x ∧ ¬ 3 ∣ x ∧ x % 4 = 3 ∧
      x ∉ L9488.resolvedW ∧ syracuse x ∉ L9488.resolvedW ∧
      (parityWindow x).tail =
        List.replicate (a + 1) true ++ (List.replicate (N * j) false ++ List.replicate s true) ∧
      (parityWindow (syracuse x)).tail =
        List.replicate a true ++ (List.replicate (N * j) false ++ List.replicate (s + 1) true) := by
  -- the target `y` and the final odd run `z`
  have hah : 3 ^ (a + 1) = 3 ^ h * 3 ^ (a + 1 - h) := by
    rw [← pow_add]; congr 1; omega
  have h9 : 9 ≤ 3 ^ (a + 1 - h) := by
    calc 9 = 3 ^ 2 := by norm_num
      _ ≤ 3 ^ (a + 1 - h) := Nat.pow_le_pow_right (by norm_num) (by omega)
  have hH1 : 1 ≤ 3 ^ h := Nat.one_le_pow _ _ (by norm_num)
  have hA9 : 9 * 3 ^ h ≤ 3 ^ (a + 1) := by rw [hah]; nlinarith
  set y := 3 ^ (a + 1) - 3 ^ h with hy
  have hy3 : 3 ^ h ∣ y := by
    refine ⟨3 ^ (a + 1 - h) - 1, ?_⟩
    rw [hy, hah, Nat.mul_sub_one]
  obtain ⟨s1, rfl⟩ : ∃ s1, s = s1 + 1 := ⟨s - 1, by omega⟩
  have hσ1 : 1 ≤ 2 ^ s1 := Nat.one_le_two_pow
  have hy1 : 1 ≤ y := by omega
  have hzpos : 1 ≤ 2 ^ (s1 + 1 + 1) * y := Nat.mul_le_mul Nat.one_le_two_pow hy1
  set z := 2 ^ (s1 + 1 + 1) * y - 1 with hz
  have hz1 : z + 1 = 2 ^ (s1 + 1 + 1) * y := by omega
  have hz1' : z + 1 = 4 * 2 ^ s1 * y := by
    rw [hz1, pow_succ, pow_succ]; ring
  have hz3h : 3 ^ h ∣ z + 1 := by rw [hz1]; exact Dvd.dvd.mul_left hy3 _
  have hz3 : z % 3 = 2 := by
    have := (pow_dvd_pow 3 h1).trans hz3h
    simp only [pow_one] at this
    omega
  -- the unit `u ≡ -1/z` modulo `3^(a+3)`
  have cop : Nat.Coprime z (3 ^ (a + 3)) :=
    Nat.Coprime.pow_right _ (Nat.coprime_comm.mp
      ((Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mpr (by omega)))
  obtain ⟨iz, hiz⟩ := L9488.exists_inv z (3 ^ (a + 3)) cop
  have h3m : 1 ≤ 3 ^ (a + 3) := Nat.one_le_pow _ _ (by norm_num)
  set u := iz * (3 ^ (a + 3) - 1) with hu
  have hzu : z * u + 1 ≡ 0 [MOD 3 ^ (a + 3)] := by
    have e1 : z * u = z * iz * (3 ^ (a + 3) - 1) := by rw [hu]; ring
    have e2 : z * iz * (3 ^ (a + 3) - 1) + 1 ≡ 1 * (3 ^ (a + 3) - 1) + 1 [MOD 3 ^ (a + 3)] :=
      Nat.ModEq.add_right _ (Nat.ModEq.mul_right _ hiz)
    rw [e1]
    refine e2.trans ?_
    rw [one_mul, Nat.sub_add_cancel h3m]
    exact Nat.modEq_zero_iff_dvd.mpr dvd_rfl
  have hu1 : u ≡ 1 [MOD 3 ^ h] := by
    rw [Nat.modEq_iff_dvd]
    have d1 : ((3 ^ h : ℕ) : ℤ) ∣ ((z * u + 1 : ℕ) : ℤ) := by
      have := (Nat.modEq_zero_iff_dvd.mp hzu)
      exact Int.natCast_dvd_natCast.mpr ((pow_dvd_pow 3 (by omega : h ≤ a + 3)).trans this)
    have d2 : ((3 ^ h : ℕ) : ℤ) ∣ ((z + 1 : ℕ) : ℤ) := Int.natCast_dvd_natCast.mpr hz3h
    have e : (1 : ℤ) - (u : ℤ) = ((z * u + 1 : ℕ) : ℤ) - (u : ℤ) * ((z + 1 : ℕ) : ℤ) := by
      push_cast; ring
    rw [show ((1 : ℕ) : ℤ) = 1 by norm_num, e]
    exact Dvd.dvd.sub d1 (Dvd.dvd.mul_left d2 _)
  -- the exponent `E = N j`
  obtain ⟨j, hJj, hj⟩ := lift_large (2 ^ N) h e hNe he h1 (a + 3) (by omega) u hu1 (J + 13)
  refine ⟨j, by omega, ?_⟩
  have hN1 : 1 ≤ N := by
    rcases Nat.eq_zero_or_pos N with h0 | h0
    · subst h0
      have : 3 ^ h * e = 0 := by simpa using hNe
      rcases Nat.mul_eq_zero.mp this with h' | h'
      · exact absurd h' (by positivity)
      · exact absurd (h' ▸ dvd_zero 3) he
    · exact h0
  set E := N * j with hE
  have hEj : j ≤ E := Nat.le_mul_of_pos_left _ hN1
  have h2E : 2 ^ E = (2 ^ N) ^ j := by rw [hE, pow_mul]
  have hEz : 2 ^ E * z + 1 ≡ 0 [MOD 3 ^ (a + 3)] := by
    rw [h2E]
    have := Nat.ModEq.add_right 1 (Nat.ModEq.mul_right z hj)
    refine this.trans ?_
    rw [mul_comm u z]; exact hzu
  obtain ⟨K3, hK3⟩ := Nat.modEq_zero_iff_dvd.mp hEz
  have hK3pos : 1 ≤ K3 := by
    rcases Nat.eq_zero_or_pos K3 with h0 | h0
    · rw [h0] at hK3; omega
    · exact h0
  have hk : 3 ^ (a + 2) * (3 * K3) = 2 ^ E * z + 1 := by
    rw [hK3, show a + 3 = (a + 2) + 1 by ring, pow_succ]; ring
  set k := 3 * K3 with hkdef
  have hk1 : 1 ≤ 2 ^ (a + 2) * k := by
    have := Nat.mul_le_mul (Nat.one_le_two_pow (n := a + 2)) (show 1 ≤ k by omega)
    simpa using this
  set x := 2 ^ (a + 2) * k - 1 with hx
  have hx1 : x + 1 = 2 ^ (a + 2) * k := by omega
  -- the parity windows
  have hTr : collatzT^[a + 2] x = 2 ^ E * z := by
    have := T_ones 0 (a + 2) x k (by simpa using hx1)
    rw [pow_zero, one_mul, hk] at this
    omega
  have hTE : collatzT^[E] (2 ^ E * z) = z := by
    simpa using T_zeros 0 E (2 ^ E * z) z (by simp)
  have hwin : ∀ s', pw z s' = List.replicate s' true →
      pw x (a + 2 + (E + s')) =
        List.replicate (a + 2) true ++ (List.replicate E false ++ List.replicate s' true) := by
    intro s' hs'
    rw [pw_add, pw_ones hx1, hTr, pw_add, pw_zeros rfl, hTE, hs']
  have hzs : pw z (s1 + 1) = List.replicate (s1 + 1) true :=
    pw_ones (c := 2 * y) (by rw [hz1, pow_succ]; ring)
  have hzs1 : pw z (s1 + 1 + 1) = List.replicate (s1 + 1 + 1) true := pw_ones hz1
  -- the sizes
  have hA : 3 ^ (a + 2) = 3 * 3 ^ (a + 1) := by rw [pow_succ]; ring
  have f1 : 3 ^ (a + 2) + 3 ≤ 4 * y := by omega
  have f2 : 3 * y + 3 ≤ 3 ^ (a + 2) := by omega
  have hP : 2 ^ (a + 2 + E) = 2 ^ (a + 2) * 2 ^ E := pow_add _ _ _
  have hR2P : 2 ^ (a + 2) ≤ 2 ^ (a + 2 + E) := Nat.pow_le_pow_right (by norm_num) (by omega)
  have hP1 : 1 ≤ 2 ^ (a + 2 + E) := Nat.one_le_two_pow
  have key : 3 ^ (a + 2) * (x + 1) + 2 ^ (a + 2 + E) =
      2 ^ (a + 2 + E) * (4 * 2 ^ s1 * y) + 2 ^ (a + 2) := by
    calc 3 ^ (a + 2) * (x + 1) + 2 ^ (a + 2 + E)
        = 2 ^ (a + 2) * (3 ^ (a + 2) * k) + 2 ^ (a + 2) * 2 ^ E := by rw [hx1, hP]; ring
      _ = 2 ^ (a + 2) * 2 ^ E * (z + 1) + 2 ^ (a + 2) := by rw [hk]; ring
      _ = _ := by rw [hz1', hP]
  set P := 2 ^ (a + 2 + E) with hPdef
  set σ := 2 ^ s1 with hσ
  set A := 3 ^ (a + 2) with hAdef
  have hPσ : P ≤ P * σ := Nat.le_mul_of_pos_right _ hσ1
  have hxlo : P * σ ≤ x := size_lo A P σ x y _ key f1 hPσ
  have hxhi : 3 * x + 1 < 4 * (P * σ) :=
    size_hi A P σ x y _ key f2 hR2P
  have hL1 : 2 ^ (a + 2 + (E + s1)) = P * σ := by rw [hPdef, hσ, ← pow_add]; congr 1; ring
  have hL2 : 2 ^ (a + 2 + (E + s1) + 1) = 2 * (P * σ) := by rw [pow_succ, hL1]; ring
  have hx4 : x % 4 = 3 := by
    have : x + 1 = 4 * (2 ^ a * k) := by rw [hx1, pow_add]; ring
    omega
  have hTx : collatzT x = (3 * x + 1) / 2 := collatzT_of_odd (by omega)
  have hsyr : syracuse x = collatzT x := by rw [hTx, L9488.syracuse_three_mod_four hx4]
  obtain ⟨δ, hδ1, hδ, hsx⟩ := size_window (d := 1) (x := x) (by rw [hL1]; exact hxlo)
    (by rw [hL2]; omega)
  obtain ⟨δ', hδ'1, hδ', hsT⟩ := size_window (d := 1) (x := collatzT x)
    (by rw [hL1, hTx]; omega) (by rw [hL2, hTx]; omega)
  have hsx' : Nat.size x = a + 2 + (E + (s1 + 1)) := by rw [hsx]; omega
  have hsT' : Nat.size (collatzT x) = a + 2 + (E + (s1 + 1)) := by rw [hsT]; omega
  -- size bounds for the invariant guards
  have h2E13 : 2 ^ 13 ≤ P := by
    rw [hPdef]; exact Nat.pow_le_pow_right (by norm_num) (by omega)
  have hTx1 : collatzT x + 1 = 2 ^ (a + 1) * (3 * k) := by
    have := T_ones (a + 1) 1 x k (by rw [show 1 + (a + 1) = a + 2 by ring]; exact hx1)
    simpa [mul_comm, mul_assoc, mul_left_comm] using this
  have hTx4 : collatzT x % 4 = 3 := by
    have : collatzT x + 1 = 4 * (2 ^ (a - 1) * (3 * k)) := by
      rw [hTx1, show a + 1 = 2 + (a - 1) by omega, pow_add]; ring
    omega
  have hxbig : 4616 < x := by omega
  have hTbig : 4616 < collatzT x := by omega
  refine ⟨x, Nat.odd_iff.mpr (by omega), by omega, ?_, hx4, ?_, ?_, ?_, ?_⟩
  · have : x + 1 = 3 * (2 ^ (a + 2) * K3) := by rw [hx1, hkdef]; ring
    omega
  · refine L9488.not_mem_W (by omega) hxbig ?_
    rw [hsyr]; omega
  · rw [hsyr]
    refine L9488.not_mem_W (by omega) hTbig ?_
    rw [L9488.syracuse_three_mod_four hTx4]; omega
  · rw [parityWindow_eq, hsx', hwin _ hzs]
    rfl
  · have hw2 := hwin _ hzs1
    rw [show a + 2 + (E + (s1 + 1 + 1)) = a + 2 + (E + (s1 + 1)) + 1 by ring, pw_succ] at hw2
    rw [hsyr, parityWindow_eq, hsT', (List.cons.inj hw2).2]
    rfl

/-! ### Section 3: affine dependence and the telescope -/

theorem eventually_pos (α β : ℝ) (h : ∀ M0 : ℕ, ∃ m : ℕ, M0 ≤ m ∧ 0 < α + β * m) :
    ∃ M0 : ℕ, ∀ m : ℕ, M0 ≤ m → 0 < α + β * m := by
  obtain ⟨m1, -, hm1⟩ := h 0
  rcases le_or_gt 0 β with hβ | hβ
  · refine ⟨m1, fun m hm => ?_⟩
    have : (m1 : ℝ) ≤ m := by exact_mod_cast hm
    nlinarith
  · exfalso
    obtain ⟨M0, hM0⟩ := exists_nat_gt (α / (-β))
    obtain ⟨m, hm, hpos⟩ := h M0
    have h1 : α / (-β) < m := lt_of_lt_of_le hM0 (by exact_mod_cast hm)
    rw [div_lt_iff₀ (by linarith)] at h1
    nlinarith

theorem common_bound (P : ℕ → ℕ → Prop) : ∀ n : ℕ,
    (∀ j < n, ∃ M0 : ℕ, ∀ m, M0 ≤ m → P j m) → ∃ M0 : ℕ, ∀ j < n, ∀ m, M0 ≤ m → P j m := by
  intro n
  induction n with
  | zero => intro _; exact ⟨0, fun j hj => absurd hj (Nat.not_lt_zero _)⟩
  | succ n ih =>
    intro h
    obtain ⟨M1, hM1⟩ := ih (fun j hj => h j (by omega))
    obtain ⟨M2, hM2⟩ := h n (by omega)
    refine ⟨max M1 M2, fun j hj m hm => ?_⟩
    rcases Nat.lt_succ_iff_lt_or_eq.mp hj with hj' | rfl
    · exact hM1 j hj' m (le_trans (le_max_left _ _) hm)
    · exact hM2 m (le_trans (le_max_right _ _) hm)

namespace Readout

variable {Q : Type} {M : Readout Q} {N : ℕ}

theorem total_zero_block (hI : M.Idem N) (q : Q) (a b m : ℕ) :
    M.total q (List.replicate a true ++ (List.replicate (N * (m + 1)) false ++
      List.replicate b true)) =
      M.cost q (List.replicate a true) +
        M.cost (M.run q (List.replicate a true)) (List.replicate N false) +
        m * M.cyc N false (M.run q (List.replicate a true)) +
        M.total (M.run (M.run q (List.replicate a true)) (List.replicate N false))
          (List.replicate b true) := by
  rw [total_append, total_append, (rep_mul hI _ false m).1, (rep_mul hI _ false m).2]
  ring

theorem total_rep_tail (hI : M.Idem N) (q : Q) {b : ℕ} (hb : N ≤ b) :
    M.total q (List.replicate (b + N) true) =
      M.total q (List.replicate b true) + M.cyc N true q := by
  simp only [total, cost_rep_add hI hb, run_rep_add hI hb]
  ring

theorem no_readout [Fintype Q] (M : Readout Q) (hyp : M.Hyp) : False := by
  obtain ⟨N, hN, h2N, hI⟩ := M.exists_idem_readout
  obtain ⟨h, e, h1, he, hNe⟩ := two_pow_eq N hN h2N
  set q0 := M.start with hq0
  -- `G a b m`: the readout of `1^a 0^(N(m+1)) 1^b`
  set G : ℕ → ℕ → ℕ → ℝ := fun a b m => M.total q0 (List.replicate a true ++
    (List.replicate (N * (m + 1)) false ++ List.replicate b true)) with hG
  set B := N + h + 1 with hB
  -- every step of the telescope is eventually positive
  have hstep : ∀ j < N, ∃ M0 : ℕ, ∀ m, M0 ≤ m →
      0 < G (B + (N - 1 - j) + 1) (N + j) m - G (B + (N - 1 - j)) (N + j + 1) m := by
    intro j _
    set a := B + (N - 1 - j) with ha
    set p1 := M.run q0 (List.replicate (a + 1) true)
    set p2 := M.run q0 (List.replicate a true)
    set α := (M.cost q0 (List.replicate (a + 1) true) +
        M.cost p1 (List.replicate N false) +
        M.total (M.run p1 (List.replicate N false)) (List.replicate (N + j) true)) -
      (M.cost q0 (List.replicate a true) + M.cost p2 (List.replicate N false) +
        M.total (M.run p2 (List.replicate N false)) (List.replicate (N + j + 1) true))
    have haff : ∀ m : ℕ, G (a + 1) (N + j) m - G a (N + j + 1) m =
        α + (M.cyc N false p1 - M.cyc N false p2) * m := by
      intro m
      simp only [hG, total_zero_block hI]
      ring
    obtain ⟨M0, hM0⟩ := eventually_pos α (M.cyc N false p1 - M.cyc N false p2) (by
      intro M0
      obtain ⟨j', hj', x, hodd, hx1, h3, hx4, hW1, hW2, hw1, hw2⟩ :=
        edge_family N h e hNe he h1 a (N + j) (by omega) (by omega) (M0 + 1)
      have hlt := (hyp x hodd hx1 h3 hW1 hW2).2 hx4
      rw [value_eq, value_eq, hw1, hw2] at hlt
      obtain ⟨m, rfl⟩ : ∃ m, j' = m + 1 := ⟨j' - 1, by omega⟩
      refine ⟨m, by omega, ?_⟩
      rw [← haff m]
      simp only [hG]
      linarith)
    exact ⟨M0, fun m hm => by rw [haff m]; exact hM0 m hm⟩
  obtain ⟨M0, hM0⟩ := common_bound _ N hstep
  set m := M0
  -- the telescope
  set F : ℕ → ℝ := fun j => G (B + (N - j)) (N + j) m with hF
  have hFstep : ∀ j ∈ Finset.range N, 0 < F j - F (j + 1) := by
    intro j hj
    rw [Finset.mem_range] at hj
    have := hM0 j hj m le_rfl
    simp only [hF]
    rw [show B + (N - j) = B + (N - 1 - j) + 1 by omega,
      show B + (N - (j + 1)) = B + (N - 1 - j) by omega, show N + (j + 1) = N + j + 1 by ring]
    exact this
  have hsum := Finset.sum_pos hFstep ⟨0, Finset.mem_range.mpr hN⟩
  rw [Finset.sum_range_sub'] at hsum
  -- the telescope's endpoints differ by the two one-run rates
  set Z := List.replicate (N * (m + 1)) false with hZ
  set p := M.run q0 (List.replicate B true) with hp
  set qE := M.run p Z with hqE
  have hBN : N ≤ B := by omega
  have hF0 : F 0 = M.cost q0 (List.replicate B true) + M.cyc N true q0 +
      M.cost p Z + M.total qE (List.replicate N true) := by
    simp only [hF, hG, Nat.sub_zero, add_zero]
    rw [total_append, total_append, cost_rep_add hI hBN, run_rep_add hI hBN, hqE, hp, hZ]
    ring
  have hFN : F N = M.cost q0 (List.replicate B true) + M.cost p Z +
      M.total qE (List.replicate N true) + M.cyc N true qE := by
    simp only [hF, hG, Nat.sub_self, add_zero]
    rw [total_append, total_append, total_rep_tail hI _ le_rfl]
    ring
  rw [hF0, hFN] at hsum
  have hrate := M.rate_le hyp hI hN (List.replicate B true ++ Z)
  rw [run_append] at hrate
  linarith

end Readout

theorem claim : statement := by
  intro Q _ M hyp
  exact Readout.no_readout M hyp

end Collatz.L9489
