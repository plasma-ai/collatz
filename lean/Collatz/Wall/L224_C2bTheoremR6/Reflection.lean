/-
Collatz/Wall/L224_C2bTheoremR6/Reflection.lean -- the kernel walk
layer: decidable backward-walk realization (`walkV`), the list form
of rho (`rhoL`, `rhoP`), the complete composition enumerator
(`comps`), the witness-table checker (`chkWit`), and the non-word
kill certificate (`killB`).

PROVENANCE + SCOPE (vocabulary landing, no claim surface). Kernel
fragment of the card collatz/theory/wall/chains/L224_c2b_theorem_r6: the
reflection layer that lets `decide` certify the card's executed
objects. `walkV` runs the backward INTO-1 walk on a List-word over ℕ
(sign as a Bool); exact division forces integrality, so
`(walkV cpos w).isSome` decides realization of positive-letter words
-- `realized_of_walkV` / `walkV_of_realized` are the two bridge
directions to `Realized`, and `rhoSetE_mem_of_walkV` /
`muE_le_of_walkV` / `VtSet_mem_of_walkV` / `exists_word_of_mem` read
class memberships off walks. `comps` + `comps_complete` enumerate
every composition (the finite word pool for sweep lower bounds:
`not_realizedClass_of_sweep`, `le_muE_of_sweep`); `chkWit` +
`Vt_le_of_chkWit` check witness tables against `Vt`; `killB` +
`rho_ne_of_killB` certify "this number is rho of NO length-r
positive word, any E, any sign" by EXHAUSTIVE increasing-exponent
enumeration of prefix compositions (rho never reads the last letter,
so `rhoP` drops it; `two_pow_sum_le_rhoP` bounds the prefix sums the
sweep must reach, and soundness of the last-letter split is
`List.dropLast_append_getLast`).

This layer is machinery shared with the executed data leaves of this
folder (Tables, Census); it renders no card clause by itself. The
card describes the kills as greedy 2-adic PEELS -- that method
wording stays prose: the kernel certificate here is the exhaustive
enumeration form, which is what the kill_* theorems execute.

Junk values documented (none load-bearing): `walkV` on the empty
word returns the top value 1 (the empty chain); `rhoL [] = 0`;
`comps 0 E` is `[[]]` at `E = 0` and `[]` otherwise (no empty word
has positive sum).
-/
import Collatz.Wall.L224_C2bTheoremR6.Frames
import Mathlib.Data.List.GetD

namespace Collatz

/-! ### The kernel walk layer (decide vocabulary, L233-style data
interface)

`walkV` runs the backward INTO-1 walk on a `List`-word (letters in
orbit order): starting from the top value `1`, each letter `e`
inverts one step, `v = (2^e v' - c) / 3`, over ℕ with the sign split
into a `Bool` (`true = +1`, `false = -1`). Exactness of the division
forces integrality; positivity and oddness of every value are
automatic, so `(walkV cpos w).isSome` DECIDES realization of
positive-letter words (bridge below). `rhoL` is the list form of
`rho` (front recursion), `comps` the proven-complete composition
enumerator (the L157 cellWords pattern), `rhoP` the last-letter-free
rho used by the non-word kills. -/

/-- One backward step at sign `+1` (`cpos = true`) or `-1`:
`v = (2^e v' ∓ 1) / 3` when the division is exact, else `none`. -/
def wstepB (cpos : Bool) (e v : ℕ) : Option ℕ :=
  let m := if cpos then 2 ^ e * v - 1 else 2 ^ e * v + 1
  if m % 3 = 0 then some (m / 3) else none

/-- The backward walk from the top value `1` down a `List`-word. -/
def walkV (cpos : Bool) (w : List ℕ) : Option ℕ :=
  w.foldr (fun e acc => acc.bind (wstepB cpos e)) (some 1)

/-- The list form of `rho` (front recursion `rho_succ_left`). -/
def rhoL : List ℕ → ℕ
  | [] => 0
  | e :: t => 3 ^ t.length + 2 ^ e * rhoL t

/-- List-words as letter functions (`1`-padded beyond the word). -/
def toFun (w : List ℕ) : ℕ → ℕ := fun i => w.getD i 1

/-- The sign of the Bool sign bit. -/
def sgn (cpos : Bool) : ℤ := if cpos then 1 else -1

/-- `sgn` lands in `{+1, -1}` (the shape the tower lemmas take). -/
theorem sgn_cases (cpos : Bool) : sgn cpos = 1 ∨ sgn cpos = -1 := by
  cases cpos
  · exact Or.inr rfl
  · exact Or.inl rfl

/-- `sgn` is odd (the shape `Realized.e_pos` takes). -/
theorem sgn_odd (cpos : Bool) : Odd (sgn cpos) := by
  cases cpos <;> decide

/-- The empty walk succeeds at the top value `1`. -/
theorem walkV_nil (cpos : Bool) : walkV cpos [] = some 1 := rfl

/-- The walk unfolds one front letter at a time (foldr cons step). -/
theorem walkV_cons (cpos : Bool) (a : ℕ) (t : List ℕ) :
    walkV cpos (a :: t) = (walkV cpos t).bind (wstepB cpos a) := rfl

/-- `toFun` reads the head at position 0. -/
theorem toFun_cons_zero (a : ℕ) (t : List ℕ) : toFun (a :: t) 0 = a := by
  simp [toFun]

/-- `toFun` shifts to the tail at positive positions. -/
theorem toFun_cons_succ (a : ℕ) (t : List ℕ) (j : ℕ) :
    toFun (a :: t) (j + 1) = toFun t j := by
  simp [toFun]

/-- Word sums through `toFun`: `wE` of a list-word is its `sum`. -/
theorem wE_toFun (w : List ℕ) : wE (toFun w) w.length = w.sum := by
  induction w with
  | nil => simp [wE]
  | cons a t ih =>
    rw [List.length_cons, wE_succ_left, List.sum_cons,
      wE_congr (g := toFun t) (fun j _ => toFun_cons_succ a t j), ih,
      toFun_cons_zero]

/-- `rhoL` through `toFun`: the list rho is `rho`. -/
theorem rhoL_toFun (w : List ℕ) : rhoL w = rho w.length (toFun w) := by
  induction w with
  | nil => simp [rhoL, rho]
  | cons a t ih =>
    have hsh : rho t.length (fun j => toFun (a :: t) (j + 1))
        = rho t.length (toFun t) :=
      rho_congr fun j _ => toFun_cons_succ a t j
    rw [List.length_cons, rho_succ_left, toFun_cons_zero, hsh, ← ih]
    rfl

/-- The step numerator over ℤ: `mB = 2^a u - sgn cpos` (the ℕ
subtraction never truncates once `1 ≤ 2^a u`). -/
theorem wstepB_num_cast (cpos : Bool) (a u : ℕ) (h2 : 1 ≤ 2 ^ a * u) :
    ((if cpos then 2 ^ a * u - 1 else 2 ^ a * u + 1 : ℕ) : ℤ)
      = 2 ^ a * u - sgn cpos := by
  cases cpos
  · simp only [sgn, Bool.false_eq_true, if_false]
    push_cast
    ring
  · simp only [sgn, if_true]
    rw [Nat.cast_sub h2]
    push_cast
    ring

/-- The step numerator is odd (letters `≥ 1`, value `≥ 1`). -/
theorem wstepB_num_odd (cpos : Bool) {a u : ℕ} (ha : 1 ≤ a) (hu : 1 ≤ u) :
    (if cpos then 2 ^ a * u - 1 else 2 ^ a * u + 1) % 2 = 1 := by
  have h2 : 2 ^ a % 2 = 0 := by
    obtain ⟨b, rfl⟩ : ∃ b, a = b + 1 := ⟨a - 1, by omega⟩
    simp [pow_succ]
  have h2u : (2 ^ a * u) % 2 = 0 := by
    rw [Nat.mul_mod, h2]
    simp
  have h2le : 2 ≤ 2 ^ a * u := by
    have hp : 2 ^ 1 ≤ 2 ^ a := Nat.pow_le_pow_right (by norm_num) ha
    calc 2 = 2 ^ 1 * 1 := by norm_num
    _ ≤ 2 ^ a * u := Nat.mul_le_mul hp hu
  cases cpos
  · simp only [Bool.false_eq_true, if_false]
    omega
  · simp only [if_true]
    omega

/-- Walk soundness: a successful walk on a positive-letter word yields
a realized chain whose head value is the walk output. -/
theorem realized_of_walkV (cpos : Bool) :
    ∀ (w : List ℕ), (∀ x ∈ w, 1 ≤ x) → ∀ u : ℕ, walkV cpos w = some u →
      ∃ v : ℕ → ℕ, Realized (sgn cpos) w.length v (toFun w) ∧ v 0 = u := by
  intro w
  induction w with
  | nil =>
    intro _ u hu
    rw [walkV_nil] at hu
    obtain rfl : (1 : ℕ) = u := Option.some.inj hu
    exact ⟨fun _ => 1, ⟨fun i _ => ⟨0, by norm_num⟩, rfl,
      fun i hi => absurd hi (Nat.not_lt_zero i)⟩, rfl⟩
  | cons a t ih =>
    intro hlet u hu
    rw [walkV_cons] at hu
    cases hwt : walkV cpos t with
    | none => rw [hwt] at hu; exact absurd hu (by simp)
    | some u' =>
      rw [hwt] at hu
      replace hu : wstepB cpos a u' = some u := hu
      simp only [wstepB] at hu
      by_cases hm3 : (if cpos then 2 ^ a * u' - 1 else 2 ^ a * u' + 1) % 3 = 0
      case neg =>
        rw [if_neg hm3] at hu
        exact absurd hu (by simp)
      case pos =>
        rw [if_pos hm3] at hu
        obtain rfl := Option.some.inj hu
        obtain ⟨v', hv', hv'0⟩ :=
          ih (fun x hx => hlet x (List.mem_cons_of_mem a hx)) u' hwt
        have ha1 : 1 ≤ a := hlet a (by simp)
        have hu'1 : 1 ≤ u' := by
          rw [← hv'0]
          exact hv'.v_pos (Nat.zero_le _)
        have h2au : 1 ≤ 2 ^ a * u' :=
          Nat.mul_pos (Nat.two_pow_pos a) hu'1
        have hmz := wstepB_num_cast cpos a u' h2au
        have hmodd := wstepB_num_odd cpos ha1 hu'1
        refine ⟨fun i => match i with
          | 0 => (if cpos then 2 ^ a * u' - 1 else 2 ^ a * u' + 1) / 3
          | j + 1 => v' j,
          ⟨?_, ?_, ?_⟩, rfl⟩
        · intro i hi
          cases i with
          | zero =>
            show Odd ((if cpos then 2 ^ a * u' - 1 else 2 ^ a * u' + 1) / 3)
            rw [Nat.odd_iff]
            omega
          | succ j => exact hv'.1 j (by simpa using hi)
        · exact hv'.2.1
        · intro i hi
          cases i with
          | zero =>
            show 3 * (((if cpos then 2 ^ a * u' - 1 else 2 ^ a * u' + 1) / 3 : ℕ) : ℤ)
                + sgn cpos = 2 ^ toFun (a :: t) 0 * ((v' 0 : ℕ) : ℤ)
            rw [toFun_cons_zero, hv'0]
            have hdiv : 3 * ((if cpos then 2 ^ a * u' - 1 else 2 ^ a * u' + 1) / 3)
                = (if cpos then 2 ^ a * u' - 1 else 2 ^ a * u' + 1) := by
              omega
            have hcast : (3 : ℤ) * (((if cpos then 2 ^ a * u' - 1 else 2 ^ a * u' + 1) / 3 : ℕ) : ℤ)
                = ((if cpos then 2 ^ a * u' - 1 else 2 ^ a * u' + 1 : ℕ) : ℤ) := by
              have := congrArg (Nat.cast : ℕ → ℤ) hdiv
              push_cast at this ⊢
              linarith [this]
            rw [hmz] at hcast
            linarith [hcast]
          | succ j =>
            have hstep := hv'.2.2 j (by simpa using hi)
            show 3 * ((v' j : ℕ) : ℤ) + sgn cpos
                = 2 ^ toFun (a :: t) (j + 1) * ((v' (j + 1) : ℕ) : ℤ)
            rw [toFun_cons_succ]
            exact hstep

/-- Walk completeness: every realized chain on a list-word is found by
the walk, with the head value as output. -/
theorem walkV_of_realized (cpos : Bool) :
    ∀ (w : List ℕ) (v : ℕ → ℕ), Realized (sgn cpos) w.length v (toFun w) →
      walkV cpos w = some (v 0) := by
  intro w
  induction w with
  | nil =>
    intro v hv
    have h0 : v 0 = 1 := hv.2.1
    rw [walkV_nil, h0]
  | cons a t ih =>
    intro v hv
    have hsuf := hv.suffix (i := 1)
      (by simp only [List.length_cons]; omega)
    have hv1 : (fun j => v (1 + j)) = fun j => v (j + 1) := by
      funext j
      rw [Nat.add_comm]
    have he1 : eSh (toFun (a :: t)) 1 = toFun t := by
      funext j
      show toFun (a :: t) (1 + j) = toFun t j
      rw [Nat.add_comm]
      exact toFun_cons_succ a t j
    rw [hv1, he1] at hsuf
    have hsuf' : Realized (sgn cpos) t.length (fun j => v (j + 1)) (toFun t) := hsuf
    have hwt := ih (fun j => v (j + 1)) hsuf'
    rw [walkV_cons, hwt]
    show wstepB cpos a (v 1) = some (v 0)
    have hstep := hv.2.2 0 (by simp only [List.length_cons]; omega)
    rw [toFun_cons_zero] at hstep
    have hstep' : 3 * ((v 0 : ℕ) : ℤ) + sgn cpos
        = 2 ^ a * ((v 1 : ℕ) : ℤ) := hstep
    have hv11 : 1 ≤ v 1 := hv.v_pos (by simp only [List.length_cons]; omega)
    have h2au : 1 ≤ 2 ^ a * v 1 :=
      Nat.mul_pos (Nat.two_pow_pos a) hv11
    have hmz := wstepB_num_cast cpos a (v 1) h2au
    have hm : (if cpos then 2 ^ a * v 1 - 1 else 2 ^ a * v 1 + 1) = 3 * v 0 := by
      have hz : ((if cpos then 2 ^ a * v 1 - 1 else 2 ^ a * v 1 + 1 : ℕ) : ℤ)
          = 3 * v 0 := by
        rw [hmz]
        linarith [hstep']
      exact_mod_cast hz
    simp only [wstepB, hm]
    rw [if_pos (by omega : 3 * v 0 % 3 = 0)]
    congr 1
    omega

/-- Length-generalized walk completeness. -/
theorem walkV_of_realized' {cpos : Bool} {c : ℤ} (hc : c = sgn cpos)
    {w : List ℕ} {r : ℕ} (hr : w.length = r) {v : ℕ → ℕ}
    (hv : Realized c r v (toFun w)) : walkV cpos w = some (v 0) := by
  subst hc
  subst hr
  exact walkV_of_realized cpos w v hv

/-- Class membership from a verified walk. -/
theorem rhoSetE_mem_of_walkV {cpos : Bool} {c : ℤ} (hc : c = sgn cpos)
    (w : List ℕ) (hlet : ∀ x ∈ w, 1 ≤ x) (hsome : (walkV cpos w).isSome)
    {r E : ℕ} (hr : w.length = r) (hE : w.sum = E) :
    rhoL w ∈ rhoSetE c r E := by
  obtain ⟨u, hu⟩ := Option.isSome_iff_exists.mp hsome
  obtain ⟨v, hv, -⟩ := realized_of_walkV cpos w hlet u hu
  subst hc
  subst hr
  subst hE
  exact ⟨v, toFun w, hv, wE_toFun w, (rhoL_toFun w).symm⟩

/-- Class-minimum bound from a verified walk. -/
theorem muE_le_of_walkV {cpos : Bool} {c : ℤ} (hc : c = sgn cpos)
    (w : List ℕ) (hlet : ∀ x ∈ w, 1 ≤ x) (hsome : (walkV cpos w).isSome)
    {r E : ℕ} (hr : w.length = r) (hE : w.sum = E) :
    muE c r E ≤ rhoL w :=
  muE_le (rhoSetE_mem_of_walkV hc w hlet hsome hr hE)

/-- `VtSet` membership from a verified walk with canonical last
letter. -/
theorem VtSet_mem_of_walkV {cpos : Bool} {c : ℤ} (hc : c = sgn cpos)
    (w : List ℕ) (hlet : ∀ x ∈ w, 1 ≤ x) (hsome : (walkV cpos w).isSome)
    {r m : ℕ} (hr : w.length = r) (hm : w.sum % (2 * 3 ^ (r - 1)) = m)
    (hlast : w.getD (r - 1) 1 ≤ 2 * 3 ^ (r - 1)) :
    rhoL w ∈ VtSet c r m := by
  obtain ⟨u, hu⟩ := Option.isSome_iff_exists.mp hsome
  obtain ⟨v, hv, -⟩ := realized_of_walkV cpos w hlet u hu
  subst hc
  subst hr
  refine ⟨v, toFun w, hv, ?_, hlast, (rhoL_toFun w).symm⟩
  rw [wE_toFun]
  exact hm

/-- Every class member is the `rhoL` of an enumerable word: length,
letters, sum, and walk all pinned. -/
theorem exists_word_of_mem {cpos : Bool} {c : ℤ} (hc : c = sgn cpos)
    {r E n : ℕ} (hn : n ∈ rhoSetE c r E) :
    ∃ w : List ℕ, w.length = r ∧ (∀ x ∈ w, 1 ≤ x) ∧ w.sum = E ∧
      (walkV cpos w).isSome ∧ rhoL w = n := by
  obtain ⟨v, e, hv, hE, hrho⟩ := hn
  have hcodd : Odd c := by rw [hc]; exact sgn_odd cpos
  have he : ∀ i < r, 1 ≤ e i := fun i hi => hv.e_pos hcodd hi
  have hlen : (List.ofFn fun j : Fin r => e j).length = r := by simp
  have hagree : ∀ i, i < r → toFun (List.ofFn fun j : Fin r => e j) i = e i := by
    intro i hi
    show (List.ofFn fun j : Fin r => e j).getD i 1 = e i
    rw [List.getD_eq_getElem _ _ (by rw [hlen]; exact hi)]
    simp
  have hlet : ∀ x ∈ (List.ofFn fun j : Fin r => e j), 1 ≤ x := by
    intro x hx
    obtain ⟨i, rfl⟩ := List.mem_ofFn.mp hx
    exact he i i.isLt
  have hsum : (List.ofFn fun j : Fin r => e j).sum = E := by
    rw [← wE_toFun, hlen, wE_congr (fun j hj => hagree j hj)]
    exact hE
  have hv' : Realized c r v (toFun (List.ofFn fun j : Fin r => e j)) :=
    realized_congr hv fun i hi => (hagree i hi).symm
  refine ⟨List.ofFn fun j : Fin r => e j, hlen, hlet, hsum, ?_, ?_⟩
  · rw [walkV_of_realized' hc hlen hv']
    rfl
  · rw [rhoL_toFun, hlen, rho_congr (fun j hj => hagree j (by omega))]
    exact hrho

/-! ### The composition enumerator (the L157 cellWords pattern) -/

/-- All length-`r` positive-letter words of sum `E`, kernel-enumerable
(structural recursion on `r`). -/
def comps : ℕ → ℕ → List (List ℕ)
  | 0, 0 => [[]]
  | 0, _ + 1 => []
  | r + 1, E =>
    (List.range E).flatMap fun a => (comps r (E - (a + 1))).map ((a + 1) :: ·)

/-- Completeness of the enumerator: every positive-letter word of the
right length and sum is enumerated. -/
theorem comps_complete : ∀ (r : ℕ) (w : List ℕ) (E : ℕ), w.length = r →
    (∀ x ∈ w, 1 ≤ x) → w.sum = E → w ∈ comps r E := by
  intro r
  induction r with
  | zero =>
    intro w E hlen hx hsum
    cases w with
    | nil =>
      obtain rfl : E = 0 := by simpa using hsum.symm
      simp [comps]
    | cons a t => simp at hlen
  | succ n ih =>
    intro w E hlen hx hsum
    cases w with
    | nil => simp at hlen
    | cons a t =>
      have hlent : t.length = n := by simpa using hlen
      have ha1 : 1 ≤ a := hx a (by simp)
      rw [List.sum_cons] at hsum
      show (a :: t) ∈ (List.range E).flatMap
        fun b => (comps n (E - (b + 1))).map ((b + 1) :: ·)
      refine List.mem_flatMap.mpr ⟨a - 1, List.mem_range.mpr (by omega), ?_⟩
      refine List.mem_map.mpr ⟨t, ih t (E - (a - 1 + 1)) hlent
        (fun x hx' => hx x (List.mem_cons_of_mem a hx')) (by omega), ?_⟩
      rw [show a - 1 + 1 = a by omega]

/-- An all-walks-fail sweep proves a class EMPTY. -/
theorem not_realizedClass_of_sweep {cpos : Bool} {c : ℤ} (hc : c = sgn cpos)
    {r E : ℕ}
    (hsweep : (comps r E).all (fun w => !(walkV cpos w).isSome) = true) :
    ¬ RealizedClass c r E := by
  rintro ⟨n, hn⟩
  obtain ⟨w, hlen, hlet, hsum, hsome, -⟩ := exists_word_of_mem hc hn
  have h := List.all_eq_true.mp hsweep w (comps_complete r w E hlen hlet hsum)
  rw [hsome] at h
  simp at h

/-- An all-successes-are-`≥ M` sweep bounds the class minimum below. -/
theorem le_muE_of_sweep {cpos : Bool} {c : ℤ} (hc : c = sgn cpos)
    {r E M : ℕ}
    (hsweep : (comps r E).all
      (fun w => !(walkV cpos w).isSome || decide (M ≤ rhoL w)) = true)
    (hcls : RealizedClass c r E) : M ≤ muE c r E := by
  refine le_csInf hcls ?_
  intro n hn
  obtain ⟨w, hlen, hlet, hsum, hsome, hrho⟩ := exists_word_of_mem hc hn
  have h := List.all_eq_true.mp hsweep w (comps_complete r w E hlen hlet hsum)
  rw [Bool.or_eq_true] at h
  rcases h with h | h
  · rw [hsome] at h
    simp at h
  · rw [← hrho]
    exact of_decide_eq_true h

/-! ### The witness-table checker (Theorem V data layer) -/

/-- Table checker: entry `m` is a positive-letter `r`-word with
canonical last letter, sum `≡ m` mod the period, successful walk, and
`rhoL ≤ vmax`. -/
def chkWit (cpos : Bool) (r vmax : ℕ) (tbl : List (List ℕ)) : Bool :=
  (List.range (2 * 3 ^ (r - 1))).all fun m =>
    let w := tbl.getD m []
    decide (w.length = r) && w.all (fun x => decide (1 ≤ x)) &&
      decide (w.sum % (2 * 3 ^ (r - 1)) = m) &&
      decide (w.getD (r - 1) 1 ≤ 2 * 3 ^ (r - 1)) &&
      (walkV cpos w).isSome && decide (rhoL w ≤ vmax)

/-- A passing table checker bounds `Vt` at EVERY residue. -/
theorem Vt_le_of_chkWit {cpos : Bool} {c : ℤ} (hc : c = sgn cpos)
    {r vmax : ℕ} {tbl : List (List ℕ)}
    (hchk : chkWit cpos r vmax tbl = true) :
    ∀ m < 2 * 3 ^ (r - 1), Vt c r m ≤ vmax := by
  intro m hm
  have h := List.all_eq_true.mp hchk m (List.mem_range.mpr hm)
  simp only [Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true] at h
  obtain ⟨⟨⟨⟨⟨hlen, hlet⟩, hsum⟩, hlast⟩, hsome⟩, hrho⟩ := h
  refine le_trans (Nat.sInf_le ?_) hrho
  exact VtSet_mem_of_walkV hc (tbl.getD m []) hlet hsome hlen hsum hlast

/-! ### The non-word kill layer (window closures) -/

/-- The last-letter-free rho of a prefix word (rho never reads its
word's last letter): `rhoP w = rhoL (w ++ [a])` for every `a`. -/
def rhoP : List ℕ → ℕ
  | [] => 1
  | e :: t => 3 ^ (t.length + 1) + 2 ^ e * rhoP t

/-- `rhoP` is `rhoL` with ANY last letter appended (rho never reads
its word's last letter). -/
theorem rhoL_append (w : List ℕ) (a : ℕ) : rhoL (w ++ [a]) = rhoP w := by
  induction w with
  | nil => simp [rhoL, rhoP]
  | cons e t ih =>
    show 3 ^ (t ++ [a]).length + 2 ^ e * rhoL (t ++ [a])
      = 3 ^ (t.length + 1) + 2 ^ e * rhoP t
    simp [List.length_append, ih]

/-- The last term of rho: `2^(prefix sum) ≤ rhoP`. -/
theorem two_pow_sum_le_rhoP (w : List ℕ) : 2 ^ w.sum ≤ rhoP w := by
  induction w with
  | nil => simp [rhoP]
  | cons e t ih =>
    show 2 ^ (e :: t).sum ≤ 3 ^ (t.length + 1) + 2 ^ e * rhoP t
    rw [List.sum_cons, pow_add]
    exact le_trans (Nat.mul_le_mul_left _ ih) (Nat.le_add_left _ _)

/-- Kill checker: no positive-letter `(r-1)`-prefix with sum `≤ B` has
`rhoP = x`. -/
def killB (x r B : ℕ) : Bool :=
  (List.range (B + 1)).all fun s =>
    (comps (r - 1) s).all fun w => decide (rhoP w ≠ x)

/-- A `killB` certificate excludes `x` as the rho of ANY
positive-letter `r`-word -- any sign, any class total (the pages'
non-word kill, in exhaustive increasing-exponent form). -/
theorem rho_ne_of_killB {x r B : ℕ} (hr : 1 ≤ r) (hx : x < 2 ^ (B + 1))
    (hkill : killB x r B = true) {e : ℕ → ℕ} (he : ∀ i < r, 1 ≤ e i) :
    rho r e ≠ x := by
  intro hrho
  have hlen : (List.ofFn fun j : Fin r => e j).length = r := by simp
  have hagree : ∀ i, i < r → toFun (List.ofFn fun j : Fin r => e j) i = e i := by
    intro i hi
    show (List.ofFn fun j : Fin r => e j).getD i 1 = e i
    rw [List.getD_eq_getElem _ _ (by rw [hlen]; exact hi)]
    simp
  have hrhoL : rhoL (List.ofFn fun j : Fin r => e j) = x := by
    rw [rhoL_toFun, hlen, rho_congr (fun j hj => hagree j (by omega))]
    exact hrho
  have hne : (List.ofFn fun j : Fin r => e j) ≠ [] := by
    intro h0
    rw [h0] at hlen
    simp at hlen
    omega
  obtain ⟨w', b, hwb⟩ : ∃ w' b, (List.ofFn fun j : Fin r => e j) = w' ++ [b] :=
    ⟨_, _, (List.dropLast_append_getLast hne).symm⟩
  have hw'len : w'.length = r - 1 := by
    have h := hlen
    rw [hwb, List.length_append] at h
    simp only [List.length_cons, List.length_nil] at h
    omega
  have hw'let : ∀ y ∈ w', 1 ≤ y := by
    intro y hy
    have hyw : y ∈ (List.ofFn fun j : Fin r => e j) := by
      rw [hwb]
      exact List.mem_append_left _ hy
    obtain ⟨i, rfl⟩ := List.mem_ofFn.mp hyw
    exact he i i.isLt
  have hrhoP : rhoP w' = x := by
    rw [← rhoL_append w' b, ← hwb]
    exact hrhoL
  have hsumB : w'.sum ≤ B := by
    have h2 := two_pow_sum_le_rhoP w'
    rw [hrhoP] at h2
    have := (Nat.pow_lt_pow_iff_right (by norm_num : 1 < 2)).mp
      (lt_of_le_of_lt h2 hx)
    omega
  have hmem := comps_complete (r - 1) w' w'.sum hw'len hw'let rfl
  have hs := List.all_eq_true.mp hkill w'.sum (List.mem_range.mpr (by omega))
  have hfin := List.all_eq_true.mp hs w' hmem
  rw [decide_eq_true_eq] at hfin
  exact hfin hrhoP

end Collatz
