/-
Collatz/G0Cycles/L11668_AntiperiodFoldCoalescence/Proof.lean -- proof of
claim L11668.

Wiki claim: wiki/theory/g0_cycles/L11668_antiperiod_fold_coalescence (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Carries: tracking an affine relation through each aligned pair of
  letters gives the carry difference and shows the prefix sums agree only
  at the half boundaries, which identifies the equal-half cuts and proves
  primitivity (`walk`, `PairPath`, `halvesPath`, `carryDiff`, `cuts`,
  `primitive`).
* Source steps: rotating the integral cycle equation gives the exact
  source steps, whose first exponents give the fold and the one-step
  transient, and periodicity rules out the proposed carry (`CycleAt`,
  `CycleAt.rotate`, `source`, `foldLocal`, `folded`, `cancelOnCycle`,
  `noCarry`, `transient`, `allConsequences`).
* Unboundedness: choosing between two fixed block types keeps the ratio
  `2^sum / 3^length` between 1 and 2; the normalized carry grows with the
  block count, and a uniform prefix bound carries the growth to every
  phase, with cyclic run bound 32 (`Balanced`, `balancedExists`,
  `Balanced.totalGrowth`, `PrefixBound`, `Balanced.prefixBound`,
  `Balanced.runs`, `unboundedWords`).
-/
import Collatz.G0Cycles.L11668_AntiperiodFoldCoalescence.Statement

set_option linter.unusedSimpArgs false
set_option linter.unnecessarySeqFocus false

namespace Collatz.L11668

namespace Calibration
open Collatz.L11668
abbrev Trip := ℕ × ℕ × ℕ
abbrev P (x : Trip) := wordP x.1 x.2.1 x.2.2
abbrev Q (x : Trip) := wordQ x.1 x.2.1 x.2.2
abbrev blocks (f : Trip → List ℕ) (L : List Trip) := (L.map f).flatten

theorem pLen (x : Trip) : (P x).length = x.1 + x.2.1 + x.2.2 + 8 := by
  simp [P, wordP]; omega
theorem qLen (x : Trip) : (Q x).length = x.1 + x.2.1 + x.2.2 + 8 := by
  simp [Q, wordQ]; omega
theorem pSum (x : Trip) : (P x).sum = 2*x.1 + x.2.1 + x.2.2 + 17 := by
  simp [P, wordP, List.sum_replicate_nat]; omega
theorem qSum (x : Trip) : (Q x).sum = 2*x.1 + x.2.1 + x.2.2 + 17 := by
  simp [Q, wordQ, List.sum_replicate_nat]; omega

theorem dataCounts (L : List Trip) : Counts L := by
  have aux (f : Trip → List ℕ) (hl : ∀ x, (f x).length = x.1+x.2.1+x.2.2+8)
      (hs : ∀ x, (f x).sum = 2*x.1+x.2.1+x.2.2+17) :
      (blocks f L).length = (L.map fun x => x.1+x.2.1+x.2.2+8).sum ∧
      (blocks f L).sum = (L.map fun x => 2*x.1+x.2.1+x.2.2+17).sum := by
    induction L with
    | nil => simp [blocks]
    | cons x l ih =>
      simpa only [blocks, List.map_cons, List.flatten_cons, List.length_append, List.sum_append,
        List.sum_cons, hl, hs, ih.1, ih.2, and_self] using And.intro
          (congrArg ((x.1+x.2.1+x.2.2+8)+·) ih.1) (congrArg ((2*x.1+x.2.1+x.2.2+17)+·) ih.2)
  obtain ⟨hp, hp'⟩ := aux P pLen pSum
  obtain ⟨hq, hq'⟩ := aux Q qLen qSum
  change ([1,1,3] ++ blocks P L ++ [2,1,3]).length = _ ∧
    ([1,1,3] ++ blocks P L ++ [2,1,3]).sum = _ ∧
    ([5,1,1] ++ blocks Q L ++ [1,1,2]).length = _ ∧
    ([5,1,1] ++ blocks Q L ++ [1,1,2]).sum = _
  simp only [List.length_append, List.length_cons, List.length_nil, List.sum_append,
    List.sum_cons, List.sum_nil, hp, hp', hq, hq', halfLen, halfSum]
  refine ⟨?_,?_,?_,?_⟩ <;> ring

theorem tpos (L : List Trip) : 0 < halfLen L := by unfold halfLen; omega
theorem rpos (L : List Trip) : 0 < halfSum L := by unfold halfSum; omega

theorem carry_app (A B : List ℕ) :
    carry (A ++ B) = 3^B.length * carry A + 2^A.sum * carry B := by
  induction A with
  | nil => simp [carry]
  | cons e A ih =>
    simp only [List.cons_append, carry, List.length_append, List.sum_cons, pow_add, ih]
    ring

def walk : List ℕ → ℚ → ℚ
  | [], x => x
  | e :: w, x => walk w ((3*x+1)/2^e)

theorem walk_app (A B : List ℕ) (x : ℚ) : walk (A ++ B) x = walk B (walk A x) := by
  induction A generalizing x with
  | nil => rfl
  | cons e w ih => exact ih _

theorem walk_eq (W : List ℕ) (x : ℚ) :
    2^W.sum * walk W x = 3^W.length * x + (carry W : ℚ) := by
  induction W generalizing x with
  | nil => simp [walk, carry]
  | cons e w ih =>
    simp only [List.sum_cons, pow_add, walk, mul_assoc, ih, carry, Int.cast_add, Int.cast_pow,
      Int.cast_ofNat, Int.cast_mul, List.length_cons, pow_succ]
    field_simp
    <;> ring

/-- Transport of an affine relation along a pair of equally long words.
The integer index records the difference of their prefix sums. -/
structure PairPath (g : ℤ) (c : ℚ) (h : ℤ) (b : ℚ) (A B : List ℕ) : Prop where
  len : A.length = B.length
  gap : g + B.sum - A.sum = h
  interior : ∀ i, 0 < i → i < A.length → g + (B.take i).sum - (A.take i).sum ≠ 0
  transport : ∀ x : ℚ, walk A ((2:ℚ)^g*x+c) = (2:ℚ)^h * walk B x + b

theorem emptyPath (g : ℤ) (c : ℚ) : PairPath g c g c [] [] := by
  constructor <;> simp [walk]
theorem singlePath {g h : ℤ} {c b : ℚ} {e f : ℕ} (hg : g + f - e = h)
    (hc : ∀ x : ℚ, (3*(2^g*x+c)+1)/2^e = 2^h*((3*x+1)/2^f)+b) :
    PairPath g c h b [e] [f] := by
  exact ⟨rfl, by simpa using hg, by intro i hi hi'; simp only [List.length_singleton] at hi'; omega, hc⟩

theorem PairPath.join {g h j : ℤ} {c b k : ℚ} {A B C D : List ℕ}
    (u : PairPath g c h b A B) (v : PairPath h b j k C D) (hn : h ≠ 0) :
    PairPath g c j k (A ++ C) (B ++ D) := by
  constructor
  · simp [u.len, v.len]
  · simp only [List.sum_append, Nat.cast_add]
    linarith [u.gap, v.gap]
  · intro i hi hi'
    simp only [List.length_append] at hi'
    rcases lt_trichotomy i A.length with hh|rfl|hh
    · rw [List.take_append_of_le_length hh.le, List.take_append_of_le_length (u.len ▸ hh.le)]
      exact u.interior i hi hh
    · rw [List.take_append_length, u.len, List.take_append_length, u.gap]
      exact hn
    · let n := i - A.length
      have hiA : i = A.length+n := by dsimp [n]; omega
      have hiB : i = B.length+n := by rw [← u.len, ← hiA]
      rw [show (A++C).take i = A ++ C.take n by rw [hiA, List.take_length_add_append],
        show (B++D).take i = B ++ D.take n by rw [hiB, List.take_length_add_append]]
      simp only [List.sum_append, Nat.cast_add]
      have := v.interior n (by dsimp [n]; omega) (by dsimp [n]; omega)
      intro he
      apply this
      linarith [u.gap]
  · intro x
    simp only [walk_app, u.transport, v.transport]

theorem loopPath {g : ℤ} {c : ℚ} {e : ℕ} (s : PairPath g c g c [e] [e])
    (hg : g ≠ 0) (n : ℕ) : PairPath g c g c (List.replicate n e) (List.replicate n e) := by
  induction n with
  | zero => exact emptyPath .. 
  | succ n ih => simpa only [List.replicate_succ, List.singleton_append] using s.join ih hg

theorem blockPath (u v w : ℕ) : PairPath 2 (-3) 2 (-3) (wordP u v w) (wordQ u v w) := by
  have a : PairPath 2 (-3) 2 (-3) [2] [2] := by apply singlePath <;> norm_num <;> intro x <;> ring
  have b : PairPath 2 (-3) 3 (-3) [2] [3] := by apply singlePath <;> norm_num <;> intro x <;> ring
  have c : PairPath 3 (-3) (-1) (-1/2) [5] [1] := by apply singlePath <;> norm_num <;> intro x <;> ring
  have d : PairPath (-1) (-1/2) (-1) (-1/2) [1] [1] := by apply singlePath <;> norm_num <;> intro x <;> ring
  have e : PairPath (-1) (-1/2) (-4) (-1/16) [4] [1] := by apply singlePath <;> norm_num <;> intro x <;> ring
  have f : PairPath (-4) (-1/16) (-3) (3/8) [1] [2] := by apply singlePath <;> norm_num <;> intro x <;> ring
  have g : PairPath (-3) (3/8) 1 1 [1] [5] := by apply singlePath <;> norm_num <;> intro x <;> ring
  have h : PairPath 1 1 1 1 [1] [1] := by apply singlePath <;> norm_num <;> intro x <;> ring
  have j : PairPath 1 1 3 1 [1] [3] := by apply singlePath <;> norm_num <;> intro x <;> ring
  have k : PairPath 3 1 2 (-1) [2] [1] := by apply singlePath <;> norm_num <;> intro x <;> ring
  have m : PairPath 2 (-1) 2 (-3) [1] [1] := by apply singlePath <;> norm_num <;> intro x <;> ring
  have s := (loopPath a (by decide) u).join b (by decide)
  have s := (s.join c (by decide)).join (loopPath d (by decide) v) (by decide)
  have s := ((s.join e (by decide)).join f (by decide)).join g (by decide)
  have s := (s.join (loopPath h (by decide) w) (by decide)).join j (by decide)
  have s := (s.join k (by decide)).join m (by decide)
  unfold wordP wordQ
  rw [List.replicate_succ' (n := u), List.replicate_succ (n := v+1), List.replicate_succ' (n := v),
    List.replicate_succ (n := w+2), List.replicate_succ (n := w+1), List.replicate_succ' (n := w)]
  simpa only [List.append_assoc, List.cons_append, List.nil_append] using s

theorem halvesPath (L : List Trip) : PairPath 0 2 0 (-2) (wordU L) (wordV L) := by
  have allBlocks : PairPath 2 (-3) 2 (-3) (blocks P L) (blocks Q L) := by
    induction L with
    | nil => exact emptyPath .. 
    | cons x l ih => exact (blockPath ..).join ih (by decide)
  have a : PairPath 0 2 4 3 [1] [5] := by apply singlePath <;> norm_num <;> intro x <;> ring
  have b : PairPath 4 3 4 (-3) [1] [1] := by apply singlePath <;> norm_num <;> intro x <;> ring
  have c : PairPath 4 (-3) 2 (-3) [3] [1] := by apply singlePath <;> norm_num <;> intro x <;> ring
  have d : PairPath 2 (-3) 1 (-3) [2] [1] := by apply singlePath <;> norm_num <;> intro x <;> ring
  have e : PairPath 1 (-3) 1 (-5) [1] [1] := by apply singlePath <;> norm_num <;> intro x <;> ring
  have f : PairPath 1 (-5) 0 (-2) [3] [2] := by apply singlePath <;> norm_num <;> intro x <;> ring
  have s := ((a.join b (by decide)).join c (by decide)).join allBlocks (by decide)
  have s := ((s.join d (by decide)).join e (by decide)).join f (by decide)
  simpa only [wordU, wordV, List.append_assoc, List.cons_append, List.nil_append] using s

theorem carryDiff (L : List Trip) : carry (wordV L) - carry (wordU L) = 2*bigE L := by
  obtain ⟨hl, hs, hl', hs'⟩ := dataCounts L
  have he := (halvesPath L).transport 0
  norm_num at he
  have hu := walk_eq (wordU L) 2
  have hv := walk_eq (wordV L) 0
  rw [hl, hs] at hu
  rw [hl', hs'] at hv
  unfold bigE
  exact_mod_cast (show (carry (wordV L):ℚ) - carry (wordU L) =
      2*((2:ℚ)^halfSum L+3^halfLen L) by
    linear_combination hu - hv - (2:ℚ)^halfSum L * he)

theorem window {A B : List ℕ} (hl : A.length = B.length) {i : ℕ} (hi : i ≤ A.length) :
    (((A++B).rotate i).take A.length).sum + (A.take i).sum =
      A.sum + (B.take i).sum := by
  rw [List.rotate_eq_drop_append_take (by simp; omega),
    List.drop_append_of_le_length hi, List.take_append_of_le_length hi, List.append_assoc]
  have ht : A.length = (A.drop i).length + i := by simp; omega
  conv_lhs => arg 1; arg 1; arg 1; rw [ht]
  rw [List.take_length_add_append, List.take_append_of_le_length (hl ▸ hi), List.sum_append]
  have hh := congrArg List.sum (List.take_append_drop i A)
  rw [List.sum_append] at hh
  omega

theorem lengthS (L : List Trip) : (wordS L).length = 2*halfLen L := by
  obtain ⟨hl, -, hl', -⟩ := dataCounts L
  simp [wordS, hl, hl', two_mul]

theorem cuts (L : List Trip) (i : ℕ) (hi : i < 2*halfLen L) :
    IsEqualHalfCut (wordS L) (halfLen L) (halfSum L) i ↔ i = 0 ∨ i = halfLen L := by
  obtain ⟨ul, us, vl, vs⟩ := dataCounts L
  let t := halfLen L
  have hlen := ul.trans vl.symm
  have inner (j : ℕ) (hj : 0 < j) (hj' : j < halfLen L) :
      (wordV L |>.take j).sum ≠ (wordU L |>.take j).sum := by
    intro eq
    have h := (halvesPath L).interior j hj (ul ▸ hj')
    simp [eq] at h
  unfold IsEqualHalfCut wordS
  constructor
  · intro eq
    by_contra! hn
    by_cases h : i ≤ halfLen L
    · have w := window hlen (i := i) (ul ▸ h)
      rw [ul, us, eq] at w
      exact inner i (by omega) (by omega) (by omega)
    · let j := i-halfLen L
      have hij : i = (wordU L).length + j := by dsimp [j]; omega
      rw [hij, ← List.rotate_rotate, List.rotate_append_length_eq] at eq
      have w := window hlen.symm (i := j) (by dsimp [j]; omega)
      rw [vl, vs, eq] at w
      exact inner j (by dsimp [j]; omega) (by dsimp [j]; omega) (by omega)
  · rintro (rfl|rfl)
    · simpa only [List.rotate_zero, ← ul, List.take_append_length] using us
    · rw [← ul, List.rotate_append_length_eq, hlen, List.take_append_length, vs]

theorem primitive (L : List Trip) : IsPrimitive (wordS L) := by
  intro k V hk eq
  have len := congrArg List.length eq
  simp [lengthS] at len
  have t := tpos L
  have hv : 0 < V.length := by by_contra! hn; simp [Nat.eq_zero_of_le_zero hn] at len; omega
  have hlt : V.length < 2*halfLen L := by
    have := Nat.mul_le_mul_right V.length hk
    nlinarith
  obtain ⟨n, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (show k ≠ 0 by omega)
  have rot : (wordS L).rotate V.length = wordS L := by
    rw [eq]
    conv_lhs => rw [List.replicate_succ, List.flatten_cons, List.rotate_append_length_eq]
    rw [List.replicate_succ', List.flatten_append, List.flatten_cons, List.flatten_nil,
      List.append_nil]
  have cut0 := (cuts L 0 (by omega)).2 (Or.inl rfl)
  have hc : IsEqualHalfCut (wordS L) (halfLen L) (halfSum L) V.length := by
    unfold IsEqualHalfCut at *
    simpa only [rot, List.rotate_zero] using cut0
  have hv' := (cuts L _ hlt).1 hc
  obtain ⟨ul, -, -, -⟩ := dataCounts L
  rw [show V.length = (wordU L).length by omega, wordS, List.rotate_append_length_eq] at rot
  have bad := congrArg List.head? rot
  exact (by decide : (some 5 : Option ℕ) ≠ some 1) bad

abbrev A2 (L : List Trip) : ℤ := 2^halfSum L
abbrev B3 (L : List Trip) : ℤ := 3^halfLen L
def topNum (L : List Trip) := carry (wordU L) + 2*A2 L

theorem denS (L : List Trip) : denom (wordS L) = bigE L * bigH L := by
  obtain ⟨ul, us, vl, vs⟩ := dataCounts L
  simp only [wordS, denom, List.sum_append, List.length_append, us, vs, ul, vl, pow_add,
    bigE, bigH]
  ring

theorem numS (L : List Trip) : carry (wordS L) = bigE L * topNum L := by
  obtain ⟨ul, us, vl, vs⟩ := dataCounts L
  have diff := carryDiff L
  rw [wordS, carry_app, us, vl]
  unfold bigE at *
  unfold topNum A2
  linear_combination (2:ℤ)^halfSum L * diff

theorem numSwap (L : List Trip) : carry (wordV L ++ wordU L) = bigE L * (topNum L - 2*bigH L) := by
  obtain ⟨ul, us, vl, vs⟩ := dataCounts L
  have diff := carryDiff L
  rw [carry_app, vs, ul]
  unfold bigE at *
  unfold topNum bigH A2
  linear_combination (3:ℤ)^halfLen L * diff

theorem sumNum (L : List Trip) : carry (wordU L) + carry (wordV L) =
    2*topNum L + (-2)*bigH L := by
  have h := carryDiff L
  unfold topNum bigH bigE A2 at *
  linarith

theorem oddThree (k : ℕ) : Odd ((3:ℤ)^k) := (by decide : Odd (3:ℤ)).pow
theorem evenTwo {k : ℕ} (h : 0 < k) : Even ((2:ℤ)^k) := (by decide : Even (2:ℤ)).pow_of_ne_zero h.ne'
theorem oddH (L : List Trip) : Odd (bigH L) := (evenTwo (rpos L)).sub_odd (oddThree _)
theorem oddCoprime {D : ℤ} (h : Odd D) : IsCoprime D 2 := by
  obtain ⟨k,hk⟩ := h
  exact ⟨1,-k,by linarith⟩
theorem epos (L : List Trip) : 0 < bigE L := by unfold bigE; positivity

theorem cond (L : List Trip) : conductor (wordS L) =
    bigH L / (Int.gcd (bigH L) (carry (wordU L) + carry (wordV L)) : ℤ) := by
  rw [Collatz.L11668.conductor, denS, numS, Int.gcd_mul_left, Nat.cast_mul,
    Int.natCast_natAbs, abs_of_pos (epos L), Int.mul_ediv_mul_of_pos _ _ (epos L),
    sumNum, Int.gcd_add_mul_right_right,
    Int.gcd_mul_right_right_of_gcd_eq_one (Int.isCoprime_iff_gcd_eq_one.mp (oddCoprime (oddH L)))]

theorem admitsH {L : List Trip} (hh : 0 < bigH L) : Admits L (bigH L) :=
  ⟨hh, oddH _, by rw [cond]; exact Int.ediv_dvd_of_dvd (Int.gcd_dvd_left ..)⟩

theorem denpos {L : List Trip} (h : 0 < bigH L) : 0 < denom (wordS L) := by
  rw [denS]; exact mul_pos (epos _) h

def Positive (W : List ℕ) := ∀ e ∈ W, 0 < e

theorem positiveBlocks (L : List Trip) (f : Trip → List ℕ) (hf : ∀ x, Positive (f x)) :
    Positive (blocks f L) := by
  intro e he
  obtain ⟨l,hl,he⟩ := List.mem_flatten.mp he
  obtain ⟨x,hx,rfl⟩ := List.mem_map.mp hl
  exact hf x e he

theorem positiveS (L : List Trip) : Positive (wordS L) := by
  have hp : ∀ x, Positive (P x) := by
    intro x e he
    simp [P, wordP, List.mem_replicate] at he
    omega
  have hq : ∀ x, Positive (Q x) := by
    intro x e he
    simp [Q, wordQ, List.mem_replicate] at he
    omega
  have pp := positiveBlocks L P hp
  have pq := positiveBlocks L Q hq
  intro e he
  change e ∈ ([1,1,3] ++ blocks P L ++ [2,1,3]) ++ ([5,1,1] ++ blocks Q L ++ [1,1,2]) at he
  simp only [List.mem_append, List.mem_cons, List.not_mem_nil, or_false] at he
  have := pp e
  have := pq e
  rcases he with ((a|a)|a)|((a|a)|a)
  all_goals first | solve_by_elim | omega

theorem carryNonneg (W : List ℕ) : 0 ≤ carry W := by
  induction W with
  | nil => exact le_rfl
  | cons e W ih => simp only [carry]; positivity

theorem carryPos {W : List ℕ} (hn : W ≠ []) : 0 < carry W := by
  cases W with
  | nil => contradiction
  | cons e W => simp only [carry]; have := carryNonneg W; positivity

theorem carryOdd {W : List ℕ} (hn : W ≠ []) (hw : Positive W) : Odd (carry W) := by
  cases W with
  | nil => contradiction
  | cons e W =>
    exact (oddThree _).add_even ((evenTwo (hw e (by simp))).mul_right _)

theorem sumPos {W : List ℕ} (hn : W ≠ []) (hw : Positive W) : 0 < W.sum := by
  cases W with
  | nil => contradiction
  | cons e W => have := hw e (by simp); simp; omega

theorem valOdd {y : ℤ} (hy : Odd y) (e : ℕ) : padicValInt 2 ((2:ℤ)^e*y) = e := by
  have hy' := Int.odd_iff.mp hy
  rw [padicValInt.mul (pow_ne_zero _ (by decide)) (by omega),
    padicValInt.eq_zero_of_not_dvd (show ¬ ((2:ℕ):ℤ) ∣ y by omega), add_zero]
  change padicValNat 2 (((2:ℤ)^e).natAbs) = e
  rw [Int.natAbs_pow]
  exact padicValNat.prime_pow e

theorem exactStep {d x y : ℤ} {e : ℕ} (h : 3*x+d = 2^e*y) (hy : Odd y) :
    padicValInt 2 (3*x+d) = e ∧ fstep d x = y := by
  have hval : padicValInt 2 (3*x+d) = e := by rw [h, valOdd hy]
  exact ⟨hval, by rw [fstep, hval, h, Int.mul_ediv_cancel_left _ (pow_ne_zero _ (by decide))]⟩

/-- An integral solution of the cycle equation at a specified starting letter. -/
structure CycleAt (d : ℤ) (W : List ℕ) (x : ℤ) : Prop where
  dpos : 0 < d
  dodd : Odd d
  ne : W ≠ []
  letters : Positive W
  den : 0 < denom W
  eqn : denom W*x = d*carry W

theorem CycleAt.pos {d x : ℤ} {W : List ℕ} (s : CycleAt d W x) : 0 < x := by
  have hh := mul_pos s.dpos (carryPos s.ne)
  rw [← s.eqn] at hh
  exact pos_of_mul_pos_right hh s.den.le

theorem CycleAt.odd {d x : ℤ} {W : List ℕ} (s : CycleAt d W x) : Odd x := by
  have hh := s.dodd.mul (carryOdd s.ne s.letters)
  rw [← s.eqn] at hh
  exact (Int.odd_mul.mp hh).2

theorem CycleAt.advance {d x : ℤ} {e : ℕ} {W : List ℕ} (s : CycleAt d (e::W) x) :
    CycleAt d (W++[e]) (fstep d x) ∧ 3*x+d = 2^e * fstep d x := by
  let D := denom (e::W)
  have hd : denom (W++[e]) = D := by simp [D, denom, Nat.add_comm]
  have hodd : Odd D := (evenTwo (sumPos s.ne s.letters)).sub_odd (oddThree _)
  have hnum : (2:ℤ)^e * carry (W++[e]) = 3*carry (e::W)+D := by
    simp only [D, denom, carry_app, carry, List.sum_cons, List.length_cons, List.length_nil,
      pow_zero, mul_zero, add_zero, pow_add, pow_succ, mul_one]
    ring
  have heq : D*(3*x+d) = 2^e*(d*carry (W++[e])) := by
    linear_combination 3*s.eqn - d*hnum
  have hdv : D ∣ d*carry (W++[e]) :=
    ((oddCoprime hodd).pow_right (n := e)).dvd_of_dvd_mul_left ⟨3*x+d,heq.symm⟩
  obtain ⟨y,hy⟩ := hdv
  have sy : CycleAt d (W++[e]) y := by
    refine ⟨s.dpos,s.dodd,by simp, ?_,hd ▸ s.den, hd ▸ hy.symm⟩
    intro a ha
    apply s.letters
    simpa [or_comm] using ha
  have hx : 3*x+d = 2^e*y := by
    apply mul_left_cancel₀ (ne_of_gt s.den)
    change D*(3*x+d) = D*(2^e*y)
    rw [heq,hy]
    ring
  rw [(exactStep hx sy.odd).2]
  exact ⟨sy,hx⟩

theorem CycleAt.rotate {d x : ℤ} {W : List ℕ} (s : CycleAt d W x) (i : ℕ) :
    CycleAt d (W.rotate i) ((fstep d)^[i] x) := by
  induction i generalizing W x with
  | zero => simpa
  | succ i ih =>
    cases W with
    | nil => exact (s.ne rfl).elim
    | cons e W =>
      rw [List.rotate_cons_succ, Function.iterate_succ_apply]
      exact ih s.advance.1

theorem CycleAt.period {d x : ℤ} {W : List ℕ} (s : CycleAt d W x) :
    Function.IsPeriodicPt (fstep d) W.length x := by
  have h := (s.rotate W.length).eqn
  rw [List.rotate_length] at h
  exact mul_left_cancel₀ s.den.ne' (h.trans s.eqn.symm)

theorem source {L : List Trip} {d : ℤ} (hh : 0 < bigH L) (hd : Admits L d) :
    CycleAt d (wordS L) (seed L d) := by
  let D := denom (wordS L)
  let C := carry (wordS L)
  let g : ℤ := D.gcd C
  obtain ⟨k,hk⟩ := hd.2.2
  change d = D / g * k at hk
  have h1 : D/g*g = D := Int.ediv_mul_cancel (Int.gcd_dvd_left ..)
  have h2 : C/g*g = C := Int.ediv_mul_cancel (Int.gcd_dvd_right ..)
  have hdv : D ∣ d*C := by
    refine ⟨k*(C/g),?_⟩
    calc
      d*C = (D/g*k)*(C/g*g) := by rw [hk,h2]
      _ = (D/g*g)*(k*(C/g)) := by ring
      _ = D*(k*(C/g)) := by rw [h1]
  exact ⟨hd.1,hd.2.1,by simp [wordS,wordU],positiveS _,denpos hh,Int.mul_ediv_cancel' hdv⟩

theorem sourceHalf {L : List Trip} {d : ℤ} (hh : 0 < bigH L) (hd : Admits L d) :
    CycleAt d (wordV L ++ wordU L) (phase L d (halfLen L)) := by
  obtain ⟨ul, -, -, -⟩ := dataCounts L
  simpa only [phase, ← ul, wordS, List.rotate_append_length_eq] using
    (source hh hd).rotate (wordU L).length

theorem sourceNums {L : List Trip} {d : ℤ} (hh : 0 < bigH L) (hd : Admits L d) :
    bigH L * phase L d 0 = d*topNum L ∧
    bigH L * phase L d (halfLen L) = d*(topNum L - 2*bigH L) := by
  have a := (source hh hd).eqn
  have b := (sourceHalf hh hd).eqn
  have ds : denom (wordV L ++ wordU L) = denom (wordS L) := by simp [denom, wordS, add_comm]
  rw [denS, numS] at a
  rw [ds, denS, numSwap] at b
  constructor
  · apply mul_left_cancel₀ (epos L).ne'
    change bigE L*(bigH L*seed L d) = _
    linear_combination a
  · apply mul_left_cancel₀ (epos L).ne'
    linear_combination b

theorem phaseDiff {L : List Trip} {d : ℤ} (hh : 0 < bigH L) (hd : Admits L d) :
    phase L d 0 - phase L d (halfLen L) = 2*d := by
  obtain ⟨a,b⟩ := sourceNums hh hd
  apply mul_left_cancel₀ hh.ne'
  linear_combination a - b

theorem phaseSucc (L : List Trip) (d : ℤ) (i : ℕ) :
    phase L d (i+1) = fstep d (phase L d i) := Function.iterate_succ_apply' ..

theorem phaseAdd (L : List Trip) (d : ℤ) (i j : ℕ) :
    phase L d (i+j) = (fstep d)^[j] (phase L d i) := by
  rw [phase, Nat.add_comm, Function.iterate_add_apply]; rfl

def Reads (d : ℤ) (x : ℤ) : List ℕ → Prop
  | [] => True
  | e :: W => 3*x+d = 2^e * fstep d x ∧ Odd (fstep d x) ∧ Reads d (fstep d x) W

theorem CycleAt.reads {d x : ℤ} {A B : List ℕ} (s : CycleAt d (A++B) x) : Reads d x A := by
  induction A generalizing B x with
  | nil => trivial
  | cons e A ih =>
    obtain ⟨s',h⟩ := (show CycleAt d (e::(A++B)) x from s).advance
    exact ⟨h,s'.odd,ih (List.append_assoc .. ▸ s')⟩

theorem startReads {L : List Trip} {d : ℤ} (hh : 0 < bigH L) (hd : Admits L d) :
    Reads d (phase L d 0) [1,1,3] :=
  (source hh hd).reads (A := [1,1,3]) (B := blocks P L ++ [2,1,3] ++ wordV L)

theorem halfReads {L : List Trip} {d : ℤ} (hh : 0 < bigH L) (hd : Admits L d) :
    Reads d (phase L d (halfLen L)) [5,1,1] := by
  apply CycleAt.reads (B := blocks Q L ++ ([1,1,2] ++ wordU L))
  simpa only [wordV, List.append_assoc] using sourceHalf hh hd

abbrev foldSeed (x y : ℤ) := (x+y)/4

structure Folded (d x y : ℤ) : Prop where
  dvd : 4 ∣ x+y
  odd : Odd (foldSeed x y)
  one : padicValInt 2 (3*foldSeed x y+d) = 1
  two : padicValInt 2 (3*fstep d (foldSeed x y)+d) = 2
  three : padicValInt 2 (3*fstep d (fstep d (foldSeed x y))+d) = 1
  endsAt : (fstep d)^[3] (foldSeed x y) = (fstep d)^[3] x

theorem foldLocal {d x y : ℤ} (hd : Odd d) (hxy : x-y = 2*d)
    (hx : Reads d x [1,1,3]) (hy : Reads d y [5,1,1]) : Folded d x y := by
  obtain ⟨u1,_,u2,_,u3,_,_⟩ := hx
  obtain ⟨v1,vo,_⟩ := hy
  let b := fstep d y
  change 3*y+d = 32*b at v1
  change Odd b at vo
  norm_num at u1 u2 u3
  have od := Int.odd_iff.mp hd
  have ob := Int.odd_iff.mp vo
  have h1 := exactStep (d := d) (x := foldSeed x y) (y := 8*b+d) (e := 1)
    (by dsimp [foldSeed]; omega) (Int.odd_iff.mpr (by omega))
  have h2 := exactStep (d := d) (x := 8*b+d) (y := 6*b+d) (e := 2)
    (by ring) (Int.odd_iff.mpr (by omega))
  have h3 := exactStep (d := d) (x := 6*b+d) (y := 9*b+2*d) (e := 1)
    (by ring) (Int.odd_iff.mpr (by omega))
  refine ⟨by omega, Int.odd_iff.mpr (by dsimp [foldSeed]; omega), h1.1, ?_, ?_, ?_⟩
  · rw [h1.2,h2.1]
  · rw [h1.2,h2.2,h3.1]
  · change fstep d (fstep d (fstep d (foldSeed x y))) = fstep d (fstep d (fstep d x))
    rw [h1.2,h2.2,h3.2]
    omega

theorem folded {L : List Trip} {d : ℤ} (hh : 0 < bigH L) (hd : Admits L d) :
    Folded d (phase L d 0) (phase L d (halfLen L)) :=
  foldLocal hd.2.1 (phaseDiff hh hd) (startReads hh hd) (halfReads hh hd)

theorem atH {L : List Trip} (hh : 0 < bigH L) :
    phase L (bigH L) 0 + phase L (bigH L) (halfLen L) =
      carry (wordU L) + carry (wordV L) := by
  obtain ⟨a,b⟩ := sourceNums hh (admitsH hh)
  rw [mul_left_cancel₀ hh.ne' a, mul_left_cancel₀ hh.ne' b, sumNum]
  ring

theorem carryFour {L : List Trip} (hh : 0 < bigH L) :
    4 ∣ carry (wordU L) + carry (wordV L) ∧
    padicValInt 2 (carry (wordU L) + carry (wordV L)) = 2 := by
  rw [← atH hh]
  have f := folded hh (admitsH hh)
  refine ⟨f.dvd,?_⟩
  have h := valOdd f.odd 2
  simpa only [show (2:ℤ)^2 = 4 by decide, foldSeed, Int.mul_ediv_cancel' f.dvd] using h

theorem cancelOnCycle {α : Type*} {f : α → α} {n j : ℕ} {x y : α}
    (hx : Function.IsPeriodicPt f n x) (hy : Function.IsPeriodicPt f n y)
    (hj : j ≤ n) (he : f^[j] x = f^[j] y) : x = y := by
  have eq := congrArg f^[n-j] he
  simpa only [← Function.iterate_add_apply, Nat.sub_add_cancel hj, hx.eq, hy.eq] using eq

theorem noCarry {L : List Trip} (hh : 0 < bigH L) (W : List ℕ) (hw : Positive W)
    (hl : W.length = halfLen L) (hs : W.sum = halfSum L) :
    carry W ≠ (carry (wordU L) + carry (wordV L))/4 := by
  intro hc
  let d := bigH L
  let x := seed L d
  let y := phase L d (halfLen L)
  let z := foldSeed x y
  have hd : Admits L d := admitsH hh
  have s := source hh hd
  have ht := tpos L
  have hden : denom W = d := by simp [denom, d, bigH, hl, hs]
  have hz : z = carry W := by rw [hc, ← atH hh]; rfl
  have sz : CycleAt d W z := ⟨hh,oddH _,by intro h; simp [h] at hl; omega,
    hw,hden ▸ hh,by rw [hden,hz]⟩
  have per := sz.period
  rw [hl] at per
  have co : (fstep d)^[3] z = (fstep d)^[3] x := (folded hh hd).endsAt
  have per3 := per.apply_iterate 3
  rw [co] at per3
  have eq3 : (fstep d)^[3] y = (fstep d)^[3] x := by
    change (fstep d)^[3] (phase L d (halfLen L)) = phase L d 3
    rw [← phaseAdd, Nat.add_comm, phaseAdd]
    exact per3.eq
  have yx : y = x := cancelOnCycle (s.period.apply_iterate _) s.period
    (by rw [lengthS]; unfold halfLen; omega) eq3
  have hdi : x-y = 2*d := phaseDiff hh hd
  have dp : 0 < d := hh
  omega

theorem transientCalc {d x y a b c e : ℤ} (hd : 0 < d) (hy : 0 < y) (hxy : x-y = 2*d)
    (v1 : 3*y+d = 32*a) (v2 : 3*a+d = 2*b) (v3 : 3*b+d = 2*c)
    (v4 : 3*c+d = 8*e) (oc : Odd c) (oe : Odd e) :
    let j := (27*x-13*d)/512
    512 ∣ 27*x-13*d ∧ 0 < j ∧ Odd j ∧ padicValInt 2 (3*j+d) = 1 ∧
    fstep d j = e ∧ j ≠ c := by
  have hj : 27*x-13*d = 512*(c-2*e) := by linarith
  dsimp only
  refine ⟨⟨_,hj⟩,?_⟩
  rw [hj, Int.mul_ediv_cancel_left _ (by decide)]
  have eq : 3*(c-2*e)+d = 2^1*e := by linarith
  have ex := exactStep eq oe
  have hp : 0 < c-2*e := by linarith only [hj,hxy,hd,hy]
  have hodd : Odd (c-2*e) := oc.sub_even (even_two_mul e)
  have hne : c-2*e ≠ c := by
    intro he
    have he0 : e = 0 := by linarith only [he]
    rw [he0] at oe
    exact (by decide : ¬Odd (0:ℤ)) oe
  exact ⟨hp,hodd,ex.1,ex.2,hne⟩

theorem transientLocal {d x y : ℤ} (hd : 0 < d) (hy : 0 < y) (hxy : x-y = 2*d)
    (h : Reads d y [5,1,1,3]) :
    let j := (27*x-13*d)/512
    512 ∣ 27*x-13*d ∧ 0 < j ∧ Odd j ∧ padicValInt 2 (3*j+d) = 1 ∧
    fstep d j = (fstep d)^[4] y ∧ j ≠ (fstep d)^[3] y := by
  obtain ⟨v1,_,v2,_,v3,ho3,v4,ho4,_⟩ := h
  exact transientCalc hd hy hxy v1 v2 v3 v4 ho3 ho4

theorem transient {L : List Trip} (hh : 0 < bigH L) (v w : ℕ) (l : List Trip)
    (hl : L = (0,v,w)::l) (d : ℤ) (hd : Admits L d) :
    512 ∣ 27 * phase L d 0 - 13 * d ∧
    0 < (27 * phase L d 0 - 13 * d) / 512 ∧
    Odd ((27 * phase L d 0 - 13 * d) / 512) ∧
    padicValInt 2 (3 * ((27 * phase L d 0 - 13 * d) / 512) + d) = 1 ∧
    fstep d ((27 * phase L d 0 - 13 * d) / 512) = phase L d (halfLen L + 4) ∧
    ∀ i, phase L d i ≠ (27 * phase L d 0 - 13 * d) / 512 := by
  let y := phase L d (halfLen L)
  let j := (27*phase L d 0-13*d)/512
  have sy := sourceHalf hh hd
  have ht : (wordV L ++ wordU L).take 4 = [5,1,1,3] := by subst L; rfl
  have read : Reads d y [5,1,1,3] := by
    rw [← ht]
    apply CycleAt.reads (B := (wordV L ++ wordU L).drop 4)
    simpa only [List.take_append_drop] using sy
  obtain ⟨dv,jp,jo,jv,je,jn⟩ := transientLocal hd.1 sy.pos (phaseDiff hh hd) read
  refine ⟨dv,jp,jo,jv,by rw [phaseAdd]; exact je,?_⟩
  intro i he
  apply jn
  rw [← he]
  have per := (source hh hd).period
  apply cancelOnCycle (j := 1) (per.apply_iterate i) ((per.apply_iterate (halfLen L)).apply_iterate 3)
    (by rw [lengthS]; have := tpos L; omega)
  change fstep d (phase L d i) = (fstep d)^[4] y
  rw [he]
  exact je

theorem allConsequences {L : List Trip} (hh : 0 < bigH L) : Consequences L := by
  refine ⟨carryDiff _,cond _,lengthS _,primitive _,cuts _,?_,⟨(carryFour hh).1,noCarry hh⟩,
    transient hh⟩
  intro d hd
  have f := folded hh hd
  exact ⟨phaseDiff hh hd,(carryFour hh).2,f.dvd,f.one,f.two,f.three,f.endsAt⟩

/-- The two coefficients after dividing the word equation by the power of three. -/
def rate (W : List ℕ) : ℚ := 2^W.sum / 3^W.length
def bias (W : List ℕ) : ℚ := (carry W : ℚ) / 3^W.length

theorem ratePos (W : List ℕ) : 0 < rate W := by unfold rate; positivity
theorem biasNonneg (W : List ℕ) : 0 ≤ bias W := by
  unfold bias
  have := carryNonneg W
  positivity

theorem rateApp (A B : List ℕ) : rate (A++B) = rate A * rate B := by
  simp only [rate, List.sum_append, List.length_append, pow_add]
  ring
theorem biasApp (A B : List ℕ) : bias (A++B) = bias A + rate A*bias B := by
  simp only [bias, rate, carry_app, Int.cast_add, Int.cast_mul, Int.cast_pow, Int.cast_ofNat,
    List.length_append, pow_add]
  field_simp

theorem rateEq (L : List Trip) : rate (blocks Q L) = rate (blocks P L) := by
  induction L with
  | nil => rfl
  | cons x l ih =>
    change rate (Q x ++ blocks Q l) = rate (P x ++ blocks P l)
    rw [rateApp,rateApp,ih]
    simp [rate,pLen,pSum,qLen,qSum]

theorem sourceRate (L : List Trip) :
    rate (wordU L) = (2048/729)*rate (blocks P L) ∧ rate (wordV L) = rate (wordU L) := by
  obtain ⟨ul,us,vl,vs⟩ := dataCounts L
  constructor
  · change rate (([1,1,3] ++ blocks P L) ++ [2,1,3]) = _
    rw [rateApp,rateApp]
    rw [show rate [1,1,3] = 32/27 by decide +kernel,
      show rate [2,1,3] = 64/27 by decide +kernel]
    ring
  · simp only [rate,ul,us,vl,vs]

theorem readsFormula {d x : ℤ} {W : List ℕ} (h : Reads d x W) :
    2^W.sum * (fstep d)^[W.length] x = 3^W.length * x + d*carry W := by
  induction W generalizing x with
  | nil => simp [carry]
  | cons e W ih =>
    obtain ⟨he,_,hr⟩ := h
    simp only [List.sum_cons,pow_add,List.length_cons,Function.iterate_succ_apply,
      pow_succ,carry]
    linear_combination (2:ℤ)^e * ih hr - (3:ℤ)^W.length * he

theorem CycleAt.scaled {d x : ℤ} {W : List ℕ} (s : CycleAt d W x) :
    (rate W-1)*(x:ℚ) = (d:ℚ)*bias W := by
  have he := s.eqn
  unfold denom at he
  have eq : ((2:ℚ)^W.sum-3^W.length)*x = (d:ℚ)*carry W := by exact_mod_cast he
  unfold rate bias
  field_simp
  linear_combination eq

theorem CycleAt.prefixLower {d x : ℤ} {W : List ℕ} (s : CycleAt d W x) (j : ℕ)
    (hj : j ≤ W.length) : (x:ℚ) ≤ rate (W.take j) * ((fstep d)^[j] x : ℤ) := by
  let A := W.take j
  have ra : Reads d x A := by
    apply CycleAt.reads (B := W.drop j)
    simpa only [A, List.take_append_drop] using s
  have ha : A.length = j := by simp [A, Nat.min_eq_left hj]
  have eq := readsFormula ra
  rw [ha] at eq
  have le : x*3^j ≤ 2^A.sum*(fstep d)^[j] x := by
    rw [eq,mul_comm x]
    have := mul_nonneg s.dpos.le (carryNonneg A)
    linarith
  change (x:ℚ) ≤ rate A * _
  rw [rate,ha,div_mul_eq_mul_div,le_div_iff₀ (by positivity)]
  exact_mod_cast le

def PrefixBound (W : List ℕ) (b : ℚ) := ∀ i, rate (W.take i) ≤ b

theorem PrefixBound.mono {A : List ℕ} {b c : ℚ} (ha : PrefixBound A b) (h : b ≤ c) :
    PrefixBound A c := fun i => (ha i).trans h

theorem prefixApp {A B : List ℕ} {b c : ℚ} (ha : PrefixBound A c)
    (hb : PrefixBound B b) (h : rate A*b ≤ c) : PrefixBound (A++B) c := by
  intro i
  by_cases hi : i ≤ A.length
  · rw [List.take_append_of_le_length hi]; exact ha i
  · rw [List.take_append,List.take_of_length_le (by omega),rateApp]
    exact (mul_le_mul_of_nonneg_left (hb _) (ratePos _).le).trans h

theorem prefixSmall {W : List ℕ} {m : ℕ} (hm : W.sum ≤ m) : PrefixBound W (2^m) := by
  intro i
  have h := congrArg List.sum (List.take_append_drop i W)
  rw [List.sum_append] at h
  exact (div_le_self (by positivity) (one_le_pow₀ (by norm_num : (1:ℚ) ≤ 3))).trans
    (pow_le_pow_right₀ (by norm_num) (show (W.take i).sum ≤ m by omega))

def Choice (x : Trip) := x = (0,7,0) ∨ x = (0,8,0)
abbrev blockBound : ℚ := 67108864

structure Balanced (L : List Trip) : Prop where
  choices : ∀ x ∈ L, Choice x
  lo : 1 ≤ rate (blocks P L)
  hi : rate (blocks P L) ≤ 2
  prefixP : PrefixBound (blocks P L) blockBound
  prefixQ : PrefixBound (blocks Q L) blockBound
  growth : (L.length:ℚ) ≤ 3*bias (blocks P L)

theorem blocksSnoc (f : Trip → List ℕ) (L : List Trip) (x : Trip) :
    blocks f (L++[x]) = blocks f L ++ f x := by simp [blocks]

theorem Balanced.snoc {L : List Trip} (h : Balanced L) {x : Trip} (hx : Choice x)
    (hr : 1 ≤ rate (blocks P L)*rate (P x) ∧ rate (blocks P L)*rate (P x) ≤ 2) :
    Balanced (L++[x]) := by
  have sp : (P x).sum ≤ 25 := by rcases hx with rfl|rfl <;> decide
  have sq : (Q x).sum ≤ 25 := by rcases hx with rfl|rfl <;> decide
  have bp : 1 ≤ 3*bias (P x) := by rcases hx with rfl|rfl <;> decide +kernel
  constructor
  · intro a ha
    rcases List.mem_append.mp ha with hh|hh
    · exact h.choices a hh
    · simpa only [List.mem_singleton.mp hh] using hx
  · rw [blocksSnoc,rateApp]; exact hr.1
  · rw [blocksSnoc,rateApp]; exact hr.2
  · rw [blocksSnoc]
    exact prefixApp h.prefixP (prefixSmall sp) (by
      have := h.hi
      norm_num [blockBound]
      linarith)
  · rw [blocksSnoc]
    exact prefixApp h.prefixQ (prefixSmall sq) (by
      rw [rateEq]
      have := h.hi
      norm_num [blockBound]
      linarith)
  · rw [blocksSnoc,biasApp,List.length_append,Nat.cast_add]
    have hmul := mul_le_mul_of_nonneg_right h.lo (biasNonneg (P x))
    have hg := h.growth
    norm_num at *
    linarith

theorem balancedExists (m : ℕ) : ∃ L : List Trip, L.length = m ∧ Balanced L := by
  induction m with
  | zero =>
    refine ⟨[],rfl,?_⟩
    constructor
    · simp
    · decide +kernel
    · decide +kernel
    · intro i; simp [blocks,rate,blockBound]
    · intro i; simp [blocks,rate,blockBound]
    · decide +kernel
  | succ m ih =>
    obtain ⟨L,hl,h⟩ := ih
    have lo := h.lo
    have hi := h.hi
    by_cases hh : rate (blocks P L) ≤ 3/2
    · refine ⟨L++[(0,7,0)],by simp [hl],h.snoc (Or.inl rfl) ?_⟩
      rw [show rate (P (0,7,0)) = 16777216/14348907 by decide +kernel]
      constructor <;> linarith
    · refine ⟨L++[(0,8,0)],by simp [hl],h.snoc (Or.inr rfl) ?_⟩
      rw [show rate (P (0,8,0)) = 33554432/43046721 by decide +kernel]
      constructor <;> linarith

theorem halfPrefix {a C b : List ℕ} (ha : a.sum ≤ 7) (hb : b.sum ≤ 7)
    (ar : rate a ≤ 5) (cr : rate C ≤ 2) (cp : PrefixBound C blockBound) :
    PrefixBound (a++C++b) 1000000000 := by
  have ap : PrefixBound a (1000000000:ℚ) := (prefixSmall ha).mono (by norm_num)
  have acp := prefixApp ap cp (show rate a*blockBound ≤ 1000000000 by
    dsimp [blockBound]; linarith)
  apply prefixApp acp (prefixSmall hb)
  have ac : rate (a++C) ≤ 10 := by
    rw [rateApp]
    exact (mul_le_mul ar cr (ratePos _).le (by norm_num)).trans (by norm_num)
  norm_num
  linarith

theorem Balanced.halfRange {L : List Trip} (h : Balanced L) :
    1 < rate (wordU L) ∧ rate (wordU L) ≤ 6 := by
  rw [(sourceRate L).1]
  have := h.lo
  have := h.hi
  constructor <;> linarith

theorem Balanced.bigHPos {L : List Trip} (h : Balanced L) : 0 < bigH L := by
  obtain ⟨ul,us,-,-⟩ := dataCounts L
  have lo := h.halfRange.1
  rw [rate,lt_div_iff₀ (by positivity),one_mul,ul,us] at lo
  unfold bigH
  apply sub_pos.mpr
  exact_mod_cast lo

theorem Balanced.rateBound {L : List Trip} (h : Balanced L) : rate (wordS L) ≤ 36 := by
  rw [wordS,rateApp,(sourceRate L).2]
  exact (mul_le_mul h.halfRange.2 h.halfRange.2 (ratePos _).le (by norm_num)).trans (by norm_num)

theorem Balanced.prefixBound {L : List Trip} (h : Balanced L) :
    PrefixBound (wordS L) 6000000000 := by
  have hu : PrefixBound (wordU L) 1000000000 := halfPrefix (a := [1,1,3]) (b := [2,1,3])
    (by decide) (by decide) (by decide +kernel) h.hi h.prefixP
  have hv : PrefixBound (wordV L) 1000000000 := halfPrefix (a := [5,1,1]) (b := [1,1,2])
    (by decide) (by decide) (by decide +kernel) (by rw [rateEq]; exact h.hi) h.prefixQ
  apply prefixApp (hu.mono (by norm_num)) hv
  linarith [h.halfRange.2]

theorem biasAppLeft (A B : List ℕ) : bias A ≤ bias (A++B) := by
  rw [biasApp]
  exact le_add_of_nonneg_right (mul_nonneg (ratePos _).le (biasNonneg _))

theorem Balanced.totalGrowth {L : List Trip} (h : Balanced L) :
    (L.length:ℚ) ≤ 3*bias (wordS L) := by
  have h0 : 1 ≤ rate [1,1,3] := by decide +kernel
  have h1 := mul_le_mul_of_nonneg_right h0 (biasNonneg (blocks P L))
  have h2 : bias (blocks P L) ≤ bias ([1,1,3]++blocks P L) := by
    rw [biasApp]
    linarith [biasNonneg [1,1,3]]
  have h3 : bias (blocks P L) ≤ bias (wordS L) :=
    (h2.trans (biasAppLeft _ [2,1,3])).trans (biasAppLeft (wordU L) (wordV L))
  linarith [h.growth]

def Chunk (C : List ℕ) := C.length ≤ 16 ∧ 1 ∈ C ∧ (2 ∈ C ∨ 3 ∈ C ∨ 5 ∈ C)

theorem flatPrefix {cs : List (List ℕ)} (hc : ∀ C ∈ cs, Chunk C)
    {n a : ℕ} (hp : List.IsPrefix (List.replicate n a) cs.flatten) : n ≤ 16 := by
  cases cs with
  | nil => have := hp.length_le; simp at this; omega
  | cons C cs =>
    obtain ⟨hlen,hone,hother⟩ := hc C (by simp)
    by_contra! h
    have cp : List.IsPrefix C (List.replicate n a) :=
      List.prefix_of_prefix_length_le (List.prefix_append C cs.flatten) hp (by simp; omega)
    have he (b : ℕ) (hb : b ∈ C) : b = a := List.eq_of_mem_replicate (cp.subset hb)
    have := he 1 hone
    rcases hother with h|h|h
    · have := he 2 h; omega
    · have := he 3 h; omega
    · have := he 5 h; omega

theorem flatRun {cs : List (List ℕ)} (hc : ∀ C ∈ cs, Chunk C) {n a : ℕ}
    (hi : List.IsInfix (List.replicate n a) cs.flatten) : n ≤ 32 := by
  induction cs with
  | nil => have := hi.length_le; simp at this; omega
  | cons C cs ih =>
    have hl := (hc C (by simp)).1
    have tail (D : List ℕ) (hd : D ∈ cs) := hc D (List.mem_cons_of_mem _ hd)
    rcases List.infix_append_iff.mp hi with h|h|⟨b,c,he,hb,hc'⟩
    · have := h.length_le; simp at this; omega
    · exact ih tail h
    · obtain ⟨hs,_,hr⟩ := List.replicate_eq_append_iff.mp he
      have hb' := hb.length_le
      have hc'' := flatPrefix tail (hr ▸ hc')
      omega

def chunks (L : List Trip) : List (List ℕ) :=
  [[1,1,3]] ++ L.map P ++ [[2,1,3],[5,1,1]] ++ L.map Q ++ [[1,1,2]]

theorem chunksFlatten (L : List Trip) : (chunks L).flatten = wordS L := by
  simp [chunks,wordS,wordU,wordV,List.append_assoc,P,Q]

theorem Balanced.runs {L : List Trip} (h : Balanced L) : RunsBounded 32 (wordS L) := by
  have okP (x : Trip) (hx : x ∈ L) : Chunk (P x) := by
    rcases h.choices x hx with rfl|rfl <;> unfold Chunk <;> decide
  have okQ (x : Trip) (hx : x ∈ L) : Chunk (Q x) := by
    rcases h.choices x hx with rfl|rfl <;> unfold Chunk <;> decide
  have good (c : List ℕ) (hc : c ∈ chunks L) : Chunk c := by
    simp only [chunks,List.mem_append,List.mem_cons,List.not_mem_nil,or_false] at hc
    rcases hc with (((rfl|hp)|hf)|hq)|rfl
    · unfold Chunk; decide
    · obtain ⟨x,hx,rfl⟩ := List.mem_map.mp hp; exact okP _ hx
    · rcases hf with rfl|rfl <;> unfold Chunk <;> decide
    · obtain ⟨x,hx,rfl⟩ := List.mem_map.mp hq; exact okQ _ hx
    · unfold Chunk; decide
  intro a ha
  have eq : (chunks L ++ chunks L).flatten = wordS L ++ wordS L := by
    rw [List.flatten_append, chunksFlatten]
  rw [← eq] at ha
  have hh := flatRun (cs := chunks L ++ chunks L) (by simpa using good) ha
  omega

theorem lenLower (L : List Trip) : L.length ≤ halfLen L := by
  unfold halfLen
  induction L with
  | nil => simp
  | cons x l ih => simp only [List.length_cons,List.map_cons,List.sum_cons]; omega

theorem Balanced.minimum {L : List Trip} (h : Balanced L) (d : ℤ) (hd : Admits L d) (i : ℕ) :
    (L.length:ℚ)*d ≤ 648000000000*(phase L d i:ℚ) := by
  have s := source h.bigHPos hd
  let N := (wordS L).length
  let j := i % N
  have hn : 0 < N := List.length_pos_iff.mpr s.ne
  have hj : j ≤ N := (Nat.mod_lt _ hn).le
  have ep : phase L d j = phase L d i := s.period.iterate_mod_apply i
  have lower := s.prefixLower j hj
  change (seed L d:ℚ) ≤ rate ((wordS L).take j)*(phase L d j:ℚ) at lower
  rw [ep] at lower
  have xp : 0 ≤ (seed L d:ℚ) := by exact_mod_cast s.pos.le
  have dp : 0 ≤ (d:ℚ) := by exact_mod_cast hd.1.le
  have ip : 0 ≤ (phase L d i:ℚ) := by exact_mod_cast (s.rotate i).pos.le
  have low := lower.trans (mul_le_mul_of_nonneg_right (h.prefixBound j) ip)
  have a := mul_le_mul_of_nonneg_right h.totalGrowth dp
  have b := mul_le_mul_of_nonneg_right h.rateBound xp
  have eq := s.scaled
  calc
    (L.length:ℚ)*d ≤ 3*bias (wordS L)*d := a
    _ = 3*((rate (wordS L)-1)*(seed L d:ℚ)) := by rw [eq]; ring
    _ ≤ 108*(seed L d:ℚ) := by linarith
    _ ≤ 648000000000*(phase L d i:ℚ) := by linarith

theorem unboundedWords : Unbounded := by
  refine ⟨32,?_⟩
  intro B
  obtain ⟨L,hl,h⟩ := balancedExists (1000000000000*(B+1))
  have hb := lenLower L
  refine ⟨L,by intro he; simp [he] at hl, h.bigHPos, by omega, h.runs,?_⟩
  intro d hd i
  have hm := h.minimum d hd i
  rw [hl] at hm
  push_cast at hm
  have dp : (0:ℚ) < d := by exact_mod_cast hd.1
  have bp : (0:ℚ) ≤ B := by positivity
  have bd := mul_nonneg bp dp.le
  have gt : (B:ℚ)*d < (phase L d i:ℚ) := by linarith
  exact_mod_cast gt

end Calibration

/-- Claim L11668. -/
theorem claim : statement := by
  exact ⟨fun L _ => ⟨Calibration.dataCounts L,fun hh => Calibration.allConsequences hh⟩,
    Calibration.unboundedWords⟩

end Collatz.L11668
