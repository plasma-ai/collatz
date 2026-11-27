/-
Collatz/SpinePotential/L11402_FilteredBinaryKernelBarrier/Proof.lean -- proof of
claim L11402.

Wiki claim: wiki/theory/spine_potential/paid_excursion/L11402_filtered_binary_kernel_barrier
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Sequence calculus: integer polynomials act on integer sequences through
  the shift (`act`); periods combine by gcd (`Periodic'.gcd`), period sums
  are shift invariant (`Periodic'.sum_shift`, `Periodic'.sum_act`,
  `Periodic'.sum_mul`), and a sequence killed by a monic polynomial of
  degree `d` that vanishes on `[0, d)` vanishes (`eq_zero_of_act_monic`).
* The filter of the fixed-cutoff construction: `r = 2Q - 2` phases with
  the pairwise coprime periods `P_k = 1 + (k+1) B`, `B = 2((r+1)!)^2`
  (`per_coprime`), with `2S <= P_k P_k'` (`two_sumS_le`); the binary filter
  `f = sum_k g_k` (`fseq`), its monic annihilator
  `Q_0 = (X^r - 1) prod_k V_k(X^r)` of degree `R_0 = r S`
  (`act_Q0_fseq`, `natDegree_Q0`), and the period sum of an impulse
  (`sum_period_of_impulse`), which takes the place of the generating
  function identities (P1), (P2).
* The fold lemma (`fold_lemma`): an integer relation annihilating `f`
  annihilates every phase component. The components' periods combine by
  gcd to `r`, averaging over the `P_k` lifts (`sum_gcomp_shift`) gives a
  weighted circulant relation, and a descent at a prime of `P_0` kills it.
  Over ℤ this replaces the mod-2 Fourier argument of the card.
* The binary circulant (the card's first section): the character
  correlation through the Jacobi sum (`sum_chi_mul_chi_sub`), the column
  identity `C Cbar = Q^2 + Q - (p-1)/4 I + (p+7)/4 F`
  (`four_col_identity`, `col_relation`), generation of `Z^p / C Z^p` by
  three classes and `|det C| <= |s|^3` whenever `s e_y ∈ C Z^p`
  (`quotient_generated`, `natAbs_det_le`), and the Gauss-sum eigenvalue
  bound `|det C| >= ((sqrt p - 3)/2)^(p-1)` (`det_circ_eq_prod`,
  `norm_lam_ge`, `abs_det_circ_ge`).
* The word `e_n = f_n a_(n mod p)` for primes `p ≡ 1 (mod 4K)`: residue
  class sequences of residuals are `Q_0`-recurrent
  (`act_Q0_resid_class`), so a residual vanishing on `[0, R_0 p)`
  vanishes (`resid_global_zero`); the invertible circulant separates a
  global relation into filter relations, one per residue class
  (`separation`); class period sums give `s e_(-1) ∈ C Z^p` for the next
  residual `s` of a window relation (`s_mem_colLattice`).
* Nonsingularity of `H_(M+1)`: a filter relation of length `R_0` in each
  class vanishes at the `R_0` roots of unity of order dividing some
  `r P_k` (`card_rootsU`, `class_zero_of_fold`, `hankel_kernel_trivial`,
  `hankel_det_ne_zero`).
* No short relation: a short relation has `|s| < |det C|^(1/3)`, hence
  `s = 0` and it is global; the partner argument then gives `l1 >= r + 1`
  (`partner`, `no_short_relation`, `no_short_relation_word`).
* Heights: spanning sets exist (`spanningHeights_nonempty`), and every one
  contains a relation with `s != 0`, so
  `((sqrt p - 3)/2)^(p-1) <= (2M h)^3` (`height_bound`,
  `spanningHeights_bound`).
* `claim`: primes `p_k ≡ 1 (mod 4K)` with
  `(2 exp(6 R_0 (k+2)) + 3)^2 <= p_k` (`exists_good_prime`), the words of
  `package` with `M_k = R_0 p_k - 1`, and `log(h_k)/M_k >= k`.
-/
import Collatz.SpinePotential.L11402_FilteredBinaryKernelBarrier.Statement

namespace Collatz.L11402

open Finset Polynomial

/-! Integer sequences, the shift action of polynomials, periods -/

section Sequences

/-- The shift `u ↦ (n ↦ u (n + 1))` on integer sequences. -/
def shiftL : Module.End ℤ (ℕ → ℤ) where
  toFun u n := u (n + 1)
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

/-- The action of an integer polynomial on sequences, `X` acting as the shift. -/
noncomputable def act (q : ℤ[X]) : Module.End ℤ (ℕ → ℤ) := aeval shiftL q

theorem shiftL_pow_apply (i : ℕ) (u : ℕ → ℤ) (n : ℕ) : (shiftL ^ i) u n = u (n + i) := by
  induction i generalizing n with
  | zero => rfl
  | succ i ih =>
    rw [pow_succ', Module.End.mul_apply]
    show (shiftL ^ i) u (n + 1) = u (n + (i + 1))
    rw [ih]; congr 1; omega

theorem act_apply (q : ℤ[X]) (u : ℕ → ℤ) (n : ℕ) :
    act q u n = ∑ i ∈ range (q.natDegree + 1), q.coeff i * u (n + i) := by
  rw [act, aeval_eq_sum_range, LinearMap.sum_apply, Finset.sum_apply]
  refine Finset.sum_congr rfl (fun i _ => ?_)
  rw [LinearMap.smul_apply, Pi.smul_apply, shiftL_pow_apply, smul_eq_mul]

theorem act_mul (q r : ℤ[X]) (u : ℕ → ℤ) : act (q * r) u = act q (act r u) := by
  rw [act, map_mul, Module.End.mul_apply]; rfl

theorem act_mul_comm (q r : ℤ[X]) (u : ℕ → ℤ) : act (q * r) u = act r (act q u) := by
  rw [mul_comm, act_mul]

theorem act_X_pow_sub_one (T : ℕ) (u : ℕ → ℤ) (n : ℕ) :
    act (X ^ T - 1) u n = u (n + T) - u n := by
  simp only [act, map_sub, map_pow, aeval_X, map_one, LinearMap.sub_apply, Pi.sub_apply,
    Module.End.one_apply, shiftL_pow_apply]

theorem act_X_pow_sub_one_eq_zero {T : ℕ} {u : ℕ → ℤ} (h : ∀ n, u (n + T) = u n) :
    act (X ^ T - 1) u = 0 := by
  funext n
  rw [act_X_pow_sub_one, h, sub_self]; rfl

theorem act_C_mul_X_pow (a : ℤ) (i : ℕ) (u : ℕ → ℤ) (n : ℕ) :
    act (C a * X ^ i) u n = a * u (n + i) := by
  rw [act, map_mul, aeval_C, map_pow, aeval_X, Module.End.mul_apply,
    Algebra.algebraMap_eq_smul_one, LinearMap.smul_apply, Module.End.one_apply, Pi.smul_apply,
    shiftL_pow_apply, smul_eq_mul]

/-- Periodicity of a sequence with period `T`. -/
def Periodic' (u : ℕ → ℤ) (T : ℕ) : Prop := ∀ n, u (n + T) = u n

theorem Periodic'.mul {u : ℕ → ℤ} {T : ℕ} (h : Periodic' u T) (c : ℕ) : Periodic' u (T * c) := by
  induction c with
  | zero => intro n; rfl
  | succ c ih =>
    intro n
    rw [Nat.mul_succ, ← Nat.add_assoc, h, ih]

theorem Periodic'.sub {u : ℕ → ℤ} {a b : ℕ} (ha : Periodic' u a) (hb : Periodic' u b) (hab : a ≤ b) :
    Periodic' u (b - a) := by
  intro n
  rw [← ha (n + (b - a)), Nat.add_assoc, Nat.sub_add_cancel hab, hb]

theorem Periodic'.gcd {u : ℕ → ℤ} {a b : ℕ} (ha : Periodic' u a) (hb : Periodic' u b) :
    Periodic' u (Nat.gcd a b) := by
  induction a, b using Nat.gcd.induction with
  | H0 n => simpa using hb
  | H1 m n _ ih =>
    rw [Nat.gcd_rec]
    apply ih _ ha
    have h1 : n % m = n - m * (n / m) := by
      rw [Nat.mod_eq_sub_mul_div]
    rw [h1]
    exact (ha.mul _).sub hb (Nat.mul_div_le n m)

theorem Periodic'.act_left {u : ℕ → ℤ} {T : ℕ} (h : Periodic' u T) (q : ℤ[X]) : Periodic' (act q u) T := by
  intro n
  rw [act_apply, act_apply]
  refine Finset.sum_congr rfl (fun i _ => ?_)
  rw [show n + T + i = n + i + T by ring, h]

/-- Sums over a period are shift invariant. -/
theorem Periodic'.sum_shift {u : ℕ → ℤ} {T : ℕ} (h : Periodic' u T) (c : ℕ) :
    ∑ m ∈ range T, u (m + c) = ∑ m ∈ range T, u m := by
  induction c with
  | zero => rfl
  | succ c ih =>
    rw [← ih]
    have h1 := Finset.sum_range_succ' (fun m => u (m + c)) T
    have h2 := Finset.sum_range_succ (fun m => u (m + c)) T
    simp only [zero_add] at h1
    have h3 : u (T + c) = u c := by rw [Nat.add_comm, h]
    have : ∑ m ∈ range T, u (m + 1 + c) = ∑ m ∈ range T, u (m + c) := by linarith
    rw [← this]
    refine Finset.sum_congr rfl (fun m _ => ?_)
    rw [Nat.add_assoc, Nat.add_comm 1 c]

theorem Periodic'.sum_act {u : ℕ → ℤ} {T : ℕ} (h : Periodic' u T) (q : ℤ[X]) :
    ∑ m ∈ range T, act q u m = q.eval 1 * ∑ m ∈ range T, u m := by
  simp_rw [act_apply]
  rw [Finset.sum_comm, eval_eq_sum_range, Finset.sum_mul]
  refine Finset.sum_congr rfl (fun i _ => ?_)
  rw [← Finset.mul_sum, h.sum_shift, one_pow, mul_one]

/-- A sum of a `t`-periodic sequence over `t * N` terms. -/
theorem Periodic'.sum_mul {w : ℕ → ℤ} {t : ℕ} (h : Periodic' w t) (N : ℕ) :
    ∑ m ∈ range (t * N), w m = N * ∑ m ∈ range t, w m := by
  induction N with
  | zero => simp
  | succ N ih =>
    rw [Nat.mul_succ, Finset.sum_range_add, ih]
    have : ∑ x ∈ range t, w (t * N + x) = ∑ x ∈ range t, w x := by
      rw [← h.sum_shift (t * N)]
      exact Finset.sum_congr rfl (fun x _ => by rw [Nat.add_comm])
    push_cast
    rw [this]; ring

/-- Forward recurrence: a sequence killed by a monic polynomial of degree `d` that vanishes
on `[0, d)` vanishes. -/
theorem eq_zero_of_act_monic {q : ℤ[X]} (hq : q.Monic) {u : ℕ → ℤ} (hu : act q u = 0)
    (h0 : ∀ m < q.natDegree, u m = 0) : ∀ m, u m = 0 := by
  intro m
  induction m using Nat.strong_induction_on with
  | _ m ih =>
    by_cases hm : m < q.natDegree
    · exact h0 m hm
    · obtain ⟨n, rfl⟩ : ∃ n, m = n + q.natDegree := ⟨m - q.natDegree, by omega⟩
      have := congrFun hu n
      rw [act_apply, Finset.sum_range_succ, hq.coeff_natDegree, one_mul] at this
      have hs : ∑ i ∈ range q.natDegree, q.coeff i * u (n + i) = 0 :=
        Finset.sum_eq_zero (fun i hi => by
          rw [ih (n + i) (by simp at hi; omega), mul_zero])
      rw [hs, zero_add] at this
      exact this

end Sequences

/-! The filter `f`: phases, periods, and its annihilator `Q_0` -/

section Filter

variable (r : ℕ)

/-- The common step `B = 2 ((r+1)!)^2` of the periods. -/
def perB : ℕ := 2 * (r + 1).factorial ^ 2

/-- The pairwise coprime periods `P_k = 1 + (k+1) B`. -/
def per (k : ℕ) : ℕ := 1 + (k + 1) * perB r

/-- The phase-`k` component of the filter: `1` iff `n ≡ k (mod r P_k)`. -/
def gcomp (k n : ℕ) : ℤ := if n % (r * per r k) = k then 1 else 0

/-- The binary periodic filter `f = sum_(k<r) g_k`. -/
def fseq (n : ℕ) : ℤ := ∑ k ∈ range r, gcomp r k n

/-- `S = 1 + sum_k (P_k - 1)`. -/
def sumS : ℕ := 1 + ∑ k ∈ range r, (per r k - 1)

/-- The recurrence order `R_0 = r S` of the filter. -/
def degR : ℕ := r * sumS r

/-- The period `K = r prod_k P_k` of the filter. -/
def perK : ℕ := r * ∏ k ∈ range r, per r k

/-- `V_k(X^r) = 1 + X^r + ... + X^(r (P_k - 1))`. -/
noncomputable def Vk (k : ℕ) : ℤ[X] := ∑ a ∈ range (per r k), (X ^ r) ^ a

/-- `V = prod_k V_k(X^r)`. -/
noncomputable def Vp : ℤ[X] := ∏ k ∈ range r, Vk r k

/-- The monic annihilator `Q_0 = (X^r - 1) V` of the filter. -/
noncomputable def Q0 : ℤ[X] := (X ^ r - 1) * Vp r

variable {r}

theorem perB_pos : 0 < perB r := by
  unfold perB; positivity

theorem per_pos (k : ℕ) : 0 < per r k := by unfold per; omega

theorem two_le_per (k : ℕ) : 2 ≤ per r k := by
  have := perB_pos (r := r)
  unfold per
  nlinarith

theorem per_sub_one (k : ℕ) : per r k - 1 = (k + 1) * perB r := by unfold per; omega

theorem per_coprime {k k' : ℕ} (hk : k < r) (hk' : k' < r) (hne : k ≠ k') :
    Nat.Coprime (per r k) (per r k') := by
  wlog hlt : k < k' generalizing k k'
  · exact (this hk' hk (Ne.symm hne) (by omega)).symm
  set d := Nat.gcd (per r k) (per r k')
  have hd1 : d ∣ per r k := Nat.gcd_dvd_left _ _
  have hd2 : d ∣ per r k' := Nat.gcd_dvd_right _ _
  have hdiff : d ∣ k' - k := by
    have e : (k' + 1) * per r k - (k + 1) * per r k' = k' - k := by
      unfold per
      rw [Nat.mul_add, Nat.mul_add, mul_one, mul_one, ← mul_assoc, ← mul_assoc,
        mul_comm (k' + 1) (k + 1)]
      omega
    rw [← e]
    exact Nat.dvd_sub (dvd_mul_of_dvd_right hd1 _) (dvd_mul_of_dvd_right hd2 _)
  have hdpos : 0 < d := Nat.gcd_pos_of_pos_left _ (per_pos k)
  have hdle : d ≤ r + 1 := (Nat.le_of_dvd (by omega) hdiff).trans (by omega)
  have hdB : d ∣ perB r := by
    unfold perB
    exact dvd_mul_of_dvd_right (dvd_pow (Nat.dvd_factorial hdpos hdle) (by norm_num)) _
  have : d ∣ 1 := by
    have h3 : d ∣ (k + 1) * perB r := dvd_mul_of_dvd_right hdB _
    have := Nat.dvd_sub hd1 h3
    unfold per at this
    simpa using this
  exact Nat.eq_one_of_dvd_one this

theorem sumS_le : sumS r ≤ 1 + r * r * perB r := by
  unfold sumS
  have : ∑ k ∈ range r, (per r k - 1) ≤ ∑ _k ∈ range r, r * perB r := by
    refine Finset.sum_le_sum (fun k hk => ?_)
    rw [per_sub_one]
    simp at hk
    exact Nat.mul_le_mul_right _ (by omega)
  rw [Finset.sum_const, Finset.card_range, smul_eq_mul] at this
  nlinarith

theorem two_sumS_le (k k' : ℕ) : 2 * sumS r ≤ per r k * per r k' := by
  have h1 := sumS_le (r := r)
  have hB : 2 * (r + 1) * (r + 1) ≤ perB r := by
    unfold perB
    have := Nat.self_le_factorial (r + 1)
    nlinarith
  have hk : 1 + perB r ≤ per r k := by unfold per; nlinarith
  have hk' : 1 + perB r ≤ per r k' := by unfold per; nlinarith
  have := Nat.mul_le_mul hk hk'
  nlinarith

theorem one_le_sumS : 1 ≤ sumS r := by unfold sumS; omega

theorem gcomp_periodic (k : ℕ) : Periodic' (gcomp r k) (r * per r k) := by
  intro n
  simp only [gcomp, Nat.add_mod_right]

theorem dvd_perK {k : ℕ} (hk : k < r) : r * per r k ∣ perK r := by
  unfold perK
  exact Nat.mul_dvd_mul_left _ (Finset.dvd_prod_of_mem _ (by simpa using hk))

theorem fseq_eq_sum : fseq r = ∑ k ∈ range r, gcomp r k := by
  funext n; simp [fseq]

theorem fseq_periodic : Periodic' (fseq r) (perK r) := by
  intro n
  simp only [fseq]
  refine Finset.sum_congr rfl (fun k hk => ?_)
  obtain ⟨c, hc⟩ := dvd_perK (Finset.mem_range.mp hk)
  rw [hc]
  exact (gcomp_periodic k).mul c n

theorem gcomp_ne_zero {k n : ℕ} (hk : k < r) (h : gcomp r k n ≠ 0) : n % r = k := by
  unfold gcomp at h
  split_ifs at h with h'
  · rw [← Nat.mod_mul_right_mod n r (per r k), h', Nat.mod_eq_of_lt hk]
  · exact absurd rfl h

theorem fseq_eq (hr : 0 < r) (n : ℕ) : fseq r n = gcomp r (n % r) n := by
  unfold fseq
  rw [Finset.sum_eq_single (n % r)]
  · intro k hk' hk
    by_contra h
    exact hk (gcomp_ne_zero (Finset.mem_range.mp hk') h).symm
  · intro h
    exact absurd (Finset.mem_range.mpr (Nat.mod_lt n hr)) h

theorem fseq_binary (hr : 0 < r) (n : ℕ) : fseq r n = 0 ∨ fseq r n = 1 := by
  rw [fseq_eq hr]
  unfold gcomp
  split_ifs <;> simp

theorem fseq_zero (hr : 0 < r) : fseq r 0 = 1 := by
  rw [fseq_eq hr]
  simp [gcomp]

theorem perK_pos (hr : 0 < r) : 0 < perK r := by
  unfold perK
  exact Nat.mul_pos hr (Finset.prod_pos (fun k _ => per_pos k))

theorem X_pow_sub_one_mul_Vk (k : ℕ) : (X ^ r - 1) * Vk r k = X ^ (r * per r k) - 1 := by
  rw [Vk, mul_comm, geom_sum_mul, ← pow_mul]

theorem Vk_eq_expand (k : ℕ) : Vk r k = expand ℤ r (∑ a ∈ range (per r k), X ^ a) := by
  simp [Vk, map_sum, map_pow, expand_X]

theorem natDegree_geom (P : ℕ) (hP : 0 < P) :
    (∑ a ∈ range P, (X : ℤ[X]) ^ a).natDegree = P - 1 := by
  have h1 : (X - C (1 : ℤ)) * ∑ a ∈ range P, (X : ℤ[X]) ^ a = X ^ P - C 1 := by
    rw [map_one, mul_comm, geom_sum_mul]
  have h2 := congrArg natDegree h1
  rw [(monic_X_sub_C 1).natDegree_mul (monic_geom_sum_X hP.ne'), natDegree_X_sub_C,
    natDegree_X_pow_sub_C] at h2
  omega

theorem Vk_monic (hr : 0 < r) (k : ℕ) : (Vk r k).Monic := by
  rw [Vk_eq_expand]
  exact (monic_geom_sum_X (per_pos k).ne').expand hr

theorem natDegree_Vk (k : ℕ) : (Vk r k).natDegree = r * (per r k - 1) := by
  rw [Vk_eq_expand, natDegree_expand, natDegree_geom _ (per_pos k), mul_comm]

theorem Vp_monic (hr : 0 < r) : (Vp r).Monic :=
  monic_prod_of_monic _ _ (fun k _ => Vk_monic hr k)

theorem natDegree_Vp (hr : 0 < r) : (Vp r).natDegree = r * (sumS r - 1) := by
  rw [Vp, natDegree_prod_of_monic _ _ (fun k _ => Vk_monic hr k)]
  simp_rw [natDegree_Vk]
  rw [← Finset.mul_sum]
  unfold sumS
  congr 1
  omega

theorem eval_one_Vp : (Vp r).eval 1 = ∏ k ∈ range r, (per r k : ℤ) := by
  rw [Vp, eval_prod]
  refine Finset.prod_congr rfl (fun k _ => ?_)
  simp [Vk, eval_finsetSum]

theorem X_pow_sub_one_monic (hr : 0 < r) : ((X : ℤ[X]) ^ r - 1).Monic := by
  have := monic_X_pow_sub_C (1 : ℤ) hr.ne'
  rwa [map_one] at this

theorem Q0_monic (hr : 0 < r) : (Q0 r).Monic :=
  (X_pow_sub_one_monic hr).mul (Vp_monic hr)

theorem natDegree_Q0 (hr : 0 < r) : (Q0 r).natDegree = degR r := by
  rw [Q0, (X_pow_sub_one_monic hr).natDegree_mul (Vp_monic hr), natDegree_Vp hr]
  have := monic_X_pow_sub_C (1 : ℤ) hr.ne'
  rw [map_one] at this
  have h2 : ((X : ℤ[X]) ^ r - 1).natDegree = r := by
    have := natDegree_X_pow_sub_C (R := ℤ) (n := r) (r := 1)
    rwa [map_one] at this
  rw [h2, degR]
  have := one_le_sumS (r := r)
  rw [Nat.mul_sub, mul_one]
  have : r ≤ r * sumS r := Nat.le_mul_of_pos_right r (by omega)
  omega

theorem act_Q0_gcomp {k : ℕ} (hk : k < r) : act (Q0 r) (gcomp r k) = 0 := by
  have hQ : Q0 r = (X ^ (r * per r k) - 1) * ∏ j ∈ (range r).erase k, Vk r j := by
    rw [Q0, Vp, ← Finset.mul_prod_erase _ _ (Finset.mem_range.mpr hk), ← mul_assoc,
      X_pow_sub_one_mul_Vk]
  rw [hQ, act_mul_comm, act_X_pow_sub_one_eq_zero (gcomp_periodic k), map_zero]

theorem act_Q0_fseq : act (Q0 r) (fseq r) = 0 := by
  rw [fseq_eq_sum, map_sum]
  exact Finset.sum_eq_zero (fun k hk => act_Q0_gcomp (Finset.mem_range.mp hk))


/-- The `V`-trick: a `K`-periodic sequence killed by `Q_0` and vanishing on
`[0, degR - 1)` has period sum equal to its value at `degR - 1`. -/
theorem sum_period_of_impulse (hr : 0 < r) {v : ℕ → ℤ} (hper : Periodic' v (perK r))
    (hact : act (Q0 r) v = 0) (h0 : ∀ m < degR r - 1, v m = 0) :
    ∑ m ∈ range (perK r), v m = v (degR r - 1) := by
  set w := act (Vp r) v with hw
  have hwper : Periodic' w r := by
    intro n
    have := congrFun (show act (X ^ r - 1) w = 0 by rw [hw, ← act_mul]; exact hact) n
    rw [act_X_pow_sub_one] at this
    exact sub_eq_zero.mp this
  have h1 : ∑ m ∈ range (perK r), w m = (∏ k ∈ range r, (per r k : ℤ)) * ∑ m ∈ range (perK r), v m := by
    rw [hw, hper.sum_act, eval_one_Vp]
  have h2 : ∑ m ∈ range (perK r), w m = (∏ k ∈ range r, (per r k : ℤ)) * ∑ m ∈ range r, w m := by
    rw [perK, hwper.sum_mul]; push_cast; rfl
  have hprod : (∏ k ∈ range r, (per r k : ℤ)) ≠ 0 :=
    Finset.prod_ne_zero_iff.mpr (fun k _ => by exact_mod_cast (per_pos k).ne')
  have h3 : ∑ m ∈ range (perK r), v m = ∑ m ∈ range r, w m :=
    mul_left_cancel₀ hprod (h1.symm.trans h2)
  rw [h3]
  have hdV := natDegree_Vp hr
  have hdeg : degR r = (Vp r).natDegree + r := by
    rw [hdV, degR]
    have := one_le_sumS (r := r)
    rw [Nat.mul_sub, mul_one]
    have : r ≤ r * sumS r := Nat.le_mul_of_pos_right r (by omega)
    omega
  have hterm : ∀ m ∈ range r, ∀ i ∈ range ((Vp r).natDegree + 1),
      (Vp r).coeff i * v (m + i) =
        if i = (Vp r).natDegree then (if m = r - 1 then v (degR r - 1) else 0) else 0 := by
    intro m hm i hi
    simp only [Finset.mem_range] at hm hi
    by_cases hlt : m + i < degR r - 1
    · rw [h0 _ hlt, mul_zero]
      split_ifs with h1 h2 <;> first | rfl | omega
    · have hm' : m = r - 1 := by omega
      have hi' : i = (Vp r).natDegree := by omega
      rw [if_pos hm', if_pos hi', hi', (Vp_monic hr).coeff_natDegree, one_mul]
      congr 1; omega
  simp_rw [hw, act_apply]
  rw [Finset.sum_congr rfl (fun m hm => Finset.sum_congr rfl (hterm m hm))]
  simp only [Finset.sum_ite_eq', Finset.mem_range, Nat.lt_succ_self, ite_true]
  rw [if_pos (by omega)]

end Filter

/-! The fold lemma -/

section Fold

variable {r : ℕ}

theorem mod_add_sub_eq_zero_iff {q k : ℕ} (hq : q < r) (hk : k < r) :
    (q + (r - k)) % r = 0 ↔ q = k := by
  constructor
  · intro h
    by_contra hne
    rcases Nat.lt_or_gt_of_ne hne with hlt | hgt
    · rw [Nat.mod_eq_of_lt (by omega)] at h
      omega
    · rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)] at h
      omega
  · rintro rfl
    rw [show q + (r - q) = r by omega, Nat.mod_self]

theorem mod_shift_iff (hr : 0 < r) {k : ℕ} (hk : k < r) (x : ℕ) :
    (x + (r - k)) % r = 0 ↔ x % r = k := by
  rw [← Nat.mod_add_mod]
  exact mod_add_sub_eq_zero_iff (Nat.mod_lt x hr) hk

theorem sum_indicator_mod (P c : ℕ) (hP : 0 < P) :
    ∑ a ∈ range P, (if (c + a) % P = 0 then (1 : ℤ) else 0) = 1 := by
  have hper : Periodic' (fun a => if a % P = 0 then (1 : ℤ) else 0) P := by
    intro n; simp only [Nat.add_mod_right]
  have := hper.sum_shift c
  rw [show ∑ a ∈ range P, (if (c + a) % P = 0 then (1 : ℤ) else 0) =
      ∑ a ∈ range P, (if (a + c) % P = 0 then (1 : ℤ) else 0) from
    Finset.sum_congr rfl (fun a _ => by rw [Nat.add_comm]), this]
  rw [Finset.sum_eq_single 0]
  · simp
  · intro b hb hb0
    rw [Nat.mod_eq_of_lt (Finset.mem_range.mp hb), if_neg hb0]
  · intro h; exact absurd (Finset.mem_range.mpr hP) h

/-- Averaging a phase component over its `P_k` lifts. -/
theorem sum_gcomp_shift (hr : 0 < r) {k : ℕ} (hk : k < r) (m : ℕ) :
    ∑ a ∈ range (per r k), gcomp r k (m + r * a) = if m % r = k then 1 else 0 := by
  have hcomp : ∀ a, gcomp r k (m + r * a) =
      if m % r = k ∧ (m / r + a) % per r k = 0 then 1 else 0 := by
    intro a
    unfold gcomp
    have e : (m + r * a) % (r * per r k) = m % r + r * ((m / r + a) % per r k) := by
      rw [Nat.mod_mul, Nat.add_mul_mod_self_left, Nat.add_mul_div_left _ _ hr]
    rw [e]
    congr 1
    apply propext
    constructor
    · intro h
      have hlt := Nat.mod_lt m hr
      rcases Nat.eq_zero_or_pos ((m / r + a) % per r k) with h0 | h0
      · rw [h0] at h; exact ⟨by simpa using h, h0⟩
      · have : r ≤ r * ((m / r + a) % per r k) := Nat.le_mul_of_pos_right r h0
        omega
    · rintro ⟨h1, h2⟩
      rw [h1, h2]; simp
  simp_rw [hcomp]
  by_cases hm : m % r = k
  · simp only [hm, true_and, ite_true]
    exact sum_indicator_mod _ _ (per_pos k)
  · simp [hm]

/-- The fold lemma: an integer relation annihilating the filter annihilates each of its
phase components. -/
theorem fold_lemma (hr : 0 < r) {h : ℕ → ℤ} {L : ℕ}
    (hann : ∀ n, ∑ j ∈ range L, h j * fseq r (n + j) = 0) {k : ℕ} (hk : k < r) (n : ℕ) :
    ∑ j ∈ range L, h j * gcomp r k (n + j) = 0 := by
  set u : ℕ → ℕ → ℤ := fun k n => ∑ j ∈ range L, h j * gcomp r k (n + j) with hu
  have hsum : ∀ n, ∑ k ∈ range r, u k n = 0 := by
    intro n
    rw [← hann n]
    simp only [hu, fseq, Finset.mul_sum]
    exact Finset.sum_comm
  have hper : ∀ k, Periodic' (u k) (r * per r k) := by
    intro k n
    simp only [hu]
    refine Finset.sum_congr rfl (fun j _ => ?_)
    rw [show n + r * per r k + j = n + j + r * per r k by ring, gcomp_periodic]
  -- each component is periodic with the product of the other periods
  have hperO : ∀ k < r, Periodic' (u k) (r * ∏ j ∈ (range r).erase k, per r j) := by
    intro k hk n
    have e : ∀ m, u k m = -∑ k' ∈ (range r).erase k, u k' m := by
      intro m
      have := hsum m
      rw [← Finset.add_sum_erase _ _ (Finset.mem_range.mpr hk)] at this
      linarith
    rw [e, e]
    congr 1
    refine Finset.sum_congr rfl (fun k' hk' => ?_)
    obtain ⟨c, hc⟩ : r * per r k' ∣ r * ∏ j ∈ (range r).erase k, per r j :=
      Nat.mul_dvd_mul_left _ (Finset.dvd_prod_of_mem _ hk')
    rw [hc]
    exact (hper k').mul c n
  -- hence periodic with period `r`
  have hperR : ∀ k < r, Periodic' (u k) r := by
    intro k hk
    have := (hper k).gcd (hperO k hk)
    rwa [Nat.gcd_mul_left, (Nat.Coprime.prod_right (fun j hj => per_coprime hk
      (Finset.mem_range.mp (Finset.mem_of_mem_erase hj)) (Finset.ne_of_mem_erase hj).symm)),
      mul_one] at this
  -- averaging over the lifts
  set H : ℕ → ℕ → ℤ := fun n k => ∑ j ∈ range L, h j * (if (n + j) % r = k then 1 else 0)
    with hH
  have havg : ∀ k < r, ∀ n, (per r k : ℤ) * u k n = H n k := by
    intro k hk n
    have e1 : (per r k : ℤ) * u k n = ∑ a ∈ range (per r k), u k (n + r * a) := by
      rw [Finset.sum_congr rfl (fun a _ => (hperR k hk).mul a n), Finset.sum_const,
        Finset.card_range, nsmul_eq_mul]
    rw [e1]
    simp only [hu, hH]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl (fun j _ => ?_)
    rw [← Finset.mul_sum, ← sum_gcomp_shift hr hk (n + j)]
    congr 1
    refine Finset.sum_congr rfl (fun a _ => ?_)
    rw [show n + r * a + j = n + j + r * a by ring]
  -- the weighted relation
  set W : ℕ → ℤ := fun k => ∏ j ∈ (range r).erase k, (per r j : ℤ) with hW
  have hrel : ∀ n, ∑ k ∈ range r, W k * H n k = 0 := by
    intro n
    have : ∀ k ∈ range r, W k * H n k = (∏ j ∈ range r, (per r j : ℤ)) * u k n := by
      intro k hk
      rw [← havg k (Finset.mem_range.mp hk), ← mul_assoc, hW]
      congr 1
      rw [mul_comm]
      exact Finset.mul_prod_erase _ (fun j => (per r j : ℤ)) hk
    rw [Finset.sum_congr rfl this, ← Finset.mul_sum, hsum, mul_zero]
  have hshift : ∀ n, ∀ k < r, H n k = H (n + (r - k)) 0 := by
    intro n k hk
    simp only [hH]
    refine Finset.sum_congr rfl (fun j _ => ?_)
    rw [show n + (r - k) + j = n + j + (r - k) by ring]
    simp only [mod_shift_iff hr hk]
  -- descent at a prime of `P_0`
  obtain ⟨q0, hq0, hq0d⟩ := Nat.exists_prime_and_dvd (show per r 0 ≠ 1 by
    have := two_le_per (r := r) 0; omega)
  have h0mem : 0 ∈ range r := Finset.mem_range.mpr hr
  have hWk : ∀ k ∈ (range r).erase 0, (q0 : ℤ) ∣ W k := by
    intro k hk
    have h0k : 0 ∈ (range r).erase k :=
      Finset.mem_erase.mpr ⟨(Finset.ne_of_mem_erase hk).symm, h0mem⟩
    exact (Int.natCast_dvd_natCast.mpr hq0d).trans (Finset.dvd_prod_of_mem _ h0k)
  have hW0 : IsCoprime (q0 : ℤ) (W 0) := by
    have hc : Nat.Coprime (per r 0) (∏ j ∈ (range r).erase 0, per r j) :=
      Nat.Coprime.prod_right (fun j hj => per_coprime hr
        (Finset.mem_range.mp (Finset.mem_of_mem_erase hj)) (Finset.ne_of_mem_erase hj).symm)
    have hc' : Nat.Coprime q0 (∏ j ∈ (range r).erase 0, per r j) :=
      Nat.Coprime.coprime_dvd_left hq0d hc
    rw [hW]
    simp only
    rw [← Nat.cast_prod]
    exact Nat.isCoprime_iff_coprime.mpr hc'
  have hdesc : ∀ N : ℕ, ∀ n, (q0 : ℤ) ^ N ∣ H n 0 := by
    intro N
    induction N with
    | zero => intro n; simp
    | succ N ih =>
      intro n
      have e := hrel n
      rw [← Finset.add_sum_erase _ _ h0mem] at e
      have hdvd : (q0 : ℤ) ^ (N + 1) ∣ W 0 * H n 0 := by
        have : W 0 * H n 0 = -∑ k ∈ (range r).erase 0, W k * H n k := by linarith
        rw [this]
        refine dvd_neg.mpr (Finset.dvd_sum (fun k hk => ?_))
        rw [pow_succ, mul_comm ((q0 : ℤ) ^ N)]
        have hk' : k < r := Finset.mem_range.mp (Finset.mem_of_mem_erase hk)
        rw [hshift n k hk']
        exact mul_dvd_mul (hWk k hk) (ih _)
      exact (hW0.pow_left).dvd_of_dvd_mul_left hdvd
  have hH0 : ∀ n, H n 0 = 0 := by
    intro n
    apply Int.eq_zero_of_abs_lt_dvd (hdesc (H n 0).natAbs n)
    have h2 : 2 ≤ q0 := hq0.two_le
    have : (H n 0).natAbs < q0 ^ (H n 0).natAbs :=
      Nat.lt_pow_self (by omega)
    rw [Int.abs_eq_natAbs]
    exact_mod_cast this
  have := havg k hk n
  rw [hshift n k hk, hH0] at this
  have hp0 : (per r k : ℤ) ≠ 0 := by exact_mod_cast (per_pos k).ne'
  exact (mul_eq_zero.mp this).resolve_left hp0

end Fold

/-! The binary circulant `C`: column identity, cokernel, determinant -/

section Circulant

variable {p : ℕ} [hp : Fact p.Prime]

/-- The quadratic character of `ZMod p`, integer valued. -/
abbrev chi (p : ℕ) [Fact p.Prime] : MulChar (ZMod p) ℤ := quadraticChar (ZMod p)

/-- The first column `a_m = C_(m,0)` of the binary circulant `C = (F + L + I + 2Q)/2`. -/
def cc (a m : ZMod p) : ℤ :=
  if m = 0 then 1 else if m = a then 1 else if chi p m = 1 then 1 else 0

/-- The first column of the integer companion `Cbar = (F - L + I + 2Q)/2`. -/
def ccbar (a m : ZMod p) : ℤ :=
  if m = 0 then 1 else if m = a then 2 else if chi p m = 1 then 0 else 1

theorem chi_ne_zero_values {m : ZMod p} (hm : m ≠ 0) : chi p m = 1 ∨ chi p m = -1 :=
  quadraticChar_dichotomy hm

theorem two_cc {a : ZMod p} (ha : chi p a = -1) (m : ZMod p) :
    2 * cc a m = 1 + chi p m + (if m = 0 then 1 else 0) + (if m = a then 2 else 0) := by
  have ha0 : a ≠ 0 := by
    rintro rfl
    simp at ha
  unfold cc
  by_cases h0 : m = 0
  · subst h0
    simp [ha0.symm]
  · by_cases h1 : m = a
    · subst h1
      simp [h0, ha]
    · rcases chi_ne_zero_values h0 with h | h <;> simp [h0, h1, h]

theorem two_ccbar {a : ZMod p} (ha : chi p a = -1) (m : ZMod p) :
    2 * ccbar a m = 1 - chi p m + (if m = 0 then 1 else 0) + (if m = a then 2 else 0) := by
  have ha0 : a ≠ 0 := by
    rintro rfl
    simp at ha
  unfold ccbar
  by_cases h0 : m = 0
  · subst h0
    simp [ha0.symm]
  · by_cases h1 : m = a
    · subst h1
      simp [h0, ha]
    · rcases chi_ne_zero_values h0 with h | h <;> simp [h0, h1, h]

theorem ringChar_ne_two (hp2 : p ≠ 2) : ringChar (ZMod p) ≠ 2 := by
  rw [ZMod.ringChar_zmod_n]; exact hp2

theorem chi_neg_one (hp4 : p % 4 = 1) : chi p (-1) = 1 := by
  have hp2 : p ≠ 2 := by omega
  rw [chi, quadraticChar_neg_one (ringChar_ne_two hp2), ZMod.card]
  exact ZMod.χ₄_nat_one_mod_four hp4

theorem sum_chi (hp2 : p ≠ 2) : ∑ v : ZMod p, chi p v = 0 :=
  quadraticChar_sum_zero (ringChar_ne_two hp2)

theorem sum_chi_sub (hp2 : p ≠ 2) (d : ZMod p) : ∑ v : ZMod p, chi p (d - v) = 0 := by
  rw [← sum_chi hp2]
  exact Fintype.sum_equiv (Equiv.subLeft d) _ _ (fun v => rfl)

theorem chi_sq (v : ZMod p) : chi p v * chi p v = if v = 0 then 0 else 1 := by
  split_ifs with h
  · simp [h]
  · rw [← sq]; exact quadraticChar_sq_one h

/-- The character correlation `sum_v chi(v) chi(d - v)`. -/
theorem sum_chi_mul_chi_sub (hp4 : p % 4 = 1) (d : ZMod p) :
    ∑ v : ZMod p, chi p v * chi p (d - v) = if d = 0 then (p : ℤ) - 1 else -1 := by
  have hp2 : p ≠ 2 := by omega
  split_ifs with hd
  · subst hd
    have : ∀ v : ZMod p, chi p v * chi p (0 - v) = chi p v * chi p v := by
      intro v
      rw [zero_sub, show -v = (-1) * v by ring, map_mul, chi_neg_one hp4, one_mul]
    simp_rw [this, chi_sq]
    rw [Finset.sum_ite, Finset.sum_const_zero, zero_add, Finset.sum_const, nsmul_eq_mul, mul_one]
    have : (Finset.univ.filter (fun v : ZMod p => ¬ v = 0)).card = p - 1 := by
      rw [Finset.filter_ne' , Finset.card_erase_of_mem (Finset.mem_univ _), Finset.card_univ,
        ZMod.card]
    rw [this]
    have : 1 ≤ p := hp.out.one_lt.le
    push_cast [this]
    ring
  · have hJ : jacobiSum (chi p) (chi p)⁻¹ = -chi p (-1) :=
      jacobiSum_nontrivial_inv (quadraticChar_ne_one (ringChar_ne_two hp2))
    rw [(quadraticChar_isQuadratic (ZMod p)).inv, chi_neg_one hp4] at hJ
    rw [← hJ, jacobiSum]
    rw [← Fintype.sum_equiv (Equiv.mulLeft₀ d hd) (fun y => chi p (d * y) * chi p (d - d * y)) _
      (fun y => rfl)]
    apply Finset.sum_congr rfl
    intro y _
    rw [show d - d * y = d * (1 - y) by ring, map_mul, map_mul]
    have h2 : chi p d * chi p d = 1 := by rw [chi_sq, ite_eq_right_iff.mpr (fun h => absurd h hd)]
    calc chi p d * chi p y * (chi p d * chi p (1 - y))
        = (chi p d * chi p d) * (chi p y * chi p (1 - y)) := by ring
      _ = _ := by rw [h2, one_mul]


theorem ite_sub_eq (d v c : ZMod p) (x : ℤ) :
    (if d - v = c then x else 0) = if v = d - c then x else 0 := by
  congr 1
  apply propext
  constructor <;> intro h
  · rw [← h]; ring
  · rw [h]; ring

/-- The column identity `C Cbar = Q^2 + Q - (p-1)/4 I + (p+7)/4 F`, times four. -/
theorem four_col_identity {a : ZMod p} (ha : chi p a = -1) (hp4 : p % 4 = 1) (i j : ZMod p) :
    4 * ∑ u : ZMod p, cc a (i - u) * ccbar a (u - j) =
      (if i - j = 2 * a then 4 else 0) + (if i - j = a then 4 else 0) -
        (if i - j = 0 then (p : ℤ) - 1 else 0) + ((p : ℤ) + 7) := by
  have hp2 : p ≠ 2 := by omega
  set d := i - j with hd
  have hre : ∑ u : ZMod p, cc a (i - u) * ccbar a (u - j) =
      ∑ v : ZMod p, cc a v * ccbar a (d - v) := by
    refine (Fintype.sum_equiv (Equiv.subLeft i) _ _ (fun u => ?_))
    simp only [Equiv.subLeft_apply, hd]
    congr 2; ring
  rw [hre, Finset.mul_sum]
  have hterm : ∀ v : ZMod p, 4 * (cc a v * ccbar a (d - v)) =
      (1 + chi p v + (if v = 0 then 1 else 0) + (if v = a then 2 else 0)) *
        (1 - chi p (d - v) + (if v = d then 1 else 0) + (if v = d - a then 2 else 0)) := by
    intro v
    rw [show (4 : ℤ) * (cc a v * ccbar a (d - v)) = (2 * cc a v) * (2 * ccbar a (d - v)) by ring,
      two_cc ha, two_ccbar ha, ite_sub_eq, ite_sub_eq, sub_zero]
  simp_rw [hterm]
  simp only [add_mul, mul_add, mul_sub, one_mul, mul_one, Finset.sum_add_distrib,
    Finset.sum_sub_distrib, ite_mul, mul_ite, zero_mul, mul_zero, Finset.sum_ite_eq',
    Finset.mem_univ, ite_true, sum_chi hp2, sum_chi_sub hp2,
    sum_chi_mul_chi_sub hp4, Finset.sum_const, Finset.card_univ, ZMod.card, nsmul_eq_mul]
  have ha0 : a ≠ 0 := by
    rintro rfl
    simp at ha
  have h2a : (2 : ZMod p) * a ≠ 0 := by
    refine mul_ne_zero ?_ ha0
    intro h
    have : ((2 : ℕ) : ZMod p) = 0 := by exact_mod_cast h
    rw [ZMod.natCast_eq_zero_iff] at this
    have := Nat.le_of_dvd (by norm_num) this
    have := hp.out.two_le
    omega
  have haa : a ≠ 2 * a := by
    intro h
    apply ha0
    linear_combination -h
  have e1 : (d - a = 0) ↔ d = a := sub_eq_zero
  have e2 : (d - a = a) ↔ d = 2 * a := by
    constructor <;> intro h
    · linear_combination h
    · rw [h]; ring
  simp only [e1, e2, sub_zero]
  by_cases hd0 : d = 0
  · simp only [hd0, ite_true, ha0.symm, h2a.symm, ite_false]
    simp only [zero_sub, show -a = (-1) * a by ring, map_mul, chi_neg_one hp4, ha]
    ring
  · by_cases hda : d = a
    · subst hda
      simp [hd0, haa, ha]
      ring
    · by_cases hd2 : d = 2 * a
      · rw [hd2] at hd0 hda ⊢
        simp only [hd0, hda, ite_false, ite_true, show (2 : ZMod p) * a - a = a by ring, ha]
        ring
      · simp only [hd0, hda, hd2, ite_false]
        ring


/-- The binary circulant `C_(i,j) = a_(i-j)`. -/
def circ (a : ZMod p) : Matrix (ZMod p) (ZMod p) ℤ := fun i j => cc a (i - j)

/-- The integer column lattice `C Z^p`. -/
abbrev colLattice (a : ZMod p) : Submodule ℤ (ZMod p → ℤ) :=
  LinearMap.range (circ a).mulVecLin

theorem col_relation {a : ZMod p} (ha : chi p a = -1) (hp4 : p % 4 = 1) (κ μ : ℤ)
    (hκ : 4 * κ = p - 1) (hμ : 4 * μ = p + 7) (j : ZMod p) :
    Pi.single (j + 2 * a) 1 + Pi.single (j + a) 1 - κ • Pi.single j 1 + μ • (1 : ZMod p → ℤ) ∈
      colLattice a := by
  refine ⟨fun u => ccbar a (u - j), ?_⟩
  funext i
  simp only [Matrix.mulVecLin_apply, Matrix.mulVec, dotProduct, circ]
  have h4 := four_col_identity ha hp4 i j
  have e1 : (i - j = 2 * a) ↔ i = j + 2 * a := by
    constructor <;> intro h
    · rw [← h]; ring
    · rw [h]; ring
  have e2 : (i - j = a) ↔ i = j + a := by
    constructor <;> intro h
    · rw [← h]; ring
    · rw [h]; ring
  have e3 : (i - j = 0) ↔ i = j := sub_eq_zero
  simp only [e1, e2, e3] at h4
  simp only [Pi.add_apply, Pi.sub_apply, Pi.smul_apply, Pi.single_apply, Pi.one_apply,
    smul_eq_mul, mul_ite, mul_one, mul_zero]
  apply Int.eq_of_mul_eq_mul_left (show (4 : ℤ) ≠ 0 by norm_num)
  rw [h4]
  split_ifs <;> omega

theorem circ_mulVec_shift (a : ZMod p) (v : ZMod p → ℤ) (c : ZMod p) :
    (circ a).mulVec (fun u => v (u + c)) = fun i => (circ a).mulVec v (i + c) := by
  funext i
  simp only [Matrix.mulVec, dotProduct, circ]
  exact Fintype.sum_equiv (Equiv.addRight c) _ _ (fun u => by
    simp only [Equiv.coe_addRight]
    congr 2; ring)

theorem single_mem_of_single_mem {a : ZMod p} {s : ℤ} {y : ZMod p}
    (h : s • Pi.single y (1 : ℤ) ∈ colLattice a) (j : ZMod p) :
    s • Pi.single j (1 : ℤ) ∈ colLattice a := by
  obtain ⟨v, hv⟩ := h
  refine ⟨fun u => v (u + (y - j)), ?_⟩
  rw [Matrix.mulVecLin_apply, circ_mulVec_shift]
  rw [Matrix.mulVecLin_apply] at hv
  funext i
  rw [hv]
  simp only [Pi.smul_apply, Pi.single_apply, smul_eq_mul]
  congr 1
  have : (i + (y - j) = y) ↔ i = j := by
    constructor <;> intro h
    · linear_combination h
    · rw [h]; ring
  simp only [this]

theorem smul_mem_of_single_mem {a : ZMod p} {s : ℤ} {y : ZMod p}
    (h : s • Pi.single y (1 : ℤ) ∈ colLattice a) (x : ZMod p → ℤ) :
    s • x ∈ colLattice a := by
  have hx : x = ∑ j, x j • Pi.single j (1 : ℤ) := by
    funext i
    simp [Pi.single_apply]
  rw [hx, Finset.smul_sum]
  refine Submodule.sum_mem _ (fun j _ => ?_)
  rw [smul_comm]
  exact Submodule.smul_mem _ _ (single_mem_of_single_mem h j)

/-- The cokernel `Z^p / C Z^p` is generated by `[e_0]`, `[e_a]` and the class of the
all-one vector. -/
theorem quotient_generated {a : ZMod p} (ha : chi p a = -1) (hp4 : p % 4 = 1)
    (g : (ZMod p → ℤ) ⧸ colLattice a) :
    g ∈ Submodule.span ℤ {Submodule.Quotient.mk (Pi.single 0 (1 : ℤ)),
      Submodule.Quotient.mk (Pi.single a (1 : ℤ)), Submodule.Quotient.mk (1 : ZMod p → ℤ)} := by
  set S := Submodule.span ℤ {Submodule.Quotient.mk (p := colLattice a) (Pi.single 0 (1 : ℤ)),
      Submodule.Quotient.mk (Pi.single a (1 : ℤ)), Submodule.Quotient.mk (1 : ZMod p → ℤ)}
  have ha0 : a ≠ 0 := by
    rintro rfl
    simp at ha
  obtain ⟨κ, hκ⟩ : ∃ κ : ℤ, 4 * κ = p - 1 := ⟨(p - 1 : ℕ) / 4, by
    have : 4 ∣ p - 1 := by omega
    have h1 : 1 ≤ p := hp.out.one_lt.le
    rw [← Int.natCast_dvd_natCast] at this
    push_cast [h1] at this ⊢
    exact Int.mul_ediv_cancel' this⟩
  obtain ⟨μ, hμ⟩ : ∃ μ : ℤ, 4 * μ = p + 7 := ⟨(p + 7 : ℕ) / 4, by
    have : 4 ∣ p + 7 := by omega
    rw [← Int.natCast_dvd_natCast] at this
    push_cast at this ⊢
    exact Int.mul_ediv_cancel' this⟩
  have hF : Submodule.Quotient.mk (p := colLattice a) (1 : ZMod p → ℤ) ∈ S :=
    Submodule.subset_span (by simp)
  have hrel : ∀ j : ZMod p, Submodule.Quotient.mk (p := colLattice a) (Pi.single (j + 2 * a) 1) =
      κ • Submodule.Quotient.mk (Pi.single j 1) - Submodule.Quotient.mk (Pi.single (j + a) 1) -
        μ • Submodule.Quotient.mk (1 : ZMod p → ℤ) := by
    intro j
    have := (Submodule.Quotient.mk_eq_zero (colLattice a)).mpr (col_relation ha hp4 κ μ hκ hμ j)
    simp only [Submodule.Quotient.mk_add, Submodule.Quotient.mk_sub,
      Submodule.Quotient.mk_smul] at this
    rw [← sub_eq_zero]
    convert this using 1
    abel
  have hstep : ∀ n : ℕ, Submodule.Quotient.mk (p := colLattice a) (Pi.single ((n : ZMod p) * a) 1) ∈ S ∧
      Submodule.Quotient.mk (p := colLattice a) (Pi.single (((n : ZMod p) + 1) * a) 1) ∈ S := by
    intro n
    induction n with
    | zero =>
      constructor
      · simp only [Nat.cast_zero, zero_mul]
        exact Submodule.subset_span (by simp)
      · simp only [Nat.cast_zero, zero_add, one_mul]
        exact Submodule.subset_span (by simp)
    | succ n ih =>
      refine ⟨by simpa using ih.2, ?_⟩
      have := hrel ((n : ZMod p) * a)
      rw [show (n : ZMod p) * a + 2 * a = (((n + 1 : ℕ) : ZMod p) + 1) * a by push_cast; ring,
        show (n : ZMod p) * a + a = ((n : ZMod p) + 1) * a by ring] at this
      rw [this]
      exact S.sub_mem (S.sub_mem (S.smul_mem _ ih.1) ih.2) (S.smul_mem _ hF)
  have hall : ∀ j : ZMod p, Submodule.Quotient.mk (p := colLattice a) (Pi.single j 1) ∈ S := by
    intro j
    have := (hstep (j * a⁻¹).val).1
    rwa [ZMod.natCast_zmod_val, mul_assoc, inv_mul_cancel₀ ha0, mul_one] at this
  obtain ⟨x, rfl⟩ := Submodule.Quotient.mk_surjective (colLattice a) g
  have hx : x = ∑ j, x j • Pi.single j (1 : ℤ) := by
    funext i
    simp [Pi.single_apply]
  rw [hx]
  show (colLattice a).mkQ _ ∈ S
  rw [map_sum]
  exact S.sum_mem (fun j _ => by
    rw [map_smul, Submodule.mkQ_apply]
    exact S.smul_mem _ (hall j))


theorem circ_injective {a : ZMod p} (hdet : (circ a).det ≠ 0) :
    Function.Injective (circ a).mulVecLin := by
  rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
  intro v hv
  exact Matrix.eq_zero_of_mulVec_eq_zero hdet hv

theorem card_quotient {a : ZMod p} (hdet : (circ a).det ≠ 0) :
    Nat.card ((ZMod p → ℤ) ⧸ colLattice a) = (circ a).det.natAbs := by
  rw [← Submodule.natAbs_det_equiv (colLattice a) (LinearEquiv.ofInjective _ (circ_injective hdet))]
  congr 1
  rw [← LinearMap.det_toLin', Matrix.toLin'_apply']
  congr 1

/-- A cokernel generated by three classes, each killed by `s`, has at most `|s|^3`
elements; hence `|det C| <= |s|^3`. -/
theorem natAbs_det_le {a : ZMod p} (ha : chi p a = -1) (hp4 : p % 4 = 1)
    (hdet : (circ a).det ≠ 0) {s : ℤ} (hs : s ≠ 0) {y : ZMod p}
    (h : s • Pi.single y (1 : ℤ) ∈ colLattice a) :
    (circ a).det.natAbs ≤ s.natAbs ^ 3 := by
  set n := s.natAbs with hn
  have hn0 : 0 < n := Int.natAbs_pos.mpr hs
  have hkill : ∀ g : (ZMod p → ℤ) ⧸ colLattice a, (n : ℤ) • g = 0 := by
    intro g
    obtain ⟨x, rfl⟩ := Submodule.Quotient.mk_surjective (colLattice a) g
    rw [← Submodule.Quotient.mk_smul, Submodule.Quotient.mk_eq_zero]
    rcases Int.natAbs_eq s with hs' | hs'
    · rw [← hn] at hs'
      rw [← hs']
      exact smul_mem_of_single_mem h x
    · rw [← hn] at hs'
      have : (n : ℤ) = -s := by omega
      rw [this, neg_smul]
      exact (colLattice a).neg_mem (smul_mem_of_single_mem h x)
  have hred : ∀ (A : ℤ) (g : (ZMod p → ℤ) ⧸ colLattice a),
      A • g = (((A % (n : ℤ)).toNat : ℕ) : ℤ) • g := by
    intro A g
    rw [Int.toNat_of_nonneg (Int.emod_nonneg A (by exact_mod_cast hn0.ne'))]
    conv_lhs => rw [← Int.mul_ediv_add_emod A n]
    rw [add_smul, mul_comm, mul_smul, hkill, smul_zero, zero_add]
  have hlt : ∀ A : ℤ, ((A % (n : ℤ)).toNat) < n := by
    intro A
    have h1 := Int.emod_lt_of_pos A (show (0 : ℤ) < n by exact_mod_cast hn0)
    have h2 := Int.emod_nonneg A (show (n : ℤ) ≠ 0 by exact_mod_cast hn0.ne')
    omega
  let φ : Fin n × Fin n × Fin n → (ZMod p → ℤ) ⧸ colLattice a := fun t =>
    ((t.1 : ℕ) : ℤ) • Submodule.Quotient.mk (Pi.single 0 (1 : ℤ)) +
      ((t.2.1 : ℕ) : ℤ) • Submodule.Quotient.mk (Pi.single a (1 : ℤ)) +
      ((t.2.2 : ℕ) : ℤ) • Submodule.Quotient.mk (1 : ZMod p → ℤ)
  have hsurj : Function.Surjective φ := by
    intro g
    have hg := quotient_generated ha hp4 g
    obtain ⟨A, w, hw, rfl⟩ := Submodule.mem_span_insert.mp hg
    obtain ⟨B, C, rfl⟩ := Submodule.mem_span_pair.mp hw
    refine ⟨(⟨_, hlt A⟩, ⟨_, hlt B⟩, ⟨_, hlt C⟩), ?_⟩
    simp only [φ]
    rw [← hred, ← hred, ← hred, add_assoc]
  have := Nat.card_le_card_of_surjective φ hsurj
  rw [card_quotient hdet] at this
  simpa [Nat.card_prod, pow_succ, mul_assoc] using this


section Spectrum

variable [NeZero p]

/-- The standard additive character `j ↦ exp(2πij/p)`. -/
noncomputable abbrev psi (p : ℕ) [NeZero p] : AddChar (ZMod p) ℂ := ZMod.stdAddChar

/-- The discrete Fourier matrix `V_(j,m) = psi(j m)`. -/
noncomputable def fourierMat (p : ℕ) [NeZero p] : Matrix (ZMod p) (ZMod p) ℂ :=
  fun j m => psi p (j * m)

/-- The eigenvalue `lambda_m = sum_u a_u psi(-m u)` of the circulant. -/
noncomputable def lam (a m : ZMod p) : ℂ := ∑ u : ZMod p, (cc a u : ℂ) * psi p (-m * u)

theorem circ_mul_fourier (a : ZMod p) :
    (circ a).map (Int.cast : ℤ → ℂ) * fourierMat p =
      fourierMat p * Matrix.diagonal (lam a) := by
  ext i m
  simp only [Matrix.mul_apply, Matrix.map_apply, circ, fourierMat, Matrix.diagonal_apply,
    mul_ite, mul_zero, Finset.sum_ite_eq', Finset.mem_univ, ite_true, lam, Finset.mul_sum]
  refine Fintype.sum_equiv (Equiv.subLeft i) _ _ (fun j => ?_)
  simp only [Equiv.subLeft_apply]
  rw [show j * m = i * m + (-m * (i - j)) by ring, AddChar.map_add_eq_mul]
  ring

theorem fourier_mul_conj :
    fourierMat p * Matrix.of (fun m k => psi p (-(m * k))) = (p : ℂ) • (1 : Matrix (ZMod p) (ZMod p) ℂ) := by
  ext j k
  simp only [Matrix.mul_apply, fourierMat, Matrix.of_apply, Matrix.smul_apply, Matrix.one_apply,
    smul_eq_mul, mul_ite, mul_one, mul_zero]
  have : ∀ m : ZMod p, psi p (j * m) * psi p (-(m * k)) = psi p (m * (j - k)) := by
    intro m
    rw [← AddChar.map_add_eq_mul]
    congr 1; ring
  simp_rw [this]
  rw [AddChar.sum_mulShift _ (ZMod.isPrimitive_stdAddChar p)]
  simp only [sub_eq_zero, ZMod.card]
  split_ifs <;> simp

theorem det_fourier_ne_zero : (fourierMat p).det ≠ 0 := by
  intro h
  have := congrArg Matrix.det (fourier_mul_conj (p := p))
  rw [Matrix.det_mul, h, zero_mul, Matrix.det_smul, Matrix.det_one, mul_one] at this
  have hp0 : (p : ℂ) ≠ 0 := by exact_mod_cast (NeZero.ne p)
  exact pow_ne_zero _ hp0 this.symm

theorem det_circ_eq_prod (a : ZMod p) :
    ((circ a).det : ℂ) = ∏ m : ZMod p, lam a m := by
  have h := congrArg Matrix.det (circ_mul_fourier (p := p) a)
  rw [Matrix.det_mul, Matrix.det_mul, Matrix.det_diagonal, mul_comm] at h
  have := mul_left_cancel₀ (det_fourier_ne_zero (p := p)) h
  rw [← this]
  exact RingHom.map_det (Int.castRingHom ℂ) (circ a)


theorem two_sum_cc {a : ZMod p} (ha : chi p a = -1) (hp2 : p ≠ 2) :
    2 * ∑ u : ZMod p, cc a u = p + 3 := by
  rw [Finset.mul_sum]
  simp_rw [two_cc ha]
  simp only [Finset.sum_add_distrib, sum_chi hp2, Finset.sum_ite_eq', Finset.mem_univ, ite_true,
    Finset.sum_const, Finset.card_univ, ZMod.card, nsmul_eq_mul, mul_one]
  ring

/-- The complexified quadratic character. -/
noncomputable abbrev chiC (p : ℕ) [Fact p.Prime] : MulChar (ZMod p) ℂ :=
  (chi p).ringHomComp (Int.castRingHom ℂ)

theorem norm_gaussSum (hp4 : p % 4 = 1) :
    ‖gaussSum (chiC p) (psi p)‖ = Real.sqrt p := by
  have hp2 : p ≠ 2 := by omega
  obtain ⟨b, hb⟩ := quadraticChar_exists_neg_one (ringChar_ne_two hp2)
  have hne : chiC p ≠ 1 := by
    intro h
    have hb0 : b ≠ 0 := by
      rintro rfl
      simp at hb
    have := congrArg (fun χ : MulChar (ZMod p) ℂ => χ b) h
    simp only [MulChar.ringHomComp_apply, MulChar.one_apply (isUnit_iff_ne_zero.mpr hb0)] at this
    rw [show quadraticChar (ZMod p) b = chi p b from rfl, hb] at this
    norm_num at this
  have hq : (chiC p).IsQuadratic := (quadraticChar_isQuadratic (ZMod p)).comp _
  have hsq := gaussSum_sq hne hq (ZMod.isPrimitive_stdAddChar p)
  rw [MulChar.ringHomComp_apply, chi_neg_one hp4, ZMod.card] at hsq
  simp only [eq_intCast, Int.cast_one, one_mul] at hsq
  have hn : ‖gaussSum (chiC p) (psi p)‖ ^ 2 = p := by
    rw [← norm_pow, hsq, Complex.norm_natCast]
  rw [← hn, Real.sqrt_sq (norm_nonneg _)]

theorem lam_zero {a : ZMod p} (ha : chi p a = -1) (hp2 : p ≠ 2) :
    2 * lam a 0 = (p : ℂ) + 3 := by
  have h := two_sum_cc ha hp2
  simp only [lam, neg_zero, zero_mul, AddChar.map_zero_eq_one, mul_one]
  exact_mod_cast h

theorem two_lam {a : ZMod p} (ha : chi p a = -1) {m : ZMod p} (hm : m ≠ 0) :
    2 * lam a m = gaussSum (chiC p) ((psi p).mulShift (-m)) + 1 + 2 * psi p (-m * a) := by
  have hsum : ∑ u : ZMod p, psi p (-m * u) = 0 := by
    have := AddChar.sum_mulShift (-m) (ZMod.isPrimitive_stdAddChar p)
    rw [if_neg (neg_ne_zero.mpr hm), Nat.cast_zero] at this
    rw [← this]
    exact Finset.sum_congr rfl (fun u _ => by rw [mul_comm])
  have hcast : ∀ u : ZMod p, (2 : ℂ) * (cc a u : ℂ) =
      1 + (chi p u : ℂ) + (if u = 0 then 1 else 0) + (if u = a then 2 else 0) := by
    intro u
    have := two_cc ha u
    have h' : ((2 * cc a u : ℤ) : ℂ) = ((1 + chi p u + (if u = 0 then 1 else 0) +
        (if u = a then 2 else 0) : ℤ) : ℂ) := by rw [this]
    push_cast at h'
    rw [h']
  simp only [lam, Finset.mul_sum, ← mul_assoc, hcast, add_mul, Finset.sum_add_distrib, one_mul,
    hsum, ite_mul, zero_mul, Finset.sum_ite_eq', Finset.mem_univ, ite_true, mul_zero,
    AddChar.map_zero_eq_one, gaussSum, AddChar.mulShift_apply, MulChar.ringHomComp_apply,
    eq_intCast, zero_add]

theorem norm_lam_ge {a : ZMod p} (ha : chi p a = -1) (hp4 : p % 4 = 1) {m : ZMod p}
    (hm : m ≠ 0) : (Real.sqrt p - 3) / 2 ≤ ‖lam a m‖ := by
  have hp2 : p ≠ 2 := by omega
  have h2 := two_lam ha hm
  have hu : IsUnit (-m) := isUnit_iff_ne_zero.mpr (neg_ne_zero.mpr hm)
  have hg := gaussSum_mulShift (chiC p) (psi p) hu.unit
  have hchi : ‖chiC p (-m)‖ = 1 := by
    rw [MulChar.ringHomComp_apply]
    rcases chi_ne_zero_values (neg_ne_zero.mpr hm) with h | h <;> simp [h]
  have hG : ‖gaussSum (chiC p) ((psi p).mulShift (-m))‖ = Real.sqrt p := by
    rw [← norm_gaussSum hp4, ← hg, norm_mul, IsUnit.unit_spec, hchi, one_mul]
  have hψ : ‖psi p (-m * a)‖ = 1 := AddChar.norm_apply _ _
  have htri : ‖gaussSum (chiC p) ((psi p).mulShift (-m))‖ ≤
      ‖2 * lam a m‖ + 1 + 2 := by
    have : gaussSum (chiC p) ((psi p).mulShift (-m)) =
        2 * lam a m - 1 - 2 * psi p (-m * a) := by rw [h2]; ring
    rw [this]
    calc ‖2 * lam a m - 1 - 2 * psi p (-m * a)‖
        ≤ ‖2 * lam a m - 1‖ + ‖2 * psi p (-m * a)‖ := norm_sub_le _ _
      _ ≤ ‖2 * lam a m‖ + ‖(1 : ℂ)‖ + ‖2 * psi p (-m * a)‖ := by
          gcongr; exact norm_sub_le _ _
      _ = ‖2 * lam a m‖ + 1 + 2 := by
          rw [norm_mul (2 : ℂ) (psi p (-m * a)), hψ, norm_one]; norm_num
  rw [hG, norm_mul] at htri
  norm_num at htri
  linarith

/-- `|det C| >= ((sqrt p - 3)/2)^(p-1)` (inequality (A), with `k >= 1`). -/
theorem abs_det_circ_ge {a : ZMod p} (ha : chi p a = -1) (hp4 : p % 4 = 1) (hp9 : 9 ≤ p) :
    ((Real.sqrt p - 3) / 2) ^ (p - 1) ≤ |((circ a).det : ℝ)| := by
  have hp2 : p ≠ 2 := by omega
  have hα : 0 ≤ (Real.sqrt p - 3) / 2 := by
    have : (3 : ℝ) ≤ Real.sqrt p := by
      rw [show (3 : ℝ) = Real.sqrt 9 by
        rw [show (9 : ℝ) = 3 ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]]
      exact Real.sqrt_le_sqrt (by exact_mod_cast hp9)
    linarith
  have habs : |((circ a).det : ℝ)| = ‖((circ a).det : ℂ)‖ := by
    rw [← Complex.norm_intCast]
  rw [habs, det_circ_eq_prod, norm_prod, ← Finset.mul_prod_erase _ _ (Finset.mem_univ 0)]
  have h0 : 1 ≤ ‖lam a 0‖ := by
    have := lam_zero ha hp2
    have h' : lam a 0 = ((p : ℝ) + 3) / 2 := by
      rw [show lam a 0 = (2 * lam a 0) / 2 by ring, this]; push_cast; ring
    rw [h', show (((p : ℝ) + 3) / 2 : ℂ) = ((((p : ℝ) + 3) / 2 : ℝ) : ℂ) by push_cast; ring,
      Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg (by positivity)]
    have : (9 : ℝ) ≤ p := by exact_mod_cast hp9
    linarith
  have hrest : ((Real.sqrt p - 3) / 2) ^ (p - 1) ≤
      ∏ m ∈ Finset.univ.erase (0 : ZMod p), ‖lam a m‖ := by
    have hcard : (Finset.univ.erase (0 : ZMod p)).card = p - 1 := by
      rw [Finset.card_erase_of_mem (Finset.mem_univ _), Finset.card_univ, ZMod.card]
    rw [← hcard, ← Finset.prod_const]
    exact Finset.prod_le_prod₀ (fun _ _ => hα) (fun m hm =>
      norm_lam_ge ha hp4 (Finset.ne_of_mem_erase hm))
  calc ((Real.sqrt p - 3) / 2) ^ (p - 1) = 1 * ((Real.sqrt p - 3) / 2) ^ (p - 1) := by ring
    _ ≤ ‖lam a 0‖ * ∏ m ∈ Finset.univ.erase (0 : ZMod p), ‖lam a m‖ :=
        mul_le_mul h0 hrest (by positivity) (norm_nonneg _)

end Spectrum

end Circulant

/-! The word `e_n = f_n a_(n mod p)`: residuals, separation, divisibility -/

section Word

variable {r p : ℕ} [Fact p.Prime]

/-- The binary word `e_n = f_n a_(n mod p)`. -/
def eword (r : ℕ) (a : ZMod p) (n : ℕ) : ℤ := fseq r n * cc a (n : ZMod p)

/-- The residual `R_n = sum_(j<L) c_j e_(n+j)`. -/
def resid (r : ℕ) (a : ZMod p) (c : ℕ → ℤ) (L n : ℕ) : ℤ :=
  ∑ j ∈ range L, c j * eword r a (n + j)

theorem cc_binary (a m : ZMod p) : cc a m = 0 ∨ cc a m = 1 := by
  unfold cc; split_ifs <;> simp

theorem eword_binary (hr : 0 < r) (a : ZMod p) (n : ℕ) :
    eword r a n = 0 ∨ eword r a n = 1 := by
  unfold eword
  rcases fseq_binary hr n with h | h <;> rcases cc_binary a (n : ZMod p) with h' | h' <;>
    simp [h, h']

omit [Fact p.Prime] in
theorem fseq_add_mul (hpK : p % perK r = 1) (n m : ℕ) :
    fseq r (n + p * m) = fseq r (n + m) := by
  have hp : p = perK r * (p / perK r) + 1 := by
    have := Nat.div_add_mod p (perK r); omega
  rw [hp, Nat.add_mul, one_mul, ← Nat.add_assoc, Nat.add_right_comm, mul_assoc]
  exact fseq_periodic.mul _ _

theorem act_comb (q : ℤ[X]) (u : ℕ → ℤ) (s : Finset ℕ) (γ : ℕ → ℤ) (σ' : ℕ → ℕ) (n : ℕ) :
    act q (fun m => ∑ j ∈ s, γ j * u (m + σ' j)) n = ∑ j ∈ s, γ j * act q u (n + σ' j) := by
  simp only [act_apply, Finset.mul_sum]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl (fun j _ => Finset.sum_congr rfl (fun i _ => ?_))
  rw [show n + i + σ' j = n + σ' j + i by ring]
  ring

/-- The residue-class sequences `m ↦ R_(y + p m)` are combinations of shifts of the filter. -/
theorem resid_class (hpK : p % perK r = 1) (a : ZMod p) (c : ℕ → ℤ) (L y m : ℕ) :
    resid r a c L (y + p * m) =
      ∑ j ∈ range L, (c j * cc a ((y + j : ℕ) : ZMod p)) * fseq r (m + (y + j)) := by
  unfold resid eword
  refine Finset.sum_congr rfl (fun j _ => ?_)
  have h1 : y + p * m + j = (y + j) + p * m := by ring
  rw [h1, fseq_add_mul hpK]
  have h2 : (((y + j) + p * m : ℕ) : ZMod p) = ((y + j : ℕ) : ZMod p) := by
    push_cast; rw [ZMod.natCast_self]; ring
  rw [h2, show y + j + m = m + (y + j) by ring]
  ring

theorem act_Q0_resid_class (hpK : p % perK r = 1) (a : ZMod p) (c : ℕ → ℤ) (L y : ℕ) :
    act (Q0 r) (fun m => resid r a c L (y + p * m)) = 0 := by
  funext n
  have : (fun m => resid r a c L (y + p * m)) =
      fun m => ∑ j ∈ range L, (c j * cc a ((y + j : ℕ) : ZMod p)) * fseq r (m + (y + j)) := by
    funext m; exact resid_class hpK a c L y m
  rw [this, act_comb (Q0 r) (fseq r) (range L) (fun j => c j * cc a ((y + j : ℕ) : ZMod p))
    (fun j => y + j) n, act_Q0_fseq]
  simp


/-- The class sequences vanish once they vanish on `degR` initial terms. -/
theorem resid_class_zero (hr : 0 < r) (hpK : p % perK r = 1) (a : ZMod p) (c : ℕ → ℤ)
    (L y : ℕ) (h0 : ∀ m < degR r, resid r a c L (y + p * m) = 0) (m : ℕ) :
    resid r a c L (y + p * m) = 0 := by
  have := eq_zero_of_act_monic (Q0_monic hr) (act_Q0_resid_class hpK a c L y)
    (by rw [natDegree_Q0 hr]; exact h0)
  exact this m

/-- A residual vanishing on `[0, degR p)` vanishes everywhere. -/
theorem resid_global_zero (hr : 0 < r) (hpK : p % perK r = 1) (a : ZMod p) (c : ℕ → ℤ) (L : ℕ)
    (h0 : ∀ n < degR r * p, resid r a c L n = 0) (n : ℕ) : resid r a c L n = 0 := by
  have hp0 : 0 < p := (Fact.out : p.Prime).pos
  rw [← Nat.mod_add_div n p]
  refine resid_class_zero hr hpK a c L (n % p) (fun m hm => h0 _ ?_) (n / p)
  have := Nat.mod_lt n hp0
  have : p * m + p ≤ degR r * p := by
    rw [mul_comm]; nlinarith
  omega

/-- The period sum of a class sequence. -/
theorem sum_resid_class (hpK : p % perK r = 1) (a : ZMod p) (c : ℕ → ℤ) (L y : ℕ) :
    ∑ m ∈ range (perK r), resid r a c L (y + p * m) =
      (∑ m ∈ range (perK r), fseq r m) * ∑ j ∈ range L, c j * cc a ((y + j : ℕ) : ZMod p) := by
  simp_rw [resid_class hpK a c L y]
  rw [Finset.sum_comm, Finset.mul_sum]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  rw [← Finset.mul_sum, fseq_periodic.sum_shift, mul_comm]


theorem resid_class_periodic (hpK : p % perK r = 1) (a : ZMod p) (c : ℕ → ℤ) (L y : ℕ) :
    Periodic' (fun m => resid r a c L (y + p * m)) (perK r) := by
  intro m
  simp only [resid_class hpK a c L y]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  rw [show m + perK r + (y + j) = m + (y + j) + perK r by ring, fseq_periodic]

theorem perK_cast_ne_zero (hr : 0 < r) (hpK : p % perK r = 1) : ((perK r : ℕ) : ZMod p) ≠ 0 := by
  intro h
  rw [ZMod.natCast_eq_zero_iff] at h
  have hK := perK_pos hr (r := r)
  have hp2 := (Fact.out : p.Prime).two_le
  obtain ⟨t, ht⟩ := h
  rcases Nat.eq_zero_or_pos t with rfl | ht0
  · omega
  · have hle : p ≤ perK r := by rw [ht]; exact Nat.le_mul_of_pos_right p ht0
    rcases Nat.lt_or_ge p (perK r) with hlt | hge
    · rw [Nat.mod_eq_of_lt hlt] at hpK; omega
    · have : p = perK r := le_antisymm hle hge
      rw [this, Nat.mod_self] at hpK; omega

/-- Decomposition of the residual over residue classes modulo `p`. -/
theorem resid_decomp (a : ZMod p) (c : ℕ → ℤ) (L n : ℕ) :
    resid r a c L n = ∑ ρ : ZMod p, cc a ((n : ZMod p) + ρ) *
      ∑ j ∈ range L, (if ((j : ℕ) : ZMod p) = ρ then c j else 0) * fseq r (n + j) := by
  unfold resid eword
  simp only [Finset.mul_sum]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  simp only [ite_mul, zero_mul, mul_ite, mul_zero, Finset.sum_ite_eq, Finset.mem_univ, ite_true]
  push_cast
  ring

/-- The separation lemma: a global relation of the word splits into relations of the filter,
one for each residue class modulo `p`. -/
theorem separation (hr : 0 < r) (hpK : p % perK r = 1) {a : ZMod p} (hdet : (circ a).det ≠ 0)
    {c : ℕ → ℤ} {L : ℕ} (hz : ∀ n, resid r a c L n = 0) (ρ : ZMod p) (n0 : ℕ) :
    ∑ j ∈ range L, (if ((j : ℕ) : ZMod p) = ρ then c j else 0) * fseq r (n0 + j) = 0 := by
  set Γ : ZMod p → ℕ → ℤ := fun ρ n =>
    ∑ j ∈ range L, (if ((j : ℕ) : ZMod p) = ρ then c j else 0) * fseq r (n + j) with hΓ
  have hΓper : ∀ ρ, Periodic' (Γ ρ) (perK r) := by
    intro ρ n
    simp only [hΓ]
    refine Finset.sum_congr rfl (fun j _ => ?_)
    rw [show n + perK r + j = n + j + perK r by ring, fseq_periodic]
  have hK := perK_cast_ne_zero hr hpK
  have hrow : ∀ y : ZMod p, ∑ ρ : ZMod p, cc a (y + ρ) * Γ ρ n0 = 0 := by
    intro y
    set z := ((y - n0) * ((perK r : ℕ) : ZMod p)⁻¹).val
    have hn : ((n0 + perK r * z : ℕ) : ZMod p) = y := by
      push_cast
      rw [ZMod.natCast_zmod_val]
      field_simp
      ring
    have := hz (n0 + perK r * z)
    rw [resid_decomp, hn] at this
    rw [← this]
    refine Finset.sum_congr rfl (fun ρ _ => ?_)
    congr 1
    exact ((hΓper ρ).mul z n0).symm
  have hvec : (circ a).mulVec (fun j => Γ (-j) n0) = 0 := by
    funext y
    simp only [Matrix.mulVec, dotProduct, circ, Pi.zero_apply]
    rw [← hrow y]
    exact Fintype.sum_equiv (Equiv.neg (ZMod p)) _ _ (fun j => by
      simp only [Equiv.neg_apply, sub_eq_add_neg])
  have := congrFun (Matrix.eq_zero_of_mulVec_eq_zero hdet hvec) (-ρ)
  simp only [neg_neg, Pi.zero_apply] at this
  exact this

theorem neg_one_val_iff (y : ZMod p) : y = -1 ↔ y.val = p - 1 := by
  have hp1 := (Fact.out : p.Prime).one_lt
  have e : ((p - 1 : ℕ) : ZMod p) = -1 := by
    rw [Nat.cast_sub hp1.le, ZMod.natCast_self]; ring
  constructor
  · rintro rfl
    rw [← e, ZMod.val_natCast_of_lt (by omega)]
  · intro h
    rw [← ZMod.natCast_zmod_val y, h, e]

/-- Divisibility: for an integer relation `c` of the first `M = degR p - 1` rows, the next
residual `s` satisfies `s e_(-1) ∈ C Z^p`. -/
theorem s_mem_colLattice (hr : 0 < r) (hpK : p % perK r = 1) (a : ZMod p) {c : ℕ → ℤ} {L : ℕ}
    (hz : ∀ n < degR r * p - 1, resid r a c L n = 0) :
    resid r a c L (degR r * p - 1) • Pi.single (-1 : ZMod p) (1 : ℤ) ∈ colLattice a := by
  have hp1 := (Fact.out : p.Prime).one_lt
  have hR := one_le_sumS (r := r)
  have hdeg : 1 ≤ degR r := by unfold degR; nlinarith
  set x : ZMod p → ℤ := fun ρ => ∑ j ∈ range L, if ((j : ℕ) : ZMod p) = ρ then c j else 0
  set σf := ∑ m ∈ range (perK r), fseq r m
  have hclass : ∀ y : ℕ, y < p → σf * ∑ ρ : ZMod p, cc a ((y : ZMod p) + ρ) * x ρ =
      if y = p - 1 then resid r a c L (degR r * p - 1) else 0 := by
    intro y hy
    have hfib : ∑ ρ : ZMod p, cc a ((y : ZMod p) + ρ) * x ρ =
        ∑ j ∈ range L, c j * cc a ((y + j : ℕ) : ZMod p) := by
      simp only [x, Finset.mul_sum]
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl (fun j _ => ?_)
      simp only [mul_ite, mul_zero, Finset.sum_ite_eq, Finset.mem_univ, ite_true]
      push_cast; ring
    rw [hfib, ← sum_resid_class hpK a c L y]
    split_ifs with hy1
    · subst hy1
      rw [sum_period_of_impulse hr (resid_class_periodic hpK a c L _)
        (act_Q0_resid_class hpK a c L _)]
      · congr 1
        rw [Nat.mul_sub, mul_one, mul_comm]
        have : p ≤ degR r * p := Nat.le_mul_of_pos_left p (by omega)
        omega
      · intro m hm
        apply hz
        have : p * m + p ≤ p * (degR r - 1) := by
          rw [← Nat.mul_succ]; exact Nat.mul_le_mul_left _ (by omega)
        have : p * (degR r - 1) = degR r * p - p := by rw [Nat.mul_sub, mul_one, mul_comm]
        omega
    · refine Finset.sum_eq_zero (fun m _ => ?_)
      refine resid_class_zero hr hpK a c L y (fun m hm => hz _ ?_) m
      have : p * m + p ≤ p * degR r := by
        rw [← Nat.mul_succ]; exact Nat.mul_le_mul_left _ (by omega)
      rw [mul_comm p (degR r)] at this
      omega
  refine ⟨fun j => σf * x (-j), ?_⟩
  funext y
  simp only [Matrix.mulVecLin_apply, Matrix.mulVec, dotProduct, circ, Pi.smul_apply,
    Pi.single_apply, smul_eq_mul, mul_ite, mul_one, mul_zero]
  have hy := hclass y.val (ZMod.val_lt y)
  rw [ZMod.natCast_zmod_val] at hy
  have e : ∑ j : ZMod p, cc a (y - j) * (σf * x (-j)) =
      σf * ∑ ρ : ZMod p, cc a (y + ρ) * x ρ := by
    rw [Finset.mul_sum]
    exact Fintype.sum_equiv (Equiv.neg (ZMod p)) _ _ (fun j => by
      simp only [Equiv.neg_apply, sub_eq_add_neg]; ring)
  rw [e, hy]
  split_ifs with h1 h2 h2
  · rfl
  · exact absurd ((neg_one_val_iff y).mpr h1) h2
  · exact absurd ((neg_one_val_iff y).mp h2) h1
  · rfl

end Word

/-! Roots of unity and the partner argument -/

section Roots

variable {r : ℕ}

theorem mod_shift_iff' {T i x : ℕ} (hT : 0 < T) (hi : i < T) (hx : x < T) (j : ℕ) :
    (i + (T - x) + j) % T = i ↔ j % T = x := by
  rw [← mod_shift_iff hT hx j]
  have e1 : (i + (T - x) + j) % T = i ↔ i + ((T - x) + j) ≡ i + 0 [MOD T] := by
    unfold Nat.ModEq
    rw [Nat.add_zero, Nat.mod_eq_of_lt hi, Nat.add_assoc]
  rw [e1]
  constructor
  · intro h
    have := Nat.ModEq.add_left_cancel' i h
    unfold Nat.ModEq at this
    rw [Nat.add_comm] at this
    simpa using this
  · intro h
    apply Nat.ModEq.add_left
    unfold Nat.ModEq
    rw [Nat.add_comm, h, Nat.zero_mod]

/-- A filter-fold relation forces vanishing at the roots of `X^(r P_i) - 1`. -/
theorem eval_zero_of_fold (h : ℕ → ℤ) (N : ℕ) (hr : 0 < r) {i : ℕ} (hi : i < r)
    (hfold : ∀ n, ∑ j ∈ range N, h j * gcomp r i (n + j) = 0) {ω : ℂ}
    (hω : ω ^ (r * per r i) = 1) : ∑ j ∈ range N, (h j : ℂ) * ω ^ j = 0 := by
  set T := r * per r i with hT
  have hT0 : 0 < T := Nat.mul_pos hr (per_pos i)
  have hiT : i < T := lt_of_lt_of_le hi (Nat.le_mul_of_pos_right r (per_pos i))
  rw [← Finset.sum_fiberwise_of_maps_to (g := fun j => j % T) (t := range T)
    (fun j _ => Finset.mem_range.mpr (Nat.mod_lt j hT0))]
  refine Finset.sum_eq_zero (fun x hx => ?_)
  have hxT : x < T := Finset.mem_range.mp hx
  have e1 : ∑ j ∈ range N with j % T = x, (h j : ℂ) * ω ^ j =
      ω ^ x * ((∑ j ∈ range N with j % T = x, h j : ℤ) : ℂ) := by
    push_cast
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl (fun j hj => ?_)
    have hj' := (Finset.mem_filter.mp hj).2
    have : ω ^ j = ω ^ x := by rw [pow_eq_pow_mod j hω, hj']
    rw [this]
    ring
  rw [e1]
  have e2 : ∑ j ∈ range N with j % T = x, h j = 0 := by
    rw [← hfold (i + (T - x)), Finset.sum_filter]
    refine Finset.sum_congr rfl (fun j _ => ?_)
    unfold gcomp
    rw [← hT]
    simp only [mod_shift_iff' hT0 hiT hxT]
    split_ifs <;> simp
  rw [e2]; simp

theorem sum_range_mul_split (φ : ℕ → ℂ) (R p : ℕ) :
    ∑ j ∈ range (R * p), φ j = ∑ m ∈ range R, ∑ y ∈ range p, φ (y + p * m) := by
  induction R with
  | zero => simp
  | succ R ih =>
    rw [Nat.succ_mul, Finset.sum_range_add, ih, Finset.sum_range_succ]
    congr 1
    refine Finset.sum_congr rfl (fun y _ => ?_)
    congr 1; ring

/-- The `r S` roots of unity of order dividing some `r P_i`. -/
noncomputable def rootsU (r : ℕ) : Finset ℂ :=
  Polynomial.nthRootsFinset r (1 : ℂ) ∪ (range r).biUnion (fun i =>
    Polynomial.nthRootsFinset (r * per r i) (1 : ℂ) \ Polynomial.nthRootsFinset r (1 : ℂ))

theorem card_nthRoots_complex {n : ℕ} (hn : 0 < n) :
    (Polynomial.nthRootsFinset n (1 : ℂ)).card = n :=
  (Complex.isPrimitiveRoot_exp n hn.ne').card_nthRootsFinset

theorem card_rootsU (hr : 0 < r) : (rootsU r).card = degR r := by
  have hsub : ∀ i, Polynomial.nthRootsFinset r (1 : ℂ) ⊆
      Polynomial.nthRootsFinset (r * per r i) (1 : ℂ) := by
    intro i ω hω
    rw [Polynomial.mem_nthRootsFinset hr] at hω
    rw [Polynomial.mem_nthRootsFinset (Nat.mul_pos hr (per_pos i)), pow_mul, hω, one_pow]
  unfold rootsU
  rw [Finset.card_union_of_disjoint, Finset.card_biUnion]
  · rw [card_nthRoots_complex hr]
    have : ∀ i ∈ range r, (Polynomial.nthRootsFinset (r * per r i) (1 : ℂ) \
        Polynomial.nthRootsFinset r (1 : ℂ)).card = r * (per r i - 1) := by
      intro i _
      rw [Finset.card_sdiff, Finset.inter_eq_left.mpr (hsub i),
        card_nthRoots_complex (Nat.mul_pos hr (per_pos i)), card_nthRoots_complex hr,
        Nat.mul_sub, mul_one]
    rw [Finset.sum_congr rfl this, ← Finset.mul_sum, degR, sumS, Nat.mul_add, mul_one]
  · intro i hi i' hi' hne
    simp only [Function.onFun]
    rw [Finset.disjoint_left]
    intro ω h1 h2
    rw [Finset.mem_sdiff, Polynomial.mem_nthRootsFinset (Nat.mul_pos hr (per_pos i))] at h1
    rw [Finset.mem_sdiff, Polynomial.mem_nthRootsFinset (Nat.mul_pos hr (per_pos i'))] at h2
    apply h1.2
    rw [Polynomial.mem_nthRootsFinset hr]
    have := pow_gcd_eq_one.mpr ⟨h1.1, h2.1⟩
    rwa [Nat.gcd_mul_left, per_coprime (Finset.mem_range.mp (Finset.mem_coe.mp hi))
      (Finset.mem_range.mp (Finset.mem_coe.mp hi')) hne,
      mul_one] at this
  · rw [Finset.disjoint_left]
    intro ω h1 h2
    obtain ⟨i, _, hi⟩ := Finset.mem_biUnion.mp h2
    exact (Finset.mem_sdiff.mp hi).2 h1

theorem mem_rootsU (hr : 0 < r) {ω : ℂ} (h : ω ∈ rootsU r) : ∃ i < r, ω ^ (r * per r i) = 1 := by
  unfold rootsU at h
  rcases Finset.mem_union.mp h with h1 | h2
  · rw [Polynomial.mem_nthRootsFinset hr] at h1
    exact ⟨0, hr, by rw [pow_mul, h1, one_pow]⟩
  · obtain ⟨i, hi, hω⟩ := Finset.mem_biUnion.mp h2
    rw [Finset.mem_sdiff, Polynomial.mem_nthRootsFinset (Nat.mul_pos hr (per_pos i))] at hω
    exact ⟨i, Finset.mem_range.mp hi, hω.1⟩


theorem pow_p_eq_self (hr : 0 < r) {p : ℕ} (hpK : p % perK r = 1) {i : ℕ} (hi : i < r) {ω : ℂ}
    (hω : ω ^ (r * per r i) = 1) : ω ^ p = ω := by
  have hT2 : 2 ≤ r * per r i := by
    have := two_le_per (r := r) i
    nlinarith
  have hpT : p % (r * per r i) = 1 := by
    rw [← Nat.mod_mod_of_dvd p (dvd_perK hi), hpK, Nat.mod_eq_of_lt (by omega)]
  rw [pow_eq_pow_mod p hω, hpT, pow_one]

/-- The root argument: a class-supported relation of length `degR p` whose phase folds all
vanish is zero. -/
theorem class_zero_of_fold (hr : 0 < r) {p : ℕ} (hpK : p % perK r = 1) (h : ℕ → ℤ) {ρ : ℕ}
    (hρ : ρ < p) (hcls : ∀ j, h j ≠ 0 → j % p = ρ)
    (hfold : ∀ i < r, ∀ n, ∑ j ∈ range (degR r * p), h j * gcomp r i (n + j) = 0) :
    ∀ m < degR r, h (ρ + p * m) = 0 := by
  set G : Polynomial ℂ := ∑ m : Fin (degR r), Polynomial.C ((h (ρ + p * m) : ℤ) : ℂ) *
    Polynomial.X ^ (m : ℕ) with hG
  have heval : ∀ ω ∈ rootsU r, G.eval ω = 0 := by
    intro ω hω
    obtain ⟨i, hi, hωi⟩ := mem_rootsU hr hω
    have h0 := eval_zero_of_fold h _ hr hi (hfold i hi) hωi
    rw [sum_range_mul_split] at h0
    have hω0 : ω ≠ 0 := by
      rintro rfl
      rw [zero_pow (Nat.mul_pos hr (per_pos i)).ne'] at hωi
      exact zero_ne_one hωi
    have hpω := pow_p_eq_self hr hpK hi hωi
    have e : ∀ m ∈ range (degR r), ∑ y ∈ range p, (h (y + p * m) : ℂ) * ω ^ (y + p * m) =
        ω ^ ρ * ((h (ρ + p * m) : ℂ) * ω ^ m) := by
      intro m _
      rw [Finset.sum_eq_single ρ]
      · rw [pow_add, pow_mul, hpω]; ring
      · intro y hy hyρ
        have : h (y + p * m) = 0 := by
          by_contra hne
          have := hcls _ hne
          rw [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt (Finset.mem_range.mp hy)] at this
          exact hyρ this
        rw [this]; simp
      · intro h'; exact absurd (Finset.mem_range.mpr hρ) h'
    rw [Finset.sum_congr rfl e, ← Finset.mul_sum] at h0
    have h1 := (mul_eq_zero.mp h0).resolve_left (pow_ne_zero _ hω0)
    rw [hG, Polynomial.eval_finsetSum]
    simp only [Polynomial.eval_mul, Polynomial.eval_C, Polynomial.eval_pow, Polynomial.eval_X]
    rw [Fin.sum_univ_eq_sum_range (fun m => (h (ρ + p * m) : ℂ) * ω ^ m)]
    exact h1
  have hdeg1 : 1 ≤ degR r := by
    unfold degR; have := one_le_sumS (r := r); nlinarith
  have hGz : G = 0 := by
    apply Polynomial.eq_zero_of_natDegree_lt_card_of_eval_eq_zero' G (rootsU r) heval
    rw [card_rootsU hr]
    by_cases hG0 : G = 0
    · rw [hG0, Polynomial.natDegree_zero]; omega
    · rw [Polynomial.natDegree_lt_iff_degree_lt hG0, hG]
      exact Polynomial.degree_sum_fin_lt _
  intro m hm
  have := congrArg (fun q : Polynomial ℂ => q.coeff m) hGz
  simp only [hG, Polynomial.finsetSum_coeff, Polynomial.coeff_C_mul_X_pow,
    Polynomial.coeff_zero] at this
  rw [Fintype.sum_eq_single ⟨m, hm⟩ (fun k hk => by
    rw [if_neg]; intro h'; apply hk; ext; exact h'.symm)] at this
  simp only [ite_true] at this
  exact_mod_cast this


theorem coprime_p_perK (hr : 0 < r) {p : ℕ} [Fact p.Prime] (hpK : p % perK r = 1) :
    Nat.Coprime p (perK r) := by
  rw [Nat.Prime.coprime_iff_not_dvd Fact.out]
  intro h
  exact perK_cast_ne_zero hr hpK ((ZMod.natCast_eq_zero_iff _ _).mpr h)

/-- The partner argument: a class-supported relation of length at most `2 degR p` whose phase
folds vanish has `l1` norm at least `r + 1` once it is nonzero. -/
theorem partner (hr : 0 < r) {p : ℕ} [Fact p.Prime] (hpK : p % perK r = 1) (h : ℕ → ℤ) {ρ : ℕ}
    (hcls : ∀ j, h j ≠ 0 → j % p = ρ) {L : ℕ} (hL : L ≤ 2 * degR r * p)
    (hfold : ∀ i < r, ∀ n, ∑ j ∈ range L, h j * gcomp r i (n + j) = 0) {j0 : ℕ} (hj0 : j0 < L)
    (hne : h j0 ≠ 0) : (r : ℤ) + 1 ≤ ∑ j ∈ range L, |h j| := by
  have hex : ∀ i, ∃ j, i < r → (j < L ∧ j ≠ j0 ∧ h j ≠ 0 ∧ j ≡ j0 [MOD r * per r i]) := by
    intro i
    by_cases hi : i < r
    · set T := r * per r i with hT
      have hiT : i < T := lt_of_lt_of_le hi (Nat.le_mul_of_pos_right r (per_pos i))
      set n := T * (j0 + 1) + i - j0
      have hn : n + j0 = T * (j0 + 1) + i := by
        have : j0 + 1 ≤ T * (j0 + 1) := Nat.le_mul_of_pos_left _ (by omega)
        omega
      have hn0 : (n + j0) % T = i := by
        rw [hn, Nat.mul_add_mod, Nat.mod_eq_of_lt hiT]
      obtain ⟨j, hj, hprod⟩ : ∃ j ∈ (range L).erase j0, h j * gcomp r i (n + j) ≠ 0 := by
        by_contra hcon
        push Not at hcon
        have hsum := hfold i hi n
        rw [← Finset.add_sum_erase _ _ (Finset.mem_range.mpr hj0), Finset.sum_eq_zero hcon,
          add_zero] at hsum
        unfold gcomp at hsum
        rw [← hT, if_pos hn0, mul_one] at hsum
        exact hne hsum
      have hg : gcomp r i (n + j) ≠ 0 := right_ne_zero_of_mul hprod
      unfold gcomp at hg
      rw [← hT] at hg
      split_ifs at hg with hg'
      · exact ⟨j, fun _ => ⟨Finset.mem_range.mp (Finset.mem_of_mem_erase hj),
          Finset.ne_of_mem_erase hj, left_ne_zero_of_mul hprod,
          Nat.ModEq.add_left_cancel' n (hg'.trans hn0.symm)⟩⟩
      · exact absurd rfl hg
    · exact ⟨0, fun h' => absurd h' hi⟩
  choose jj hjj using hex
  have hcop := coprime_p_perK hr hpK
  have hinj : Set.InjOn jj (range r : Set ℕ) := by
    intro i hi i' hi' heq
    by_contra hne'
    have hi1 : i < r := Finset.mem_range.mp hi
    have hi2 : i' < r := Finset.mem_range.mp hi'
    obtain ⟨hjL, hjne, hjh, hjm⟩ := hjj i hi1
    obtain ⟨_, _, _, hjm'⟩ := hjj i' hi2
    rw [← heq] at hjm'
    set j := jj i
    set d : ℤ := (j0 : ℤ) - j with hd
    have d1 : ((r * per r i : ℕ) : ℤ) ∣ d := Nat.modEq_iff_dvd.mp hjm
    have d2 : ((r * per r i' : ℕ) : ℤ) ∣ d := Nat.modEq_iff_dvd.mp hjm'
    have d3 : (p : ℤ) ∣ d := by
      apply Nat.modEq_iff_dvd.mp
      unfold Nat.ModEq
      rw [hcls j hjh, hcls j0 hne]
    obtain ⟨d', hd'⟩ : (r : ℤ) ∣ d := (Int.natCast_dvd_natCast.mpr (dvd_mul_right r _)).trans d1
    have hr0 : (r : ℤ) ≠ 0 := by exact_mod_cast hr.ne'
    have e1 : (per r i : ℤ) ∣ d' := by
      rw [hd'] at d1; push_cast at d1
      exact (mul_dvd_mul_iff_left hr0).mp d1
    have e2 : (per r i' : ℤ) ∣ d' := by
      rw [hd'] at d2; push_cast at d2
      exact (mul_dvd_mul_iff_left hr0).mp d2
    have hcii : IsCoprime (per r i : ℤ) (per r i') :=
      Nat.isCoprime_iff_coprime.mpr (per_coprime hi1 hi2 hne')
    have e3 : ((r * (per r i * per r i') : ℕ) : ℤ) ∣ d := by
      rw [hd']; push_cast
      exact mul_dvd_mul_left _ (hcii.mul_dvd e1 e2)
    have hsubK : r * (per r i * per r i') ∣ perK r := by
      unfold perK
      apply Nat.mul_dvd_mul_left
      rw [← Finset.prod_pair (f := per r) hne']
      exact Finset.prod_dvd_prod_of_subset _ _ _ (by
        intro x hx
        simp only [Finset.mem_insert, Finset.mem_singleton] at hx
        rcases hx with rfl | rfl <;> simpa)
    have hcop2 : IsCoprime (p : ℤ) ((r * (per r i * per r i') : ℕ) : ℤ) :=
      Nat.isCoprime_iff_coprime.mpr (Nat.Coprime.coprime_dvd_right hsubK hcop)
    have e4 : ((p * (r * (per r i * per r i')) : ℕ) : ℤ) ∣ d := by
      push_cast
      have := hcop2.mul_dvd d3 e3
      push_cast at this
      exact this
    have hbound : |d| < ((p * (r * (per r i * per r i')) : ℕ) : ℤ) := by
      have h1 : |d| < L := by
        rw [hd, abs_lt]; constructor <;> omega
      have h2 : 2 * degR r * p ≤ p * (r * (per r i * per r i')) := by
        unfold degR
        have := two_sumS_le (r := r) i i'
        calc 2 * (r * sumS r) * p = p * (r * (2 * sumS r)) := by ring
          _ ≤ p * (r * (per r i * per r i')) := by
            apply Nat.mul_le_mul_left; apply Nat.mul_le_mul_left; exact this
      have : (L : ℤ) ≤ ((p * (r * (per r i * per r i')) : ℕ) : ℤ) := by exact_mod_cast hL.trans h2
      linarith
    have := Int.eq_zero_of_abs_lt_dvd e4 hbound
    apply hjne
    omega
  set Sset := insert j0 ((range r).image jj)
  have hj0S : j0 ∉ (range r).image jj := by
    intro hm
    obtain ⟨i, hi, hji⟩ := Finset.mem_image.mp hm
    exact (hjj i (Finset.mem_range.mp hi)).2.1 hji
  have hcard : Sset.card = r + 1 := by
    rw [Finset.card_insert_of_notMem hj0S, Finset.card_image_of_injOn hinj, Finset.card_range]
  have hsub : Sset ⊆ range L := by
    intro j hj
    rcases Finset.mem_insert.mp hj with rfl | hm
    · exact Finset.mem_range.mpr hj0
    · obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp hm
      exact Finset.mem_range.mpr (hjj i (Finset.mem_range.mp hi)).1
  have hone : ∀ j ∈ Sset, (1 : ℤ) ≤ |h j| := by
    intro j hj
    rcases Finset.mem_insert.mp hj with rfl | hm
    · exact Int.one_le_abs hne
    · obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp hm
      exact Int.one_le_abs (hjj i (Finset.mem_range.mp hi)).2.2.1
  calc (r : ℤ) + 1 = ∑ _j ∈ Sset, (1 : ℤ) := by
        rw [Finset.sum_const, hcard, nsmul_eq_mul, mul_one]; push_cast; ring
    _ ≤ ∑ j ∈ Sset, |h j| := Finset.sum_le_sum hone
    _ ≤ ∑ j ∈ range L, |h j| :=
        Finset.sum_le_sum_of_subset_of_nonneg hsub (fun _ _ _ => abs_nonneg _)

end Roots

/-! The three properties at one prime -/

section SinglePrime

variable {r p : ℕ} [Fact p.Prime]

omit [Fact p.Prime] in
theorem sqrt_gt_three (hp : 10 ≤ p) : 0 < (Real.sqrt p - 3) / 2 := by
  have : (3 : ℝ) < Real.sqrt p := by
    rw [show (3 : ℝ) = Real.sqrt 9 by
      rw [show (9 : ℝ) = 3 ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]]
    exact Real.sqrt_lt_sqrt (by norm_num) (by exact_mod_cast (show 9 < p by omega))
  linarith

theorem det_circ_ne_zero {a : ZMod p} (ha : chi p a = -1) (hp4 : p % 4 = 1) (hp : 10 ≤ p) :
    (circ a).det ≠ 0 := by
  intro h
  have := abs_det_circ_ge ha hp4 (by omega)
  rw [h, Int.cast_zero, abs_zero] at this
  have := pow_pos (sqrt_gt_three hp) (p - 1)
  linarith

/-- Nonsingularity of `H_D`, integer form. -/
theorem hankel_kernel_trivial (hr : 0 < r) (hp4 : p % 4 = 1) (hpK : p % perK r = 1)
    (hp : 10 ≤ p) {a : ZMod p} (ha : chi p a = -1) {v : ℕ → ℤ}
    (hv : ∀ n < degR r * p, resid r a v (degR r * p) n = 0) :
    ∀ j < degR r * p, v j = 0 := by
  have hdet := det_circ_ne_zero ha hp4 hp
  have hglob := resid_global_zero hr hpK a v _ hv
  have hp0 : 0 < p := (Fact.out : p.Prime).pos
  intro j hj
  set ρ := j % p
  set h : ℕ → ℤ := fun i => if ((i : ℕ) : ZMod p) = ((ρ : ℕ) : ZMod p) then v i else 0 with hh
  have hsep := separation hr hpK hdet hglob ((ρ : ℕ) : ZMod p)
  have hfold : ∀ i < r, ∀ n, ∑ x ∈ range (degR r * p), h x * gcomp r i (n + x) = 0 :=
    fun i hi n => fold_lemma hr hsep hi n
  have hcls : ∀ x, h x ≠ 0 → x % p = ρ := by
    intro x hx
    simp only [hh] at hx
    split_ifs at hx with hx'
    · rw [ZMod.natCast_eq_natCast_iff'] at hx'
      rw [hx', Nat.mod_mod]
    · exact absurd rfl hx
  have hz := class_zero_of_fold hr hpK h (Nat.mod_lt j hp0) hcls hfold (j / p) (by
    rw [Nat.div_lt_iff_lt_mul hp0]; exact hj)
  have hj' : ρ + p * (j / p) = j := Nat.mod_add_div j p
  rw [hj'] at hz
  simp only [hh] at hz
  rwa [if_pos (ZMod.natCast_mod j p).symm] at hz

/-- The residual `s = R_M` is bounded by the `l1` norm of the relation. -/
theorem abs_resid_le (hr : 0 < r) (a : ZMod p) (c : ℕ → ℤ) (L n : ℕ) :
    |resid r a c L n| ≤ ∑ j ∈ range L, |c j| := by
  unfold resid
  refine (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum (fun j _ => ?_))
  rw [abs_mul]
  rcases eword_binary hr a (n + j) with h | h <;> rw [h] <;> simp

/-- The height inequality: a window relation whose next residual `s` is nonzero has
`|det C| <= |s|^3`, hence `((sqrt p - 3)/2)^(p-1) <= (sum_j |c_j|)^3`. -/
theorem height_bound (hr : 0 < r) (hp4 : p % 4 = 1) (hpK : p % perK r = 1) (hp : 10 ≤ p)
    {a : ZMod p} (ha : chi p a = -1) {c : ℕ → ℤ} {L : ℕ}
    (hz : ∀ n < degR r * p - 1, resid r a c L n = 0)
    (hs : resid r a c L (degR r * p - 1) ≠ 0) :
    ((Real.sqrt p - 3) / 2) ^ (p - 1) ≤ ((∑ j ∈ range L, |c j| : ℤ) : ℝ) ^ 3 := by
  have hdet := det_circ_ne_zero ha hp4 hp
  have hmem := s_mem_colLattice hr hpK a hz
  have h1 := natAbs_det_le ha hp4 hdet hs hmem
  have h2 := abs_det_circ_ge ha hp4 (by omega : 9 ≤ p)
  have h3 := abs_resid_le hr a c L (degR r * p - 1)
  have h4 : |((circ a).det : ℝ)| ≤ |(resid r a c L (degR r * p - 1) : ℝ)| ^ 3 := by
    rw [← Int.cast_abs, ← Int.cast_abs, ← Int.cast_pow]
    exact_mod_cast (show |(circ a).det| ≤ |resid r a c L (degR r * p - 1)| ^ 3 by
      rw [Int.abs_eq_natAbs, Int.abs_eq_natAbs]; exact_mod_cast h1)
  have h5 : |(resid r a c L (degR r * p - 1) : ℝ)| ≤ ((∑ j ∈ range L, |c j| : ℤ) : ℝ) := by
    rw [← Int.cast_abs]; exact_mod_cast h3
  calc ((Real.sqrt p - 3) / 2) ^ (p - 1) ≤ |((circ a).det : ℝ)| := h2
    _ ≤ |(resid r a c L (degR r * p - 1) : ℝ)| ^ 3 := h4
    _ ≤ _ := pow_le_pow_left₀ (abs_nonneg _) h5 3

/-- No short relation: every nonzero window relation has `l1` norm at least `r + 1`. -/
theorem no_short_relation (hr : 0 < r) (hp4 : p % 4 = 1) (hpK : p % perK r = 1) (hp : 10 ≤ p)
    {a : ZMod p} (ha : chi p a = -1) (hbig : (r : ℝ) ^ 3 < ((Real.sqrt p - 3) / 2) ^ (p - 1))
    {c : ℕ → ℤ} (hz : ∀ n < degR r * p - 1, resid r a c (2 * (degR r * p - 1)) n = 0)
    {j0 : ℕ} (hj0 : j0 < 2 * (degR r * p - 1)) (hne : c j0 ≠ 0) :
    (r : ℤ) + 1 ≤ ∑ j ∈ range (2 * (degR r * p - 1)), |c j| := by
  set L := 2 * (degR r * p - 1)
  by_contra hsmall
  push Not at hsmall
  have hle : ∑ j ∈ range L, |c j| ≤ r := by omega
  have hs : resid r a c L (degR r * p - 1) = 0 := by
    by_contra hs
    have := height_bound hr hp4 hpK hp ha hz hs
    have h' : ((∑ j ∈ range L, |c j| : ℤ) : ℝ) ^ 3 ≤ (r : ℝ) ^ 3 := by
      apply pow_le_pow_left₀ (by exact_mod_cast Finset.sum_nonneg (fun j _ => abs_nonneg (c j)))
      exact_mod_cast hle
    linarith
  have hp0 : 0 < p := (Fact.out : p.Prime).pos
  have hdet := det_circ_ne_zero ha hp4 hp
  have hD : ∀ n < degR r * p, resid r a c L n = 0 := by
    intro n hn
    rcases Nat.lt_or_ge n (degR r * p - 1) with h1 | h1
    · exact hz n h1
    · rw [show n = degR r * p - 1 by omega]; exact hs
  have hglob := resid_global_zero hr hpK a c L hD
  set ρ := j0 % p
  set h : ℕ → ℤ := fun i => if ((i : ℕ) : ZMod p) = ((ρ : ℕ) : ZMod p) then c i else 0 with hh
  have hsep := separation hr hpK hdet hglob ((ρ : ℕ) : ZMod p)
  have hfold : ∀ i < r, ∀ n, ∑ x ∈ range L, h x * gcomp r i (n + x) = 0 :=
    fun i hi n => fold_lemma hr hsep hi n
  have hcls : ∀ x, h x ≠ 0 → x % p = ρ := by
    intro x hx
    simp only [hh] at hx
    split_ifs at hx with hx'
    · rw [ZMod.natCast_eq_natCast_iff'] at hx'
      rw [hx', Nat.mod_mod]
    · exact absurd rfl hx
  have hh0 : h j0 ≠ 0 := by
    simp only [hh]
    rw [if_pos (by rw [ZMod.natCast_eq_natCast_iff', Nat.mod_mod])]
    exact hne
  have hpart := partner hr hpK h hcls (by rw [Nat.mul_assoc]; omega) hfold hj0 hh0
  have : ∑ j ∈ range L, |h j| ≤ ∑ j ∈ range L, |c j| := by
    refine Finset.sum_le_sum (fun j _ => ?_)
    simp only [hh]
    split_ifs <;> simp
  omega

end SinglePrime

/-! The statement's words, matrices and spanning sets -/

section Interface

/-- Clearing denominators of a rational vector. -/
theorem exists_int_scale {n : ℕ} (v : Fin n → ℚ) :
    ∃ d : ℚ, d ≠ 0 ∧ ∃ w : Fin n → ℤ, ∀ j, (w j : ℚ) = d * v j := by
  refine ⟨∏ j, ((v j).den : ℚ), Finset.prod_ne_zero_iff.mpr (fun j _ => by
    exact_mod_cast (v j).den_nz), fun j => (v j).num * ∏ i ∈ Finset.univ.erase j, ((v i).den : ℤ),
    fun j => ?_⟩
  rw [← Finset.mul_prod_erase _ _ (Finset.mem_univ j)]
  push_cast
  rw [← Rat.mul_den_eq_num]
  ring

/-- Extension of a `Fin N`-vector by zero. -/
def extZ {N : ℕ} (c : Fin N → ℤ) (j : ℕ) : ℤ := if h : j < N then c ⟨j, h⟩ else 0

theorem sum_extZ {N : ℕ} (c : Fin N → ℤ) (F : ℕ → ℤ) :
    ∑ j ∈ range N, extZ c j * F j = ∑ j : Fin N, c j * F j := by
  rw [← Fin.sum_univ_eq_sum_range (fun j => extZ c j * F j)]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  simp [extZ, j.2]

theorem sum_abs_extZ {N : ℕ} (c : Fin N → ℤ) :
    ∑ j ∈ range N, |extZ c j| = ∑ j : Fin N, |c j| := by
  rw [← Fin.sum_univ_eq_sum_range (fun j => |extZ c j|)]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  simp [extZ, j.2]

variable {r p : ℕ} [Fact p.Prime]

/-- The binary word `e` of length `3M - 1`. -/
def wordOf (r : ℕ) (a : ZMod p) (M : ℕ) : Fin (3 * M - 1) → Fin 2 :=
  fun j => if eword r a j = 1 then 1 else 0

theorem letter_wordOf (hr : 0 < r) (a : ZMod p) (M : ℕ) {n : ℕ} (hn : n < 3 * M - 1) :
    (letter (wordOf r a M) n : ℤ) = eword r a n := by
  unfold letter wordOf
  rw [dif_pos hn]
  rcases eword_binary hr a n with h | h <;> simp [h]

theorem letter_wordOf_q (hr : 0 < r) (a : ZMod p) (M : ℕ) {n : ℕ} (hn : n < 3 * M - 1) :
    (letter (wordOf r a M) n : ℚ) = (eword r a n : ℚ) := by
  rw [← letter_wordOf hr a M hn]; push_cast; rfl

/-- Nonsingularity of `H_(M+1)` for the constructed word. -/
theorem hankel_det_ne_zero (hr : 0 < r) (hp4 : p % 4 = 1) (hpK : p % perK r = 1)
    (hp : 10 ≤ p) {a : ZMod p} (ha : chi p a = -1) :
    (hankelQ (degR r * p - 1) (wordOf r a (degR r * p - 1))).det ≠ 0 := by
  set M := degR r * p - 1 with hM
  have hdeg1 : 1 ≤ degR r := by unfold degR; have := one_le_sumS (r := r); nlinarith
  have hM2 : 2 ≤ M := by
    have : p ≤ degR r * p := Nat.le_mul_of_pos_left p (by omega)
    omega
  have hD : degR r * p = M + 1 := by omega
  intro hdet0
  obtain ⟨v, hv0, hv⟩ := Matrix.exists_mulVec_eq_zero_iff.mpr hdet0
  obtain ⟨d, hd, w, hw⟩ := exists_int_scale v
  have hres : ∀ n < degR r * p, resid r a (extZ w) (degR r * p) n = 0 := by
    intro n hn
    unfold resid
    rw [hD, sum_extZ]
    have h1 := congrFun hv ⟨n, by omega⟩
    simp only [Matrix.mulVec, dotProduct, hankelQ, Pi.zero_apply] at h1
    have : ((∑ j : Fin (M + 1), w j * eword r a (n + j) : ℤ) : ℚ) = 0 := by
      push_cast
      simp_rw [hw]
      have e : ∀ j : Fin (M + 1), d * v j * (eword r a (n + j) : ℚ) =
          d * ((letter (wordOf r a M) (n + j) : ℚ) * v j) := by
        intro j
        rw [letter_wordOf_q hr a M (by omega)]
        ring
      rw [Finset.sum_congr rfl (fun j _ => e j), ← Finset.mul_sum, h1, mul_zero]
    exact_mod_cast this
  have hz := hankel_kernel_trivial hr hp4 hpK hp ha hres
  apply hv0
  funext j
  have := hz j (by omega)
  simp only [extZ, dif_pos (show (j : ℕ) < M + 1 from j.2)] at this
  have h2 := hw j
  rw [this, Int.cast_zero] at h2
  exact (mul_eq_zero.mp h2.symm).resolve_left hd


/-- A window relation of the constructed word, as a residual. -/
theorem resid_of_intRelation (hr : 0 < r) {a : ZMod p} {M : ℕ} (hM : 2 ≤ M)
    {c : Fin (2 * M) → ℤ} (hc : IsIntRelation M (wordOf r a M) c) :
    ∀ n < M, resid r a (extZ c) (2 * M) n = 0 := by
  intro n hn
  have := hc ⟨n, hn⟩
  unfold resid
  rw [sum_extZ]
  rw [← this]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  rw [letter_wordOf hr a M (by have := j.2; simp at hn ⊢; omega)]
  ring

/-- No short relation for the constructed word. -/
theorem no_short_relation_word (hr : 0 < r) (hp4 : p % 4 = 1) (hpK : p % perK r = 1)
    (hp : 10 ≤ p) {a : ZMod p} (ha : chi p a = -1)
    (hbig : (r : ℝ) ^ 3 < ((Real.sqrt p - 3) / 2) ^ (p - 1))
    (c : Fin (2 * (degR r * p - 1)) → ℤ)
    (hc : IsIntRelation (degR r * p - 1) (wordOf r a (degR r * p - 1)) c) (hc0 : c ≠ 0) :
    (r : ℤ) + 1 ≤ ∑ j, |c j| := by
  have hdeg1 : 1 ≤ degR r := by unfold degR; have := one_le_sumS (r := r); nlinarith
  have hM2 : 2 ≤ degR r * p - 1 := by
    have : p ≤ degR r * p := Nat.le_mul_of_pos_left p (by omega)
    omega
  obtain ⟨j0, hj0⟩ : ∃ j0, c j0 ≠ 0 := by
    by_contra h; push Not at h; exact hc0 (funext h)
  have := no_short_relation hr hp4 hpK hp ha hbig (resid_of_intRelation hr hM2 hc)
    (j0 := j0) j0.2 (by simp [extZ, j0.2, hj0])
  rwa [sum_abs_extZ] at this


omit [Fact p.Prime] in
/-- Finite integer rational-spanning sets exist, so the spanning heights form a nonempty set. -/
theorem spanningHeights_nonempty (M : ℕ) (w : Fin (3 * M - 1) → Fin 2) :
    (spanningHeights M w).Nonempty := by
  obtain ⟨S, hS⟩ := IsNoetherian.noetherian (kerQ M w)
  have hsc := fun v : Fin (2 * M) → ℚ => exists_int_scale v
  choose d hd wv hwv using hsc
  refine ⟨_, S.image wv, ?_, rfl⟩
  have himg : (fun c : Fin (2 * M) → ℤ => fun j => (c j : ℚ)) '' ((S.image wv : Finset _) : Set _) =
      (fun v => d v • v) '' (S : Set _) := by
    rw [Finset.coe_image, Set.image_image]
    congr 1
    funext v j
    rw [hwv, Pi.smul_apply, smul_eq_mul]
  rw [himg, ← hS]
  apply le_antisymm
  · rw [Submodule.span_le]
    rintro _ ⟨v, hv, rfl⟩
    exact Submodule.smul_mem _ _ (Submodule.subset_span hv)
  · rw [Submodule.span_le]
    intro v hv
    have : v = (d v)⁻¹ • (d v • v) := by rw [smul_smul, inv_mul_cancel₀ (hd v), one_smul]
    rw [this]
    exact Submodule.smul_mem _ _ (Submodule.subset_span ⟨v, hv, rfl⟩)

theorem sum_fin_ext {M : ℕ} (hM : M + 1 ≤ 2 * M) (G : ℕ → ℚ) (v' : Fin (M + 1) → ℚ) :
    ∑ j : Fin (2 * M), G j * (if h : (j : ℕ) < M + 1 then v' ⟨j, h⟩ else 0) =
      ∑ j : Fin (M + 1), G j * v' j := by
  rw [Fin.sum_univ_eq_sum_range (fun j => G j * (if h : j < M + 1 then v' ⟨j, h⟩ else 0)),
    ← Finset.sum_subset (Finset.range_subset_range.mpr hM) (fun j _ hj => by
      rw [dif_neg (by simpa using hj), mul_zero]),
    ← Fin.sum_univ_eq_sum_range (fun j => G j * (if h : j < M + 1 then v' ⟨j, h⟩ else 0))]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  rw [dif_pos j.2]

/-- Every spanning set pays the large direction. -/
theorem spanningHeights_bound (hr : 0 < r) (hp4 : p % 4 = 1) (hpK : p % perK r = 1)
    (hp : 10 ≤ p) {a : ZMod p} (ha : chi p a = -1) :
    ∀ x ∈ spanningHeights (degR r * p - 1) (wordOf r a (degR r * p - 1)),
      ((Real.sqrt p - 3) / 2) ^ (p - 1) ≤ ((2 * (degR r * p - 1) : ℕ) * (x : ℝ)) ^ 3 := by
  set M := degR r * p - 1 with hM
  set w := wordOf r a M
  have hdeg1 : 1 ≤ degR r := by unfold degR; have := one_le_sumS (r := r); nlinarith
  have hM2 : 2 ≤ M := by
    have : p ≤ degR r * p := Nat.le_mul_of_pos_left p (by omega)
    omega
  rintro x ⟨B, hB, rfl⟩
  -- the rational kernel vector with `s = 1`
  have hH := hankel_det_ne_zero hr hp4 hpK hp ha
  set H := hankelQ M w
  set v' := H⁻¹.mulVec (Pi.single (Fin.last M) (1 : ℚ))
  have hHv : H.mulVec v' = Pi.single (Fin.last M) 1 := by
    rw [Matrix.mulVec_mulVec, Matrix.mul_nonsing_inv _ (isUnit_iff_ne_zero.mpr hH),
      Matrix.one_mulVec]
  set V0 : Fin (2 * M) → ℚ := fun j => if h : (j : ℕ) < M + 1 then v' ⟨j, h⟩ else 0
  have hMM : M + 1 ≤ 2 * M := by omega
  have hV0 : V0 ∈ kerQ M w := by
    rw [kerQ, LinearMap.mem_ker, Matrix.mulVecLin_apply]
    funext i
    simp only [Matrix.mulVec, dotProduct, windowQ, Pi.zero_apply, V0]
    rw [sum_fin_ext hMM (fun j => (letter w (i + j) : ℚ)) v']
    have := congrFun hHv ⟨i, by omega⟩
    simp only [Matrix.mulVec, dotProduct, H, hankelQ] at this
    rw [this, Pi.single_apply, if_neg]
    intro h
    have := congrArg Fin.val h
    simp at this
    omega
  set sLin : (Fin (2 * M) → ℚ) →ₗ[ℚ] ℚ :=
    { toFun := fun v => ∑ j : Fin (2 * M), (eword r a (M + (j : ℕ)) : ℚ) * v j
      map_add' := by intro u v; simp [mul_add, Finset.sum_add_distrib]
      map_smul' := by
        intro t v; simp [Finset.mul_sum]; exact Finset.sum_congr rfl (fun _ _ => by ring) }
  have hsV0 : sLin V0 = 1 := by
    show ∑ j : Fin (2 * M), (eword r a (M + (j : ℕ)) : ℚ) * V0 j = 1
    simp only [V0]
    rw [sum_fin_ext hMM (fun j => (eword r a (M + j) : ℚ)) v']
    have := congrFun hHv (Fin.last M)
    simp only [Matrix.mulVec, dotProduct, H, hankelQ, Fin.val_last, Pi.single_eq_same] at this
    rw [← this]
    refine Finset.sum_congr rfl (fun j _ => ?_)
    have hj := j.isLt
    rw [letter_wordOf_q hr a M (n := M + (j : ℕ)) (by omega)]
  -- some member of `B` has nonzero next residual
  obtain ⟨c, hcB, hcs⟩ : ∃ c ∈ B, sLin (fun j => (c j : ℚ)) ≠ 0 := by
    by_contra hall
    push Not at hall
    have hle : Submodule.span ℚ ((fun c : Fin (2 * M) → ℤ => fun j => (c j : ℚ)) '' (B : Set _))
        ≤ LinearMap.ker sLin := by
      rw [Submodule.span_le]
      rintro _ ⟨c, hc, rfl⟩
      exact hall c hc
    rw [hB] at hle
    have := hle hV0
    rw [LinearMap.mem_ker, hsV0] at this
    exact one_ne_zero this
  have hcker : (fun j => (c j : ℚ)) ∈ kerQ M w := by
    rw [← hB]; exact Submodule.subset_span ⟨c, hcB, rfl⟩
  have hrel : IsIntRelation M w c := by
    intro i
    rw [kerQ, LinearMap.mem_ker, Matrix.mulVecLin_apply] at hcker
    have := congrFun hcker i
    simp only [Matrix.mulVec, dotProduct, windowQ, Pi.zero_apply] at this
    exact_mod_cast this
  have hz := resid_of_intRelation hr hM2 hrel
  have hs : resid r a (extZ c) (2 * M) M ≠ 0 := by
    intro h0
    apply hcs
    show ∑ j : Fin (2 * M), (eword r a (M + (j : ℕ)) : ℚ) * (c j : ℚ) = 0
    unfold resid at h0
    rw [sum_extZ] at h0
    have : ∑ j : Fin (2 * M), (eword r a (M + (j : ℕ)) : ℚ) * (c j : ℚ) =
        ((∑ j : Fin (2 * M), c j * eword r a (M + (j : ℕ)) : ℤ) : ℚ) := by
      push_cast
      exact Finset.sum_congr rfl (fun j _ => by ring)
    rw [this, h0, Int.cast_zero]
  have hb := height_bound hr hp4 hpK hp ha (c := extZ c) (L := 2 * M) hz hs
  rw [sum_abs_extZ] at hb
  refine hb.trans (pow_le_pow_left₀ (by positivity) ?_ 3)
  have hsum : ∑ j, |c j| ≤ ∑ _j : Fin (2 * M), ((B.sup fun c => Finset.univ.sup fun j => (c j).natAbs : ℕ) : ℤ) := by
    refine Finset.sum_le_sum (fun j _ => ?_)
    rw [Int.abs_eq_natAbs]
    have h1 : (c j).natAbs ≤ Finset.univ.sup fun j => (c j).natAbs :=
      Finset.le_sup (f := fun j => (c j).natAbs) (Finset.mem_univ j)
    have h2 := Finset.le_sup (f := fun c : Fin (2 * M) → ℤ => Finset.univ.sup fun j => (c j).natAbs) hcB
    exact_mod_cast h1.trans h2
  rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul] at hsum
  have : ((∑ j, |c j| : ℤ) : ℝ) ≤ ((2 * M : ℕ) : ℝ) *
      ((B.sup fun c => Finset.univ.sup fun j => (c j).natAbs : ℕ) : ℝ) := by
    exact_mod_cast hsum
  exact this

end Interface

/-! Choice of primes and the claim -/

section Assembly

theorem two_le_perK {r : ℕ} (hr : 0 < r) : 2 ≤ perK r := by
  unfold perK
  have h1 : per r 0 ≤ ∏ k ∈ range r, per r k :=
    Finset.single_le_prod' (fun k _ => (per_pos k)) (Finset.mem_range.mpr hr)
  have := two_le_per (r := r) 0
  nlinarith

/-- Primes `p ≡ 1 (mod 4K)` beyond any bound. -/
theorem exists_good_prime {r : ℕ} (hr : 0 < r) (E : ℝ) :
    ∃ p : ℕ, p.Prime ∧ p % 4 = 1 ∧ p % perK r = 1 ∧ 10 ≤ p ∧ (2 * E + 3) ^ 2 ≤ (p : ℝ) := by
  have hK := two_le_perK hr
  obtain ⟨p, hp, hNp, hmod⟩ := Nat.exists_prime_gt_modEq_one (⌈(2 * E + 3) ^ 2⌉₊ + 10)
    (k := 4 * perK r) (by omega)
  have h1 : p % (4 * perK r) = 1 := by
    rw [hmod, Nat.mod_eq_of_lt (by omega)]
  refine ⟨p, hp, ?_, ?_, by omega, ?_⟩
  · rw [← Nat.mod_mod_of_dvd p (dvd_mul_right 4 (perK r)), h1]
  · rw [← Nat.mod_mod_of_dvd p (dvd_mul_left (perK r) 4), h1, Nat.mod_eq_of_lt (by omega)]
  · have := Nat.le_ceil ((2 * E + 3) ^ 2)
    have : ((⌈(2 * E + 3) ^ 2⌉₊ + 10 : ℕ) : ℝ) < p := by exact_mod_cast hNp
    push_cast at this
    linarith

/-- The per-prime package: the word, its nonsingular Hankel matrix, the relation cutoff and
the height inequality. -/
theorem package {r : ℕ} (hr : 0 < r) {p : ℕ} (hp : p.Prime) (hp4 : p % 4 = 1)
    (hpK : p % perK r = 1) (hp10 : 10 ≤ p)
    (hbig : (r : ℝ) ^ 3 < ((Real.sqrt p - 3) / 2) ^ (p - 1)) :
    ∃ w : Fin (3 * (degR r * p - 1) - 1) → Fin 2,
      (hankelQ (degR r * p - 1) w).det ≠ 0 ∧
      (∀ c : Fin (2 * (degR r * p - 1)) → ℤ, IsIntRelation (degR r * p - 1) w c → c ≠ 0 →
        (r : ℤ) + 1 ≤ ∑ j, |c j|) ∧
      ((Real.sqrt p - 3) / 2) ^ (p - 1) ≤
        ((2 * (degR r * p - 1) : ℕ) * (spanningHeight (degR r * p - 1) w : ℝ)) ^ 3 := by
  have := Fact.mk hp
  obtain ⟨a, ha⟩ := quadraticChar_exists_neg_one (ringChar_ne_two (p := p) (by omega))
  refine ⟨wordOf r a (degR r * p - 1), hankel_det_ne_zero hr hp4 hpK hp10 ha,
    fun c hc hc0 => no_short_relation_word hr hp4 hpK hp10 ha hbig c hc hc0, ?_⟩
  exact spanningHeights_bound hr hp4 hpK hp10 ha _
    (Nat.sInf_mem (spanningHeights_nonempty _ _))

theorem alpha_ge {E : ℝ} (hE : 0 ≤ E) {p : ℕ} (h : (2 * E + 3) ^ 2 ≤ (p : ℝ)) :
    E ≤ (Real.sqrt p - 3) / 2 := by
  have : 2 * E + 3 ≤ Real.sqrt p := by
    rw [← Real.sqrt_sq (show 0 ≤ 2 * E + 3 by linarith)]
    exact Real.sqrt_le_sqrt h
  linarith

end Assembly

theorem claim : statement := by
  intro Q hQ
  set r := (2 * Q - 2).toNat with hrdef
  have hr2 : 2 ≤ r := by omega
  have hr : 0 < r := by omega
  have hrQ : (r : ℤ) + 1 = 2 * Q - 1 := by omega
  set E : ℕ → ℝ := fun k => Real.exp (6 * degR r * (k + 2)) with hE
  choose pk hpk using fun k => exists_good_prime hr (E k)
  have hdeg : (r : ℝ) ≤ degR r := by
    have := one_le_sumS (r := r)
    unfold degR
    exact_mod_cast Nat.le_mul_of_pos_right r (by omega)
  have hE1 : ∀ k, 1 + 6 * (degR r : ℝ) * (k + 2) ≤ E k := by
    intro k
    have := Real.add_one_le_exp (6 * (degR r : ℝ) * (k + 2))
    simp only [hE]; linarith
  have hEpos : ∀ k, 0 < E k := fun k => Real.exp_pos _
  have hα : ∀ k, E k ≤ (Real.sqrt (pk k) - 3) / 2 :=
    fun k => alpha_ge (hEpos k).le (hpk k).2.2.2.2
  have hbig : ∀ k, (r : ℝ) ^ 3 < ((Real.sqrt (pk k) - 3) / 2) ^ (pk k - 1) := by
    intro k
    have hk0 : (0 : ℝ) ≤ k := Nat.cast_nonneg k
    have hrE : (r : ℝ) < E k := by
      have := hE1 k
      nlinarith
    have h1 : (r : ℝ) < (Real.sqrt (pk k) - 3) / 2 := lt_of_lt_of_le hrE (hα k)
    have h1' : (1 : ℝ) ≤ (Real.sqrt (pk k) - 3) / 2 := by
      have : (1 : ℝ) ≤ r := by exact_mod_cast hr
      linarith
    calc (r : ℝ) ^ 3 < ((Real.sqrt (pk k) - 3) / 2) ^ 3 :=
          pow_lt_pow_left₀ h1 (by positivity) (by norm_num)
      _ ≤ ((Real.sqrt (pk k) - 3) / 2) ^ (pk k - 1) :=
          pow_le_pow_right₀ h1' (by have := (hpk k).2.2.2.1; omega)
  choose w hw using fun k =>
    package hr (hpk k).1 (hpk k).2.1 (hpk k).2.2.1 (hpk k).2.2.2.1 (hbig k)
  refine ⟨fun k => degR r * pk k - 1, w, ?_, fun k => (hw k).1, ?_, ?_⟩
  · -- `M_k → ∞`
    refine Filter.tendsto_atTop_mono (fun k => ?_) Filter.tendsto_id
    have hp := (hpk k).2.2.2.2
    have h1 := hE1 k
    have hk0 : (0 : ℝ) ≤ k := Nat.cast_nonneg k
    have hdg : (1 : ℝ) ≤ degR r := le_trans (by exact_mod_cast hr) hdeg
    have : (k : ℝ) + 1 < pk k := by nlinarith [hEpos k]
    have : k + 1 < pk k := by exact_mod_cast this
    have : pk k ≤ degR r * pk k := Nat.le_mul_of_pos_left _ (by exact_mod_cast
      (show (0 : ℝ) < degR r by linarith))
    simp only [id]
    omega
  · intro k c hc hc0
    rw [← hrQ]
    exact (hw k).2.1 c hc hc0
  · -- `log(h_k)/M_k → ∞`
    refine Filter.tendsto_atTop_mono (fun k => ?_) tendsto_natCast_atTop_atTop
    have hw3 := (hw k).2.2
    set p := pk k with hpdef
    set h := spanningHeight (degR r * p - 1) (w k)
    have hp10 : 10 ≤ p := (hpk k).2.2.2.1
    have hdg1 : 1 ≤ degR r := by
      unfold degR; have := one_le_sumS (r := r); nlinarith
    have hMn : p ≤ degR r * p := Nat.le_mul_of_pos_left p (by omega)
    have hMc : ((degR r * p - 1 : ℕ) : ℝ) = (degR r : ℝ) * p - 1 := by
      rw [Nat.cast_sub (by omega)]; push_cast; ring
    have h2Mc : ((2 * (degR r * p - 1) : ℕ) : ℝ) = 2 * ((degR r : ℝ) * p - 1) := by
      rw [Nat.cast_mul, hMc]; push_cast; ring
    have hpc : ((p - 1 : ℕ) : ℝ) = (p : ℝ) - 1 := by
      rw [Nat.cast_sub (by omega)]; push_cast; ring
    have hEp : E k ^ (p - 1) ≤ ((Real.sqrt p - 3) / 2) ^ (p - 1) :=
      pow_le_pow_left₀ (hEpos k).le (hα k) _
    have hpos : 0 < E k ^ (p - 1) := pow_pos (hEpos k) _
    set X := ((2 * (degR r * p - 1) : ℕ) : ℝ) * (h : ℝ) with hX
    have hX3 : E k ^ (p - 1) ≤ X ^ 3 := hEp.trans hw3
    have hP : (10 : ℝ) ≤ p := by exact_mod_cast hp10
    have hDg : (1 : ℝ) ≤ degR r := by exact_mod_cast hdg1
    have hMpos : (0 : ℝ) < (degR r : ℝ) * p - 1 := by nlinarith
    have hhpos : (0 : ℝ) < h := by
      rcases Nat.eq_zero_or_pos h with h0 | h0
      · exfalso
        rw [hX, h0, Nat.cast_zero, mul_zero] at hX3
        rw [zero_pow (by norm_num)] at hX3
        linarith
      · exact_mod_cast h0
    have hXpos : 0 < X := by rw [hX, h2Mc]; positivity
    have hlog := Real.log_le_log hpos hX3
    rw [Real.log_pow, Real.log_pow, hX, Real.log_mul (by rw [h2Mc]; positivity) hhpos.ne',
      hE, Real.log_exp, hpc, h2Mc] at hlog
    have hl2 := Real.log_le_sub_one_of_pos (show (0 : ℝ) < 2 * ((degR r : ℝ) * p - 1) by
      positivity)
    have hk0 : (0 : ℝ) ≤ k := Nat.cast_nonneg k
    have hmain : (k : ℝ) * ((degR r : ℝ) * p - 1) ≤ Real.log h := by
      push_cast at hlog
      nlinarith [mul_nonneg (mul_nonneg (by linarith : (0 : ℝ) ≤ degR r) hk0)
        (by linarith : (0 : ℝ) ≤ p - 2), mul_nonneg (by linarith : (0 : ℝ) ≤ degR r)
        (by linarith : (0 : ℝ) ≤ p - 2)]
    show (k : ℝ) ≤ Real.log h / ((degR r * p - 1 : ℕ) : ℝ)
    rw [hMc, le_div_iff₀ hMpos]
    exact hmain

end Collatz.L11402
