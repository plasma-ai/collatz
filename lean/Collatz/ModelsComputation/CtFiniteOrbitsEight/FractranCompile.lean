import Collatz.ModelsComputation.CtFiniteOrbitsEight.Defs

/-!
# Counter machines compiled to uniformly robust FRACTRAN

Part of the eight-generator fragment (`Statement.lean`), in
`namespace Collatz.CtFiniteOrbits`, no claim surface. With `Fractran.lean` it
replaces the premise the source page
`wiki/research/models_computation/ct_finite_orbits/eight_generators` takes from
Endrullis, Grabmayer and Hendriks (their Theorem 2.2) by a proof.

A counter machine `CProg` is a list of instructions over registers `ℕ → ℕ`:
`add r k q` adds `k` to register `r` and goes to `q`; `dec r q₁ q₀`
decrements a positive `r` and goes to `q₁`, else goes to `q₀`; `halt` and a
state past the list have no step. Self-loops are allowed.

`compile m P` is Conway's encoding with two control primes per state, a main
prime and a waiting prime, and one prime per register `r < m`, all distinct
primes `pr i`. A step from the main prime of `s` lands on the waiting prime of
the target, and the waiting prime of `t` moves to the main prime of `t`, so no
fraction has a common factor of numerator and denominator. The cleanup
fractions `1 / (x y)` for control primes `x, y` come first: from any positive
integer they remove control primes until at most one is left, a number with
none halts at once, and a number with exactly one simulates `P`
(`uniformHalt_compile`): the program halts from every positive integer exactly
when `P` halts from every configuration whose state is in the list.
-/

namespace Collatz.CtFiniteOrbits

open Collatz.CtCycleFiniteness Function

namespace Conway

/-- A counter-machine instruction. -/
inductive CInstr
  /-- Add `k` to register `r` and go to `q`. -/
  | add (r k q : ℕ)
  /-- Decrement register `r` and go to `q₁` when it is positive, else go to
  `q₀`. -/
  | dec (r q₁ q₀ : ℕ)
  /-- No step. -/
  | halt

/-- A counter machine: its instructions, indexed by state. -/
abbrev CProg := List CInstr

/-- One step of a counter machine; `none` at `halt` and past the list. -/
def CProg.step (P : CProg) (c : FConf) : Option FConf :=
  match P[c.1]? with
  | none => none
  | some .halt => none
  | some (.add r k q) => some (q, update c.2 r (c.2 r + k))
  | some (.dec r q₁ q₀) =>
    if 0 < c.2 r then some (q₁, update c.2 r (c.2 r - 1)) else some (q₀, c.2)

/-- The instruction reads registers below `m` and moves to states below `K`. -/
def CInstr.WF (m K : ℕ) : CInstr → Prop
  | add r _ q => r < m ∧ q < K
  | dec r q₁ q₀ => r < m ∧ q₁ < K ∧ q₀ < K
  | halt => True

/-- Every instruction reads registers below `m` and stays in the list. -/
def CProg.WF (m : ℕ) (P : CProg) : Prop := ∀ ι ∈ P, ι.WF m P.length

/-! ### The primes -/

/-- The `i`-th prime: register `r` is `pr r`; with `m` registers, state `s`
has the main prime `pr (m + 2 s)` and the waiting prime `pr (m + 2 s + 1)`. -/
noncomputable def pr (i : ℕ) : ℕ := Nat.nth Nat.Prime i

lemma pr_prime (i : ℕ) : (pr i).Prime := Nat.prime_nth_prime i

lemma pr_pos (i : ℕ) : 0 < pr i := (pr_prime i).pos

lemma pr_inj {a b : ℕ} : pr a = pr b ↔ a = b :=
  (Nat.nth_injective Nat.infinite_setOfPred_prime).eq_iff

lemma pr_dvd_pr {a b : ℕ} : pr a ∣ pr b ↔ a = b := by
  rw [Nat.prime_dvd_prime_iff_eq (pr_prime a) (pr_prime b), pr_inj]

lemma eq_of_pr_dvd_pow {a b k : ℕ} (h : pr a ∣ pr b ^ k) : a = b :=
  pr_dvd_pr.mp ((pr_prime a).dvd_of_dvd_pow h)

lemma fac_pr_pow (a b k : ℕ) : (pr a ^ k).factorization (pr b) = if a = b then k else 0 := by
  rw [(pr_prime a).factorization_pow, Finsupp.single_apply]
  simp [pr_inj]

lemma fac_pr (a b : ℕ) : (pr a).factorization (pr b) = if a = b then 1 else 0 := by
  simpa using fac_pr_pow a b 1

lemma fac_pr_mul {a X : ℕ} (hX : X ≠ 0) (p : ℕ) :
    (pr a * X).factorization p = (pr a).factorization p + X.factorization p := by
  rw [Nat.factorization_mul (pr_pos a).ne' hX, Finsupp.add_apply]

lemma pr_dvd_iff {i N : ℕ} (hN : N ≠ 0) : pr i ∣ N ↔ 1 ≤ N.factorization (pr i) :=
  (pr_prime i).dvd_iff_one_le_factorization hN

lemma frac_ne_zero {a b N : ℕ} (ha : a ≠ 0) (hN : N ≠ 0) (hb : b ∣ N) : a * N / b ≠ 0 := by
  have hb0 : b ≠ 0 := by rintro rfl; exact hN (zero_dvd_iff.mp hb)
  rw [Nat.mul_div_assoc _ hb]
  refine Nat.mul_ne_zero ha fun h => ?_
  rw [Nat.div_eq_zero_iff] at h
  rcases h with h | h
  · exact hb0 h
  · exact absurd (Nat.le_of_dvd (Nat.pos_of_ne_zero hN) hb) (by omega)

/-- The exponents after one fraction `a / b` with `b ∣ N`. -/
lemma fac_frac {a b N : ℕ} (ha : a ≠ 0) (hN : N ≠ 0) (hb : b ∣ N) (p : ℕ) :
    (a * N / b).factorization p = N.factorization p - b.factorization p + a.factorization p := by
  have hb0 : b ≠ 0 := by rintro rfl; exact hN (zero_dvd_iff.mp hb)
  have hq : N / b ≠ 0 := by simpa [Nat.mul_div_assoc _ hb] using frac_ne_zero one_ne_zero hN hb
  rw [Nat.mul_div_assoc _ hb, Nat.factorization_mul ha hq, Nat.factorization_div hb]
  simp [add_comm]

/-! ### The program -/

/-- The fractions leaving the main prime of state `s`. -/
noncomputable def instrFracs (m s : ℕ) : CInstr → FracProg
  | .add r k q => [(pr (m + 2 * q + 1) * pr r ^ k, pr (m + 2 * s))]
  | .dec r q₁ q₀ =>
    [(pr (m + 2 * q₁ + 1), pr (m + 2 * s) * pr r), (pr (m + 2 * q₀ + 1), pr (m + 2 * s))]
  | .halt => []

/-- The fractions of state `s`: the waiting prime moves to the main prime,
then the instruction's fractions. -/
noncomputable def stateFracs (m s : ℕ) (ι : CInstr) : FracProg :=
  (pr (m + 2 * s), pr (m + 2 * s + 1)) :: instrFracs m s ι

/-- The fractions of the states `s, s + 1, …` of a list of instructions. -/
noncomputable def blocks (m : ℕ) : ℕ → CProg → FracProg
  | _, [] => []
  | s, ι :: P => stateFracs m s ι ++ blocks m (s + 1) P

/-- The cleanup fractions `1 / (x y)` for the control primes `x, y` of `K`
states. -/
noncomputable def cleanup (m K : ℕ) : FracProg :=
  (List.range (2 * K)).flatMap fun i =>
    (List.range (2 * K)).map fun j => (1, pr (m + i) * pr (m + j))

/-- The FRACTRAN program of a counter machine with `m` registers. -/
noncomputable def compile (m : ℕ) (P : CProg) : FracProg := cleanup m P.length ++ blocks m 0 P

lemma blocks_append (m : ℕ) (P₁ P₂ : CProg) :
    ∀ s, blocks m s (P₁ ++ P₂) = blocks m s P₁ ++ blocks m (s + P₁.length) P₂ := by
  induction P₁ with
  | nil => intro s; simp [blocks]
  | cons ι P₁ ih =>
    intro s
    simp only [List.cons_append, blocks, ih, List.append_assoc, List.length_cons]
    congr 3
    omega

lemma mem_blocks {m : ℕ} {f : ℕ × ℕ} {P : CProg} : ∀ {s}, f ∈ blocks m s P →
    ∃ k ι, k < P.length ∧ ι ∈ P ∧ f ∈ stateFracs m (s + k) ι := by
  induction P with
  | nil => intro s h; simp [blocks] at h
  | cons ι P ih =>
    intro s h
    simp only [blocks, List.mem_append] at h
    rcases h with h | h
    · exact ⟨0, ι, by simp, by simp, by simpa using h⟩
    · obtain ⟨k, ι', hk, hι', hf⟩ := ih h
      exact ⟨k + 1, ι', by simp; omega, by simp [hι'],
        by rwa [show s + (k + 1) = s + 1 + k by omega]⟩

lemma compile_pos (m : ℕ) (P : CProg) : (compile m P).WF := by
  intro f hf
  simp only [compile, List.mem_append] at hf
  rcases hf with hf | hf
  · simp only [cleanup, List.mem_flatMap, List.mem_range, List.mem_map] at hf
    obtain ⟨i, -, j, -, rfl⟩ := hf
    exact ⟨one_pos, Nat.mul_pos (pr_pos _) (pr_pos _)⟩
  · obtain ⟨k, ι, -, -, hf⟩ := mem_blocks hf
    have := pr_pos
    cases ι <;> simp [stateFracs, instrFracs] at hf <;>
      rcases hf with rfl | rfl | rfl <;> simp [pr_pos]

/-- Every fraction of state `s` carries in its denominator a control prime of
`s` that its numerator lacks. -/
lemma stateFracs_den {m K s : ℕ} {ι : CInstr} (hι : ι.WF m K) : ∀ f ∈ stateFracs m s ι,
    ∃ j, (j = 2 * s ∨ j = 2 * s + 1) ∧ pr (m + j) ∣ f.2 ∧ ¬ pr (m + j) ∣ f.1 := by
  intro f hf
  rcases List.mem_cons.mp hf with rfl | hf
  · exact ⟨2 * s + 1, Or.inr rfl, dvd_rfl, fun h => by have := pr_dvd_pr.mp h; omega⟩
  refine ⟨2 * s, Or.inl rfl, ?_, ?_⟩
  · cases ι <;> simp [instrFracs] at hf <;> rcases hf with rfl | rfl <;> simp
  · cases ι with
    | add r k q =>
      simp only [instrFracs, List.mem_singleton] at hf
      subst hf
      intro h
      rcases (pr_prime _).dvd_mul.mp h with h | h
      · have := pr_dvd_pr.mp h; omega
      · have := eq_of_pr_dvd_pow h; have := hι.1; omega
    | dec r q₁ q₀ =>
      simp only [instrFracs, List.mem_cons, List.not_mem_nil, or_false] at hf
      rcases hf with rfl | rfl <;> intro h <;> have := pr_dvd_pr.mp h <;> omega
    | halt => simp [instrFracs] at hf

/-- Every fraction of the program carries in its denominator a control prime
that its numerator lacks. -/
lemma compile_den {m : ℕ} {P : CProg} (hP : P.WF m) : ∀ f ∈ compile m P,
    ∃ j < 2 * P.length, pr (m + j) ∣ f.2 ∧ ¬ pr (m + j) ∣ f.1 := by
  intro f hf
  simp only [compile, List.mem_append] at hf
  rcases hf with hf | hf
  · simp only [cleanup, List.mem_flatMap, List.mem_range, List.mem_map] at hf
    obtain ⟨i, hi, j, -, rfl⟩ := hf
    exact ⟨i, hi, dvd_mul_right _ _, fun h => (pr_prime _).one_lt.ne' (Nat.dvd_one.mp h)⟩
  · obtain ⟨k, ι, hk, hι, hf⟩ := mem_blocks hf
    obtain ⟨j, hj, h₁, h₂⟩ := stateFracs_den (hP ι hι) f hf
    exact ⟨j, by omega, h₁, h₂⟩

lemma dvd_of_den {j N : ℕ} {f : ℕ × ℕ} (h₁ : pr j ∣ f.2) (h₂ : ¬ pr j ∣ f.1)
    (h : f.2 ∣ f.1 * N) : pr j ∣ N :=
  ((pr_prime j).dvd_mul.mp (h₁.trans h)).resolve_left h₂

/-! ### Numbers with one control prime -/

/-- `N` has exactly the control prime `i` of `K` states, once, and the register
exponents `v r` for `r < m`. -/
def Enc (m K i : ℕ) (v : ℕ → ℕ) (N : ℕ) : Prop :=
  N ≠ 0 ∧ (∀ j < 2 * K, N.factorization (pr (m + j)) = if j = i then 1 else 0) ∧
    ∀ r < m, N.factorization (pr r) = v r

section Enc

variable {m K i N : ℕ} {v : ℕ → ℕ}

lemma Enc.ctl_dvd (hE : Enc m K i v N) {j : ℕ} (hj : j < 2 * K) : pr (m + j) ∣ N ↔ j = i := by
  rw [pr_dvd_iff hE.1, hE.2.1 j hj]
  split_ifs <;> simp_all

lemma Enc.reg_dvd (hE : Enc m K i v N) {r : ℕ} (hr : r < m) : pr r ∣ N ↔ 0 < v r := by
  rw [pr_dvd_iff hE.1, hE.2.2 r hr]
  omega

/-- No cleanup fraction applies to a number with one control prime. -/
lemma Enc.not_cleanup (hE : Enc m K i v N) : ∀ f ∈ cleanup m K, ¬ f.2 ∣ f.1 * N := by
  intro f hf h
  simp only [cleanup, List.mem_flatMap, List.mem_range, List.mem_map] at hf
  obtain ⟨a, ha, b, hb, rfl⟩ := hf
  simp only [one_mul] at h
  have hai := (hE.ctl_dvd ha).mp ((dvd_mul_right _ _).trans h)
  have hbi := (hE.ctl_dvd hb).mp ((dvd_mul_left _ _).trans h)
  rw [hai, hbi] at h
  have h2 := ((pr_prime _).pow_dvd_iff_le_factorization hE.1).mp (by rwa [sq])
  rw [hE.2.1 i (hai ▸ ha)] at h2
  simp at h2

/-- No fraction of another state applies to a number with one control prime. -/
lemma Enc.not_state (hE : Enc m K i v N) {s : ℕ} {ι : CInstr} (hι : ι.WF m K) (hs : s < K)
    (hi : i ≠ 2 * s ∧ i ≠ 2 * s + 1) : ∀ f ∈ stateFracs m s ι, ¬ f.2 ∣ f.1 * N := by
  intro f hf h
  obtain ⟨j, hj, h₁, h₂⟩ := stateFracs_den hι f hf
  have := (hE.ctl_dvd (by omega)).mp (dvd_of_den h₁ h₂ h)
  omega

lemma find?_append_of_none {l₁ l₂ : FracProg} (h : ∀ f ∈ l₁, ¬ f.2 ∣ f.1 * N) :
    (l₁ ++ l₂).find? (fun f => decide (f.2 ∣ f.1 * N)) =
      l₂.find? (fun f => decide (f.2 ∣ f.1 * N)) := by
  rw [List.find?_append, List.find?_eq_none.mpr (by simpa using h)]
  simp

/-- The step of the program on a number with one control prime of state `s`
is the step of the fractions of `s`. -/
lemma Enc.fracStep_eq {P : CProg} (hP : P.WF m) (hE : Enc m P.length i v N) {s : ℕ}
    (hs : i = 2 * s ∨ i = 2 * s + 1) (hsK : s < P.length) :
    fracStep (compile m P) N = ((stateFracs m s P[s]).find? fun f => decide (f.2 ∣ f.1 * N)).map
      fun f => f.1 * N / f.2 := by
  have hP' : P = P.take s ++ P[s] :: P.drop (s + 1) := by
    rw [← List.drop_eq_getElem_cons hsK, List.take_append_drop]
  have hb : blocks m 0 P = blocks m 0 (P.take s) ++
      (stateFracs m s P[s] ++ blocks m (s + 1) (P.drop (s + 1))) := by
    conv_lhs => rw [hP']
    rw [blocks_append, Nat.zero_add, List.length_take, Nat.min_eq_left hsK.le, blocks]
  have hnone : (blocks m (s + 1) (P.drop (s + 1))).find? (fun f => decide (f.2 ∣ f.1 * N)) =
      none := by
    refine List.find?_eq_none.mpr ?_
    simp only [decide_eq_true_eq]
    intro f hf
    obtain ⟨k, ι, hk, hι, hf⟩ := mem_blocks hf
    have hι' := hP ι (List.mem_of_mem_drop hι)
    simp only [List.length_drop] at hk
    exact hE.not_state hι' (by omega) (by omega) f hf
  rw [fracStep, compile, find?_append_of_none hE.not_cleanup, hb, find?_append_of_none,
    List.find?_append, hnone, Option.or_none]
  intro f hf
  obtain ⟨k, ι, hk, hι, hf⟩ := mem_blocks hf
  have hι' := hP ι (List.mem_of_mem_take hι)
  simp only [List.length_take] at hk
  exact hE.not_state hι' (by omega) (by omega) f hf

lemma CProg.step_lt {P : CProg} (hP : P.WF m) {s s' : ℕ} {v v' : ℕ → ℕ}
    (h : P.step (s, v) = some (s', v')) : s' < P.length := by
  unfold CProg.step at h
  cases hs : P[s]? with
  | none => simp [hs] at h
  | some ι =>
    have hι := hP ι (List.mem_of_getElem? hs)
    cases ι with
    | halt => simp [hs] at h
    | add r k q => simp only [hs, Option.some.injEq, Prod.mk.injEq] at h; exact h.1 ▸ hι.2
    | dec r q₁ q₀ =>
      simp only [hs] at h
      split_ifs at h <;> simp only [Option.some.injEq, Prod.mk.injEq] at h
      · exact h.1 ▸ hι.2.1
      · exact h.1 ▸ hι.2.2

/-- A waiting prime moves to the main prime of its state. -/
lemma Enc.wait {P : CProg} (hP : P.WF m) {s : ℕ} (hE : Enc m P.length (2 * s + 1) v N)
    (hsK : s < P.length) :
    ∃ N', fracStep (compile m P) N = some N' ∧ Enc m P.length (2 * s) v N' := by
  have hb : pr (m + (2 * s + 1)) ∣ N := (hE.ctl_dvd (by omega)).mpr rfl
  rw [hE.fracStep_eq hP (Or.inr rfl) hsK, stateFracs, List.find?_cons_of_pos
    (by simpa [Nat.add_assoc] using dvd_mul_of_dvd_right hb _)]
  refine ⟨_, rfl, frac_ne_zero (pr_pos _).ne' hE.1 (by simpa [Nat.add_assoc] using hb), ?_, ?_⟩
  · intro j hj
    simp only
    rw [fac_frac (pr_pos _).ne' hE.1 (by simpa [Nat.add_assoc] using hb), fac_pr, fac_pr,
      hE.2.1 j hj]
    split_ifs <;> omega
  · intro r hr
    simp only
    rw [fac_frac (pr_pos _).ne' hE.1 (by simpa [Nat.add_assoc] using hb), fac_pr, fac_pr,
      hE.2.2 r hr]
    split_ifs <;> omega

/-- A main prime runs the instruction of its state: the program halts when
the machine does, and otherwise moves to the waiting prime of the target. -/
lemma Enc.main {P : CProg} (hP : P.WF m) {s : ℕ} (hE : Enc m P.length (2 * s) v N)
    (hsK : s < P.length) :
    (P.step (s, v) = none ∧ fracStep (compile m P) N = none) ∨
      ∃ s' v' N', P.step (s, v) = some (s', v') ∧ fracStep (compile m P) N = some N' ∧
        Enc m P.length (2 * s' + 1) v' N' := by
  have hm : pr (m + 2 * s) ∣ N := (hE.ctl_dvd (by omega)).mpr rfl
  have hw : ¬ pr (m + 2 * s + 1) ∣ pr (m + 2 * s) * N := by
    intro h
    rcases (pr_prime _).dvd_mul.mp h with h | h
    · have := pr_dvd_pr.mp h; omega
    · have := (hE.ctl_dvd (j := 2 * s + 1) (by omega)).mp (by simpa [Nat.add_assoc] using h)
      omega
  have hι := hP _ (List.getElem_mem hsK)
  rw [hE.fracStep_eq hP (Or.inl rfl) hsK, stateFracs, List.find?_cons_of_neg (by simpa using hw)]
  have hs : P[s]? = some P[s] := List.getElem?_eq_getElem hsK
  generalize P[s] = ι at hs hι
  cases ι with
  | halt => left; exact ⟨by simp only [CProg.step, hs], rfl⟩
  | add r k q =>
    right
    have hstep : P.step (s, v) = some (q, update v r (v r + k)) := by simp only [CProg.step, hs]
    have ha : pr (m + 2 * q + 1) * pr r ^ k ≠ 0 :=
      Nat.mul_ne_zero (pr_pos _).ne' (pow_ne_zero _ (pr_pos _).ne')
    refine ⟨q, _, _, hstep, by
      rw [instrFracs, List.find?_cons_of_pos (by simpa using dvd_mul_of_dvd_right hm _)]; rfl,
      frac_ne_zero ha hE.1 hm, ?_, ?_⟩
    · intro j hj
      rw [fac_frac ha hE.1 hm, fac_pr_mul (pow_ne_zero _ (pr_pos _).ne'), fac_pr, fac_pr,
        fac_pr_pow, hE.2.1 j hj]
      have := hι.1
      split_ifs <;> omega
    · intro r' hr'
      rw [fac_frac ha hE.1 hm, fac_pr_mul (pow_ne_zero _ (pr_pos _).ne'), fac_pr, fac_pr,
        fac_pr_pow, hE.2.2 r' hr', update_apply]
      split_ifs <;> subst_vars <;> omega
  | dec r q₁ q₀ =>
    right
    have hstep : P.step (s, v) =
        if 0 < v r then some (q₁, update v r (v r - 1)) else some (q₀, v) := by
      simp only [CProg.step, hs]
    have hr := hι.1
    by_cases hv : 0 < v r
    · have hb : pr (m + 2 * s) * pr r ∣ N :=
        Nat.Coprime.mul_dvd_of_dvd_of_dvd
          ((Nat.coprime_primes (pr_prime _) (pr_prime _)).mpr fun h => by
            have := pr_inj.mp h; omega) hm ((hE.reg_dvd hr).mpr hv)
      have hb0 : pr r ≠ 0 := (pr_pos _).ne'
      refine ⟨q₁, update v r (v r - 1), _, by rw [hstep]; simp [hv], by
        rw [instrFracs, List.find?_cons_of_pos (by simpa using dvd_mul_of_dvd_right hb _)]; rfl,
        frac_ne_zero (pr_pos _).ne' hE.1 hb, ?_, ?_⟩
      · intro j hj
        rw [fac_frac (pr_pos _).ne' hE.1 hb, fac_pr_mul hb0, fac_pr, fac_pr, fac_pr,
          hE.2.1 j hj]
        split_ifs <;> omega
      · intro r' hr'
        rw [fac_frac (pr_pos _).ne' hE.1 hb, fac_pr_mul hb0, fac_pr, fac_pr, fac_pr,
          hE.2.2 r' hr', update_apply]
        split_ifs <;> subst_vars <;> omega
    · have hn : ¬ pr (m + 2 * s) * pr r ∣ pr (m + 2 * q₁ + 1) * N := by
        intro h
        rcases (pr_prime _).dvd_mul.mp ((dvd_mul_left _ _).trans h) with h | h
        · have := pr_dvd_pr.mp h; omega
        · exact hv ((hE.reg_dvd hr).mp h)
      refine ⟨q₀, v, _, by rw [hstep]; simp [hv], by
        rw [instrFracs, List.find?_cons_of_neg (by simpa using hn),
          List.find?_cons_of_pos (by simpa using dvd_mul_of_dvd_right hm _)]; rfl,
        frac_ne_zero (pr_pos _).ne' hE.1 hm, ?_, ?_⟩
      · intro j hj
        rw [fac_frac (pr_pos _).ne' hE.1 hm, fac_pr, fac_pr, hE.2.1 j hj]
        split_ifs <;> omega
      · intro r' hr'
        rw [fac_frac (pr_pos _).ne' hE.1 hm, fac_pr, fac_pr, hE.2.2 r' hr']
        split_ifs <;> omega

end Enc

/-! ### Simulation -/

section Sim

variable {m : ℕ} {P : CProg}

/-- A machine that halts from a configuration makes the program halt from
every number encoding it. -/
lemma stops_of_enc (hP : P.WF m) : ∀ k s v N, s < P.length → Enc m P.length (2 * s) v N →
    iter P.step k (s, v) = none → Stops (fracStep (compile m P)) N := by
  intro k
  induction k with
  | zero => intro s v N _ _ h; simp at h
  | succ k ih =>
    intro s v N hs hE h
    rw [iter_succ'] at h
    rcases hE.main hP hs with ⟨-, h₂⟩ | ⟨s', v', N', h₁, h₂, hE'⟩
    · exact ⟨1, by rw [iter_one, h₂]⟩
    · rw [h₁, Option.bind_some] at h
      have hs' := CProg.step_lt hP h₁
      obtain ⟨N'', h₃, hE''⟩ := hE'.wait hP hs'
      exact stops_of_iter _ (n := 2) (by rw [iter_succ', h₂, Option.bind_some, iter_one, h₃])
        (ih s' v' N'' hs' hE'' h)

/-- Two program steps follow each machine step. -/
lemma run_of_enc (hP : P.WF m) : ∀ k s v N s' v', s < P.length → Enc m P.length (2 * s) v N →
    iter P.step k (s, v) = some (s', v') →
      ∃ N', iter (fracStep (compile m P)) (2 * k) N = some N' ∧
        Enc m P.length (2 * s') v' N' ∧ s' < P.length := by
  intro k
  induction k with
  | zero =>
    intro s v N s' v' hs hE h
    simp only [iter_zero, Option.some.injEq, Prod.mk.injEq] at h
    obtain ⟨rfl, rfl⟩ := h
    exact ⟨N, rfl, hE, hs⟩
  | succ k ih =>
    intro s v N s' v' hs hE h
    rw [iter_succ'] at h
    rcases hE.main hP hs with ⟨h₁, -⟩ | ⟨s₁, v₁, N₁, h₁, h₂, hE₁⟩
    · rw [h₁] at h; cases h
    · rw [h₁, Option.bind_some] at h
      have hs₁ := CProg.step_lt hP h₁
      obtain ⟨N₂, h₃, hE₂⟩ := hE₁.wait hP hs₁
      obtain ⟨N', h₄, hE', hs'⟩ := ih s₁ v₁ N₂ s' v' hs₁ hE₂ h
      refine ⟨N', ?_, hE', hs'⟩
      rw [show 2 * (k + 1) = 2 + 2 * k by ring, iter_add, iter_succ', h₂, Option.bind_some,
        iter_one, h₃, Option.bind_some, h₄]

/-- The program halts from a number encoding a configuration exactly when the
machine halts from it. -/
lemma stops_iff_enc (hP : P.WF m) {s : ℕ} {v : ℕ → ℕ} {N : ℕ} (hs : s < P.length)
    (hE : Enc m P.length (2 * s) v N) :
    Stops P.step (s, v) ↔ Stops (fracStep (compile m P)) N := by
  refine ⟨fun ⟨k, hk⟩ => stops_of_enc hP k s v N hs hE hk, fun ⟨n, hn⟩ => ?_⟩
  by_contra hS
  cases hk : iter P.step n (s, v) with
  | none => exact hS ⟨n, hk⟩
  | some c =>
    obtain ⟨N', h, -⟩ := run_of_enc hP n s v N c.1 c.2 hs hE hk
    rw [iter_none_of_le _ hn (by omega)] at h
    cases h

/-- Every configuration has an encoding. -/
lemma exists_enc (m K s : ℕ) (v : ℕ → ℕ) : ∃ N, Enc m K (2 * s) v N := by
  have hX : ∏ r ∈ Finset.range m, pr r ^ v r ≠ 0 :=
    Finset.prod_ne_zero_iff.mpr fun r _ => pow_ne_zero _ (pr_pos r).ne'
  have hfac : ∀ x, (∏ r ∈ Finset.range m, pr r ^ v r).factorization (pr x) =
      if x < m then v x else 0 := by
    intro x
    rw [Nat.factorization_prod fun r _ => pow_ne_zero _ (pr_pos r).ne',
      Finsupp.finsetSum_apply]
    simp only [fac_pr_pow]
    rw [Finset.sum_ite_eq']
    simp
  refine ⟨pr (m + 2 * s) * ∏ r ∈ Finset.range m, pr r ^ v r,
    Nat.mul_ne_zero (pr_pos _).ne' hX, fun j _ => ?_, fun r hr => ?_⟩
  · rw [fac_pr_mul hX, fac_pr, hfac]
    split_ifs <;> omega
  · rw [fac_pr_mul hX, fac_pr, hfac]
    split_ifs <;> omega

/-- The number of control primes of `N`, with multiplicity. -/
noncomputable def ctlCount (m K N : ℕ) : ℕ :=
  ∑ j ∈ Finset.range (2 * K), N.factorization (pr (m + j))

/-- The compiled program halts from every positive integer exactly when the
machine halts from every configuration whose state is in the list. -/
theorem uniformHalt_compile (hP : P.WF m) :
    UniformHalt (compile m P) ↔ ∀ s < P.length, ∀ v, Stops P.step (s, v) := by
  constructor
  · intro hU s hs v
    obtain ⟨N, hE⟩ := exists_enc m P.length s v
    exact (stops_iff_enc hP hs hE).mpr (hU N (Nat.pos_of_ne_zero hE.1))
  intro hS
  set K := P.length with hK
  suffices h : ∀ n N, 0 < N → ctlCount m K N = n → Stops (fracStep (compile m P)) N from
    fun N hN => h _ N hN rfl
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
  intro N hN hn
  have hN0 : N ≠ 0 := hN.ne'
  rcases Nat.lt_or_ge n 2 with hlt | hge
  · rcases Nat.lt_or_ge n 1 with h0 | h1
    · -- no control prime: no fraction applies
      refine ⟨1, ?_⟩
      rw [iter_one, fracStep, List.find?_eq_none.mpr, Option.map_none]
      intro f hf hf'
      obtain ⟨j, hj, h₁, h₂⟩ := compile_den hP f hf
      have hd := (pr_dvd_iff hN0).mp (dvd_of_den h₁ h₂ (by simpa using hf'))
      have : N.factorization (pr (m + j)) ≤ n := by
        rw [← hn, ctlCount]
        exact Finset.single_le_sum (f := fun j => N.factorization (pr (m + j)))
          (fun _ _ => Nat.zero_le _) (Finset.mem_range.mpr hj)
      omega
    · -- one control prime: the program simulates the machine
      have hn1 : n = 1 := by omega
      obtain ⟨i, hi, hi0⟩ := Finset.exists_ne_zero_of_sum_ne_zero
        (s := Finset.range (2 * K)) (f := fun j => N.factorization (pr (m + j)))
        (by rw [← ctlCount, hn]; omega)
      have hsplit := Finset.add_sum_erase (Finset.range (2 * K))
        (fun j => N.factorization (pr (m + j))) hi
      rw [← ctlCount, hn, hn1] at hsplit
      have hrest : ∀ j ∈ (Finset.range (2 * K)).erase i, N.factorization (pr (m + j)) = 0 :=
        Finset.sum_eq_zero_iff.mp (by omega)
      have hE : Enc m K i (fun r => N.factorization (pr r)) N := by
        refine ⟨hN0, fun j hj => ?_, fun r _ => rfl⟩
        split_ifs with hji
        · subst hji; omega
        · exact hrest j (Finset.mem_erase.mpr ⟨hji, Finset.mem_range.mpr hj⟩)
      have hi' := Finset.mem_range.mp hi
      rcases Nat.even_or_odd' i with ⟨s, rfl | rfl⟩
      · exact (stops_iff_enc hP (by omega) hE).mp (hS s (by omega) _)
      · obtain ⟨N', h₁, hE'⟩ := hE.wait hP (by omega)
        exact stops_of_iter _ (n := 1) (by rw [iter_one, h₁])
          ((stops_iff_enc hP (by omega) hE').mp (hS s (by omega) _))
  · -- two control primes: a cleanup fraction removes them
    have hpair : ∃ a < 2 * K, ∃ b < 2 * K, pr (m + a) * pr (m + b) ∣ N := by
      obtain ⟨a, ha, ha0⟩ := Finset.exists_ne_zero_of_sum_ne_zero
        (s := Finset.range (2 * K)) (f := fun j => N.factorization (pr (m + j)))
        (by rw [← ctlCount, hn]; omega)
      rcases Nat.lt_or_ge (N.factorization (pr (m + a))) 2 with ha1 | ha2
      · have hsplit := Finset.add_sum_erase (Finset.range (2 * K))
          (fun j => N.factorization (pr (m + j))) ha
        rw [← ctlCount, hn] at hsplit
        obtain ⟨b, hb, hb0⟩ := Finset.exists_ne_zero_of_sum_ne_zero
          (s := (Finset.range (2 * K)).erase a) (f := fun j => N.factorization (pr (m + j)))
          (by omega)
        obtain ⟨hba, hb⟩ := Finset.mem_erase.mp hb
        refine ⟨a, Finset.mem_range.mp ha, b, Finset.mem_range.mp hb, ?_⟩
        exact Nat.Coprime.mul_dvd_of_dvd_of_dvd
          ((Nat.coprime_primes (pr_prime _) (pr_prime _)).mpr fun h => hba (by
            have := pr_inj.mp h; omega))
          ((pr_dvd_iff hN0).mpr (by omega)) ((pr_dvd_iff hN0).mpr (by omega))
      · exact ⟨a, Finset.mem_range.mp ha, a, Finset.mem_range.mp ha, by
          rw [← sq]; exact ((pr_prime _).pow_dvd_iff_le_factorization hN0).mpr ha2⟩
    obtain ⟨a, ha, b, hb, hab⟩ := hpair
    have hfind : ((compile m P).find? fun f => decide (f.2 ∣ f.1 * N)) =
        (cleanup m K).find? fun f => decide (f.2 ∣ f.1 * N) := by
      rw [compile, List.find?_append]
      cases h : (cleanup m K).find? fun f => decide (f.2 ∣ f.1 * N) with
      | some f => rfl
      | none =>
        exact absurd (List.find?_eq_none.mp h (1, pr (m + a) * pr (m + b))
          (by simp only [cleanup, List.mem_flatMap, List.mem_range, List.mem_map]
              exact ⟨a, ha, b, hb, rfl⟩)) (by simpa using hab)
    cases h : (cleanup m K).find? fun f => decide (f.2 ∣ f.1 * N) with
    | none =>
      exact absurd (List.find?_eq_none.mp h (1, pr (m + a) * pr (m + b))
        (by simp only [cleanup, List.mem_flatMap, List.mem_range, List.mem_map]
            exact ⟨a, ha, b, hb, rfl⟩)) (by simpa using hab)
    | some f =>
      have hf := List.mem_of_find?_eq_some h
      have hfd := List.find?_some h
      simp only [cleanup, List.mem_flatMap, List.mem_range, List.mem_map] at hf
      obtain ⟨a', ha', b', hb', rfl⟩ := hf
      simp only [one_mul, decide_eq_true_eq] at hfd
      have hstep : fracStep (compile m P) N = some (1 * N / (pr (m + a') * pr (m + b'))) := by
        rw [fracStep, hfind, h]; rfl
      have hb0 : pr (m + b') ≠ 0 := (pr_pos _).ne'
      have hN' := frac_ne_zero one_ne_zero hN0 hfd
      refine stops_of_iter _ (n := 1) (by rw [iter_one, hstep])
        (ih _ ?_ _ (Nat.pos_of_ne_zero hN') rfl)
      rw [← hn]
      refine Finset.sum_lt_sum (fun j _ => ?_) ⟨a', Finset.mem_range.mpr ha', ?_⟩
      · rw [fac_frac one_ne_zero hN0 hfd]
        simp
      · rw [fac_frac one_ne_zero hN0 hfd, fac_pr_mul hb0, fac_pr]
        have := (Nat.factorization_le_iff_dvd (Nat.mul_ne_zero (pr_pos _).ne' hb0) hN0).mpr hfd
          (pr (m + a'))
        rw [fac_pr_mul hb0, fac_pr] at this
        simp only [↓reduceIte] at this ⊢
        simp only [Nat.factorization_one, Finsupp.coe_zero, Pi.zero_apply, add_zero]
        omega

end Sim

end Conway

end Collatz.CtFiniteOrbits
