/-
Collatz/G0Cycles/L2005_ConstantHeightNormalizedReturnRing/Proof.lean --
proof of claim L2005.

Wiki claim: wiki/theory/g0_cycles/L2005_constant_height_normalized_return_ring
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Coordinates: set `y = (l - sigma)/F`, `Y = B y` and `Z = G sigma - y`; a
  normal step sends `(Y, Z)` to `(3 Y, 3 Z + G)/2^(alpha_i)` and a
  reversal swaps the outputs (`y`, `Y`, `Z`, `orient_step`, `step`,
  `transport`, `half_turn`).
* Run equations: iterating over one run gives the return equation and the
  inverse formulas, and over a full period the odd number of swaps and
  `2^a > 3^t` give positivity (`run_evol`, `y_run`, `Y_run`, `Z_next`,
  `Z_prev`, `ring_eq`, `inverse_eq`, `y_pos`).
* Denominators: the gcd identity makes `F` and `(2^a + B 3^t)/G` coprime,
  and with both multipliers and the full-period equation every `c_k` has
  the common reduced denominator of the `x_i` (`gcd_id`, `Clears`,
  `clears_iff`, `clear_y`, `clear_Z`, `den_x`, `den_c`).
* Numerators and valuation: reducing the run equations mod 2 and mod 3
  gives the numerator claims, the denominator equality gives the
  integrality equivalence, and `l_k - sigma_k = F 2^(E_k) c_k` gives the
  valuation (`d_odd`, `x_odd`, `c_odd`, `c_three`, `integer_iff`,
  `integral_iff`, `val_diff`, `conclusion`).
-/
import Collatz.G0Cycles.L2005_ConstantHeightNormalizedReturnRing.Statement

namespace Collatz.L2005
namespace Proof

open Source
variable (S : Source)

private theorem hr : 0 < S.r := by
  obtain ⟨j, hj⟩ := S.R_odd
  change 0 < S.R.card
  omega

private theorem ht : 0 < S.t := by
  have h := Finset.card_le_card S.R_sub
  simp only [Finset.card_range] at h
  change S.r ≤ S.t at h
  have := hr S
  omega

private theorem ha : 0 < S.a := by
  have h : 3 ^ S.t < 2 ^ S.a := S.D_pos
  by_contra! he
  rw [show S.a = 0 by omega, pow_zero] at h
  have : 0 < 3 ^ S.t := by positivity
  omega

private theorem hDM : 0 < S.D * S.M := by
  have h : 3 ^ S.t < 2 ^ S.a := S.D_pos
  unfold D M
  exact Nat.mul_pos (by omega) (by positivity)

private theorem b_large : 1 < S.B := by
  exact one_lt_pow₀ (by decide : 1 < (2:ℕ)) (show S.H ≠ 0 by have := S.H_pos; omega)

private theorem c_factor : S.C = (S.B+1)*(S.B-1) := by
  have h := b_large S
  unfold C
  zify [show 1 ≤ S.B^2 by nlinarith, show 1 ≤ S.B by omega]
  ring

private def K := 2 ^ S.a + S.B * 3 ^ S.t

private theorem gcd_id : S.G = Nat.gcd S.C (K S) := by
  have hb := b_large S
  have he : 2 ∣ S.B := dvd_pow_self _ (show S.H ≠ 0 by have := S.H_pos; omega)
  have hcop : Nat.Coprime (S.B+1) (S.B-1) := by
    rw [show S.B+1 = 2+(S.B-1) by omega, Nat.coprime_add_self_left]
    rw [Nat.coprime_two_left, Nat.odd_iff]
    omega
  have hd : 3 ^ S.t ≤ 2 ^ S.a := S.D_pos.le
  have h1 : K S = S.D + 3^S.t*(S.B+1) := by
    unfold K D
    rw [Nat.mul_add, Nat.mul_one, Nat.mul_comm (3^S.t)]
    omega
  have h2 : K S = S.M + 3^S.t*(S.B-1) := by
    unfold K M
    have h := Nat.sub_add_cancel (show 1 ≤ S.B by omega)
    calc
      _ = 2^S.a + ((S.B-1)+1)*3^S.t := by rw [h]
      _ = _ := by ring
  rw [c_factor, hcop.mul_gcd]
  unfold G
  congr 1
  · rw [h1, Nat.gcd_add_mul_right_right]
  · rw [h2, Nat.gcd_add_mul_right_right]

private theorem g_dvd_c : S.G ∣ S.C := gcd_id S ▸ Nat.gcd_dvd_left _ _
private theorem g_dvd_k : S.G ∣ K S := gcd_id S ▸ Nat.gcd_dvd_right _ _
private theorem fg : S.F * S.G = S.C := Nat.div_mul_cancel (g_dvd_c S)
private theorem hcpos : 0 < S.C := by rw [c_factor]; have := b_large S; exact Nat.mul_pos (by omega) (by omega)
private theorem hf : 0 < S.F := Nat.pos_of_dvd_of_pos (dvd_of_mul_right_eq _ (fg S)) (hcpos S)
private theorem hg : 0 < S.G := Nat.pos_of_dvd_of_pos (g_dvd_c S) (hcpos S)

private theorem dm_six : (S.D*S.M).Coprime 6 := by
  have h2 : 2 ∣ 2^S.a := dvd_pow_self _ (ha S).ne'
  have h3 : 3 ∣ 3^S.t := dvd_pow_self _ (ht S).ne'
  have hv := Nat.odd_iff.mp ((by decide : Odd (3:ℕ)).pow : Odd (3^S.t))
  have hu := Nat.prime_three.coprime_iff_not_dvd.mp ((by decide : Nat.Coprime 3 2).pow_right S.a)
  have h : 3 ^ S.t ≤ 2 ^ S.a := S.D_pos.le
  rw [show 6=2*3 by decide, Nat.coprime_mul_iff_left]
  unfold D M
  constructor <;>
    rw [Nat.coprime_mul_iff_right, Nat.coprime_two_right, Nat.odd_iff,
      Nat.coprime_comm, Nat.prime_three.coprime_iff_not_dvd] <;> omega

private theorem g_six : S.G.Coprime 6 :=
  (dm_six S).of_dvd_left (Nat.mul_dvd_mul (Nat.gcd_dvd_right _ _) (Nat.gcd_dvd_right _ _))

private theorem f_odd : Odd S.F := by
  have h : 2 ∣ S.B := dvd_pow_self _ (show S.H ≠ 0 by have := S.H_pos; omega)
  have h' : 2 ∣ S.B^2 := h.trans (dvd_pow_self _ (by decide))
  have hc : S.C.Coprime 2 := by
    rw [Nat.coprime_two_right, Nat.odd_iff, C]
    have := b_large S
    have : 1 ≤ S.B^2 := by nlinarith
    omega
  exact Nat.coprime_two_right.mp (hc.of_dvd_left (dvd_of_mul_right_eq _ (fg S)))

/-! ### Rotation of the doubled word -/

private theorem range_sum (g : ℕ → ℕ) (n : ℕ) :
    ((List.range n).map g).sum = ∑ i ∈ Finset.range n, g i := by
  induction n with
  | zero => simp
  | succ n ih => simp [List.range_succ, Finset.sum_range_succ, ih]

private theorem ef_sum (i : ℕ) : S.e i + S.f i = S.α i + S.α i := by
  by_cases h : i ∈ S.R
  · have := S.R_gt _ h
    cases hs : S.pos i <;> simp [e,f,h,hs] <;> omega
  · simp [e,f,h]

private theorem ef_pos {i : ℕ} (hi : i < S.t) : 0 < S.e i ∧ 0 < S.f i := by
  have hp := S.α_pos i hi
  by_cases h : i ∈ S.R
  · have := S.R_gt _ h
    cases hs : S.pos i <;> simp [e,f,h,hs] <;> omega
  · simp [e,f,h,hp]

private theorem w_len : S.w.length = 2*S.t := by simp [w, two_mul]

private theorem w_sum : S.w.sum = 2*S.a := by
  simp only [w, List.sum_append, range_sum, ← Finset.sum_add_distrib, ef_sum]
  simp [a, Finset.sum_add_distrib, two_mul]

private theorem w_e {i : ℕ} (h : i < S.t) :
    S.w[i]'(by rw [w_len]; omega) = S.e i := by
  simp [w, List.getElem_append_left (by simpa using h : i < ((List.range S.t).map S.e).length)]

private theorem w_f {i : ℕ} (h : i < S.t) :
    S.w[i+S.t]'(by rw [w_len]; omega) = S.f i := by
  simp [w, List.getElem_append_right (by simp : ((List.range S.t).map S.e).length ≤ i+S.t)]

private theorem w_pos {i : ℕ} (h : i < S.w.length) : 0 < S.w[i] := by
  by_cases hi : i < S.t
  · rw [w_e S hi]; exact (ef_pos S hi).1
  · have h' : i-S.t < S.t := by rw [w_len] at h; omega
    convert (w_f S h').symm ▸ (ef_pos S h').2 using 1
    simp [Nat.sub_add_cancel (by omega : S.t ≤ i)]

private theorem rho_cons (b : ℕ) (v : List ℕ) :
    rho (b::v) = 3^v.length + 2^b * rho v := by
  unfold rho
  rw [List.length_cons, Finset.sum_range_succ', Finset.mul_sum]
  simp only [List.take_zero, List.sum_nil, pow_zero, mul_one, Nat.add_sub_cancel,
    Nat.sub_zero, List.take_succ_cons, List.sum_cons, pow_add]
  rw [add_comm]
  congr 1
  apply Finset.sum_congr rfl
  intro i hi
  have h := Finset.mem_range.mp hi
  rw [show v.length - (i+1) = v.length-1-i by omega]
  ring

private theorem rho_snoc (v : List ℕ) (b : ℕ) :
    rho (v++[b]) = 3*rho v + 2^v.sum := by
  induction v with
  | nil => simp [rho]
  | cons a v ih =>
    rw [List.cons_append, rho_cons, ih, rho_cons]
    simp [pow_add, pow_succ, List.sum_cons]
    ring

private theorem x_cross (i : ℕ) (h : i < S.w.length) :
    (2:ℚ)^S.w[i] * S.x (i+1) = 3*S.x i + 1 := by
  have hlen : 0 < (S.w.rotate i).length := by simpa using (show 0 < S.w.length by omega)
  obtain ⟨b,v,hv⟩ := List.exists_cons_of_length_pos hlen
  have hb : b = S.w[i] := by
    have hh : (S.w.rotate i)[0] = b := by simp [hv]
    simpa [Nat.mod_eq_of_lt h] using hh.symm
  have hsm := (S.w.rotate_perm i).sum_eq
  rw [hv, List.sum_cons, w_sum] at hsm
  have hln : v.length+1 = 2*S.t := by simpa only [List.length_cons, List.length_rotate, w_len] using congrArg List.length hv.symm
  have hd : ((S.D*S.M : ℕ):ℚ) = (2:ℚ)^(b+v.sum) - 3^(v.length+1) := by
    rw [hsm,hln, Nat.cast_mul, D,M,Nat.cast_sub (show 3^S.t ≤ 2^S.a from S.D_pos.le)]
    push_cast
    rw [two_mul,two_mul,pow_add,pow_add]
    ring
  have hn : ((S.D*S.M : ℕ):ℚ) ≠ 0 := by exact_mod_cast (hDM S).ne'
  unfold x
  rw [← List.rotate_rotate, hv, show (b::v).rotate 1 = v++[b] by simp, rho_snoc, rho_cons, ← hb]
  field_simp [hn]
  push_cast
  push_cast at hd
  rw [pow_add,pow_succ] at hd
  linarith only [hd]

private theorem x_positive (i : ℕ) : 0 < S.x i := by
  have hlen : 0 < (S.w.rotate i).length := by rw [List.length_rotate,w_len]; have := ht S; omega
  obtain ⟨b,v,hv⟩ := List.exists_cons_of_length_pos hlen
  unfold x
  rw [hv,rho_cons]
  exact div_pos (by positivity) (by exact_mod_cast hDM S)

private theorem x_wrap : S.x (2*S.t) = S.x 0 := by simp [x, ← w_len S]

private theorem sign_succ (i : ℕ) :
    S.pos (i+1) = if i ∈ S.R then !(S.pos i) else S.pos i := by
  unfold pos
  by_cases h : i ∈ S.R
  · have he : S.R.filter (· < i+1) = insert i (S.R.filter (· < i)) := by
      ext j
      simp only [Finset.mem_insert, Finset.mem_filter]
      constructor
      · rintro ⟨a,b⟩
        by_cases hj : j=i
        · exact Or.inl hj
        · exact Or.inr ⟨a, by omega⟩
      · rintro (rfl | ⟨a,b⟩)
        · exact ⟨h, by omega⟩
        · exact ⟨a, by omega⟩
    rw [he, Finset.card_insert_of_notMem (by simp), ite_eq_left h]
    apply Bool.eq_iff_iff.mpr
    simp
    omega
  · have he : S.R.filter (· < i+1) = S.R.filter (· < i) := by
      ext j
      simp only [Finset.mem_filter]
      constructor
      · rintro ⟨a,b⟩
        exact ⟨a, by have : j ≠ i := fun e => h (e ▸ a); omega⟩
      · rintro ⟨a,b⟩
        exact ⟨a, by omega⟩
    rw [he, ite_eq_right h]

private theorem orient_wrap : S.l S.t = S.l 0 ∧ S.sig S.t = S.sig 0 := by
  have he : S.R.filter (· < S.t) = S.R := Finset.filter_true_of_mem fun i hi => Finset.mem_range.mp (S.R_sub hi)
  have hmod := Nat.odd_iff.mp S.R_odd
  simp [l,sig,pos,he,hmod, ← two_mul,x_wrap]

private theorem orient_mod {i : ℕ} (hi : i ≤ S.t) :
    S.l (i%S.t) = S.l i ∧ S.sig (i%S.t) = S.sig i := by
  rcases hi.lt_or_eq with h | rfl
  · simp [Nat.mod_eq_of_lt h]
  · simpa using And.intro (orient_wrap S).1.symm (orient_wrap S).2.symm

/-! ### Coordinates on the oriented pair

Write `y = (l - σ) / F`, `Y = B y`, and `Z = G σ - y`. Each step multiplies
both coordinates by three and adds `G` to the second. A reversal then exchanges
the coordinates. In both cases the common divisor is `2 ^ αᵢ`.
-/

private def large (n : ℕ) := S.l (n%S.t)
private def small (n : ℕ) := S.sig (n%S.t)
private def y (n : ℕ) : ℚ := (large S n - small S n) / S.F
private def Y (n : ℕ) : ℚ := S.B * y S n
private def Z (n : ℕ) : ℚ := S.G * small S n - y S n

private theorem orient_step (n : ℕ) :
    let i := n % S.t
    if i ∈ S.R then
      (2:ℚ)^(S.α i) * large S (n+1) = S.B*(3*small S n+1) ∧
      (2:ℚ)^(S.α i) * S.B * small S (n+1) = 3*large S n+1
    else
      (2:ℚ)^(S.α i) * large S (n+1) = 3*large S n+1 ∧
      (2:ℚ)^(S.α i) * small S (n+1) = 3*small S n+1 := by
  let i := n % S.t
  have hi : i < S.t := Nat.mod_lt _ (ht S)
  have he := x_cross S i (by rw [w_len]; omega)
  have hf' := x_cross S (i+S.t) (by rw [w_len]; omega)
  rw [w_e S hi] at he
  rw [w_f S hi, show i+S.t+1=i+1+S.t by omega] at hf'
  have hm : (n+1)%S.t = (i+1)%S.t := (Nat.mod_add_mod _ _ _).symm
  dsimp only
  simp only [large,small,hm, (orient_mod S (by omega : i+1 ≤ S.t)).1,
    (orient_mod S (by omega : i+1 ≤ S.t)).2]
  change (if i ∈ S.R then
    (2:ℚ)^S.α i*S.l (i+1)=S.B*(3*S.sig i+1) ∧
    (2:ℚ)^S.α i*S.B*S.sig (i+1)=3*S.l i+1 else
    (2:ℚ)^S.α i*S.l (i+1)=3*S.l i+1 ∧ (2:ℚ)^S.α i*S.sig (i+1)=3*S.sig i+1)
  by_cases hr' : i ∈ S.R
  · have hh := S.R_gt _ hr'
    have hp : (2:ℚ)^S.α i = 2^(S.α i-S.H) * 2^S.H := by
      rw [← pow_add, Nat.sub_add_cancel hh.le]
    cases hs : S.pos i <;>
      simp [e,f,l,sig,hr',hs,sign_succ, B, pow_add] at he hf' ⊢ <;>
      constructor <;> first | assumption | (rw [hp]; linarith only [he,hf',congrArg (fun z : ℚ => 2^S.H*z) he,congrArg (fun z : ℚ => 2^S.H*z) hf'])
  · cases hs : S.pos i <;> simp [e,f,l,sig,hr',hs,sign_succ] at he hf' ⊢ <;> exact ⟨by assumption,by assumption⟩

private theorem f_y (n : ℕ) : (S.F:ℚ)*y S n = large S n - small S n := by
  unfold y
  field_simp [show (S.F:ℚ) ≠ 0 by exact_mod_cast (hf S).ne']

private theorem fY (n : ℕ) : (S.F:ℚ)*Y S n = S.B*(large S n - small S n) := by
  unfold Y
  rw [mul_left_comm, f_y]

private theorem fg_rat : (S.F:ℚ)*S.G = (S.B:ℚ)^2 - 1 := by
  have h : 1 ≤ S.B^2 := by have := b_large S; nlinarith
  exact_mod_cast (show S.F*S.G = S.B^2-1 from fg S)

private theorem fZ (n : ℕ) : (S.F:ℚ)*Z S n = (S.B:ℚ)^2*small S n - large S n := by
  unfold Z
  rw [mul_sub, ← mul_assoc, fg_rat, f_y]
  ring

private theorem step (n : ℕ) :
    let p := (2:ℚ)^S.α (n%S.t)
    if n%S.t ∈ S.R then
      p*Y S (n+1) = 3*Z S n+S.G ∧ p*Z S (n+1) = 3*Y S n
    else
      p*Y S (n+1) = 3*Y S n ∧ p*Z S (n+1) = 3*Z S n+S.G := by
  have h := orient_step S n
  have fn : (S.F:ℚ) ≠ 0 := by exact_mod_cast (hf S).ne'
  dsimp only at h ⊢
  split at h <;> rename_i hc <;> simp only [hc, ite_true, ite_false] <;>
    obtain ⟨h₁,h₂⟩ := h <;> constructor <;> apply mul_left_cancel₀ fn <;>
    simp only [mul_add, mul_left_comm (S.F:ℚ), fY,fZ,fg_rat]
  · linear_combination (S.B:ℚ)*h₁ - h₂
  · linear_combination (S.B:ℚ)*h₂ - h₁
  · linear_combination (S.B:ℚ)*h₁ - (S.B:ℚ)*h₂
  · linear_combination (S.B:ℚ)^2*h₂ - h₁

private def positions (n m : ℕ) := (List.range m).map fun j => (n+j)%S.t
private def word (n m : ℕ) := (positions S n m).map S.α
private def total (n m : ℕ) := (word S n m).sum
private def countRev (n m : ℕ) := ((positions S n m).map fun i => if i ∈ S.R then 1 else 0).sum

private theorem word_succ (n m : ℕ) :
    word S n (m+1) = word S n m ++ [S.α ((n+m)%S.t)] := by
  simp [word,positions,List.range_succ]

private theorem total_succ (n m : ℕ) :
    total S n (m+1) = total S n m + S.α ((n+m)%S.t) := by simp [total,word_succ]

private theorem count_succ (n m : ℕ) :
    countRev S n (m+1) = countRev S n m + (if (n+m)%S.t ∈ S.R then 1 else 0) := by
  simp [countRev,positions,List.range_succ]

private theorem full_positions (n : ℕ) :
    positions S n S.t = (List.range S.t).rotate n := by
  apply List.ext_getElem
  · simp [positions]
  · intro j h₁ h₂
    simp [positions, Nat.add_comm]

private theorem full_data (n : ℕ) : total S n S.t = S.a ∧ countRev S n S.t = S.r := by
  have he : {i ∈ Finset.range S.t | i ∈ S.R} = S.R := by ext; simp [and_iff_right_of_imp (fun h => Finset.mem_range.mp (S.R_sub h))]
  have h := (List.range S.t).rotate_perm n
  constructor
  · unfold total word
    rw [full_positions,(h.map S.α).sum_eq, range_sum, a]
  · unfold countRev
    rw [full_positions,(h.map _).sum_eq,range_sum,Finset.sum_boole,he]
    rfl

-- Each coordinate after m steps has the original coordinate times 3^m,
-- plus a nonnegative integral multiple of G, after clearing the power of two.
private theorem transport (n m : ℕ) :
    ∃ j k : ℕ, (m > 0 → 0 < j+k) ∧
    (2:ℚ)^total S n m*Y S (n+m) =
      3^m*(if countRev S n m % 2 = 0 then Y S n else Z S n) + S.G*j ∧
    (2:ℚ)^total S n m*Z S (n+m) =
      3^m*(if countRev S n m % 2 = 0 then Z S n else Y S n) + S.G*k := by
  induction m with
  | zero => exact ⟨0,0,by simp,by simp [total,word,positions,countRev],by simp [total,word,positions,countRev]⟩
  | succ m ih =>
    obtain ⟨j,k,_,hY,hZ⟩ := ih
    have h := step S (n+m)
    dsimp only at h
    rw [total_succ,count_succ,pow_add,pow_succ, ← Nat.add_assoc n m 1]
    by_cases hm : (n+m)%S.t ∈ S.R
    · rw [ite_eq_left hm] at h ⊢
      obtain ⟨h₁,h₂⟩ := h
      refine ⟨3*k+2^total S n m,3*j,fun _ => by positivity,?_,?_⟩
      · push_cast
        have he : (countRev S n m + 1)%2=0 ↔ ¬ countRev S n m%2=0 := by omega
        rw [if_congr he rfl rfl, ite_not]
        linear_combination (2:ℚ)^total S n m*h₁ + 3*hZ
      · push_cast
        have he : (countRev S n m + 1)%2=0 ↔ ¬ countRev S n m%2=0 := by omega
        rw [if_congr he rfl rfl, ite_not]
        linear_combination (2:ℚ)^total S n m*h₂ + 3*hY
    · rw [ite_eq_right hm] at h ⊢
      obtain ⟨h₁,h₂⟩ := h
      refine ⟨3*j,3*k+2^total S n m,fun _ => by positivity,?_,?_⟩ <;> simp only [add_zero]
      · push_cast
        linear_combination (2:ℚ)^total S n m*h₁ + 3*hY
      · push_cast
        linear_combination (2:ℚ)^total S n m*h₂ + 3*hZ

private theorem half_turn (n : ℕ) :
    ∃ j k : ℕ, 0 < j+k ∧
      (2:ℚ)^S.a*Y S n = 3^S.t*Z S n+S.G*j ∧
      (2:ℚ)^S.a*Z S n = 3^S.t*Y S n+S.G*k := by
  obtain ⟨j,k,hp,h₁,h₂⟩ := transport S n S.t
  have ho : S.r % 2 = 1 := Nat.odd_iff.mp S.R_odd
  simp only [(full_data S n).1,(full_data S n).2,ho,show ¬ (1:ℕ)=0 by decide,ite_false,
    Y,Z,y,large,small,Nat.add_mod_right] at h₁ h₂
  exact ⟨j,k,hp (ht S),h₁,h₂⟩

private theorem y_pos (n : ℕ) : 0 < y S n := by
  obtain ⟨j,k,hpos,h₁,h₂⟩ := half_turn S n
  have hd : (3:ℚ)^S.t < 2^S.a := by exact_mod_cast (show 3^S.t < 2^S.a from S.D_pos)
  have hp : (0:ℚ) < 2^S.a*2^S.a - 3^S.t*3^S.t := by
    nlinarith only [mul_pos (sub_pos.mpr hd) (show 0 < (2:ℚ)^S.a+3^S.t by positivity)]
  have hG : (0:ℚ) < S.G := by exact_mod_cast hg S
  have hsum : (0:ℚ) < 2^S.a*j + 3^S.t*k := by
    rcases Nat.eq_zero_or_pos j with rfl | hj
    · have : 0 < k := by omega
      positivity
    · positivity
  have eqn : ((2:ℚ)^S.a*2^S.a - 3^S.t*3^S.t)*Y S n =
      S.G*(2^S.a*j+3^S.t*k) := by linear_combination (2:ℚ)^S.a*h₁+(3:ℚ)^S.t*h₂
  have hY : 0 < Y S n := pos_of_mul_pos_right (eqn ▸ mul_pos hG hsum) hp.le
  exact pos_of_mul_pos_right hY (Nat.cast_nonneg S.B)

private theorem half_small (n : ℕ) :
    ∃ k : ℕ, (2:ℚ)^S.a * small S n = ((K S / S.G : ℕ):ℚ)*y S n + k := by
  obtain ⟨_,k,_,_,hk⟩ := half_turn S n
  have hc : ((K S / S.G : ℕ):ℚ)*S.G = (2:ℚ)^S.a + S.B*3^S.t := by
    exact_mod_cast (show (K S/S.G)*S.G = K S from Nat.div_mul_cancel (g_dvd_k S))
  refine ⟨k, mul_left_cancel₀ (show (S.G:ℚ) ≠ 0 by exact_mod_cast (hg S).ne') ?_⟩
  unfold Z Y at hk
  linear_combination hk - y S n * hc

private theorem normal_segment (n m : ℕ)
    (hn : ∀ j < m, (n+j)%S.t ∉ S.R) :
    (2:ℚ)^total S n m*Y S (n+m) = 3^m*Y S n ∧
    (2:ℚ)^total S n m*Z S (n+m) = 3^m*Z S n+S.G*(rho (word S n m):ℕ) := by
  induction m with
  | zero => simp [total,word,positions,rho]
  | succ m ih =>
    obtain ⟨hY,hZ⟩ := ih (fun j hj => hn _ (by omega))
    have hh := step S (n+m)
    dsimp only at hh
    rw [ite_eq_right (hn m (by omega))] at hh
    rw [total_succ,word_succ,rho_snoc,pow_add,pow_succ, ← Nat.add_assoc n m 1]
    push_cast
    change _ ∧ _ = _ + _*(3*(_ : ℚ)+2^total S n m)
    constructor
    · linear_combination (2:ℚ)^total S n m*hh.1 + 3*hY
    · linear_combination (2:ℚ)^total S n m*hh.2 + 3*hZ

/-! ### Runs between consecutive reversals -/

private theorem rv_eq (m : ℕ) :
    S.rv m = S.R.orderEmbOfFin rfl ⟨m%S.r,Nat.mod_lt _ (hr S)⟩ := by
  simp [rv,Nat.mod_lt _ (hr S)]

private theorem rv_mem (m : ℕ) : S.rv m ∈ S.R := by
  rw [rv_eq]
  exact S.R.orderEmbOfFin_mem _ _

private theorem rv_lt (m : ℕ) : S.rv m < S.t := Finset.mem_range.mp (S.R_sub (rv_mem S m))

private theorem T_mod (m : ℕ) : (S.T m)%S.t = S.rv m := by simp [T,Nat.mod_eq_of_lt (rv_lt S m)]

private theorem T_strict : StrictMono S.T := by
  apply strictMono_nat_of_lt_succ
  intro m
  have hd : m/S.r ≤ (m+1)/S.r := Nat.div_le_div_right (by omega)
  rcases hd.eq_or_lt with he | hlt
  · have hm := Nat.mod_add_div m S.r
    have hm' := Nat.mod_add_div (m+1) S.r
    rw [← he] at hm'
    have hm_lt : m%S.r < (m+1)%S.r := by omega
    unfold T
    rw [← he,rv_eq,rv_eq]
    exact Nat.add_lt_add_right ((S.R.orderEmbOfFin rfl).strictMono (Fin.mk_lt_mk.mpr hm_lt)) _
  · have hmul := Nat.mul_le_mul_right S.t (show m/S.r+1 ≤ (m+1)/S.r from hlt)
    rw [Nat.add_mul,Nat.one_mul] at hmul
    unfold T
    have := rv_lt S m
    omega

private theorem T_surj {j : ℕ} (hj : j%S.t ∈ S.R) : ∃ m, S.T m = j := by
  obtain ⟨p,hp⟩ : ∃ p : Fin S.r, S.R.orderEmbOfFin rfl p = j%S.t :=
    (S.R.range_orderEmbOfFin rfl).ge hj
  refine ⟨p.val+(j/S.t)*S.r,?_⟩
  simp only [T,rv_eq,Nat.add_mul_mod_self_right,Nat.mod_eq_of_lt p.isLt,
    Nat.add_mul_div_right _ _ (hr S),Nat.div_eq_of_lt p.isLt,zero_add,Fin.eta,hp]
  exact Nat.mod_add_div' _ _

private theorem T_add (m : ℕ) : S.T (m+S.r) = S.T m + S.t := by
  simp [T,rv_eq,Nat.add_div_right _ (hr S), Nat.add_mul,Nat.add_assoc]

private theorem run_times (k : ℕ) :
    0 < S.q k ∧ S.start k+(S.q k-1) = S.T (k+S.r) ∧
    S.start k+S.q k = S.start (k+1) := by
  have h := hr S
  have hs := T_strict S (show k+S.r-1 < k+S.r by omega)
  have hidx : k+1+S.r-1=k+S.r := by omega
  simp only [q,start,hidx]
  omega

private theorem run_normal (k j : ℕ) (hj : j < S.q k - 1) :
    (S.start k+j)%S.t ∉ S.R := by
  intro hm
  obtain ⟨m,he⟩ := T_surj S hm
  have h₁ : S.T (k+S.r-1) < S.T m := by rw [he,start]; omega
  have h₂ : S.T m < S.T (k+S.r) := by rw [he,← (run_times S k).2.1]; omega
  have := (T_strict S).lt_iff_lt.mp h₁
  have := (T_strict S).lt_iff_lt.mp h₂
  omega

private theorem run_last (k : ℕ) :
    (S.start k+(S.q k-1))%S.t ∈ S.R := by
  rw [(run_times S k).2.1,T_mod]
  apply rv_mem

private theorem start_period (k : ℕ) : S.start (k+S.r) = S.start k + S.t := by
  have := hr S
  unfold start
  rw [show k+S.r+S.r-1=k+S.r-1+S.r by omega,T_add]
  omega

private theorem q_split (k : ℕ) : S.q k = (S.q k-1)+1 := by have := (run_times S k).1; omega

private theorem run_word (k : ℕ) : S.run k = word S (S.start k) (S.q k) := by
  simp [run,word,positions,List.map_map,Function.comp_def]

private theorem A_split (k : ℕ) :
    S.A k = total S (S.start k) (S.q k-1) + S.α ((S.start k+(S.q k-1))%S.t) := by
  change (S.run k).sum = _
  rw [run_word]
  change total S (S.start k) (S.q k) = _
  conv_lhs => rw [q_split S k,total_succ]

private theorem EA (k : ℕ) : 0 < S.E k ∧ S.E k + S.H = S.A k := by
  have hl := S.R_gt _ (run_last S k)
  unfold E
  rw [A_split]
  omega

private theorem run_evol (k : ℕ) :
    (2:ℚ)^S.A k * Y S (S.start (k+1)) = 3^S.q k*Z S (S.start k)+S.G*(S.Rk k:ℕ) ∧
    (2:ℚ)^S.A k * Z S (S.start (k+1)) = 3^S.q k*Y S (S.start k) := by
  let n := S.start k
  let m := S.q k-1
  obtain ⟨hY,hZ⟩ := normal_segment S n m (run_normal S k)
  have hh := step S (n+m)
  dsimp only at hh
  rw [ite_eq_left (run_last S k)] at hh
  have he : S.start (k+1) = n+m+1 := by
    rw [← (run_times S k).2.2]
    dsimp [n,m]
    have := (run_times S k).1
    omega
  have hrho : S.Rk k = 3*rho (word S n m)+2^total S n m := by
    unfold Rk
    rw [run_word, q_split S k,word_succ,rho_snoc]
    rfl
  rw [he,A_split,hrho,q_split S k,pow_succ,pow_add]
  push_cast
  change (2:ℚ)^total S n m*2^S.α ((n+m)%S.t)*Y S (n+m+1) =
    3^m*3*Z S n + S.G*(3*(rho (word S n m):ℚ)+2^total S n m) ∧
    (2:ℚ)^total S n m*2^S.α ((n+m)%S.t)*Z S (n+m+1) = 3^m*3*Y S n
  constructor
  · linear_combination (2:ℚ)^total S n m*hh.1 + 3*hZ
  · linear_combination (2:ℚ)^total S n m*hh.2 + 3*hY

private theorem y_run (k : ℕ) : y S (S.start k) = (2:ℚ)^S.E k * S.c k := by
  change (S.l (S.st k)-S.sig (S.st k)) / S.F = _
  unfold c
  field_simp

private theorem Y_run (k : ℕ) : Y S (S.start k) = (2:ℚ)^S.A k * S.c k := by
  rw [Y,y_run, B,Nat.cast_pow,Nat.cast_ofNat,← mul_assoc,← pow_add,add_comm S.H,(EA S k).2]

private theorem Z_next (k : ℕ) : Z S (S.start (k+1)) = (3:ℚ)^S.q k*S.c k := by
  have h := (run_evol S k).2
  rw [Y_run] at h
  exact mul_left_cancel₀ (by positivity : (2:ℚ)^S.A k ≠ 0) (by linear_combination h)

private theorem Z_prev (k : ℕ) : Z S (S.start k) = (3:ℚ)^S.q (k+S.r-1)*S.c (k+S.r-1) := by
  have h := Z_next S (k+S.r-1)
  have := hr S
  rw [show k+S.r-1+1=k+S.r by omega,start_period] at h
  simpa [Z,y,small,large] using h

private theorem ring_eq (k : ℕ) :
    (2:ℚ)^(S.A k+S.A (k+1))*S.c (k+1) =
    3^(S.q (k+S.r-1)+S.q k)*S.c (k+S.r-1)+S.G*(S.Rk k:ℕ) := by
  have h := (run_evol S k).1
  rw [Z_prev,Y_run] at h
  simpa only [pow_add,mul_assoc,mul_left_comm,mul_comm] using h

private theorem inverse_eq (k : ℕ) :
    S.sig (S.st k) = (2^S.E k*S.c k + 3^S.q (k+S.r-1)*S.c (k+S.r-1))/(S.G:ℚ) ∧
    S.l (S.st k) = (2^(S.E k+2*S.H)*S.c k + 3^S.q (k+S.r-1)*S.c (k+S.r-1))/(S.G:ℚ) := by
  rw [← Z_prev, pow_add, show 2*S.H=S.H*2 by omega, pow_mul, ← show ((S.B:ℚ))=(2:ℚ)^S.H by simp [B]]
  have h₁ := f_y S (S.start k)
  have hy := y_run S k
  change small S (S.start k) = _ ∧ large S (S.start k) = _
  constructor <;> apply (eq_div_iff (by exact_mod_cast (hg S).ne')).mpr <;> unfold Z
  · linear_combination hy
  · linear_combination (S.G:ℚ)*(-h₁) + y S (S.start k)*fg_rat S + ((S.B:ℚ)^2)*hy

/-! ### The common denominator

Both `F y` and `((2^a + B 3^t) / G) y` have denominators dividing the common
denominator of the cycle. Their coefficients are coprime by the gcd identity.
At a run start the two multipliers of `c` are a power of two and a power of three.
-/
private def Clears (d : ℕ) (x : ℚ) : Prop := ∃ z : ℤ, (d:ℚ)*x = z

private theorem clears_iff (d : ℕ) (x : ℚ) : Clears d x ↔ x.den ∣ d := by
  constructor
  · rintro ⟨z,hz⟩
    by_cases hd : d=0
    · simp [hd]
    have hx : x = (z:ℚ)/d := (eq_div_iff (by exact_mod_cast hd)).mpr (by rw [mul_comm,hz])
    have hh := Rat.den_dvd z (d:ℤ)
    rw [Rat.divInt_eq_div,Int.cast_natCast,← hx] at hh
    exact_mod_cast hh
  · rintro ⟨k,hk⟩
    have h := (div_eq_iff (by exact_mod_cast x.den_ne_zero)).mp x.num_div_den
    refine ⟨(k:ℤ)*x.num,?_⟩
    rw [hk,Nat.cast_mul,Int.cast_mul,Int.cast_natCast,h]
    ring

private theorem own_clear (x : ℚ) : Clears x.den x := (clears_iff _ _).mpr dvd_rfl

private theorem clear_nat (d a : ℕ) : Clears d a := ⟨(d:ℤ)*a,by simp⟩

private theorem clear_add {d : ℕ} {x y : ℚ} (hx : Clears d x) (hy : Clears d y) : Clears d (x+y) := by
  obtain ⟨z,hz⟩ := hx
  obtain ⟨w,hw⟩ := hy
  exact ⟨z+w,by simp [mul_add,hz,hw]⟩

private theorem clear_sub {d : ℕ} {x y : ℚ} (hx : Clears d x) (hy : Clears d y) : Clears d (x-y) := by
  obtain ⟨z,hz⟩ := hx
  obtain ⟨w,hw⟩ := hy
  exact ⟨z-w,by simp [mul_sub,hz,hw]⟩

private theorem clear_mul {d : ℕ} {x : ℚ} (a : ℕ) (hx : Clears d x) : Clears d ((a:ℚ)*x) := by
  obtain ⟨z,hz⟩ := hx
  exact ⟨(a:ℤ)*z,by rw [mul_left_comm,hz]; simp⟩

private theorem clear_pow {d : ℕ} {x : ℚ} (a m : ℕ) (hx : Clears d x) : Clears d ((a:ℚ)^m*x) := by
  simpa only [Nat.cast_pow] using clear_mul (a^m) hx

private theorem clear_dvd_prod {d a : ℕ} {x : ℚ} (hx : Clears d ((a:ℚ)*x)) : x.den ∣ d*a := by
  apply (clears_iff _ _).mp
  simpa only [Clears,Nat.cast_mul,mul_assoc] using hx

private theorem clear_cancel {d a : ℕ} {x : ℚ} (hc : x.den.Coprime a) (hx : Clears d ((a:ℚ)*x)) :
    Clears d x := (clears_iff _ _).mpr (hc.dvd_of_dvd_mul_right (clear_dvd_prod hx))

private theorem clear_pair {d a b : ℕ} {x : ℚ} (hc : a.Coprime b)
    (ha : Clears d ((a:ℚ)*x)) (hb : Clears d ((b:ℚ)*x)) : Clears d x := by
  apply (clears_iff _ _).mpr
  have h := Nat.dvd_gcd (clear_dvd_prod ha) (clear_dvd_prod hb)
  simpa only [Nat.gcd_mul_left,hc.gcd_eq_one,mul_one] using h

private def d := (S.x 0).den

private theorem x_six (i : ℕ) : (S.x i).den.Coprime 6 := by
  apply (dm_six S).of_dvd_left
  unfold x
  rw [Rat.natCast_div_eq_divInt]
  exact_mod_cast Rat.den_dvd (rho (S.w.rotate i)) (S.D*S.M:ℕ)

private theorem den_x (i : ℕ) (hi : i ≤ 2*S.t) : (S.x i).den = d S := by
  induction i with
  | zero => rfl
  | succ i ih =>
    have hi' : i < S.w.length := by rw [w_len]; omega
    have h := x_cross S i hi'
    rw [← ih (by omega)]
    apply Nat.dvd_antisymm
    · apply (clears_iff _ _).mp
      apply clear_cancel ((x_six S (i+1)).of_dvd_right (by decide : 2 ∣ 6) |>.pow_right S.w[i])
      rw [Nat.cast_pow,Nat.cast_ofNat,h]
      exact clear_add (clear_mul 3 (own_clear _)) (clear_nat _ 1)
    · apply (clears_iff _ _).mp
      apply clear_cancel ((x_six S i).of_dvd_right (by decide : 3 ∣ 6))
      simp only [Nat.cast_ofNat]
      rw [show (3:ℚ)*S.x i = 2^S.w[i]*S.x (i+1)-1 by linarith only [h]]
      exact clear_sub (clear_pow 2 _ (own_clear _)) (clear_nat _ 1)

private theorem orient_den (n : ℕ) : (large S n).den = d S ∧ (small S n).den = d S := by
  have h := Nat.mod_lt n (ht S)
  cases hs : S.pos (n%S.t) <;> simp only [large,small,l,sig,hs,Bool.false_eq_true,ite_false,ite_true] <;>
    constructor <;> apply den_x <;> omega

private theorem clear_y (n : ℕ) : Clears (d S) (y S n) := by
  have hl := (clears_iff _ _).mpr (dvd_of_eq (orient_den S n).1)
  have hs := (clears_iff _ _).mpr (dvd_of_eq (orient_den S n).2)
  apply clear_pair (a:=S.F) (b:=K S/S.G)
  · unfold F
    rw [gcd_id]
    exact Nat.coprime_div_gcd_div_gcd (Nat.gcd_pos_of_pos_left _ (hcpos S))
  · rw [f_y]
    exact clear_sub hl hs
  · obtain ⟨k,hk⟩ := half_small S n
    rw [show ((K S/S.G:ℕ):ℚ)*y S n = 2^S.a*small S n-k by linarith only [hk]]
    exact clear_sub (clear_pow 2 _ hs) (clear_nat _ _)

private theorem clear_Z (n : ℕ) : Clears (d S) (Z S n) :=
  clear_sub (clear_mul _ ((clears_iff _ _).mpr (dvd_of_eq (orient_den S n).2))) (clear_y S n)

private theorem den_c (k : ℕ) : (S.c k).den = d S := by
  apply Nat.dvd_antisymm
  · apply (clears_iff _ _).mp
    apply clear_pair ((by decide : Nat.Coprime 2 3).pow (S.E k) (S.q k))
    · rw [Nat.cast_pow,Nat.cast_ofNat,← y_run]
      exact clear_y S _
    · rw [Nat.cast_pow,Nat.cast_ofNat,← Z_next]
      exact clear_Z S _
  · let n := S.start k
    rw [← (orient_den S n).2]
    apply (clears_iff _ _).mp
    have hcop : (small S n).den.Coprime 2 := by
      rw [(orient_den S n).2]
      exact (x_six S 0).of_dvd_right (by decide)
    apply clear_cancel (hcop.pow_right S.a)
    obtain ⟨j,hj⟩ := half_small S n
    rw [Nat.cast_pow,Nat.cast_ofNat,hj]
    apply clear_add _ (clear_nat _ _)
    apply clear_mul
    rw [show n=S.start k from rfl,y_run]
    exact clear_pow 2 _ (own_clear _)

private theorem c_pos (k : ℕ) : 0 < S.c k := by
  have hp := y_pos S (S.start k)
  rw [y_run] at hp
  exact pos_of_mul_pos_right hp (by positivity)

/-! ### Reduced numerators and integral cycles -/

private def N (x : ℚ) := x.num.natAbs

private theorem scaled {x : ℚ} {b : ℕ} (hx : 0 ≤ x) (hb : x.den = b) :
    (N x:ℚ) = (b:ℚ)*x := by
  have hn := Int.natAbs_of_nonneg (Rat.num_nonneg.mpr hx)
  have h := (div_eq_iff (by exact_mod_cast x.den_ne_zero)).mp x.num_div_den
  rw [← hb,mul_comm,← h]
  rw [N,← Int.cast_natCast,hn]

private theorem scaled_x (i : ℕ) (h : i ≤ 2*S.t) :
    (N (S.x i):ℚ) = d S * S.x i := scaled (x_positive S i).le (den_x S i h)

private theorem scaled_c (k : ℕ) :
    (N (S.c k):ℚ) = d S * S.c k := scaled (c_pos S k).le (den_c S k)

private theorem d_odd : Odd (d S) :=
  Nat.coprime_two_right.mp ((x_six S 0).of_dvd_right (by decide))

private theorem x_odd (i : ℕ) (hi : i < 2*S.t) : Odd (N (S.x i)) := by
  have h' : i < S.w.length := by simpa only [w_len] using hi
  have h := x_cross S i h'
  have eqQ : (2:ℚ)^S.w[i]*(N (S.x (i+1)):ℚ) = 3*(N (S.x i):ℚ) + d S := by
    rw [scaled_x S _ (by omega),scaled_x S _ (by omega)]
    linear_combination (d S:ℚ)*h
  have eqN : 2^S.w[i]*N (S.x (i+1)) = 3*N (S.x i) + d S := by exact_mod_cast eqQ
  have he : 2 ∣ 3*N (S.x i) + d S :=
    eqN ▸ dvd_mul_of_dvd_left (dvd_pow_self _ (w_pos S h').ne') _
  have ho := Nat.odd_iff.mp (d_odd S)
  rw [Nat.odd_iff]
  omega

private theorem small_index (n : ℕ) : ∃ i < 2*S.t, small S n = S.x i := by
  have h := Nat.mod_lt n (ht S)
  unfold small sig
  split <;> exact ⟨_,by omega,rfl⟩

private theorem c_odd (k : ℕ) : Odd (N (S.c k)) := by
  let n := S.start (k+1)
  obtain ⟨i,hi,hx⟩ := small_index S n
  have hz := Z_next S k
  change (S.G:ℚ)*small S n-y S n = _ at hz
  rw [hx,show n=S.start (k+1) from rfl,y_run] at hz
  have eqQ : (S.G:ℚ)*(N (S.x i):ℚ) =
      (2:ℚ)^S.E (k+1)*(N (S.c (k+1)):ℚ)+3^S.q k*(N (S.c k):ℚ) := by
    rw [scaled_x S i hi.le,scaled_c,scaled_c]
    linear_combination (d S:ℚ)*hz
  have eqN : S.G*N (S.x i) = 2^S.E (k+1)*N (S.c (k+1))+3^S.q k*N (S.c k) := by
    exact_mod_cast eqQ
  have ho := Nat.odd_iff.mp (((g_six S).of_dvd_right (by decide : 2 ∣ 6)).odd_of_right.mul (x_odd S i hi))
  have hev : 2 ∣ 2^S.E (k+1)*N (S.c (k+1)) :=
    dvd_mul_of_dvd_left (dvd_pow_self _ (EA S (k+1)).1.ne') _
  rw [Nat.odd_iff]
  by_contra h
  have hdiv : 2 ∣ N (S.c k) := by omega
  have := dvd_mul_of_dvd_right hdiv (3^S.q k)
  omega

private theorem R_three (k : ℕ) : Nat.Coprime 3 (S.Rk k) := by
  apply Nat.prime_three.coprime_iff_not_dvd.mpr
  unfold Rk
  rw [run_word,q_split S k,word_succ,rho_snoc]
  have h := Nat.prime_three.coprime_iff_not_dvd.mp ((by decide : Nat.Coprime 3 2).pow_right
    (word S (S.start k) (S.q k-1)).sum)
  omega

private theorem c_three (k : ℕ) : Nat.Coprime 3 (N (S.c k)) := by
  let j := k+S.r-1
  let p := j+S.r-1
  have he : j+1=k+S.r := by dsimp [j]; have := hr S; omega
  have hY : Y S (S.start (j+1)) = Y S (S.start k) := by simp [he,start_period,Y,y,large,small]
  have h := (run_evol S j).1
  rw [hY,Y_run,Z_prev] at h
  have eqQ : (2:ℚ)^S.A j*(2^S.A k*(N (S.c k):ℚ)) =
      3^S.q j*(3^S.q p*(N (S.c p):ℚ)) + S.G*(S.Rk j:ℚ)*d S := by
    rw [scaled_c,scaled_c]
    dsimp only [p]
    linear_combination (d S:ℚ)*h
  have eqN : 2^S.A j*(2^S.A k*N (S.c k)) =
      3^S.q j*(3^S.q p*N (S.c p)) + S.G*S.Rk j*d S := by exact_mod_cast eqQ
  have hc : Nat.Coprime 3 (S.G*S.Rk j*d S) :=
    ((((g_six S).of_dvd_right (by decide : 3 ∣ 6)).symm.mul_right (R_three S j))).mul_right
      (((x_six S 0).of_dvd_right (by decide : 3 ∣ 6)).symm)
  have hnd := Nat.prime_three.coprime_iff_not_dvd.mp hc
  apply Nat.prime_three.coprime_iff_not_dvd.mpr
  intro hdiv
  have h₁ : 3 ∣ 2^S.A j*(2^S.A k*N (S.c k)) := dvd_mul_of_dvd_right (dvd_mul_of_dvd_right hdiv _) _
  have h₂ : 3 ∣ 3^S.q j*(3^S.q p*N (S.c p)) := dvd_mul_of_dvd_left (dvd_pow_self _ (run_times S j).1.ne') _
  omega

private theorem c_units (k : ℕ) :
    0 < S.c k ∧ (S.c k).num.natAbs.Coprime 6 ∧ (S.c k).den.Coprime 6 := by
  refine ⟨c_pos S k,?_,den_c S k ▸ x_six S 0⟩
  exact (show Nat.Coprime (N (S.c k)) (2*3) from
    (c_odd S k).coprime_two_right.mul_right (c_three S k).symm)

private theorem integer_iff (x : ℚ) : (∃ z : ℤ, x = z) ↔ x.den = 1 := by
  constructor
  · rintro ⟨z,rfl⟩; simp
  · intro h
    exact ⟨x.num,(Rat.coe_int_num_of_den_eq_one h).symm⟩

private theorem integral_iff (k : ℕ) : (∃ z : ℤ, S.c k = z) ↔
    ∀ i < 2*S.t, ∃ n : ℕ, 0 < n ∧ Odd n ∧ S.x i = n := by
  rw [integer_iff,den_c]
  constructor
  · intro hd i hi
    have h := scaled_x S i hi.le
    rw [hd,Nat.cast_one,one_mul] at h
    have ho := x_odd S i hi
    exact ⟨_,by have := Nat.odd_iff.mp ho; omega,ho,h.symm⟩
  · intro h
    obtain ⟨n,_,_,hn⟩ := h 0 (by have := ht S; omega)
    simp [d,hn]

private theorem val_diff (k : ℕ) :
    padicValRat 2 (S.l (S.st k)-S.sig (S.st k)) = (S.E k:ℤ) := by
  have h := f_y S (S.start k)
  change _ = S.l (S.st k)-S.sig (S.st k) at h
  rw [← h,y_run]
  have hvc : padicValRat 2 (S.c k) = 0 := by
    have hn := Nat.prime_two.coprime_iff_not_dvd.mp ((c_odd S k).coprime_two_left)
    have hd := Nat.prime_two.coprime_iff_not_dvd.mp (d_odd S).coprime_two_left
    change (padicValNat 2 (N (S.c k)):ℤ) - (padicValNat 2 (S.c k).den:ℤ) = 0
    rw [den_c,padicValNat.eq_zero_of_not_dvd hn,padicValNat.eq_zero_of_not_dvd hd]
    rfl
  have hF := Nat.prime_two.coprime_iff_not_dvd.mp (f_odd S).coprime_two_left
  have hfQ : (S.F:ℚ) ≠ 0 := by exact_mod_cast (hf S).ne'
  rw [padicValRat.mul hfQ (mul_ne_zero (by positivity) (c_pos S k).ne'),
    padicValRat.mul (by positivity) (c_pos S k).ne',padicValRat.of_nat,
    padicValNat.eq_zero_of_not_dvd hF,padicValRat.pow,hvc]
  have htwo : padicValRat 2 2 = 1 := by
    simpa only [Nat.cast_ofNat] using padicValRat.self (by decide : 1 < (2:ℕ))
  simp [htwo]

private theorem conclusion : statement := by
  intro S
  refine ⟨gcd_id S,c_units S,ring_eq S,inverse_eq S,⟨d S,fun i hi => den_x S i hi.le,den_c S⟩,
    integral_iff S,?_⟩
  intro h
  have hd : d S = 1 := (integer_iff _).mp (h 0 (by have := ht S; omega))
  refine ⟨?_,val_diff S⟩
  intro i hi
  obtain ⟨z,hz⟩ := clear_y S i
  rw [hd,Nat.cast_one,one_mul] at hz
  refine ⟨z,?_⟩
  have he := (f_y S i).symm
  simpa [large,small,Nat.mod_eq_of_lt hi,hz] using he

end Proof

/-- Claim L2005. -/
theorem claim : statement := Collatz.L2005.Proof.conclusion

end Collatz.L2005
