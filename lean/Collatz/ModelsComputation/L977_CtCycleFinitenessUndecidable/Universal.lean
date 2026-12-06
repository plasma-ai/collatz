import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.UniversalMacros

/-!
# Register machines compute every partial recursive function

Part of the L977 fragment landing, in `namespace Collatz.CtCycleFiniteness`,
not a claim surface. Every function with a `Nat.Partrec'` derivation compiles
to a structured program under every register discipline
(`partrec_compilable`), by induction on the derivation: composition runs the
inner programs into fresh registers, primitive recursion counts a copy of its
first argument down, and minimization recomputes its function until the value
is zero. Placing the program for a unary function in a register machine
gives one machine that halts on input `n` exactly when the function is
defined at `n` (`exists_rm`), with no instruction entering state `0`.
-/

namespace Collatz.CtCycleFiniteness

open Function

lemma Compilable.of_eq {n : ℕ} {f g : List.Vector ℕ n →. ℕ} (hf : Compilable f) (h : f = g) :
    Compilable g := h ▸ hf

lemma clean_update {b o y : ℕ} {v : ℕ → ℕ} (hv : Clean b v) (ho : o < b) :
    Clean b (update v o y) := fun j hj => by
  rw [update_of_ne (by omega)]
  exact hv j hj

lemma mem_mOfFn_succ {α : Type} {n : ℕ} {f : Fin (n + 1) → Part α} {x : List.Vector α (n + 1)} :
    x ∈ List.Vector.mOfFn f ↔ ∃ a ∈ f 0, ∃ x' ∈ List.Vector.mOfFn (fun i => f i.succ),
      x = a ::ᵥ x' := by
  simp only [List.Vector.mOfFn, Part.bind_eq_bind, Part.mem_bind_iff]
  constructor
  · rintro ⟨a, ha, x', hx', hx⟩
    exact ⟨a, ha, x', hx', Part.mem_some_iff.mp hx⟩
  · rintro ⟨a, ha, x', hx', rfl⟩
    exact ⟨a, ha, x', hx', Part.mem_some_iff.mpr rfl⟩

/-- The inner functions of a composition, run one after another into the
registers `o, o + 1, …`. -/
lemma gs_spec {m : ℕ} (ins : Fin m → ℕ) : ∀ {n : ℕ} (g : Fin n → List.Vector ℕ m →. ℕ),
    (∀ i, Compilable (g i)) → ∀ o b, (∀ j, ins j < o) → o + n ≤ b →
      ∃ p, ∀ v, Clean o v → ∀ w,
        Eval p v w ↔ ∃ x ∈ List.Vector.mOfFn (fun i => g i (args v ins)), w = writeVec v o x
  | 0, g, _, o, b, _, _ => by
    refine ⟨clearReg o, fun v hv w => ?_⟩
    rw [eval_clearReg, update_eq_self_iff.mpr (hv o le_rfl).symm]
    simp only [List.Vector.mOfFn]
    constructor
    · intro h
      rw [h]
      exact ⟨List.Vector.nil, Part.mem_some_iff.mpr rfl, (writeVec_nil v o).symm⟩
    · rintro ⟨x, hx, rfl⟩
      rw [Part.mem_some_iff.mp hx, writeVec_nil]
  | n + 1, g, hg, o, b, hins, hb => by
    obtain ⟨p₀, hp₀⟩ := hg 0 ins o b
      ⟨fun j => by have := hins j; omega, by omega, fun j => (hins j).ne⟩
    obtain ⟨p₁, hp₁⟩ := gs_spec ins (fun i => g i.succ) (fun i => hg i.succ) (o + 1) b
      (fun j => by have := hins j; omega) (by omega)
    refine ⟨.seq p₀ p₁, fun v hv w => ?_⟩
    have hclean : Clean b v := fun j hj => hv j (by omega)
    rw [eval_seq_iff]
    simp only [hp₀ v hclean (hv o le_rfl)]
    have hargs : ∀ y, args (update v o y) ins = args v ins :=
      fun y => args_congr fun j => update_of_ne (hins j).ne _ _
    have hcl : ∀ y, Clean (o + 1) (update v o y) := fun y j hj => by
      rw [update_of_ne (by omega)]; exact hv j (by omega)
    constructor
    · rintro ⟨u, ⟨y, hy, rfl⟩, hu⟩
      rw [hp₁ _ (hcl y), hargs] at hu
      obtain ⟨x', hx', rfl⟩ := hu
      exact ⟨y ::ᵥ x', mem_mOfFn_succ.mpr ⟨y, hy, x', hx', rfl⟩, (writeVec_cons v o y x').symm⟩
    · rintro ⟨x, hx, rfl⟩
      obtain ⟨y, hy, x', hx', rfl⟩ := mem_mOfFn_succ.mp hx
      refine ⟨_, ⟨y, hy, rfl⟩, ?_⟩
      rw [hp₁ _ (hcl y), hargs]
      exact ⟨x', hx', writeVec_cons v o y x'⟩

/-- Composition compiles. -/
theorem comp_compilable {m n : ℕ} {f : List.Vector ℕ n →. ℕ} {g : Fin n → List.Vector ℕ m →. ℕ}
    (hf : Compilable f) (hg : ∀ i, Compilable (g i)) :
    Compilable fun a => (List.Vector.mOfFn fun i => g i a) >>= f := by
  intro ins out b ⟨hins, hout, hne⟩
  obtain ⟨p₀, hp₀⟩ := gs_spec ins g hg b (b + n) hins le_rfl
  obtain ⟨p₁, hp₁⟩ := hf (fun i => b + i) out (b + n)
    ⟨fun i => by show b + (i : ℕ) < b + n; have := i.2; omega, by omega,
      fun i => by show b + (i : ℕ) ≠ out; omega⟩
  refine ⟨.seq p₀ (.seq p₁ (clearRange n b)), fun v hv hvo w => ?_⟩
  have hbind : ∀ y, y ∈ (List.Vector.mOfFn fun i => g i (args v ins)) >>= f ↔
      ∃ x ∈ List.Vector.mOfFn fun i => g i (args v ins), y ∈ f x := fun _ =>
    Part.mem_bind_iff
  rw [eval_seq_iff]
  simp only [hp₀ v hv, eval_seq_iff, eval_clearRange]
  simp only [hbind]
  have hpre : ∀ x : List.Vector ℕ n, writeVec v b x out = 0 := fun x => by
    rw [writeVec_of_lt v x hout]; exact hvo
  -- clearing the written registers restores everything but the output
  have hfin : ∀ (x : List.Vector ℕ n) (y : ℕ),
      (fun j => if b ≤ j ∧ j ≤ b + n then 0 else update (writeVec v b x) out y j) =
        update v out y := fun x y => by
    funext j
    by_cases hj : b ≤ j ∧ j ≤ b + n
    · simp only [hj, and_self, ↓reduceIte]
      rw [update_of_ne (by omega)]
      exact (hv j hj.1).symm
    · simp only [hj, ↓reduceIte]
      by_cases hjo : j = out
      · subst hjo; simp
      · rw [update_of_ne hjo, update_of_ne hjo]
        rcases Nat.lt_or_ge j b with hjb | hjb
        · exact writeVec_of_lt v x hjb
        · exact writeVec_of_ge v x (by omega)
  constructor
  · rintro ⟨_, ⟨x, hx, rfl⟩, u', hu', rfl⟩
    rw [hp₁ _ (clean_writeVec hv x) (hpre x), args_writeVec] at hu'
    obtain ⟨y, hy, rfl⟩ := hu'
    exact ⟨y, ⟨x, hx, hy⟩, hfin x y⟩
  · rintro ⟨y, ⟨x, hx, hy⟩, rfl⟩
    refine ⟨_, ⟨x, hx, rfl⟩, _, ?_, (hfin x y).symm⟩
    rw [hp₁ _ (clean_writeVec hv x) (hpre x), args_writeVec]
    exact ⟨y, hy, rfl⟩

/-- The constant zero compiles. -/
theorem zero_compilable : Compilable fun _ : List.Vector ℕ 0 => Part.some 0 := by
  intro ins out b _
  refine ⟨.dec out, fun v _ hvo w => ?_⟩
  rw [eval_dec_iff]
  simp only [Part.mem_some_iff, exists_eq_left, hvo]

/-- The successor compiles. -/
theorem succ_compilable : Compilable fun v : List.Vector ℕ 1 => Part.some (v.head + 1) := by
  intro ins out b ⟨hins, hout, hne⟩
  have h0 := hins 0
  refine ⟨.seq (copyReg (ins 0) out b) (.inc out), fun v hv hvo w => ?_⟩
  rw [eval_seq_iff]
  simp only [eval_copyReg (hne 0) (by omega) (by omega) (hv b le_rfl), exists_eq_left,
    eval_inc_iff, Part.mem_some_iff, args, List.Vector.head_ofFn, hvo]
  constructor <;> intro h <;> rw [h] <;> simp

/-- A projection compiles. -/
theorem get_compilable {n : ℕ} (i : Fin n) : Compilable fun v : List.Vector ℕ n => Part.some (v.get i) := by
  intro ins out b ⟨hins, hout, hne⟩
  have hi := hins i
  refine ⟨copyReg (ins i) out b, fun v hv hvo w => ?_⟩
  simp only [eval_copyReg (hne i) (by omega) (by omega) (hv b le_rfl), Part.mem_some_iff,
    exists_eq_left, args, List.Vector.get_ofFn, hvo, Nat.zero_add]

/-- Primitive recursion compiles: a copy of the first argument counts the
steps down while a step counter climbs. -/
theorem prec_compilable {n : ℕ} {f : List.Vector ℕ n → ℕ} {g : List.Vector ℕ (n + 2) → ℕ}
    (hf : Compilable fun v => Part.some (f v)) (hg : Compilable fun v => Part.some (g v)) :
    Compilable fun v : List.Vector ℕ (n + 1) =>
      Part.some (v.head.rec (f v.tail) fun y IH => g (y ::ᵥ IH ::ᵥ v.tail)) := by
  intro ins out b ⟨hins, hout, hne⟩
  let ins₁ : Fin n → ℕ := fun j => ins j.succ
  let ins₂ : Fin (n + 2) → ℕ := Fin.cons (b + 1) (Fin.cons out ins₁ : Fin (n + 1) → ℕ)
  have hins₁ : ∀ j, ins₁ j < b := fun j => hins j.succ
  have hne₁ : ∀ j, ins₁ j ≠ out := fun j => hne j.succ
  obtain ⟨pf, hpf⟩ := hf ins₁ out (b + 4) ⟨fun j => by have := hins₁ j; omega, by omega, hne₁⟩
  obtain ⟨pg, hpg⟩ := hg ins₂ (b + 2) (b + 4) (by
    refine ⟨fun i => ?_, by omega, fun i => ?_⟩
    · refine Fin.cases ?_ (fun i => Fin.cases ?_ (fun j => ?_) i) i
      · simp [ins₂]
      · simp [ins₂]; omega
      · simp only [ins₂, Fin.cons_succ]; have := hins₁ j; omega
    · refine Fin.cases ?_ (fun i => Fin.cases ?_ (fun j => ?_) i) i
      · simp [ins₂]
      · simp [ins₂]; omega
      · simp only [ins₂, Fin.cons_succ]; have := hins₁ j; omega)
  let body : Prog := .seq pg (.seq (clearReg out) (.seq (moveReg (b + 2) out) (.inc (b + 1))))
  refine ⟨.seq (copyReg (ins 0) b (b + 3)) (.seq pf (.seq (.loop b body) (clearReg (b + 1)))),
    fun v hv hvo w => ?_⟩
  have hi0 := hins 0
  have hne0 := hne 0
  set X := args v ins₁ with hX
  let H : ℕ → ℕ := fun k => Nat.rec (f X) (fun y IH => g (y ::ᵥ IH ::ᵥ X)) k
  let S : ℕ → ℕ → ℕ → ℕ := fun k c => update (update (update v b c) (b + 1) k) out (H k)
  have hSclean : ∀ k c, Clean (b + 4) (S k c) := fun k c j hj => by
    simp only [S]
    (simp only [update_apply]; split_ifs <;> first | rfl | omega | (have := hv j (by omega); omega))
  have hSins : ∀ k c j, S k c (ins₁ j) = v (ins₁ j) := fun k c j => by
    have := hins₁ j; have := hne₁ j; simp only [S]; (simp only [update_apply]; split_ifs <;>
        first | rfl | omega | (have := hv j (by omega); omega))
  -- one pass of the body
  have hbody : ∀ k c u, Eval body (S k c) u ↔ u = S (k + 1) c := by
    intro k c u
    have hS2 : S k c (b + 2) = 0 := by
      simp only [S, update_apply]; split_ifs <;> first | omega | exact hv _ (by omega)
    have hargs : args (S k c) ins₂ = k ::ᵥ H k ::ᵥ X := by
      have h1 : S k c (b + 1) = k := by simp only [S, update_apply]; split_ifs <;> omega
      have h2 : S k c out = H k := by simp [S]
      have h3 : (List.Vector.ofFn fun i => S k c (ins₁ i)) = X := by
        rw [hX, args]; simp only [hSins]
      simp only [args, ins₂, List.Vector.ofFn, Fin.cons_zero, Fin.cons_succ, h1, h2]
      rw [← h3]
    have hH : H (k + 1) = g (k ::ᵥ H k ::ᵥ X) := rfl
    simp only [body, eval_seq_iff, hpg _ (hSclean k c) hS2, hargs, Part.mem_some_iff,
      exists_eq_left, eval_clearReg, eval_moveReg (show b + 2 ≠ out by omega), eval_inc_iff]
    constructor <;> intro h <;> rw [h] <;> funext j <;> simp only [S, hH] <;>
      (simp only [update_apply]; split_ifs <;> first | rfl | omega |
          (have := hv j (by omega); omega))
  have hloop : ∀ c k w, Eval (.loop b body) (S k c) w ↔ w = S (k + c) 0 := by
    intro c
    induction c with
    | zero =>
      intro k w
      rw [eval_loop_iff]
      have hb : S k 0 b = 0 := by simp only [S, update_apply]; split_ifs <;> omega
      simp only [hb, lt_self_iff_false, false_and, or_false, true_and, Nat.add_zero]
    | succ c ih =>
      intro k w
      rw [eval_loop_iff]
      have hb : S k (c + 1) b = c + 1 := by simp only [S, update_apply]; split_ifs <;> omega
      have hup : update (S k (c + 1)) b (c + 1 - 1) = S k c := by
        funext j; simp only [S]; (simp only [update_apply]; split_ifs <;> first | rfl | omega |
            (have := hv j (by omega); omega))
      simp only [hb, Nat.add_one_ne_zero, false_and, false_or, Nat.zero_lt_succ, true_and, hup,
        hbody, exists_eq_left, ih]
      rw [show k + 1 + c = k + (c + 1) by omega]
  have hcopy : ∀ u, Eval (copyReg (ins 0) b (b + 3)) v u ↔ u = update v b (v (ins 0)) := by
    intro u
    rw [eval_copyReg (by omega) (by omega) (by omega) (hv _ (by omega)), hv b le_rfl, Nat.zero_add]
  have hpf' : ∀ u, Eval pf (update v b (v (ins 0))) u ↔ u = S 0 (v (ins 0)) := by
    intro u
    rw [hpf _ (clean_update (fun j hj => hv j (by omega)) (by omega))
      (by rw [update_of_ne (by omega)]; exact hvo)]
    rw [args_congr (v := v) fun j => by have := hins₁ j; rw [update_of_ne (by omega)]]
    simp only [Part.mem_some_iff, exists_eq_left]
    have hH0 : H 0 = f X := rfl
    constructor <;> intro h <;> rw [h] <;> funext j <;> simp only [S, hH0] <;>
      (simp only [update_apply]; split_ifs <;> first | rfl | omega |
          (have := hv j (by omega); omega))
  have hclear : ∀ u, Eval (clearReg (b + 1)) (S (v (ins 0)) 0) u ↔
      u = update v out (H (v (ins 0))) := by
    intro u
    rw [eval_clearReg]
    constructor <;> intro h <;> rw [h] <;> funext j <;> simp only [S] <;>
      (simp only [update_apply]; split_ifs <;> first | rfl | omega |
          (have := hv j (by omega); omega))
  simp only [eval_seq_iff, hcopy, hpf', hloop, hclear, exists_eq_left, Nat.zero_add,
    Part.mem_some_iff, args, List.Vector.head_ofFn, List.Vector.tail_ofFn]
  rfl

/-- Minimization compiles: the function is recomputed at a climbing argument
until its value is zero. -/
theorem rfind_compilable {n : ℕ} {f : List.Vector ℕ (n + 1) → ℕ}
    (hf : Compilable fun v => Part.some (f v)) :
    Compilable fun v : List.Vector ℕ n => Nat.rfind fun k => Part.some (decide (f (k ::ᵥ v) = 0)) := by
  intro ins out b ⟨hins, hout, hne⟩
  let ins' : Fin (n + 1) → ℕ := Fin.cons b ins
  obtain ⟨pf, hpf⟩ := hf ins' (b + 1) (b + 2) (by
    refine ⟨fun i => ?_, by omega, fun i => ?_⟩
    · refine Fin.cases ?_ (fun j => ?_) i
      · simp [ins']
      · simp only [ins', Fin.cons_succ]; have := hins j; omega
    · refine Fin.cases ?_ (fun j => ?_) i
      · simp [ins']
      · simp only [ins', Fin.cons_succ]; have := hins j; omega)
  let body : Prog := .seq (clearReg (b + 1)) (.seq (.inc b) pf)
  refine ⟨.seq pf (.seq (.loop (b + 1) body) (moveReg b out)), fun v hv hvo w => ?_⟩
  have hv0 : v b = 0 := hv b le_rfl
  have hv1 : v (b + 1) = 0 := hv _ (by omega)
  set X := args v ins with hX
  let F : ℕ → ℕ := fun k => f (k ::ᵥ X)
  let T : ℕ → ℕ → ℕ := fun k => update (update v b k) (b + 1) (F k)
  have hargs : ∀ k (u : ℕ → ℕ), u b = k → (∀ j, u (ins j) = v (ins j)) →
      args u ins' = k ::ᵥ X := by
    intro k u hk hu
    simp only [args, ins', List.Vector.ofFn, Fin.cons_zero, Fin.cons_succ, hk]
    congr 1
    exact args_congr hu
  have hfirst : ∀ u, Eval pf v u ↔ u = T 0 := by
    intro u
    rw [hpf v (fun j hj => hv j (by omega)) hv1, hargs 0 v hv0 fun _ => rfl]
    simp only [Part.mem_some_iff, exists_eq_left]
    constructor <;> intro h <;> rw [h] <;> funext j <;> simp only [T] <;>
      (simp only [update_apply]; split_ifs <;> first | rfl | omega |
          (have := hv j (by omega); omega))
  have hbody : ∀ k u, Eval body (update (T k) (b + 1) (T k (b + 1) - 1)) u ↔ u = T (k + 1) := by
    intro k u
    let U := update (update (T k) (b + 1) 0) b (k + 1)
    have hcl : Clean (b + 2) U := fun j hj => by
      simp only [U, T]
      (simp only [update_apply]; split_ifs <;> first | rfl | omega |
          (have := hv j (by omega); omega))
    have hz : U (b + 1) = 0 := by simp [U]
    have ha : args U ins' = (k + 1) ::ᵥ X := hargs (k + 1) U (by simp [U]) fun j => by
      have := hins j; simp only [U, T]; (simp only [update_apply]; split_ifs <;>
          first | rfl | omega | (have := hv j (by omega); omega))
    have hTb : update (T k) (b + 1) 0 b = k := by
      simp only [T, update_apply]; split_ifs <;> omega
    have hpre : ∀ u', Eval (clearReg (b + 1)) (update (T k) (b + 1) (T k (b + 1) - 1)) u' ↔
        u' = update (T k) (b + 1) 0 := by
      intro u'; rw [eval_clearReg, update_idem]
    have hinc : ∀ u', Eval (.inc b) (update (T k) (b + 1) 0) u' ↔ u' = U := by
      intro u'; rw [eval_inc_iff, hTb]
    simp only [body, eval_seq_iff, hpre, hinc, exists_eq_left, hpf _ hcl hz, ha,
      Part.mem_some_iff]
    constructor <;> intro h <;> rw [h] <;> funext j <;> simp only [U, T] <;>
      (simp only [update_apply]; split_ifs <;> first | rfl | omega |
          (have := hv j (by omega); omega))
  have hloop₁ : ∀ u w, Eval (.loop (b + 1) body) u w → ∀ k, u = T k →
      ∃ y, k ≤ y ∧ F y = 0 ∧ (∀ j, k ≤ j → j < y → F j ≠ 0) ∧ w = T y := by
    intro u w h
    generalize hq : Prog.loop (b + 1) body = q at h
    induction h with
    | inc => cases hq
    | dec => cases hq
    | seq => cases hq
    | loop_zero h0 =>
      cases hq
      intro k hk
      subst hk
      refine ⟨k, le_rfl, by simpa [T] using h0, fun j h₁ h₂ => by omega, rfl⟩
    | loop_succ h0 hb _ _ ih =>
      cases hq
      intro k hk
      subst hk
      rw [hbody] at hb
      obtain ⟨y, hy, hFy, hmin, rfl⟩ := ih rfl (k + 1) hb
      refine ⟨y, by omega, hFy, fun j h₁ h₂ => ?_, rfl⟩
      rcases Nat.eq_or_lt_of_le h₁ with rfl | h₁
      · simpa [T] using h0.ne'
      · exact hmin j h₁ h₂
  have hloop₂ : ∀ d k, F (k + d) = 0 → (∀ j, k ≤ j → j < k + d → F j ≠ 0) →
      Eval (.loop (b + 1) body) (T k) (T (k + d)) := by
    intro d
    induction d with
    | zero =>
      intro k hF _
      exact .loop_zero (by simpa [T] using hF)
    | succ d ih =>
      intro k hF hmin
      have hpos : 0 < T k (b + 1) := by
        simp only [T, update_self]; exact Nat.pos_of_ne_zero (hmin k le_rfl (by omega))
      refine .loop_succ hpos ((hbody k _).mpr rfl) ?_
      rw [show k + (d + 1) = k + 1 + d by omega] at hF ⊢
      exact ih (k + 1) hF fun j h₁ h₂ => hmin j (by omega) (by omega)
  have hmove : ∀ y, F y = 0 → update (update (T y) out (T y out + T y b)) b 0 = update v out y := by
    intro y hF
    funext j
    simp only [T]
    (simp only [update_apply]; split_ifs <;> first | rfl | omega | (have := hv j (by omega); omega))
  have hrf : ∀ y, y ∈ Nat.rfind (fun k => Part.some (decide (f (k ::ᵥ X) = 0))) ↔
      F y = 0 ∧ ∀ j < y, F j ≠ 0 := by
    intro y
    refine Nat.mem_rfind.trans ?_
    simp only [Part.mem_some_iff, F]
    constructor
    · rintro ⟨h1, h2⟩
      exact ⟨by simpa using h1.symm, fun j hj => by simpa using (h2 hj).symm⟩
    · rintro ⟨h1, h2⟩
      exact ⟨by simp [h1], fun {j} hj => by simp [h2 j hj]⟩
  simp only [eval_seq_iff, hfirst, exists_eq_left, eval_moveReg (show b ≠ out by omega)]
  constructor
  · rintro ⟨u, hu, rfl⟩
    obtain ⟨y, -, hFy, hmin, rfl⟩ := hloop₁ _ _ hu 0 rfl
    exact ⟨y, (hrf y).mpr ⟨hFy, fun j hj => hmin j (Nat.zero_le _) hj⟩, hmove y hFy⟩
  · rintro ⟨y, hy, rfl⟩
    obtain ⟨hF, hmin⟩ := (hrf y).mp hy
    refine ⟨T y, ?_, (hmove y hF).symm⟩
    simpa using hloop₂ y 0 (by simpa using hF) fun j _ hj => hmin j (by simpa using hj)

/-- Every primitive recursive function compiles. -/
theorem primrec_compilable {n : ℕ} {f : List.Vector ℕ n → ℕ} (hf : Nat.Primrec' f) :
    Compilable fun v => Part.some (f v) := by
  induction hf with
  | zero => exact zero_compilable
  | succ => exact succ_compilable
  | get i => exact get_compilable i
  | comp g _ _ ihf ihg =>
    refine (comp_compilable ihf ihg).of_eq (funext fun a => ?_)
    change (List.Vector.mOfFn fun i => pure (g i a)) >>= _ = _
    rw [List.Vector.mOfFn_pure, pure_bind]
  | prec _ _ ihf ihg => exact prec_compilable ihf ihg

/-- Every partial recursive function compiles. -/
theorem partrec_compilable {n : ℕ} {f : List.Vector ℕ n →. ℕ} (hf : Nat.Partrec' f) :
    Compilable f := by
  induction hf with
  | prim hf => exact (primrec_compilable hf).of_eq (funext fun v => (PFun.coe_val _ v).symm)
  | comp g _ _ ihf ihg => exact comp_compilable ihf ihg
  | rfind _ ih =>
    exact (rfind_compilable (ih.of_eq (funext fun v => PFun.coe_val _ v))).of_eq rfl

/-- One register machine halts on input `n` exactly when a given partial
recursive function is defined at `n`; no instruction enters state `0`. -/
theorem exists_rm {f : ℕ →. ℕ} (hf : Nat.Partrec' (n := 1) fun v => f v.head) :
    ∃ P : RProg, (∀ ι ∈ P, ¬ ι.Into 0) ∧ ∀ n, Stops P.step (0, input n) ↔ (f n).Dom := by
  obtain ⟨p, hp⟩ := partrec_compilable hf (fun _ => 0) 1 2
    ⟨fun _ => by norm_num, by norm_num, fun _ => by norm_num⟩
  let main : Prog := .seq (.dec 1) p
  let P : RProg := main.code 0 main.len
  have hP : Embeds P 0 (main.code 0 main.len) := fun i hi => by
    rw [Nat.zero_add]
    exact List.getElem?_eq_getElem hi
  have hlen : P.length = main.len := Prog.length_code _ _ _
  refine ⟨P, ?_, fun n => ?_⟩
  · intro ι hι h0
    simp only [P, main, Prog.code, Prog.len, List.mem_append, List.mem_singleton] at hι
    rcases hι with rfl | hι
    · simp [RInstr.Into] at h0
    · rcases Prog.into_code p _ _ ι hι 0 h0 with h | h <;> omega
  -- the semantics of the whole program on an input
  have hmain : ∀ w, Eval main (input n) w ↔ ∃ y ∈ f n, w = update (input n) 1 y := by
    intro w
    have h1 : input n 1 = 0 := by simp [input]
    have hc : Clean 2 (input n) := fun j hj => by
      simp [input, show j ≠ 0 by omega]
    simp only [main, eval_seq_iff, eval_dec_iff, exists_eq_left, h1]
    rw [Nat.zero_sub, ← h1, update_eq_self, hp _ hc h1]
    have : (args (input n) fun _ : Fin 1 => 0).head = n := by simp [args, input]
    beta_reduce
    rw [this]
  constructor
  · rintro ⟨N, hN⟩
    rcases run_spec main hP N (input n) with ⟨w, m, hw, -, -⟩ | hst
    · obtain ⟨y, hy, -⟩ := (hmain w).mp hw
      exact Part.dom_iff_mem.mpr ⟨y, hy⟩
    · obtain ⟨d, hd, -⟩ := hst N le_rfl
      rw [hN] at hd
      cases hd
  · intro hdom
    obtain ⟨y, hy⟩ := Part.dom_iff_mem.mp hdom
    obtain ⟨m, hm⟩ := reaches_of_eval ((hmain _).mpr ⟨y, hy, rfl⟩) hP
    refine ⟨m + 1, ?_⟩
    rw [iter_succ, hm]
    simp [RProg.step, hlen]

end Collatz.CtCycleFiniteness
