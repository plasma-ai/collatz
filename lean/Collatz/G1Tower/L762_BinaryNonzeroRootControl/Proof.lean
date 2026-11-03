/-
Collatz/G1Tower/L762_BinaryNonzeroRootControl/Proof.lean -- proof of
claim L762.

Wiki claim: wiki/theory/g1_tower/L762_binary_nonzero_root_control (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Coefficient lists: `ofList` turns a coefficient list into a
  polynomial; `ofList_addL`, `ofList_mulL`, `ofList_append`,
  `ofList_map` and `eval_ofList` carry list arithmetic, reduction and
  evaluation to `Polynomial`, so every fixed polynomial identity below is
  a list computation checked by the kernel (`decide +kernel`).
* The row: `P0 = ofList Pl` and `Q0 = ofList Ql` are the primitive
  integer row of the evidence; `contact_int` checks `z^64 ∣ Q0 H - P0`
  on the 64 low coefficients of the list product, and `row0` gives the
  rational contact row with `deg P0 = 31`, `deg Q0 = 32`.
* Resultant: `resAux` computes `Res(f, g)` at the formal sizes
  `length - 1` by leading-term elimination over a field, and
  `resAux_spec` proves each step from Mathlib's resultant calculus
  (`resultant_add_mul_left`, `resultant_succ_left_deg`,
  `resultant_add_right_deg`, `resultant_comm` and the size-zero cases).
  Over `ℚ` it returns an integer congruent to 272 modulo 289
  (`res_check`), so `Res(P0, Q0)` is nonzero with 17-adic valuation one
  (`resultant_P0Q0`, `padicValInt_eq_one`).
* Uniqueness: a nonzero resultant makes `P0`, `Q0` coprime over `ℚ`
  (`coprime_rat`). Two contact rows satisfy `Q P0 = Q0 P`, since the
  difference is divisible by `z^64` and has degree at most 63, so every
  contact row is a rational multiple of `(P0, Q0)` (`row_unique`); this
  is the one-dimensional row space (`rowSpaceLine_holds`). The coprime
  coefficients `P0(0)`, `[z^7]Q0` make `(P0, Q0)` primitive and force
  the multiple of a primitive integer row with `Q(0) > 0` to be 1
  (`primitive_unique`).
* Height and residues: `height_bounds` from the coefficient list; the
  monic gcd over `F_17` is `z + 5` from the root 12 of both reductions
  and the list-checked Bezout identity `U P + V Q = z + 5` (`gcd17`).
* Plateau point: `2^33 < 3^21 < 2^34` gives `a = floor(d log_2 3) - 2`
  (`floor_a`), and `q = 2^31/3^21` reduces to 12 modulo 17
  (`q_mod`).
* Evaluated gcd: `homL_spec` identifies `D^n P(q)` with the integer
  homogeneous evaluation; the two evaluations have gcd `2176 = 2^7 * 17`
  (`hom_gcd`), so removing 2 and 3 leaves 17.
* Certificates: reducing `U P + V Q = m z^s` modulo 17 and evaluating at
  the nonzero common root 12 gives `m 12^s = 0` in `F_17`, so `17 ∣ m`
  (`certificate`).
-/
import Collatz.G1Tower.L762_BinaryNonzeroRootControl.Statement

namespace Collatz.L762

open Polynomial

/-! ### Coefficient lists -/

section Lists

variable {R : Type*} [CommRing R]

/-- The polynomial with the given coefficients, constant term first. -/
noncomputable def ofList : List R → R[X]
  | [] => 0
  | c :: l => C c + X * ofList l

@[simp] theorem ofList_nil : ofList ([] : List R) = 0 := rfl

@[simp] theorem ofList_cons (c : R) (l : List R) : ofList (c :: l) = C c + X * ofList l := rfl

theorem coeff_ofList (l : List R) (i : ℕ) : (ofList l).coeff i = l.getD i 0 := by
  induction l generalizing i with
  | nil => simp
  | cons c l ih =>
    cases i with
    | zero => simp
    | succ i => simp [ih]

theorem natDegree_ofList_le (l : List R) : (ofList l).natDegree ≤ l.length - 1 := by
  rw [natDegree_le_iff_coeff_eq_zero]
  intro N hN
  rw [coeff_ofList, List.getD_eq_default _ _ (by omega)]

theorem ofList_map {S : Type*} [CommRing S] (φ : R →+* S) (l : List R) :
    (ofList l).map φ = ofList (l.map φ) := by
  induction l with
  | nil => simp
  | cons c l ih => simp [ih]

theorem eval_ofList (l : List R) (y : R) :
    (ofList l).eval y = l.foldr (fun c acc => c + y * acc) 0 := by
  induction l with
  | nil => simp
  | cons c l ih => simp [ih]

/-- Coefficientwise sum of two lists. -/
def addL : List R → List R → List R
  | [], t => t
  | c :: s, [] => c :: s
  | c :: s, e :: t => (c + e) :: addL s t

theorem ofList_addL : ∀ s t : List R, ofList (addL s t) = ofList s + ofList t
  | [], t => by simp [addL]
  | c :: s, [] => by simp [addL]
  | c :: s, e :: t => by
    simp only [addL, ofList_cons, ofList_addL s t, C_add]
    ring

theorem length_addL : ∀ s t : List R, (addL s t).length = max s.length t.length
  | [], t => by simp [addL]
  | c :: s, [] => by simp [addL]
  | c :: s, e :: t => by simp [addL, length_addL s t, Nat.succ_max_succ]

theorem ofList_map_mul (c : R) (l : List R) : ofList (l.map (c * ·)) = C c * ofList l := by
  induction l with
  | nil => simp
  | cons e l ih =>
    simp only [List.map_cons, ofList_cons, ih, C_mul]
    ring

/-- The product of two coefficient lists. -/
def mulL : List R → List R → List R
  | [], _ => []
  | c :: s, t => addL (t.map (c * ·)) (0 :: mulL s t)

theorem ofList_mulL (s t : List R) : ofList (mulL s t) = ofList s * ofList t := by
  induction s with
  | nil => simp [mulL]
  | cons c s ih =>
    simp only [mulL, ofList_addL, ofList_map_mul, ofList_cons, ih, C_0]
    ring

theorem ofList_append (s t : List R) : ofList (s ++ t) = ofList s + X ^ s.length * ofList t := by
  induction s with
  | nil => simp
  | cons c s ih =>
    simp only [List.cons_append, ofList_cons, ih, List.length_cons, pow_succ]
    ring

theorem ofList_replicate_zero (k : ℕ) : ofList (List.replicate k (0 : R)) = 0 := by
  induction k with
  | zero => simp
  | succ k ih => simp [List.replicate_succ, ih]

theorem ofList_replicate_append (k : ℕ) (l : List R) :
    ofList (List.replicate k 0 ++ l) = X ^ k * ofList l := by
  rw [ofList_append, ofList_replicate_zero, List.length_replicate, zero_add]

theorem ofList_dropLast (l : List R) (h : l.getD (l.length - 1) 0 = 0) :
    ofList l.dropLast = ofList l := by
  rcases l.eq_nil_or_concat with rfl | ⟨L, b, rfl⟩
  · simp
  · have hb : b = 0 := by simpa using h
    simp [ofList_append, hb]

theorem ofList_range_map (f : ℕ → R) (n : ℕ) :
    ofList ((List.range n).map f) = ∑ i ∈ Finset.range n, C (f i) * X ^ i := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [List.range_succ, List.map_append, ofList_append, ih, Finset.sum_range_succ]
    simp only [List.length_map, List.length_range, List.map_cons, List.map_nil, ofList_cons,
      ofList_nil, mul_zero, add_zero]
    ring

theorem getD_eq_zero_of_take (L : List R) (n : ℕ) (h : L.take n = List.replicate n 0)
    (i : ℕ) (hi : i < n) : L.getD i 0 = 0 := by
  have := congrArg (fun l => l.getD i 0) h
  simp only [List.getD_eq_getElem?_getD, List.getElem?_take, hi, ite_true,
    List.getElem?_replicate] at this
  simpa [List.getD_eq_getElem?_getD] using this

theorem natAbs_getD_lt (l : List ℤ) (B : ℕ) (h : ∀ z ∈ l, z.natAbs < B) (hB : 0 < B) (i : ℕ) :
    (l.getD i 0).natAbs < B := by
  rw [List.getD_eq_getElem?_getD]
  cases hl : l[i]? with
  | none => simpa using hB
  | some z => exact h z (List.mem_of_getElem? hl)

end Lists

/-! ### The resultant by leading-term elimination -/

section Resultant

variable {K : Type*} [Field K] [DecidableEq K]

/-- `Res(f, g)` at the formal sizes `f.length - 1`, `g.length - 1`, by
leading-term elimination: the size-zero cases, a swap when `f` is
shorter, dropping a zero leading coefficient, and otherwise one
subtraction of a multiple of `z^(m-n) g` that kills the top of `f`. -/
def resAux : ℕ → List K → List K → Option K
  | 0, _, _ => none
  | fuel + 1, f, g =>
    if g.length - 1 = 0 then some (g.getD 0 0 ^ (f.length - 1))
    else if f.length - 1 = 0 then some (f.getD 0 0 ^ (g.length - 1))
    else if f.length < g.length then
      (resAux fuel g f).map fun v => (-1) ^ ((f.length - 1) * (g.length - 1)) * v
    else if f.getD (f.length - 1) 0 = 0 then
      (resAux fuel f.dropLast g).map fun v =>
        (-1) ^ (g.length - 1) * g.getD (g.length - 1) 0 * v
    else if g.getD (g.length - 1) 0 = 0 then
      (resAux fuel f g.dropLast).map fun v => f.getD (f.length - 1) 0 * v
    else
      resAux fuel (addL f (List.replicate (f.length - g.length) 0 ++
        g.map ((-(f.getD (f.length - 1) 0 / g.getD (g.length - 1) 0)) * ·))) g

theorem resAux_spec : ∀ (fuel : ℕ) (f g : List K) (v : K), resAux fuel f g = some v →
    resultant (ofList f) (ofList g) (f.length - 1) (g.length - 1) = v
  | 0, f, g, v, h => by simp [resAux] at h
  | fuel + 1, f, g, v, h => by
    simp only [resAux] at h
    split_ifs at h with h1 h2 h3 h4 h5
    · rw [h1, resultant_zero_right_deg, coeff_ofList]
      exact Option.some_inj.mp h
    · rw [h2, resultant_zero_left_deg, coeff_ofList]
      exact Option.some_inj.mp h
    · obtain ⟨w, hw, rfl⟩ := Option.map_eq_some_iff.mp h
      rw [resultant_comm, resAux_spec fuel g f w hw]
    · obtain ⟨w, hw, rfl⟩ := Option.map_eq_some_iff.mp h
      have hd := resAux_spec fuel _ _ w hw
      rw [ofList_dropLast f h4, List.length_dropLast] at hd
      have hdeg : (ofList f).natDegree ≤ f.length - 1 - 1 := by
        have := natDegree_ofList_le f.dropLast
        rwa [ofList_dropLast f h4, List.length_dropLast] at this
      have hm : f.length - 1 = f.length - 1 - 1 + 1 := by omega
      rw [hm, resultant_succ_left_deg _ _ _ _ hdeg, hd, coeff_ofList]
    · obtain ⟨w, hw, rfl⟩ := Option.map_eq_some_iff.mp h
      have hd := resAux_spec fuel _ _ w hw
      rw [ofList_dropLast g h5, List.length_dropLast] at hd
      have hdeg : (ofList g).natDegree ≤ g.length - 1 - 1 := by
        have := natDegree_ofList_le g.dropLast
        rwa [ofList_dropLast g h5, List.length_dropLast] at this
      have hn : g.length - 1 = g.length - 1 - 1 + 1 := by omega
      rw [hn, resultant_add_right_deg _ _ _ _ 1 hdeg, hd, coeff_ofList, pow_one]
    · have hd := resAux_spec fuel _ _ v h
      set c := -(f.getD (f.length - 1) 0 / g.getD (g.length - 1) 0)
      have hlen : (addL f (List.replicate (f.length - g.length) 0 ++ g.map (c * ·))).length =
          f.length := by
        rw [length_addL]
        simp only [List.length_append, List.length_replicate, List.length_map]
        omega
      have hk : f.length - g.length = f.length - 1 - (g.length - 1) := by omega
      have hof : ofList (addL f (List.replicate (f.length - g.length) 0 ++ g.map (c * ·))) =
          ofList f + ofList g * (C c * X ^ (f.length - 1 - (g.length - 1))) := by
        rw [ofList_addL, ofList_replicate_append, ofList_map_mul, hk]
        ring
      rw [hlen, hof, resultant_add_mul_left] at hd
      · exact hd
      · have := natDegree_C_mul_X_pow_le c (f.length - 1 - (g.length - 1))
        omega
      · exact natDegree_ofList_le g

end Resultant

/-! ### The fixed row and its list checks -/

/-- The coefficients of `P`, constant term first. -/
def Pl : List ℤ :=
  [202705754296083395398587449216, 60782372686999188874587717024,
    971344884415453607645880469376, 1147840398436893007084168627328,
    4288770690737379538993435489856, 3733352961730376974693512151360,
    12279588239260963068486237389376, 11083325317326178748410494070705,
    58859258089914830065778223693824, 114374721965771786138593029103616,
    233104003002484331205450944602112, 460324236387867280032508864430080,
    513419069293520097207620865277952, 1307503700595703199406520086167552,
    1179392590105627209916474875969536, 2518196555149183245177636822216960,
    1155552122744990243900840612286208, 8292100795942990780193725717610496,
    12790211386322560887492127257853952, 49283988683243430106489750448470016,
    47288155109549438654174770378799104, 49912170797690679286833508984256512,
    46503579885504491413371044529666048, 51298170083962889710056299149686784,
    45192597653089720664404279878711296, 53302859431342169883919766050174976,
    41213361593110892897930618267662336, 54659300896740183364396158421202944,
    37400671573839813931394421845882880, 70649669271625182669920621591361536,
    47019118553063112772739780294703104, 129673473361497596668033647383917568]

/-- The coefficients of `Q`, constant term first. -/
def Ql : List ℤ :=
  [202705754296083395398587449216, -344629135905167601922587181408,
    849780139041455229896705035328, -794849370394014208207592311424,
    1993089893863593524825098235200, -4844188419744382103293358828352,
    4812882315800209119099213086656, -13475851161195747388561980708047,
    36692607455262472568957235552414, -3343794214057873992963418284032,
    4354559070940758928264886394880, -5883769617101382378393024774144,
    7911981316164330918910232412160, -9993523526741449969873095917568,
    14075828135716666970735164456960, -18749496407516417197161522695936,
    22846243733818049845519560568064, -36214101896289958852801794711040,
    45582124846107351775017936355328, -55404937121054295599098443595776,
    107666963720759635315093516845056, -124740751140542764985288384053248,
    136773937677462381321257287155712, -301414215315394686017473921089536,
    207570692399189396888153547997184, -352900235166891624368729273761792,
    870174862378450155414225956175872, -1644208524880228136757188718886912,
    2622242222387128679343203495903232, -7859830220261238985507000361877504,
    5284713234070304623041291386683392, 11874075272950902649828040183593984,
    -35007622827171038031706882389997568]

/-- The Bezout multiplier of `P` over `F_17`. -/
def Ul17 : List (ZMod 17) :=
  [5, 15, 10, 11, 2, 6, 15, 8, 4, 1, 4, 11, 1, 6, 11, 5, 11, 4, 8, 5, 13, 4,
    16, 8, 14, 16, 3, 14, 14, 10, 11]

/-- The Bezout multiplier of `Q` over `F_17`. -/
def Vl17 : List (ZMod 17) :=
  [9, 3, 1, 12, 15, 1, 11, 14, 1, 16, 3, 12, 2, 10, 2, 14, 6, 6, 11, 4, 1, 3,
    8, 12, 11, 6, 16, 6, 3, 9]

/-- `P`, the numerator of the primitive row. -/
noncomputable def P0 : ℤ[X] := ofList Pl

/-- `Q`, the denominator of the primitive row. -/
noncomputable def Q0 : ℤ[X] := ofList Ql

/-- The coefficients `c_0, ..., c_63` of `H`. -/
def Hz : List ℤ := (List.range 64).map coef

/-- The exact resultant run over `ℚ` returns an integer congruent to
`272 = 16 * 17` modulo `289`. -/
theorem res_check :
    (resAux 400 (Pl.map (Int.castRingHom ℚ)) (Ql.map (Int.castRingHom ℚ))).map
      (fun v => (v.den, v.num % 289)) = some (1, 272) := by
  decide +kernel

/-- The 64 low coefficients of `Q0 H - P0` vanish. -/
theorem contact_check :
    (addL (mulL Ql Hz) (Pl.map ((-1 : ℤ) * ·))).take 64 = List.replicate 64 0 := by
  decide +kernel

/-- The Bezout identity `U P + V Q = z + 5` over `F_17`, as lists. -/
theorem bezout_check :
    addL (mulL Ul17 (Pl.map (Int.castRingHom (ZMod 17))))
        (mulL Vl17 (Ql.map (Int.castRingHom (ZMod 17)))) =
      [5, 1] ++ List.replicate 60 0 := by
  decide +kernel

theorem P0_coeff (i : ℕ) : P0.coeff i = Pl.getD i 0 := coeff_ofList _ _

theorem Q0_coeff (i : ℕ) : Q0.coeff i = Ql.getD i 0 := coeff_ofList _ _

theorem natDegree_P0 : P0.natDegree = 31 :=
  natDegree_eq_of_le_of_coeff_ne_zero (natDegree_ofList_le Pl) (by rw [P0_coeff]; decide)

theorem natDegree_Q0 : Q0.natDegree = 32 :=
  natDegree_eq_of_le_of_coeff_ne_zero (natDegree_ofList_le Ql) (by rw [Q0_coeff]; decide)

theorem P0_ne : P0 ≠ 0 := fun h => by
  have := congrArg (coeff · 31) h
  simp only [P0_coeff, coeff_zero] at this
  exact absurd this (by decide)

theorem Q0_ne : Q0 ≠ 0 := fun h => by
  have := congrArg (coeff · 32) h
  simp only [Q0_coeff, coeff_zero] at this
  exact absurd this (by decide)

theorem degree_P0 : P0.degree = 31 := by
  rw [degree_eq_natDegree P0_ne, natDegree_P0]
  rfl

theorem degree_Q0 : Q0.degree = 32 := by
  rw [degree_eq_natDegree Q0_ne, natDegree_Q0]
  rfl

/-- `P0` over `ℚ`. -/
noncomputable abbrev P0q : ℚ[X] := P0.map (Int.castRingHom ℚ)

/-- `Q0` over `ℚ`. -/
noncomputable abbrev Q0q : ℚ[X] := Q0.map (Int.castRingHom ℚ)

theorem natDegree_P0q : P0q.natDegree = 31 := by
  rw [natDegree_map_eq_of_injective (Int.castRingHom ℚ).injective_int, natDegree_P0]

theorem natDegree_Q0q : Q0q.natDegree = 32 := by
  rw [natDegree_map_eq_of_injective (Int.castRingHom ℚ).injective_int, natDegree_Q0]

theorem P0q_ne : P0q ≠ 0 :=
  (Polynomial.map_ne_zero_iff (Int.castRingHom ℚ).injective_int).mpr P0_ne

theorem Q0q_ne : Q0q ≠ 0 :=
  (Polynomial.map_ne_zero_iff (Int.castRingHom ℚ).injective_int).mpr Q0_ne

/-! ### Contact -/

theorem H_eq : H = (ofList Hz).map (Int.castRingHom ℚ) := by
  rw [Hz, ofList_range_map, Polynomial.map_sum]
  simp [H]

theorem contact_int : X ^ 64 ∣ Q0 * ofList Hz - P0 := by
  have h : Q0 * ofList Hz - P0 = ofList (addL (mulL Ql Hz) (Pl.map ((-1 : ℤ) * ·))) := by
    rw [ofList_addL, ofList_mulL, ofList_map_mul, P0, Q0]
    simp only [C_neg, C_1]
    ring
  rw [h, X_pow_dvd_iff]
  intro i hi
  rw [coeff_ofList]
  exact getD_eq_zero_of_take _ 64 contact_check i hi

theorem contact_rat : X ^ 64 ∣ Q0q * H - P0q := by
  have := Polynomial.map_dvd (Int.castRingHom ℚ) contact_int
  rw [H_eq]
  simpa [Polynomial.map_sub, Polynomial.map_mul, Polynomial.map_pow] using this

theorem row0 : IsContactRow P0q Q0q :=
  ⟨by rw [degree_eq_natDegree P0q_ne, natDegree_P0q]; rfl,
    by rw [degree_eq_natDegree Q0q_ne, natDegree_Q0q]; rfl, contact_rat⟩

/-! ### The resultant -/

theorem resultant_P0Q0 : ∃ r : ℤ, resultant P0 Q0 = r ∧ r % 289 = 272 := by
  obtain ⟨v, hv, hpair⟩ := Option.map_eq_some_iff.mp res_check
  simp only [Prod.mk.injEq] at hpair
  have hs := resAux_spec 400 _ _ v hv
  rw [← ofList_map, ← ofList_map, List.length_map, List.length_map] at hs
  have hs' : resultant P0q Q0q 31 32 = v := hs
  rw [resultant_map_map] at hs'
  refine ⟨v.num, ?_, hpair.2⟩
  rw [natDegree_P0, natDegree_Q0]
  have h1 : ((resultant P0 Q0 31 32 : ℤ) : ℚ) = (v.num : ℚ) := by
    rw [Rat.coe_int_num_of_den_eq_one hpair.1]
    exact hs'
  exact_mod_cast h1

theorem padicValInt_eq_one (r : ℤ) (h : r % 289 = 272) : padicValInt 17 r = 1 := by
  have hr : r.natAbs ≠ 0 := by
    intro h0
    rw [Int.natAbs_eq_zero] at h0
    omega
  have h17 : 17 ^ 1 ∣ r.natAbs := by
    rw [← Int.natCast_dvd]
    push_cast
    omega
  have h289 : ¬ 17 ^ 2 ∣ r.natAbs := by
    rw [← Int.natCast_dvd]
    push_cast
    omega
  have a1 := (padicValNat_dvd_iff_le hr).mp h17
  have a2 : ¬ 2 ≤ padicValNat 17 r.natAbs := fun h => h289 ((padicValNat_dvd_iff_le hr).mpr h)
  unfold padicValInt
  omega

theorem coprime_rat : IsCoprime P0q Q0q := by
  obtain ⟨r, hr, hm⟩ := resultant_P0Q0
  have hne : resultant P0q Q0q ≠ 0 := by
    rw [natDegree_P0q, natDegree_Q0q, ← natDegree_P0, ← natDegree_Q0, resultant_map_map, hr]
    have : r ≠ 0 := by omega
    simpa using this
  by_contra hc
  exact hne (resultant_eq_zero_iff.mpr ⟨Or.inl P0q_ne, hc⟩)

/-! ### The row space is a line -/

/-- Every contact row is a rational multiple of `(P0, Q0)`. -/
theorem row_unique (P Q : ℚ[X]) (h : IsContactRow P Q) :
    ∃ c : ℚ, P = C c * P0q ∧ Q = C c * Q0q := by
  obtain ⟨hP, hQ, hd⟩ := h
  obtain ⟨hP0, hQ0, hd0⟩ := row0
  have hnP : P.natDegree ≤ 31 := natDegree_le_of_degree_le hP
  have hnQ : Q.natDegree ≤ 32 := natDegree_le_of_degree_le hQ
  have hz : Q * P0q - Q0q * P = 0 := by
    apply eq_zero_of_dvd_of_degree_lt (p := X ^ 64)
    · have he : Q * P0q - Q0q * P = Q0q * (Q * H - P) - Q * (Q0q * H - P0q) := by ring
      rw [he]
      exact dvd_sub (dvd_mul_of_dvd_right hd _) (dvd_mul_of_dvd_right hd0 _)
    · rw [degree_X_pow]
      have h1 : (Q * P0q).natDegree ≤ 63 :=
        (natDegree_mul_le).trans (by rw [natDegree_P0q]; omega)
      have h2 : (Q0q * P).natDegree ≤ 63 :=
        (natDegree_mul_le).trans (by rw [natDegree_Q0q]; omega)
      have h3 : (Q * P0q - Q0q * P).natDegree ≤ 63 :=
        (natDegree_sub_le _ _).trans (max_le h1 h2)
      exact (degree_le_of_natDegree_le h3).trans_lt (by exact_mod_cast (by norm_num : 63 < 64))
  have hzz : Q * P0q = Q0q * P := sub_eq_zero.mp hz
  have hdvd : Q0q ∣ Q * P0q := ⟨P, hzz⟩
  obtain ⟨k, hk⟩ := coprime_rat.symm.dvd_of_dvd_mul_right hdvd
  obtain ⟨c, rfl⟩ : ∃ c : ℚ, k = C c := by
    by_cases hk0 : k = 0
    · exact ⟨0, by simp [hk0]⟩
    · refine ⟨k.coeff 0, eq_C_of_natDegree_eq_zero ?_⟩
      have := natDegree_mul Q0q_ne hk0
      rw [← hk, natDegree_Q0q] at this
      omega
  refine ⟨c, ?_, ?_⟩
  · apply mul_left_cancel₀ Q0q_ne
    rw [← hzz, hk]
    ring
  · rw [hk]
    ring

theorem rowSpaceLine_holds : rowSpaceLine := by
  have hspan : Submodule.span ℚ {v : ℚ[X] × ℚ[X] | IsContactRow v.1 v.2} =
      ℚ ∙ (P0q, Q0q) := by
    apply le_antisymm
    · rw [Submodule.span_le]
      rintro ⟨P, Q⟩ hv
      obtain ⟨c, rfl, rfl⟩ := row_unique P Q hv
      rw [SetLike.mem_coe, Submodule.mem_span_singleton]
      exact ⟨c, by simp [smul_eq_C_mul]⟩
    · rw [Submodule.span_singleton_le_iff_mem]
      exact Submodule.subset_span row0
  rw [rowSpaceLine, hspan]
  exact finrank_span_singleton fun h => P0q_ne (congrArg Prod.fst h)

/-! ### The primitive row -/

theorem coeff_gcd_one : Int.gcd (P0.coeff 0) (Q0.coeff 7) = 1 := by
  rw [P0_coeff, Q0_coeff]
  decide +kernel

theorem Q0_coeff_pos : 0 < Q0.coeff 0 := by
  rw [Q0_coeff]
  decide

theorem isUnit_of_dvd_coeffs (k : ℤ) (hP : ∀ i, k ∣ P0.coeff i) (hQ : ∀ i, k ∣ Q0.coeff i) :
    IsUnit k := by
  have := Int.dvd_coe_gcd (hP 0) (hQ 7)
  rw [coeff_gcd_one] at this
  exact isUnit_of_dvd_one (by exact_mod_cast this)

theorem primitive_P0Q0 : IsPrimitiveRow P0 Q0 :=
  ⟨row0, isUnit_of_dvd_coeffs⟩

theorem primitive_unique (P Q : ℤ[X]) (h : IsPrimitiveRow P Q) (hq : 0 < Q.coeff 0) :
    P = P0 ∧ Q = Q0 := by
  obtain ⟨c, hPc, hQc⟩ := row_unique _ _ h.1
  have hPi : ∀ i, (P.coeff i : ℚ) = c * P0.coeff i := fun i => by
    have := congrArg (coeff · i) hPc
    simpa [coeff_map, coeff_C_mul] using this
  have hQi : ∀ i, (Q.coeff i : ℚ) = c * Q0.coeff i := fun i => by
    have := congrArg (coeff · i) hQc
    simpa [coeff_map, coeff_C_mul] using this
  -- `c` is an integer: the Bezout combination of the coprime pair.
  set A := P0.coeff 0
  set B := Q0.coeff 7
  have hab : (A * Int.gcdA A B + B * Int.gcdB A B : ℤ) = 1 := by
    rw [← Int.gcd_eq_gcd_ab, coeff_gcd_one]
    rfl
  have hc : c = ((P.coeff 0 * Int.gcdA A B + Q.coeff 7 * Int.gcdB A B : ℤ) : ℚ) := by
    have hab' : ((A * Int.gcdA A B + B * Int.gcdB A B : ℤ) : ℚ) = 1 := by exact_mod_cast hab
    push_cast at hab' ⊢
    rw [hPi 0, hQi 7]
    linear_combination (-c) * hab'
  obtain ⟨n, hn⟩ : ∃ n : ℤ, c = n := ⟨_, hc⟩
  have hPn : ∀ i, P.coeff i = n * P0.coeff i := fun i => by
    have := hPi i
    rw [hn] at this
    exact_mod_cast this
  have hQn : ∀ i, Q.coeff i = n * Q0.coeff i := fun i => by
    have := hQi i
    rw [hn] at this
    exact_mod_cast this
  have hu : IsUnit n :=
    h.2 n (fun i => ⟨P0.coeff i, hPn i⟩) (fun i => ⟨Q0.coeff i, hQn i⟩)
  have hn1 : n = 1 := by
    rcases Int.isUnit_iff.mp hu with h1 | h1
    · exact h1
    · have := hQn 0
      rw [h1] at this
      have := Q0_coeff_pos
      omega
  refine ⟨Polynomial.ext fun i => ?_, Polynomial.ext fun i => ?_⟩
  · rw [hPn i, hn1, one_mul]
  · rw [hQn i, hn1, one_mul]

/-! ### Height and the residues modulo 17 -/

theorem height_bounds : 2 ^ 116 < height P0 Q0 ∧ height P0 Q0 < 2 ^ 117 := by
  have hPb : ∀ i, (P0.coeff i).natAbs < 2 ^ 117 := fun i => by
    rw [P0_coeff]
    exact natAbs_getD_lt Pl _ (by decide +kernel) (by positivity) i
  have hQb : ∀ i, (Q0.coeff i).natAbs < 2 ^ 117 := fun i => by
    rw [Q0_coeff]
    exact natAbs_getD_lt Ql _ (by decide +kernel) (by positivity) i
  have h31 : 2 ^ 116 < (P0.coeff 31).natAbs := by
    rw [P0_coeff]
    decide +kernel
  refine ⟨?_, ?_⟩
  · refine h31.trans_le ((Finset.le_sup (f := fun i => (P0.coeff i).natAbs) ?_).trans
      (le_max_left _ _))
    rw [mem_support_iff]
    intro h0
    rw [h0] at h31
    simp at h31
  · exact max_lt ((Finset.sup_lt_iff (by simp)).mpr fun i _ => hPb i)
      ((Finset.sup_lt_iff (by simp)).mpr fun i _ => hQb i)

theorem Q0_mod : (Q0.coeff 0 : ZMod 17) = 4 := by
  rw [Q0_coeff]
  decide +kernel

/-- `P` modulo 17. -/
noncomputable def P17 : (ZMod 17)[X] := P0.map (Int.castRingHom (ZMod 17))

/-- `Q` modulo 17. -/
noncomputable def Q17 : (ZMod 17)[X] := Q0.map (Int.castRingHom (ZMod 17))

theorem P17_root : P17.eval 12 = 0 := by
  rw [P17, P0, ofList_map, eval_ofList]
  decide +kernel

theorem Q17_root : Q17.eval 12 = 0 := by
  rw [Q17, Q0, ofList_map, eval_ofList]
  decide +kernel

theorem X_add_five : (X + C 5 : (ZMod 17)[X]) = X - C 12 := by
  rw [sub_eq_add_neg, ← C_neg]
  congr 2

theorem dvd_P17 : X + C 5 ∣ P17 := by
  rw [X_add_five, dvd_iff_isRoot]
  exact P17_root

theorem dvd_Q17 : X + C 5 ∣ Q17 := by
  rw [X_add_five, dvd_iff_isRoot]
  exact Q17_root

theorem bezout17 : ofList Ul17 * P17 + ofList Vl17 * Q17 = X + C 5 := by
  rw [P17, Q17, P0, Q0, ofList_map, ofList_map, ← ofList_mulL, ← ofList_mulL, ← ofList_addL,
    bezout_check, ofList_append, ofList_replicate_zero]
  simp only [ofList_cons, ofList_nil, C_1]
  ring

theorem gcd17 : gcd P17 Q17 = X + C 5 := by
  have h1 : gcd P17 Q17 ∣ X + C 5 := by
    rw [← bezout17]
    exact dvd_add (dvd_mul_of_dvd_right (gcd_dvd_left _ _) _)
      (dvd_mul_of_dvd_right (gcd_dvd_right _ _) _)
  have h2 : X + C 5 ∣ gcd P17 Q17 := dvd_gcd dvd_P17 dvd_Q17
  exact dvd_antisymm_of_normalize_eq (normalize_gcd _ _) (monic_X_add_C 5).normalize_eq_self h1 h2

theorem rowFacts_holds : rowFacts P0 Q0 := by
  obtain ⟨r, hr, hm⟩ := resultant_P0Q0
  refine ⟨degree_P0, degree_Q0, height_bounds.1, height_bounds.2, Q0_mod, gcd17, ?_, ?_⟩
  · rw [hr]
    omega
  · rw [hr]
    exact padicValInt_eq_one r hm

/-! ### The plateau point -/

/-- A strict power bracket `2^m < 3^n < 2^(m+1)` gives
`floor(n log_2 3) = m`. -/
theorem floor_eq_of_bracket (n m : ℕ) (h₁ : 2 ^ m < 3 ^ n) (h₂ : 3 ^ n < 2 ^ (m + 1)) :
    ⌊(n : ℝ) * Real.logb 2 3⌋ = m := by
  have h₁' : (2 : ℝ) ^ m < (3 : ℝ) ^ n := by exact_mod_cast h₁
  have h₂' : (3 : ℝ) ^ n < (2 : ℝ) ^ (m + 1) := by exact_mod_cast h₂
  have h3 : (0 : ℝ) < 3 ^ n := by positivity
  rw [← Real.logb_pow, Int.floor_eq_iff]
  constructor
  · rw [Int.cast_natCast, Real.le_logb_iff_rpow_le (by norm_num) h3, Real.rpow_natCast]
    exact h₁'.le
  · rw [Real.logb_lt_iff_lt_rpow (by norm_num) h3]
    have : ((m : ℤ) : ℝ) + 1 = ((m + 1 : ℕ) : ℝ) := by push_cast; ring
    rw [this, Real.rpow_natCast]
    exact h₂'

theorem floor_a : (a : ℤ) = ⌊(d : ℝ) * Real.logb 2 3⌋ - 2 := by
  rw [floor_eq_of_bracket d (a + 2) (by decide) (by decide)]
  push_cast
  ring

theorem q_num : q.num = 2 ^ 31 := by
  decide +kernel

theorem q_den : q.den = 3 ^ 21 := by
  decide +kernel

theorem q_mod : (q.den : ZMod 17) ≠ 0 ∧ (q.num : ZMod 17) = 12 * (q.den : ZMod 17) := by
  rw [q_num, q_den]
  decide

theorem plateauPoint_holds : plateauPoint := ⟨floor_a, q_mod⟩

/-! ### The evaluated gcd -/

/-- The homogeneous evaluation `sum_i l_i y^i E^(n-i)` of a coefficient
list at `y/E` and size `n`. -/
def homL (y E : ℤ) : List ℤ → ℕ → ℤ
  | [], _ => 0
  | c :: l, n => c * E ^ n + y * homL y E l (n - 1)

theorem homL_spec (y E : ℤ) (hE : E ≠ 0) : ∀ (l : List ℤ) (n : ℕ), l.length ≤ n + 1 →
    (homL y E l n : ℚ) = (E : ℚ) ^ n * aeval ((y : ℚ) / E) (ofList l)
  | [], n, _ => by simp [homL]
  | c :: l, 0, h => by
    have : l = [] := List.eq_nil_of_length_eq_zero (by simp only [List.length_cons] at h; omega)
    subst this
    simp [homL]
  | c :: l, n + 1, h => by
    have ih := homL_spec y E hE l n (by simp only [List.length_cons] at h; omega)
    have hE' : (E : ℚ) ≠ 0 := by exact_mod_cast hE
    simp only [homL, Nat.add_sub_cancel, Int.cast_add, Int.cast_mul, Int.cast_pow, ih,
      ofList_cons, map_add, map_mul, aeval_X, eq_intCast, map_intCast]
    field_simp
    ring

/-- `D^31 P(q)` as an integer. -/
def phI : ℤ := homL x D Pl 31

/-- `D^32 Q(q)` as an integer. -/
def qhI : ℤ := homL x D Ql 32

theorem hom_gcd : Int.gcd phI qhI = 2176 := by
  decide +kernel

theorem q_eq : q = ((x : ℤ) : ℚ) / ((D : ℤ) : ℚ) := by
  simp [q]

theorem stripTwoThree_2176 : stripTwoThree 2176 = 17 := by
  have h2 : Nat.factorization 2176 2 = 7 := by
    rw [Nat.factorization_def _ Nat.prime_two, show 2176 = 2 ^ 7 * 17 by norm_num,
      padicValNat.mul (by norm_num) (by norm_num), padicValNat.prime_pow,
      padicValNat.eq_zero_of_not_dvd (by norm_num)]
  have h3 : Nat.factorization 2176 3 = 0 := by
    rw [Nat.factorization_def _ Nat.prime_three, padicValNat.eq_zero_of_not_dvd (by norm_num)]
  rw [stripTwoThree, h2, h3]
  norm_num

theorem evaluatedGcd_holds : evaluatedGcd P0 Q0 := by
  have hD : ((D : ℕ) : ℤ) ≠ 0 := by
    unfold D
    positivity
  refine ⟨phI, qhI, ?_, ?_, ?_⟩
  · rw [phI, homL_spec _ _ hD Pl 31 (by decide), q_eq]
    rfl
  · rw [qhI, homL_spec _ _ hD Ql 32 (by decide), q_eq]
    rfl
  · rw [hom_gcd, stripTwoThree_2176]

/-! ### Certificates -/

theorem certificate (U V : ℤ[X]) (m : ℤ) (s : ℕ) (_hm : m ≠ 0)
    (h : U * P0 + V * Q0 = C m * X ^ s) : (17 : ℤ) ∣ m := by
  have h' := congrArg (fun p => (p.map (Int.castRingHom (ZMod 17))).eval 12) h
  simp only [Polynomial.map_add, Polynomial.map_mul, eval_add, eval_mul, Polynomial.map_pow,
    map_C, map_X, eval_C, eval_pow, eval_X] at h'
  rw [show (P0.map (Int.castRingHom (ZMod 17))).eval 12 = 0 from P17_root,
    show (Q0.map (Int.castRingHom (ZMod 17))).eval 12 = 0 from Q17_root] at h'
  have h12 : (12 : ZMod 17) ^ s ≠ 0 := pow_ne_zero _ (by decide)
  have hm17 : ((m : ℤ) : ZMod 17) = 0 := by
    have : (Int.castRingHom (ZMod 17)) m * 12 ^ s = 0 := by
      rw [← h']
      ring
    rw [eq_intCast] at this
    exact (mul_eq_zero.mp this).resolve_right h12
  exact (ZMod.intCast_zmod_eq_zero_iff_dvd m 17).mp hm17

theorem claim : statement :=
  ⟨rowSpaceLine_holds, P0, Q0, primitive_P0Q0, Q0_coeff_pos,
    fun P' Q' h hq => primitive_unique P' Q' h hq, rowFacts_holds, plateauPoint_holds,
    evaluatedGcd_holds, certificate⟩

end Collatz.L762
