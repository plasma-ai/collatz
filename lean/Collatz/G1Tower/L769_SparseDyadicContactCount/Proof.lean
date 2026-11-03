/-
Collatz/G1Tower/L769_SparseDyadicContactCount/Proof.lean -- proof of
claim L769.

Wiki claim: wiki/theory/g1_tower/L769_sparse_dyadic_contact_count (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Section 1, the binary continuation bound: `tree_count` proves, by
  induction on the remaining length, that words whose branch equations
  `lin h x = val h b` (two distinct values per node) share a solution in
  a coset of `U` number at most `2^(dim U)`; a functional constant on
  `U` leaves one child, a nonconstant one cuts `U` to `U ⊓ ker`.
* Words and coefficients: `bitAt`, `bitSum` and `cCoef_eq` write
  `c_i = 2^(∑_(j<i) b_j)` as a range sum; `two_pow_bitSum_succ` is the
  binary ratio step; `polyH_coeff` reads the coefficients of `H`.
* Section 2, the least denominator exponent: `exists_type` takes a row,
  shows `Q ≠ 0`, divides by `z^r` with `r` the trailing exponent and
  normalizes `Q_r = 1` (`coeff_QH`), giving a type `(r, S)` with
  `S ⊆ [1, L - r]`, `|S| < s` and the contact equations `HasRowType`.
* Counting one type: `fiber_card` fixes the first `L - r` and the last
  `r` letters (`outer`) and feeds the middle block (`middle`,
  `bitAt_eq_histBit`, `outer_middle_inj`) to `tree_count` over
  `S → ℝ`, giving `2^|S|`; `type_card` multiplies by the `2^L` outer
  choices.
* Section 3, summation: `countN_le` is the union bound over types;
  `sum_supports` groups supports by size and `sum_choose_reflect` is
  `∑_r binomial(L-r,k) = binomial(L+1,k+1)`; `countBound_holds` rewrites
  the result as `2^(L-1) ∑_(j=1)^s 2^j binomial(L+1,j)` (`supportSum_eq`).
* The asymptotic consequence: `log_supportSum_le` bounds the support
  sum by `θ^(-s) (1+2θ)^(L+1) ≤ θ^(-s) e^(2s)` with `θ = s/M`, so its
  logarithm is `M (negMulLog(s/M) + 2 s/M) = o(M)`;
  `asymptoticBound_holds` takes `e = log_2` of the support sum, proves
  `e = o(M)`, the bound `N/2^(M-1) ≤ 2^(-(1-ρ)M+e)` from `L ≤ ρM`, and
  `N < 2^(M-1)` once `e ≤ (1-ρ)M/2`.
* `claim` pairs `countBound_holds` and `asymptoticBound_holds`.
-/
import Collatz.G1Tower.L769_SparseDyadicContactCount.Statement

namespace Collatz.L769

open Polynomial Filter Asymptotics

/-! Section 1: the binary continuation bound -/

/-- A finite set of binary words of length `T`, each of which admits a
common solution in `A` of its branch equations `lin h x = val h b`, has
at most `2^(dim U)` elements when `A` lies in a coset of `U` and the two
branch values always differ. -/
theorem tree_count {F : Type*} [AddCommGroup F] [Module ℝ F] [FiniteDimensional ℝ F]
    (T : ℕ) :
    ∀ (U : Submodule ℝ F) (A : Set F) (lin : List Bool → F →ₗ[ℝ] ℝ)
      (val : List Bool → Bool → ℝ),
      (∀ x ∈ A, ∀ y ∈ A, x - y ∈ U) → (∀ h, val h false ≠ val h true) →
      ∀ W : Finset (List Bool), (∀ w ∈ W, w.length = T ∧
        ∃ x ∈ A, ∀ t (ht : t < w.length), lin (w.take t) x = val (w.take t) w[t]) →
      W.card ≤ 2 ^ Module.finrank ℝ U := by
  induction T with
  | zero =>
    intro U A lin val _ _ W hW
    calc W.card ≤ 1 := Finset.card_le_one.mpr fun w hw v hv => by
          rw [List.eq_nil_of_length_eq_zero (hW w hw).1,
            List.eq_nil_of_length_eq_zero (hW v hv).1]
      _ ≤ _ := Nat.one_le_two_pow
  | succ T ih =>
    intro U A lin val hA hval W hW
    classical
    set ℓ := lin []
    let Ab : Bool → Set F := fun b => {x | x ∈ A ∧ ℓ x = val [] b}
    let Wb : Bool → Finset (List Bool) := fun b =>
      (W.filter fun w => w.head? = some b).image List.tail
    have hcard_b : ∀ b, (W.filter fun w => w.head? = some b).card = (Wb b).card := by
      intro b
      refine (Finset.card_image_of_injOn ?_).symm
      intro w hw v hv htail
      simp only [Finset.coe_filter, Set.mem_ofPred_eq] at hw hv
      obtain ⟨w', rfl⟩ := List.head?_eq_some_iff.mp hw.2
      obtain ⟨v', rfl⟩ := List.head?_eq_some_iff.mp hv.2
      simp only [List.tail_cons] at htail
      rw [htail]
    have hsplit : W.card ≤ (Wb false).card + (Wb true).card := by
      rw [← hcard_b, ← hcard_b]
      calc W.card ≤ ((W.filter fun w => w.head? = some false) ∪
            (W.filter fun w => w.head? = some true)).card := by
            apply Finset.card_le_card
            intro w hw
            obtain ⟨hlen, -⟩ := hW w hw
            obtain ⟨c, w', rfl⟩ : ∃ c w', w = c :: w' := by
              cases w with
              | nil => simp at hlen
              | cons c w' => exact ⟨c, w', rfl⟩
            cases c <;> simp [hw]
        _ ≤ _ := Finset.card_union_le _ _
    have hchild : ∀ b, ∀ w ∈ Wb b, w.length = T ∧
        ∃ x ∈ Ab b, ∀ t (ht : t < w.length),
          lin (b :: w.take t) x = val (b :: w.take t) w[t] := by
      intro b w hw
      obtain ⟨v, hv, rfl⟩ := Finset.mem_image.mp hw
      rw [Finset.mem_filter] at hv
      obtain ⟨v', rfl⟩ := List.head?_eq_some_iff.mp hv.2
      obtain ⟨hlen, x, hx, hxe⟩ := hW _ hv.1
      refine ⟨by simpa using hlen, x, ⟨hx, ?_⟩, fun t ht => ?_⟩
      · exact hxe 0 (by simp)
      · exact hxe (t + 1) (by simp at ht ⊢; omega)
    by_cases hU : U ≤ LinearMap.ker ℓ
    · have hone : (Wb false).card = 0 ∨ (Wb true).card = 0 := by
        by_contra hcon
        rw [not_or] at hcon
        obtain ⟨w, hw⟩ := Finset.card_pos.mp (Nat.pos_of_ne_zero hcon.1)
        obtain ⟨v, hv⟩ := Finset.card_pos.mp (Nat.pos_of_ne_zero hcon.2)
        obtain ⟨-, x, ⟨hxA, hx⟩, -⟩ := hchild false w hw
        obtain ⟨-, y, ⟨hyA, hy⟩, -⟩ := hchild true v hv
        have h0 : ℓ (x - y) = 0 := hU (hA x hxA y hyA)
        rw [map_sub, hx, hy, sub_eq_zero] at h0
        exact hval [] h0
      have hb : ∀ b, (Wb b).card ≤ 2 ^ Module.finrank ℝ U := fun b =>
        ih U (Ab b) (fun h => lin (b :: h)) (fun h => val (b :: h))
          (fun x hx y hy => hA x hx.1 y hy.1) (fun h => hval _) (Wb b) (hchild b)
      rcases hone with h | h
      · have := hb true
        omega
      · have := hb false
        omega
    · set U' := U ⊓ LinearMap.ker ℓ
      have hlt : U' < U := lt_of_le_of_ne inf_le_left fun h => hU (h.symm.le.trans inf_le_right)
      have hrank := Submodule.finrank_lt_finrank_of_lt hlt
      have hb : ∀ b, (Wb b).card ≤ 2 ^ Module.finrank ℝ U' := fun b =>
        ih U' (Ab b) (fun h => lin (b :: h)) (fun h => val (b :: h))
          (fun x hx y hy => Submodule.mem_inf.mpr ⟨hA x hx.1 y hy.1, by
            rw [LinearMap.mem_ker, map_sub, hx.2, hy.2, sub_self]⟩)
          (fun h => hval _) (Wb b) (hchild b)
      calc W.card ≤ 2 ^ Module.finrank ℝ U' + 2 ^ Module.finrank ℝ U' :=
            hsplit.trans (add_le_add (hb false) (hb true))
        _ = 2 ^ (Module.finrank ℝ U' + 1) := by ring
        _ ≤ 2 ^ Module.finrank ℝ U := Nat.pow_le_pow_right (by norm_num) hrank

/-! Words, letter sums and the coefficients `c_i` -/

/-- The letters of a word as a function on `ℕ` (`false` past the end). -/
def bitAt {n : ℕ} (b : Fin n → Bool) (j : ℕ) : Bool :=
  if h : j < n then b ⟨j, h⟩ else false

/-- The letter sum `∑_(j<i) e_j`. -/
def bitSum (e : ℕ → Bool) (i : ℕ) : ℕ :=
  ∑ j ∈ Finset.range i, (e j).toNat

theorem bitSum_succ (e : ℕ → Bool) (i : ℕ) :
    bitSum e (i + 1) = bitSum e i + (e i).toNat :=
  Finset.sum_range_succ _ _

theorem bitSum_congr {e e' : ℕ → Bool} {i : ℕ} (h : ∀ j < i, e j = e' j) :
    bitSum e i = bitSum e' i :=
  Finset.sum_congr rfl fun j hj => by rw [h j (Finset.mem_range.mp hj)]

theorem cCoef_eq {M : ℕ} (b : Fin (M - 1) → Bool) (i : ℕ) :
    cCoef b i = 2 ^ bitSum (bitAt b) i := by
  unfold cCoef bitSum
  congr 1
  rw [Finset.sum_filter]
  have hfun : ∀ j : Fin (M - 1), (if (j : ℕ) < i then (b j).toNat else 0) =
      (fun k => if k < i then (bitAt b k).toNat else 0) (j : ℕ) := by
    intro j
    simp [bitAt, j.2]
  rw [Finset.sum_congr rfl fun j _ => hfun j,
    Fin.sum_univ_eq_sum_range (fun k => if k < i then (bitAt b k).toNat else 0) (M - 1),
    ← Finset.sum_filter]
  have h1 : (Finset.range (M - 1)).filter (· < i) = Finset.range (min i (M - 1)) := by
    ext j
    simp only [Finset.mem_filter, Finset.mem_range]
    omega
  rw [h1]
  apply Finset.sum_subset
  · intro j
    simp only [Finset.mem_range]
    omega
  · intro j hj hj'
    simp only [Finset.mem_range] at hj hj'
    simp [bitAt, show ¬ j < M - 1 by omega]

theorem two_pow_bitSum_succ (e : ℕ → Bool) (i : ℕ) :
    (2 : ℝ) ^ bitSum e (i + 1) = 2 ^ bitSum e i * (if e i then 2 else 1) := by
  rw [bitSum_succ]
  cases e i <;> simp [pow_succ]

theorem polyH_coeff {M : ℕ} (b : Fin (M - 1) → Bool) (n : ℕ) :
    (polyH b).coeff n = if n < M then cCoef b n else 0 := by
  simp [polyH]

/-! Rows of a fixed trailing exponent and support -/

/-- The normalized contact equations with trailing exponent `r` and
support `S` of the remaining denominator positions:
`c_m + ∑_(a∈S) x_a c_(m-a) = 0` for `L - r < m < M - r`. -/
def HasRowType (M L r : ℕ) (S : Finset ℕ) (b : Fin (M - 1) → Bool) : Prop :=
  ∃ x : S → ℝ, ∀ t < M - L - 1,
    cCoef b (L - r + 1 + t) + ∑ a : S, x a * cCoef b (L - r + 1 + t - a) = 0

/-- The linear functional `y ↦ ∑_a y_a κ_a`. -/
def dotLin {ι : Type*} [Fintype ι] (κ : ι → ℝ) : (ι → ℝ) →ₗ[ℝ] ℝ where
  toFun y := ∑ a, y a * κ a
  map_add' y z := by simp [add_mul, Finset.sum_add_distrib]
  map_smul' t y := by simp [Finset.mul_sum, mul_assoc]

theorem dotLin_apply {ι : Type*} [Fintype ι] (κ : ι → ℝ) (y : ι → ℝ) :
    dotLin κ y = ∑ a, y a * κ a :=
  rfl

/-- The letters fixed by a prefix `p` followed by a history `h`. -/
def histBit {D : ℕ} (p : Fin D → Bool) (h : List Bool) (j : ℕ) : Bool :=
  if hj : j < D then p ⟨j, hj⟩ else h.getD (j - D) false

/-- The letters outside the middle block: the first `L - r` and the
last `r`. -/
def outer (M L r : ℕ) (b : Fin (M - 1) → Bool) : (Fin (L - r) → Bool) × (Fin r → Bool) :=
  (fun i => bitAt b i, fun i => bitAt b (M - r - 1 + i))

/-- The middle block of `M - L - 1` letters, starting at `L - r`. -/
def middle (M L r : ℕ) (b : Fin (M - 1) → Bool) : List Bool :=
  List.ofFn fun i : Fin (M - L - 1) => bitAt b (L - r + i)

theorem bitAt_eq_histBit {M L r : ℕ} (b : Fin (M - 1) → Bool) {t : ℕ}
    (ht : t ≤ M - L - 1) :
    ∀ j < L - r + t, bitAt b j = histBit (outer M L r b).1 ((middle M L r b).take t) j := by
  intro j hj
  unfold histBit
  split_ifs with hjD
  · rfl
  · rw [List.getD_eq_getElem _ _ (by simp [middle]; omega)]
    simp only [middle, List.getElem_take, List.getElem_ofFn]
    congr 1
    omega

theorem outer_middle_inj {M L r : ℕ} (hrL : r ≤ L) (hLM : L < M) {b b' : Fin (M - 1) → Bool}
    (ho : outer M L r b = outer M L r b') (hm : middle M L r b = middle M L r b') :
    b = b' := by
  funext j
  have hj := j.2
  have key : bitAt b j = bitAt b' j := by
    by_cases h1 : (j : ℕ) < L - r
    · have := congrFun (congrArg Prod.fst ho) ⟨j, h1⟩
      simpa [outer] using this
    by_cases h2 : (j : ℕ) < M - r - 1
    · have := congrFun (List.ofFn_inj.mp hm) ⟨j - (L - r), by omega⟩
      simp only at this
      rwa [show L - r + (j - (L - r)) = j by omega] at this
    · have := congrFun (congrArg Prod.snd ho) ⟨j - (M - r - 1), by omega⟩
      simp only [outer] at this
      rwa [show M - r - 1 + (j - (M - r - 1)) = j by omega] at this
  simpa [bitAt, hj] using key

open Classical in
/-- Section 1 for one prefix and support: the words of a fixed type
sharing their outer letters number at most `2^|S|`. -/
theorem fiber_card {M L r : ℕ} (S : Finset ℕ) (hrL : r ≤ L) (hLM : L < M)
    (hS : ∀ a ∈ S, 1 ≤ a) (pf : (Fin (L - r) → Bool) × (Fin r → Bool)) :
    ((Finset.univ.filter (HasRowType M L r S)).filter fun b => outer M L r b = pf).card ≤
      2 ^ S.card := by
  set fib := (Finset.univ.filter (HasRowType M L r S)).filter fun b => outer M L r b = pf
  have hinj : Set.InjOn (middle M L r) fib := by
    intro b hb b' hb' hm
    simp only [fib, Finset.coe_filter, Finset.mem_filter, Finset.mem_univ, true_and,
      Set.mem_ofPred_eq] at hb hb'
    exact outer_middle_inj hrL hLM (hb.2.trans hb'.2.symm) hm
  rw [← Finset.card_image_of_injOn hinj]
  have htree := tree_count (F := S → ℝ) (M - L - 1) ⊤ Set.univ
    (fun h => dotLin fun a : S => (2 : ℝ) ^ bitSum (histBit pf.1 h) (L - r + 1 + h.length - a))
    (fun h bit => -((2 : ℝ) ^ bitSum (histBit pf.1 h) (L - r + h.length) *
      (if bit then 2 else 1)))
    (fun _ _ _ _ => Submodule.mem_top) (fun h => by simp) (fib.image (middle M L r)) ?_
  · simpa [finrank_top, Module.finrank_fintype_fun_eq_card] using htree
  · intro w hw
    obtain ⟨b, hb, rfl⟩ := Finset.mem_image.mp hw
    simp only [fib, Finset.mem_filter, Finset.mem_univ, true_and] at hb
    obtain ⟨⟨x, hx⟩, hpf⟩ := hb
    subst hpf
    refine ⟨by simp [middle], x, Set.mem_univ _, fun t ht => ?_⟩
    have ht' : t < M - L - 1 := by simpa [middle] using ht
    have hlen : ((middle M L r b).take t).length = t := by
      simp [middle]
      omega
    have heq := hx t ht'
    have hagree := bitAt_eq_histBit (L := L) (r := r) b (le_of_lt ht')
    have hsum : ∀ a : S, bitSum (histBit (outer M L r b).1 ((middle M L r b).take t))
        (L - r + 1 + t - a) = bitSum (bitAt b) (L - r + 1 + t - a) := by
      intro a
      have ha := hS a a.2
      exact (bitSum_congr fun j hj => hagree j (by omega)).symm
    have hlast : bitSum (histBit (outer M L r b).1 ((middle M L r b).take t)) (L - r + t) =
        bitSum (bitAt b) (L - r + t) :=
      (bitSum_congr fun j hj => hagree j hj).symm
    have hget : (middle M L r b)[t] = bitAt b (L - r + t) := by
      simp [middle]
    have hc : cCoef b (L - r + 1 + t) =
        2 ^ bitSum (bitAt b) (L - r + t) * (if bitAt b (L - r + t) then 2 else 1) := by
      rw [cCoef_eq, show L - r + 1 + t = L - r + t + 1 by omega, two_pow_bitSum_succ]
    rw [hc] at heq
    simp only [cCoef_eq] at heq
    simp only [dotLin_apply, hlen, hsum, hlast, hget]
    linarith

open Classical in
/-- Words of a fixed type number at most `2^L 2^|S|`. -/
theorem type_card {M L r : ℕ} (S : Finset ℕ) (hrL : r ≤ L) (hLM : L < M)
    (hS : ∀ a ∈ S, 1 ≤ a) :
    (Finset.univ.filter (HasRowType M L r S)).card ≤ 2 ^ L * 2 ^ S.card := by
  calc _ ≤ 2 ^ S.card * ((Finset.univ.filter (HasRowType M L r S)).image (outer M L r)).card :=
        Finset.card_le_mul_card_image _ _ fun pf _ => fiber_card S hrL hLM hS pf
    _ ≤ 2 ^ S.card * 2 ^ L := by
        gcongr
        calc _ ≤ Fintype.card ((Fin (L - r) → Bool) × (Fin r → Bool)) :=
              Finset.card_le_univ _
          _ = 2 ^ L := by
            simp only [Fintype.card_prod, Fintype.card_fun, Fintype.card_bool, Fintype.card_fin]
            rw [← pow_add]
            congr 1
            omega
    _ = _ := mul_comm _ _

/-! Section 2: a nonzero least denominator exponent -/

/-- Above the degree bound, the coefficient of `QH` is a sum over the
support of `Q`. -/
theorem coeff_QH {M L : ℕ} (b : Fin (M - 1) → Bool) (Q : ℝ[X]) (hQ : Q.natDegree ≤ L)
    {n : ℕ} (hLn : L < n) (hnM : n < M) :
    (Q * polyH b).coeff n = ∑ k ∈ Q.support, Q.coeff k * cCoef b (n - k) := by
  rw [coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk]
  symm
  apply Finset.sum_subset_zero_on_sdiff
  · intro k hk
    have := le_natDegree_of_mem_supp k hk
    simp only [Finset.mem_range]
    omega
  · intro k hk
    simp only [Finset.mem_sdiff, mem_support_iff, not_not] at hk
    simp [hk.2]
  · intro k hk
    have := le_natDegree_of_mem_supp k hk
    rw [polyH_coeff]
    simp [show n - k < M by omega]

/-- Every row has a type: a trailing exponent `r ≤ L` and a support
`S ⊆ [1, L - r]` with `|S| < s` for which the normalized contact
equations hold. -/
theorem exists_type {M L s : ℕ} (hLM : L < M) {b : Fin (M - 1) → Bool}
    (hb : HasRow M L s b) :
    ∃ r ∈ Finset.range (L + 1), ∃ S ∈ (Finset.Icc 1 (L - r)).powerset,
      S.card < s ∧ HasRowType M L r S b := by
  obtain ⟨P, Q, hPQ, hP, hQ, hdvd, hs⟩ := hb
  have hQ0 : Q ≠ 0 := by
    rintro rfl
    have hP0 : P ≠ 0 := by
      rintro rfl
      exact hPQ rfl
    have hdP : (X : ℝ[X]) ^ M ∣ P := by
      simpa using hdvd
    have := natDegree_le_of_dvd hdP hP0
    simp only [natDegree_X_pow] at this
    omega
  obtain ⟨g, hg⟩ := hdvd
  have hcoef : ∀ n < M, (Q * polyH b).coeff n = P.coeff n := by
    intro n hn
    have := congrArg (fun p => p.coeff n) hg
    simp only [coeff_sub, coeff_X_pow_mul', show ¬ M ≤ n by omega, ↓reduceIte] at this
    linarith
  set r := Q.natTrailingDegree with hr
  have hrQ : r ≤ Q.natDegree := natTrailingDegree_le_natDegree Q
  have hq0 : Q.coeff r ≠ 0 := trailingCoeff_nonzero_iff_nonzero.mpr hQ0
  have hrs : r ∈ Q.support := mem_support_iff.mpr hq0
  have hsupp : ∀ k ∈ Q.support, r ≤ k ∧ k ≤ L := fun k hk =>
    ⟨natTrailingDegree_le_of_ne_zero (mem_support_iff.mp hk),
      (le_natDegree_of_mem_supp k hk).trans hQ⟩
  set S := (Q.support.erase r).image fun k => k - r with hS
  have hinj : Set.InjOn (fun k => k - r) ↑(Q.support.erase r) := by
    intro k hk k' hk' hkk
    simp only [Finset.coe_erase, Set.mem_sdiff, Finset.mem_coe, Set.mem_singleton_iff] at hk hk'
    have := (hsupp k hk.1).1
    have := (hsupp k' hk'.1).1
    simp only at hkk
    omega
  refine ⟨r, by simp only [Finset.mem_range]; omega, S, ?_, ?_, ?_⟩
  · rw [Finset.mem_powerset]
    intro a ha
    obtain ⟨k, hk, rfl⟩ := Finset.mem_image.mp ha
    rw [Finset.mem_erase] at hk
    have := hsupp k hk.2
    simp only [Finset.mem_Icc]
    omega
  · have h1 : S.card ≤ (Q.support.erase r).card := Finset.card_image_le
    have h2 := Finset.card_erase_of_mem hrs
    have h3 := Finset.card_pos.mpr ⟨r, hrs⟩
    omega
  · refine ⟨fun a => Q.coeff (r + a) / Q.coeff r, fun t ht => ?_⟩
    have key := hcoef (L + 1 + t) (by omega)
    rw [coeff_eq_zero_of_natDegree_lt (by omega : P.natDegree < L + 1 + t),
      coeff_QH b Q hQ (by omega) (by omega), ← Finset.add_sum_erase _ _ hrs] at key
    have hS_sum : ∑ k ∈ Q.support.erase r, Q.coeff k * cCoef b (L + 1 + t - k) =
        ∑ a ∈ S, Q.coeff (r + a) * cCoef b (L + 1 + t - (r + a)) := by
      rw [hS, Finset.sum_image hinj]
      refine Finset.sum_congr rfl fun k hk => ?_
      have := (hsupp k (Finset.mem_of_mem_erase hk)).1
      rw [show r + (k - r) = k by omega]
    rw [hS_sum] at key
    apply mul_left_cancel₀ hq0
    rw [mul_zero, mul_add, Finset.mul_sum, Finset.sum_coe_sort S (fun a =>
      Q.coeff r * (Q.coeff (r + a) / Q.coeff r * cCoef b (L - r + 1 + t - a)))]
    rw [show L - r + 1 + t = L + 1 + t - r by omega]
    have hterm : ∀ a ∈ S, Q.coeff r * (Q.coeff (r + a) / Q.coeff r *
        cCoef b (L + 1 + t - r - a)) = Q.coeff (r + a) * cCoef b (L + 1 + t - (r + a)) := by
      intro a _
      rw [show L + 1 + t - r - a = L + 1 + t - (r + a) by omega]
      field_simp
    rw [Finset.sum_congr rfl hterm]
    exact key

/-! Section 3: summation over exponents and supports -/

/-- `∑_(i<n) binomial(i,k) = binomial(n,k+1)`. -/
theorem sum_range_choose_eq (k : ℕ) : ∀ n : ℕ,
    ∑ i ∈ Finset.range n, i.choose k = n.choose (k + 1)
  | 0 => by simp
  | n + 1 => by
    rw [Finset.sum_range_succ, sum_range_choose_eq k n, Nat.choose_succ_succ, add_comm]

/-- `∑_(r=0)^L binomial(L-r,k) = binomial(L+1,k+1)`. -/
theorem sum_choose_reflect (L k : ℕ) :
    ∑ r ∈ Finset.range (L + 1), (L - r).choose k = (L + 1).choose (k + 1) := by
  rw [← sum_range_choose_eq k (L + 1), ← Finset.sum_range_reflect]
  refine Finset.sum_congr rfl fun r hr => ?_
  rw [Finset.mem_range] at hr
  congr 1
  omega

/-- The support sum for one trailing exponent: `∑_(S ⊆ [1,D], |S|<s)
2^L 2^|S| = ∑_(k≤L) binomial(D,k) g(k)`. -/
theorem sum_supports (L s D : ℕ) (hD : D ≤ L) :
    ∑ S ∈ (Finset.Icc 1 D).powerset with S.card < s, 2 ^ L * 2 ^ S.card =
      ∑ k ∈ Finset.range (L + 1), D.choose k * (if k < s then 2 ^ L * 2 ^ k else 0) := by
  rw [Finset.sum_filter, Finset.sum_powerset_apply_card
    (fun k => if k < s then 2 ^ L * 2 ^ k else 0), Nat.card_Icc,
    show D + 1 - 1 = D by omega]
  simp only [smul_eq_mul]
  apply Finset.sum_subset
  · intro k
    simp only [Finset.mem_range]
    omega
  · intro k hk hk'
    simp only [Finset.mem_range] at hk hk'
    rw [Nat.choose_eq_zero_of_lt (by omega), zero_mul]

/-- The count in `ℕ`: `N(M,L,s) ≤ ∑_(k<s) 2^L 2^k binomial(L+1,k+1)`. -/
theorem countN_le {M L s : ℕ} (hLM : L < M) (hsL : s ≤ L + 1) :
    countN M L s ≤ ∑ k ∈ Finset.range s, 2 ^ L * 2 ^ k * (L + 1).choose (k + 1) := by
  classical
  rw [countN, Nat.card_eq_fintype_card, Fintype.card_subtype]
  calc (Finset.univ.filter (HasRow M L s)).card
      ≤ ∑ r ∈ Finset.range (L + 1), ∑ S ∈ (Finset.Icc 1 (L - r)).powerset with S.card < s,
          (Finset.univ.filter (HasRowType M L r S)).card := by
        calc _ ≤ ((Finset.range (L + 1)).biUnion fun r =>
              ((Finset.Icc 1 (L - r)).powerset.filter (·.card < s)).biUnion fun S =>
                Finset.univ.filter (HasRowType M L r S)).card := by
              apply Finset.card_le_card
              intro b hb
              obtain ⟨r, hr, S, hS, hSs, hT⟩ := exists_type hLM (Finset.mem_filter.mp hb).2
              simp only [Finset.mem_biUnion, Finset.mem_filter, Finset.mem_univ, true_and]
              exact ⟨r, hr, S, ⟨hS, hSs⟩, hT⟩
          _ ≤ _ := Finset.card_biUnion_le.trans (Finset.sum_le_sum fun r _ =>
              Finset.card_biUnion_le)
    _ ≤ ∑ r ∈ Finset.range (L + 1), ∑ S ∈ (Finset.Icc 1 (L - r)).powerset with S.card < s,
          2 ^ L * 2 ^ S.card := by
        refine Finset.sum_le_sum fun r hr => Finset.sum_le_sum fun S hS => ?_
        rw [Finset.mem_range] at hr
        rw [Finset.mem_filter, Finset.mem_powerset] at hS
        exact type_card S (by omega) hLM fun a ha => (Finset.mem_Icc.mp (hS.1 ha)).1
    _ = ∑ r ∈ Finset.range (L + 1), ∑ k ∈ Finset.range (L + 1),
          (L - r).choose k * (if k < s then 2 ^ L * 2 ^ k else 0) :=
        Finset.sum_congr rfl fun r _ => sum_supports L s (L - r) (Nat.sub_le L r)
    _ = ∑ k ∈ Finset.range (L + 1), (L + 1).choose (k + 1) *
          (if k < s then 2 ^ L * 2 ^ k else 0) := by
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun k _ => ?_
        rw [← Finset.sum_mul, sum_choose_reflect]
    _ = _ := by
        symm
        apply Finset.sum_subset_zero_on_sdiff
        · intro k
          simp only [Finset.mem_range]
          omega
        · intro k hk
          simp only [Finset.mem_sdiff, Finset.mem_range] at hk
          simp [show ¬ k < s by omega]
        · intro k hk
          simp only [Finset.mem_range] at hk
          simp only [hk, ↓reduceIte]
          ring

/-- `∑_(j=1)^s 2^j binomial(L+1,j) = ∑_(k<s) 2^(k+1) binomial(L+1,k+1)`. -/
theorem supportSum_eq (L : ℕ) : ∀ s : ℕ,
    supportSum L s = ∑ k ∈ Finset.range s, (2 : ℝ) ^ (k + 1) * ((L + 1).choose (k + 1) : ℝ)
  | 0 => by simp [supportSum]
  | s + 1 => by
    rw [Finset.sum_range_succ, ← supportSum_eq L s, supportSum, supportSum,
      Finset.sum_Icc_succ_top (by omega)]

/-- The count bound of the claim. -/
theorem countBound_holds : countBound := by
  intro M L s _ hLM _ hsL
  have h2 : (2 : ℝ) ^ ((L : ℤ) - 1) * 2 = 2 ^ L := by
    rw [zpow_sub_one₀ two_ne_zero, zpow_natCast, inv_mul_cancel_right₀ two_ne_zero]
  calc (countN M L s : ℝ)
      ≤ ((∑ k ∈ Finset.range s, 2 ^ L * 2 ^ k * (L + 1).choose (k + 1) : ℕ) : ℝ) := by
        exact_mod_cast countN_le hLM hsL
    _ = (2 : ℝ) ^ ((L : ℤ) - 1) * supportSum L s := by
        rw [supportSum_eq, Finset.mul_sum]
        push_cast
        refine Finset.sum_congr rfl fun k _ => ?_
        rw [← h2]
        ring

/-! The small-support estimate and the asymptotic consequence -/

theorem supportSum_ge_one (L s : ℕ) (hs : 1 ≤ s) : 1 ≤ supportSum L s := by
  have h1 : (2 : ℝ) ^ 1 * ((L + 1).choose 1 : ℝ) ≤ supportSum L s :=
    Finset.single_le_sum (f := fun j => (2 : ℝ) ^ j * ((L + 1).choose j : ℝ))
      (fun j _ => by positivity) (Finset.mem_Icc.mpr ⟨le_rfl, hs⟩)
  have h2 : (1 : ℝ) ≤ (2 : ℝ) ^ 1 * ((L + 1).choose 1 : ℝ) := by
    rw [Nat.choose_one_right]
    push_cast
    have : (0 : ℝ) ≤ L := Nat.cast_nonneg L
    linarith
  exact h2.trans h1

/-- With `θ = s/M`, `∑_(j=1)^s 2^j binomial(L+1,j) ≤ θ^(-s) (1+2θ)^(L+1)
≤ θ^(-s) e^(2s)`, so its logarithm is at most `-s log(s/M) + 2s`. -/
theorem log_supportSum_le {L s M : ℕ} (hs : 1 ≤ s) (hsL : s ≤ L + 1) (hLM : L < M) :
    Real.log (supportSum L s) ≤ -((s : ℝ) * Real.log ((s : ℝ) / M)) + 2 * s := by
  set θ : ℝ := (s : ℝ) / M with hθ
  have hM : (0 : ℝ) < M := by exact_mod_cast (show 0 < M by omega)
  have hs0 : (0 : ℝ) < s := by exact_mod_cast hs
  have hθ0 : 0 < θ := div_pos hs0 hM
  have hθ1 : θ ≤ 1 := by
    rw [hθ, div_le_one hM]
    exact_mod_cast (show s ≤ M by omega)
  have hθL : θ * ((L : ℝ) + 1) ≤ s := by
    rw [hθ, div_mul_eq_mul_div, div_le_iff₀ hM]
    have : ((L : ℝ) + 1) ≤ M := by exact_mod_cast (show L + 1 ≤ M by omega)
    nlinarith
  have hbound : supportSum L s ≤ (θ⁻¹) ^ s * Real.exp (2 * s) := by
    calc supportSum L s
        ≤ ∑ j ∈ Finset.Icc 1 s,
            (θ⁻¹) ^ s * ((2 * θ) ^ j * ((L + 1).choose j : ℝ)) := by
          refine Finset.sum_le_sum fun j hj => ?_
          rw [Finset.mem_Icc] at hj
          have hpow : (2 : ℝ) ^ j = (θ⁻¹) ^ j * (2 * θ) ^ j := by
            rw [← mul_pow]
            congr 1
            field_simp
          have hle : (θ⁻¹) ^ j ≤ (θ⁻¹) ^ s :=
            pow_le_pow_right₀ ((one_le_inv₀ hθ0).mpr hθ1) hj.2
          rw [hpow, mul_assoc]
          exact mul_le_mul_of_nonneg_right hle (by positivity)
      _ = (θ⁻¹) ^ s * ∑ j ∈ Finset.Icc 1 s, (2 * θ) ^ j * ((L + 1).choose j : ℝ) := by
          rw [Finset.mul_sum]
      _ ≤ (θ⁻¹) ^ s *
            ∑ j ∈ Finset.range (L + 1 + 1), (2 * θ) ^ j * ((L + 1).choose j : ℝ) := by
          refine mul_le_mul_of_nonneg_left (Finset.sum_le_sum_of_subset_of_nonneg ?_ ?_)
            (by positivity)
          · intro j
            simp only [Finset.mem_Icc, Finset.mem_range]
            omega
          · intro j _ _
            positivity
      _ = (θ⁻¹) ^ s * (2 * θ + 1) ^ (L + 1) := by
          rw [add_pow]
          simp only [one_pow, mul_one]
      _ ≤ (θ⁻¹) ^ s * Real.exp (2 * s) := by
          refine mul_le_mul_of_nonneg_left ?_ (by positivity)
          calc (2 * θ + 1) ^ (L + 1) ≤ Real.exp (2 * θ) ^ (L + 1) :=
                pow_le_pow_left₀ (by positivity) (Real.add_one_le_exp _) _
            _ = Real.exp (((L + 1 : ℕ) : ℝ) * (2 * θ)) := by rw [Real.exp_nat_mul]
            _ ≤ Real.exp (2 * s) := by
                rw [Real.exp_le_exp]
                push_cast
                nlinarith
  have hpos : 0 < supportSum L s := lt_of_lt_of_le one_pos (supportSum_ge_one L s hs)
  calc Real.log (supportSum L s) ≤ Real.log ((θ⁻¹) ^ s * Real.exp (2 * s)) :=
        Real.log_le_log hpos hbound
    _ = -((s : ℝ) * Real.log θ) + 2 * s := by
        rw [Real.log_mul (by positivity) (by positivity), Real.log_pow, Real.log_inv,
          Real.log_exp]
        ring

/-- The asymptotic consequence of the claim. -/
theorem asymptoticBound_holds : asymptoticBound := by
  intro ρ hρ M L s _hM hside hρL hsM
  set e : ℕ → ℝ := fun k => Real.logb 2 (supportSum (L k) (s k)) with he
  have hu : Tendsto (fun k => (s k : ℝ) / M k) atTop (nhds 0) := hsM.tendsto_div_nhds_zero
  have hf : Tendsto (fun k => Real.negMulLog ((s k : ℝ) / M k) + 2 * ((s k : ℝ) / M k))
      atTop (nhds 0) := by
    have h1 := (Real.continuous_negMulLog.tendsto 0).comp hu
    simpa using h1.add (hu.const_mul 2)
  have heo : e =o[atTop] (fun k => (M k : ℝ)) := by
    rw [isLittleO_iff]
    intro c hc
    have hc2 : 0 < c * Real.log 2 := mul_pos hc (Real.log_pos one_lt_two)
    filter_upwards [hside, (tendsto_order.1 hf).2 _ hc2] with k hk hfk
    obtain ⟨hM1, hLM, hs1, hsL⟩ := hk
    have hMpos : (0 : ℝ) < M k := by exact_mod_cast (show 0 < M k by omega)
    have he0 : 0 ≤ e k := Real.logb_nonneg one_lt_two (supportSum_ge_one _ _ hs1)
    rw [Real.norm_of_nonneg he0, Real.norm_of_nonneg hMpos.le]
    have hlog := log_supportSum_le hs1 hsL hLM
    have hid : -((s k : ℝ) * Real.log ((s k : ℝ) / M k)) + 2 * s k =
        M k * (Real.negMulLog ((s k : ℝ) / M k) + 2 * ((s k : ℝ) / M k)) := by
      rw [Real.negMulLog]
      field_simp
    have hle : Real.log (supportSum (L k) (s k)) ≤ M k * (c * Real.log 2) := by
      rw [hid] at hlog
      exact hlog.trans (mul_le_mul_of_nonneg_left hfk.le hMpos.le)
    rw [he]
    simp only
    rw [Real.logb, div_le_iff₀ (Real.log_pos one_lt_two)]
    linarith
  have hbound : ∀ᶠ k in atTop, (countN (M k) (L k) (s k) : ℝ) / 2 ^ (M k - 1) ≤
      (2 : ℝ) ^ (-(1 - ρ) * M k + e k) := by
    filter_upwards [hside, hρL] with k hk hLk
    obtain ⟨hM1, hLM, hs1, hsL⟩ := hk
    have hN := countBound_holds (M k) (L k) (s k) hM1 hLM hs1 hsL
    have hpos : 0 < supportSum (L k) (s k) :=
      lt_of_lt_of_le one_pos (supportSum_ge_one _ _ hs1)
    have hS : supportSum (L k) (s k) = (2 : ℝ) ^ (e k) :=
      (Real.rpow_logb two_pos (by norm_num) hpos).symm
    have hL : (2 : ℝ) ^ ((L k : ℤ) - 1) = (2 : ℝ) ^ ((L k : ℝ) - 1) := by
      rw [← Real.rpow_intCast]
      push_cast
      rfl
    have hMk : (2 : ℝ) ^ (M k - 1) = (2 : ℝ) ^ ((M k : ℝ) - 1) := by
      rw [← Real.rpow_natCast, Nat.cast_sub hM1, Nat.cast_one]
    rw [hMk, div_le_iff₀ (by positivity)]
    calc (countN (M k) (L k) (s k) : ℝ) ≤ 2 ^ ((L k : ℝ) - 1) * 2 ^ (e k) := by
          rw [← hL, ← hS]
          exact hN
      _ = 2 ^ ((L k : ℝ) - 1 + e k) := (Real.rpow_add two_pos _ _).symm
      _ ≤ 2 ^ (-(1 - ρ) * M k + e k + ((M k : ℝ) - 1)) :=
          Real.rpow_le_rpow_of_exponent_le one_le_two (by nlinarith)
      _ = 2 ^ (-(1 - ρ) * M k + e k) * 2 ^ ((M k : ℝ) - 1) := Real.rpow_add two_pos _ _
  refine ⟨⟨e, heo, hbound⟩, ?_⟩
  have hc : 0 < (1 - ρ) / 2 := by linarith
  filter_upwards [hbound, isLittleO_iff.mp heo hc, hside] with k hk hek hsk
  have hM1 := hsk.1
  have hMpos : (0 : ℝ) < M k := by exact_mod_cast (show 0 < M k by omega)
  rw [Real.norm_of_nonneg hMpos.le, Real.norm_eq_abs] at hek
  have hek' : e k ≤ (1 - ρ) / 2 * M k := (le_abs_self _).trans hek
  have hlt : (2 : ℝ) ^ (-(1 - ρ) * M k + e k) < 1 :=
    Real.rpow_lt_one_of_one_lt_of_neg one_lt_two (by nlinarith)
  have h2pos : (0 : ℝ) < 2 ^ (M k - 1) := by positivity
  have hlt' : (countN (M k) (L k) (s k) : ℝ) < 2 ^ (M k - 1) := by
    have := hk.trans_lt hlt
    rwa [div_lt_one h2pos] at this
  exact_mod_cast hlt'

/-- The full claim. -/
theorem claim : statement :=
  ⟨countBound_holds, asymptoticBound_holds⟩

end Collatz.L769
