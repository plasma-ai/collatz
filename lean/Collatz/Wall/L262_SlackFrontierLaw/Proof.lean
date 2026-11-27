/-
Collatz/Wall/L262_SlackFrontierLaw/Proof.lean -- proof of claim L262.

Wiki claim: wiki/theory/wall/wallk/L262_slack_frontier_law (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Section 1 (chains, channel value, margin identity): deep-end
  extension `rho -> 2^e rho + 3^R` (`rho_succ'`, `wE_succ'`) and the
  anchor-end split `rho(r + 1) = 3 rho(r) + 2^(E')` (`rho_succ_end`);
  `RealizedInto.tail` / `.cons` peel and extend chains at the deep
  end; letters are >= 1 (`RealizedInto.e_pos`).
* The census as an enumerator with spec: `cen` lists every
  depth-R state `(E, rho, v_0)` of budget `E ≤ W` into an odd anchor,
  and `mem_cen` proves it complete and sound by the deep-end
  induction; `cq` reads a cell's minimum off the list, bridged to
  `rhoSetInto` / `muInto` / L212's `rhoSet` / `mu` by
  `nonempty_iff_cq` and `muInto_eq_cq`.
* Sections 2-3 (anchor-adjacent split, ladder): a depth-(r + 1)
  INTO-1 chain arrives through the self-loop (letter `s`, forced by
  `eq_sP_of_two_pow`) or through a non-leaf preimage (a multiple of 3
  has no odd preimage, `not_three_dvd_of_step`); with no beater
  landing the cell is the image of the prefix cell under
  `rho ↦ 3 rho + 2^(E - s)` (`rhoSet_succ_eq_image`) and the census
  equals the ladder (`residual_lower_bound`, the general no-holes
  direction).
* Section 4 (the frontier law) and Section 5 (the IFF), in-window:
  the entry letters with `e ≤ 19` are an explicit list
  (`entry_mem`); the Bool checkers `chkPair` (first failure and the
  threshold IFF on `E ≤ 30`), `chkLand` (least beater landing),
  `chkBranch` (strict undercut and achiever), `chkB` / `chkRaw`
  (spines `B_u(r)` and the unrestricted min) are proved sound and
  kernel-decided (`decide +kernel`) at all 14 (sign, r) pairs.
* Sections 6-7 (double refutation, sign face, the r = 4 tie) are
  arithmetic on the certified values; the monotone floor drops the
  deep-end step of a cheapest chain (`monotone_floor`); the parity
  effect reads `2^g ≡ c (mod 3)` on depth-1 chains (`parity_effect`).
-/
import Collatz.Wall.L262_SlackFrontierLaw.Statement

namespace Collatz.L262

/-! ### Section 1: chains at the deep end and at the anchor end -/

/-- Deep-end word sums: `E(e) = e_0 + E(tail)`. -/
theorem wE_succ' (e : ℕ → ℕ) (R : ℕ) :
    wE e (R + 1) = e 0 + wE (fun i => e (i + 1)) R := by
  simp only [wE]
  rw [Finset.sum_range_succ']
  ring

/-- Deep-end extension of the channel value: `rho -> 2^e rho + 3^R`. -/
theorem rho_succ' (e : ℕ → ℕ) (R : ℕ) :
    rho (R + 1) e = 3 ^ R + 2 ^ e 0 * rho R (fun i => e (i + 1)) := by
  show ∑ i ∈ Finset.range (R + 1), 3 ^ (R + 1 - 1 - i) * 2 ^ wE e i = _
  rw [Finset.sum_range_succ', Finset.mul_sum, add_comm]
  congr 1
  · simp [wE]
  · refine Finset.sum_congr rfl fun i _ => ?_
    rw [wE_succ', pow_add]
    have h : R + 1 - 1 - (i + 1) = R - 1 - i := by omega
    rw [h]
    ring

/-- Anchor-end split of the channel value: `rho(r + 1) = 3 rho(r) + 2^(E_r)`. -/
theorem rho_succ_end (e : ℕ → ℕ) (r : ℕ) :
    rho (r + 1) e = 3 * rho r e + 2 ^ wE e r := by
  show ∑ i ∈ Finset.range (r + 1), 3 ^ (r + 1 - 1 - i) * 2 ^ wE e i =
    3 * ∑ i ∈ Finset.range r, 3 ^ (r - 1 - i) * 2 ^ wE e i + 2 ^ wE e r
  rw [Finset.sum_range_succ, Finset.mul_sum]
  congr 1
  · refine Finset.sum_congr rfl fun i hi => ?_
    have hlt := Finset.mem_range.mp hi
    have h : r + 1 - 1 - i = (r - 1 - i) + 1 := by omega
    rw [h, pow_succ]
    ring
  · simp

/-- Prepend a deep-end entry to a sequence. -/
def consF (x : ℕ) (v : ℕ → ℕ) : ℕ → ℕ
  | 0 => x
  | i + 1 => v i

/-- Peeling the deep-end step leaves a chain into the same anchor. -/
theorem RealizedInto.tail {c : ℤ} {r : ℕ} {v e : ℕ → ℕ} {u : ℕ}
    (h : RealizedInto c (r + 1) v e u) :
    RealizedInto c r (fun i => v (i + 1)) (fun i => e (i + 1)) u :=
  ⟨fun i hi => h.1 (i + 1) (by omega), h.2.1, fun i hi => h.2.2 (i + 1) (by omega)⟩

/-- Extending a chain at the deep end by one exact step. -/
theorem RealizedInto.cons {c : ℤ} {r : ℕ} {v e : ℕ → ℕ} {u x g : ℕ}
    (h : RealizedInto c r v e u) (hx : Odd x)
    (hs : 3 * (x : ℤ) + c = 2 ^ g * (v 0 : ℤ)) :
    RealizedInto c (r + 1) (consF x v) (consF g e) u := by
  refine ⟨fun i hi => ?_, h.2.1, fun i hi => ?_⟩
  · cases i with
    | zero => exact hx
    | succ i => exact h.1 i (by omega)
  · cases i with
    | zero => exact hs
    | succ i => exact h.2.2 i (by omega)

/-- On chains at odd sign every letter is >= 1. -/
theorem RealizedInto.e_pos {c : ℤ} {r : ℕ} {v e : ℕ → ℕ} {u : ℕ}
    (h : RealizedInto c r v e u) (hc : Odd c) {i : ℕ} (hi : i < r) : 1 ≤ e i := by
  by_contra h0
  have he : e i = 0 := by omega
  have hstep := h.2.2 i hi
  rw [he, pow_zero, one_mul] at hstep
  obtain ⟨a, ha⟩ := h.1 i (le_of_lt hi)
  obtain ⟨b, hb⟩ := h.1 (i + 1) hi
  obtain ⟨t, rfl⟩ := hc
  have ha' : (v i : ℤ) = 2 * a + 1 := by exact_mod_cast ha
  have hb' : (v (i + 1) : ℤ) = 2 * b + 1 := by exact_mod_cast hb
  rw [ha', hb'] at hstep
  omega

/-! ### The census enumerator and its spec -/

/-- The sign of a Boolean side: `true` is `c = +1`, `false` is `c = -1`. -/
def sgn (plus : Bool) : ℤ := if plus then 1 else -1

theorem sgn_odd (plus : Bool) : Odd (sgn plus) := by
  cases plus
  · exact ⟨-1, by norm_num [sgn]⟩
  · exact ⟨0, by norm_num [sgn]⟩

theorem exists_sgn {c : ℤ} (hc : c = 1 ∨ c = -1) : ∃ plus, c = sgn plus := by
  rcases hc with rfl | rfl
  · exact ⟨true, rfl⟩
  · exact ⟨false, rfl⟩

/-- A census state: budget, channel value, deep-end value. -/
abbrev State := ℕ × ℕ × ℕ

/-- The backward step numerator `2^g y - c`, which is `3 x` exactly
when `x` steps to `y` with letter `g`. -/
def stepNum (plus : Bool) (y g : ℕ) : ℕ :=
  if plus then y * 2 ^ g - 1 else y * 2 ^ g + 1

theorem step_iff (plus : Bool) (x y g : ℕ) (hy : Odd y) :
    3 * (x : ℤ) + sgn plus = 2 ^ g * (y : ℤ) ↔ stepNum plus y g = 3 * x := by
  have hP : 1 ≤ y * 2 ^ g := by
    obtain ⟨k, hk⟩ := hy
    have := Nat.one_le_two_pow (n := g)
    nlinarith
  have hcast : (2 : ℤ) ^ g * (y : ℤ) = ((y * 2 ^ g : ℕ) : ℤ) := by push_cast; ring
  cases plus <;> simp only [sgn, stepNum, Bool.false_eq_true, ite_false, ite_true] <;>
    rw [hcast] <;> generalize y * 2 ^ g = P at hP ⊢ <;> omega

/-- All one-step deep-end extensions of a depth-R state within the
window `W`. -/
def extend (plus : Bool) (R W : ℕ) : State → List State
  | (E, ρ, y) => (List.range' 1 (W - E)).filterMap fun g =>
      if stepNum plus y g % 3 = 0 ∧ stepNum plus y g / 3 % 2 = 1 then
        some (E + g, 2 ^ g * ρ + 3 ^ R, stepNum plus y g / 3) else none

/-- The census into anchor `a`: every depth-R state of budget `≤ W`. -/
def cen (plus : Bool) (a W : ℕ) : ℕ → List State
  | 0 => [(0, 0, a)]
  | R + 1 => (cen plus a W R).flatMap (extend plus R W)

theorem mem_extend (plus : Bool) (R W E ρ y E' ρ' x : ℕ) :
    (E', ρ', x) ∈ extend plus R W (E, ρ, y) ↔
      ∃ g, 1 ≤ g ∧ g ≤ W - E ∧ stepNum plus y g = 3 * x ∧ x % 2 = 1 ∧
        E' = E + g ∧ ρ' = 2 ^ g * ρ + 3 ^ R := by
  simp only [extend, List.mem_filterMap, List.mem_range'_1]
  constructor
  · rintro ⟨g, ⟨hg1, hg2⟩, hs⟩
    split_ifs at hs with hc
    simp only [Option.some.injEq, Prod.mk.injEq] at hs
    obtain ⟨h1, h2, h3⟩ := hs
    refine ⟨g, hg1, by omega, by omega, by omega, h1.symm, h2.symm⟩
  · rintro ⟨g, hg1, hg2, hn, hx, rfl, rfl⟩
    refine ⟨g, ⟨hg1, by omega⟩, ?_⟩
    split_ifs with hc
    · simp only [Option.some.injEq, Prod.mk.injEq, true_and]
      omega
    · exact absurd (show _ ∧ _ by omega) hc

/-- The census spec: a state is listed iff it is the margin data of a
chain of that depth into the anchor, with budget in the window. -/
theorem mem_cen (plus : Bool) (a W : ℕ) (ha : Odd a) : ∀ R E ρ x,
    (E, ρ, x) ∈ cen plus a W R ↔
      E ≤ W ∧ ∃ v e, RealizedInto (sgn plus) R v e a ∧ v 0 = x ∧ wE e R = E ∧ rho R e = ρ := by
  intro R
  induction R with
  | zero =>
    intro E ρ x
    simp only [cen, List.mem_singleton, Prod.mk.injEq]
    constructor
    · rintro ⟨rfl, rfl, hx⟩
      refine ⟨Nat.zero_le _, fun _ => x, fun _ => 0, ⟨fun _ _ => hx ▸ ha, hx, fun i hi => ?_⟩,
        rfl, by simp [wE], by simp [rho]⟩
      omega
    · rintro ⟨-, v, e, h, rfl, rfl, rfl⟩
      exact ⟨by simp [wE], by simp [rho], h.2.1⟩
  | succ R ih =>
    intro E' ρ' x
    simp only [cen, List.mem_flatMap]
    constructor
    · rintro ⟨⟨E, ρ, y⟩, hs, hm⟩
      obtain ⟨hEW, v, e, h, rfl, rfl, rfl⟩ := (ih E ρ y).mp hs
      obtain ⟨g, hg1, hg2, hn, hx, rfl, rfl⟩ := (mem_extend plus R W _ _ _ _ _ _).mp hm
      have hxo : Odd x := Nat.odd_iff.mpr hx
      have hstep := (step_iff plus x (v 0) g (h.1 0 (Nat.zero_le _))).mpr hn
      refine ⟨by omega, consF x v, consF g e, h.cons hxo hstep, rfl, ?_, ?_⟩
      · rw [wE_succ']
        show g + wE e R = wE e R + g
        ring
      · rw [rho_succ']
        show 3 ^ R + 2 ^ g * rho R e = 2 ^ g * rho R e + 3 ^ R
        ring
    · rintro ⟨hEW, v, e, h, rfl, rfl, rfl⟩
      have ht := h.tail
      have hsum := wE_succ' e R
      have hg1 : 1 ≤ e 0 := h.e_pos (sgn_odd plus) (by omega)
      refine ⟨(wE (fun i => e (i + 1)) R, rho R (fun i => e (i + 1)), v 1),
        (ih _ _ _).mpr ⟨by omega, _, _, ht, rfl, rfl, rfl⟩, ?_⟩
      rw [mem_extend]
      have hstep := (step_iff plus (v 0) (v 1) (e 0) (h.1 1 (by omega))).mp (h.2.2 0 (by omega))
      refine ⟨e 0, hg1, by omega, hstep, Nat.odd_iff.mp (h.1 0 (Nat.zero_le _)), by omega,
        rho_succ' e R ▸ by ring⟩

/-! ### Reading cells off the census -/

/-- The channel values listed at budget `E`. -/
def cellRhos (l : List State) (E : ℕ) : List ℕ :=
  (l.filter fun s => s.1 == E).map fun s => s.2.1

/-- The minimum of a list (`none` on the empty list). -/
def lmin : List ℕ → Option ℕ
  | [] => none
  | x :: t => some (t.foldl min x)

/-- The cell minimum read off a census list. -/
def cq (l : List State) (E : ℕ) : Option ℕ := lmin (cellRhos l E)

theorem foldl_min_mem (t : List ℕ) : ∀ x, t.foldl min x ∈ x :: t := by
  induction t with
  | nil => intro x; simp
  | cons b t ih =>
    intro x
    rw [List.foldl_cons]
    rcases List.mem_cons.mp (ih (min x b)) with h | h
    · rw [h]
      rcases min_choice x b with hm | hm <;> rw [hm] <;> simp
    · exact List.mem_cons_of_mem _ (List.mem_cons_of_mem _ h)

theorem foldl_min_le (t : List ℕ) : ∀ x, ∀ y ∈ x :: t, t.foldl min x ≤ y := by
  induction t with
  | nil => intro x y hy; simp at hy; simp [hy]
  | cons b t ih =>
    intro x y hy
    rw [List.foldl_cons]
    rcases List.mem_cons.mp hy with rfl | hy
    · exact le_trans (ih _ _ (List.mem_cons_self ..)) (min_le_left _ _)
    · rcases List.mem_cons.mp hy with rfl | hy
      · exact le_trans (ih _ _ (List.mem_cons_self ..)) (min_le_right _ _)
      · exact ih _ _ (List.mem_cons_of_mem _ hy)

theorem lmin_some {l : List ℕ} {m : ℕ} (h : lmin l = some m) : m ∈ l ∧ ∀ y ∈ l, m ≤ y := by
  cases l with
  | nil => simp [lmin] at h
  | cons x t =>
    simp only [lmin, Option.some.injEq] at h
    subst h
    exact ⟨foldl_min_mem t x, foldl_min_le t x⟩

theorem lmin_none {l : List ℕ} (h : lmin l = none) : l = [] := by
  cases l with
  | nil => rfl
  | cons x t => simp [lmin] at h

theorem mem_cellRhos (l : List State) (E ρ : ℕ) :
    ρ ∈ cellRhos l E ↔ ∃ x, (E, ρ, x) ∈ l := by
  simp only [cellRhos, List.mem_map, List.mem_filter, beq_iff_eq]
  constructor
  · rintro ⟨⟨E', ρ', x⟩, ⟨hm, rfl⟩, rfl⟩
    exact ⟨x, hm⟩
  · rintro ⟨x, hm⟩
    exact ⟨(E, ρ, x), ⟨hm, rfl⟩, rfl⟩

/-- A census cell is exactly the listed channel values at its budget. -/
theorem mem_rhoSetInto_iff (plus : Bool) {a W R E : ℕ} (ha : Odd a) (hE : E ≤ W) (ρ : ℕ) :
    ρ ∈ rhoSetInto (sgn plus) a R E ↔ ρ ∈ cellRhos (cen plus a W R) E := by
  rw [mem_cellRhos]
  constructor
  · rintro ⟨v, e, h, hw, hr⟩
    exact ⟨v 0, (mem_cen plus a W ha R E ρ (v 0)).mpr ⟨hE, v, e, h, rfl, hw, hr⟩⟩
  · rintro ⟨x, hm⟩
    obtain ⟨-, v, e, h, -, hw, hr⟩ := (mem_cen plus a W ha R E ρ x).mp hm
    exact ⟨v, e, h, hw, hr⟩

theorem nonempty_iff_cq (plus : Bool) {a W R E : ℕ} (ha : Odd a) (hE : E ≤ W) :
    (rhoSetInto (sgn plus) a R E).Nonempty ↔ (cq (cen plus a W R) E).isSome = true := by
  constructor
  · rintro ⟨ρ, hρ⟩
    have hm := (mem_rhoSetInto_iff plus ha hE ρ).mp hρ
    cases hc : cq (cen plus a W R) E with
    | none =>
      rw [lmin_none (show lmin (cellRhos _ E) = none from hc)] at hm
      simp at hm
    | some m => rfl
  · intro h
    obtain ⟨m, hm⟩ := Option.isSome_iff_exists.mp h
    exact ⟨m, (mem_rhoSetInto_iff plus ha hE m).mpr (lmin_some hm).1⟩

theorem muInto_eq_cq (plus : Bool) {a W R E : ℕ} (ha : Odd a) (hE : E ≤ W) :
    muInto (sgn plus) a R E = (cq (cen plus a W R) E).getD 0 := by
  cases hc : cq (cen plus a W R) E with
  | none =>
    have hne : ¬ (rhoSetInto (sgn plus) a R E).Nonempty := by
      rw [nonempty_iff_cq plus ha hE, hc]; simp
    rw [Set.not_nonempty_iff_eq_empty] at hne
    simp [muInto, hne]
  | some m =>
    obtain ⟨hm, hle⟩ := lmin_some hc
    have hleast : IsLeast (rhoSetInto (sgn plus) a R E) m :=
      ⟨(mem_rhoSetInto_iff plus ha hE m).mpr hm,
        fun y hy => hle y ((mem_rhoSetInto_iff plus ha hE y).mp hy)⟩
    simp [muInto, hleast.csInf_eq]

/-- INTO-1 cells are L212's census cells. -/
theorem rhoSet_eq (c : ℤ) (R E : ℕ) : L212.rhoSet c R E = rhoSetInto c 1 R E := rfl

theorem mu_eq (c : ℤ) (R E : ℕ) : L212.mu c R E = muInto c 1 R E := rfl

/-! ### The ladder read off the census -/

/-- The rung price as a number: `s = 2` at `c = +1`, `s = 1` at `c = -1`. -/
def sP (plus : Bool) : ℕ := if plus then 2 else 1

theorem rungPrice_sgn (plus : Bool) : rungPrice (sgn plus) = sP plus := by
  cases plus
  · norm_num [rungPrice, sgn, sP, padicValInt]
  · have h4 : padicValNat 2 4 = 2 := by simpa using padicValNat.prime_pow (p := 2) 2
    simpa [rungPrice, sgn, sP, padicValInt] using h4

/-- The self-loop rung: `3 * 1 + c = 2^s`. -/
theorem two_pow_sP (plus : Bool) : (2 : ℤ) ^ sP plus = 3 + sgn plus := by
  cases plus <;> norm_num [sP, sgn]

/-- The self-loop letter is forced: `2^g = 3 + c` gives `g = s`. -/
theorem eq_sP_of_two_pow (plus : Bool) {g : ℕ} (h : (2 : ℤ) ^ g = 3 + sgn plus) : g = sP plus := by
  rw [← two_pow_sP plus] at h
  have h' : (2 : ℕ) ^ g = 2 ^ sP plus := by exact_mod_cast h
  exact Nat.pow_right_injective (le_refl 2) h'

/-- The computed cell minimum (junk 0 on an empty cell, as `sInf ∅`). -/
def cMu (l : List State) (E : ℕ) : ℕ := (cq l E).getD 0

/-- The computed ladder-definedness at `(r + 1, E)` from the depth-r list. -/
def cDef (plus : Bool) (lr : List State) (E : ℕ) : Bool :=
  decide (sP plus ≤ E) && (cq lr (E - sP plus)).isSome

/-- The computed ladder value at `(r + 1, E)` from the depth-r list. -/
def cLad (plus : Bool) (lr : List State) (E : ℕ) : ℕ :=
  3 * cMu lr (E - sP plus) + 2 ^ (E - sP plus)

theorem mu_eq_cMu (plus : Bool) (R E : ℕ) (hE : E ≤ 30) :
    L212.mu (sgn plus) R E = cMu (cen plus 1 30 R) E := by
  rw [mu_eq, muInto_eq_cq plus odd_one hE]
  rfl

theorem ladderDefined_iff (plus : Bool) (r E : ℕ) (hE : E ≤ 30) :
    LadderDefined (sgn plus) (r + 1) E ↔ cDef plus (cen plus 1 30 r) E = true := by
  simp only [LadderDefined, cDef, rungPrice_sgn, Nat.add_sub_cancel, rhoSet_eq,
    Bool.and_eq_true, decide_eq_true_eq]
  constructor
  · rintro ⟨h1, h2⟩
    exact ⟨h1, (nonempty_iff_cq plus odd_one (by omega)).mp h2⟩
  · rintro ⟨h1, h2⟩
    exact ⟨h1, (nonempty_iff_cq plus odd_one (by omega)).mpr h2⟩

theorem ladderValue_eq (plus : Bool) (r E : ℕ) (hE : E ≤ 30) :
    ladderValue (sgn plus) (r + 1) E = cLad plus (cen plus 1 30 r) E := by
  simp only [ladderValue, cLad, rungPrice_sgn, Nat.add_sub_cancel]
  rw [mu_eq_cMu plus r _ (by omega)]

/-! ### Section 4-5 checkers: first failure and the threshold IFF -/

/-- `N` is the first pair-r failure, and on the window `E ≤ 30`
equality holds at a defined cell iff `E < N`. -/
def chkPair (plus : Bool) (lr lr1 : List State) (N : ℕ) : Bool :=
  decide (N ≤ 30) && cDef plus lr N && !(cMu lr1 N == cLad plus lr N) &&
    (List.range 31).all fun E =>
      !cDef plus lr E || ((cMu lr1 E == cLad plus lr E) == decide (E < N))

theorem pair_sound (plus : Bool) (r N : ℕ)
    (h : chkPair plus (cen plus 1 30 r) (cen plus 1 30 (r + 1)) N = true) :
    IsLeast (failSet (sgn plus) r) N ∧
      ∀ E ≤ 30, LadderDefined (sgn plus) (r + 1) E →
        (L212.mu (sgn plus) (r + 1) E = ladderValue (sgn plus) (r + 1) E ↔ E < N) := by
  simp only [chkPair, Bool.and_eq_true, decide_eq_true_eq, Bool.not_eq_true',
    beq_eq_false_iff_ne, List.all_eq_true, List.mem_range] at h
  obtain ⟨⟨⟨hN, hdef⟩, hne⟩, hall⟩ := h
  have key : ∀ E ≤ 30, LadderDefined (sgn plus) (r + 1) E →
      (L212.mu (sgn plus) (r + 1) E = ladderValue (sgn plus) (r + 1) E ↔ E < N) := by
    intro E hE hd
    have hE' := hall E (by omega)
    rw [(ladderDefined_iff plus r E hE).mp hd] at hE'
    rw [mu_eq_cMu plus _ E hE, ladderValue_eq plus r E hE]
    have h2 : (cMu (cen plus 1 30 (r + 1)) E == cLad plus (cen plus 1 30 r) E) =
        decide (E < N) := by simpa using hE'
    rw [Bool.eq_iff_iff, beq_iff_eq, decide_eq_true_eq] at h2
    exact h2
  refine ⟨⟨⟨(ladderDefined_iff plus r N hN).mpr hdef, ?_⟩, ?_⟩, key⟩
  · rw [mu_eq_cMu plus _ N hN, ladderValue_eq plus r N hN]
    exact hne
  · rintro E ⟨hd, hne'⟩
    by_contra hlt
    exact hne' ((key E (by omega) hd).mpr (not_le.mp hlt))

/-! ### Entry letters up to 19 -/

/-- The non-leaf anchor preimages with entry letter `e ≤ 19`. -/
def entryList (plus : Bool) : List (ℕ × ℕ) :=
  if plus then [(5, 4), (85, 8), (341, 10), (5461, 14), (21845, 16)]
  else [(11, 5), (43, 7), (683, 11), (2731, 13), (43691, 17), (174763, 19)]

theorem entry_mem (plus : Bool) {u g : ℕ} (h : NonLeafPreimage (sgn plus) u g) (hg : g ≤ 19) :
    (u, g) ∈ entryList plus := by
  obtain ⟨hodd, h1, h3, hp⟩ := h
  rw [Nat.odd_iff] at hodd
  have h3' : u % 3 ≠ 0 := fun h0 => h3 (Nat.dvd_of_mod_eq_zero h0)
  cases plus <;> simp only [sgn, entryList, Bool.false_eq_true, ite_false, ite_true] at hp ⊢ <;>
    interval_cases g <;> norm_num at hp ⊢ <;> omega

theorem entry_nonLeaf (plus : Bool) : ∀ p ∈ entryList plus, NonLeafPreimage (sgn plus) p.1 p.2 := by
  intro p hp
  cases plus <;> simp only [entryList, Bool.false_eq_true, ite_false, ite_true, List.mem_cons,
    List.not_mem_nil, or_false] at hp <;>
    rcases hp with rfl | rfl | rfl | rfl | rfl | rfl <;>
    exact ⟨by decide, by decide, by decide, by norm_num [sgn]⟩

/-! ### Section 4 checkers: landings, branches, spines -/

/-- `N` is the least defined beater landing of pair `r`, witnessed by
`(u, g)`. -/
def chkLand (plus : Bool) (r : ℕ) (lr : List State) (N u g : ℕ) : Bool :=
  decide (N ≤ 19) && decide (g ≤ N) && cDef plus lr N && (cq (cen plus u 19 r) (N - g)).isSome &&
    (entryList plus).all fun p => (List.range N).all fun E =>
      !cDef plus lr E || decide (E < p.2) || (cq (cen plus p.1 19 r) (E - p.2)).isNone

theorem land_sound (plus : Bool) (r N u g : ℕ) (hu : NonLeafPreimage (sgn plus) u g)
    (h : chkLand plus r (cen plus 1 30 r) N u g = true) :
    IsLeast (landingSet (sgn plus) r) N := by
  simp only [chkLand, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true,
    List.mem_range] at h
  obtain ⟨⟨⟨⟨hN, hg⟩, hdef⟩, hcell⟩, hall⟩ := h
  refine ⟨⟨(ladderDefined_iff plus r N (by omega)).mpr hdef, u, g, hu, hg,
    (nonempty_iff_cq plus hu.1 (W := 19) (by omega)).mpr hcell⟩, ?_⟩
  rintro E ⟨hd, u', g', hu', hg', hne⟩
  by_contra hlt
  have hlt' : E < N := not_le.mp hlt
  have hE := hall (u', g') (entry_mem plus hu' (by omega)) E hlt'
  rw [(ladderDefined_iff plus r E (by omega)).mp hd] at hE
  have hne' := (nonempty_iff_cq plus hu'.1 (W := 19) (R := r) (E := E - g') (by omega)).mp hne
  simp only [Bool.not_true, Bool.false_or, Bool.or_eq_true, decide_eq_true_eq] at hE
  rcases hE with h1 | h1
  · omega
  · rw [Option.isNone_iff_eq_none] at h1
    rw [h1] at hne'
    simp at hne'

/-- The beater `(u, g)` is present at the frontier cell `(r + 1, N)`,
attains the census minimum there, and strictly undercuts the ladder. -/
def chkBranch (plus : Bool) (r : ℕ) (lr lr1 : List State) (N u g : ℕ) : Bool :=
  decide (g ≤ N) && decide (N ≤ 19) && (cq (cen plus u 19 r) (N - g)).isSome &&
    (3 * cMu (cen plus u 19 r) (N - g) + 2 ^ (N - g) == cMu lr1 N) &&
    decide (3 * cMu (cen plus u 19 r) (N - g) + 2 ^ (N - g) < cLad plus lr N)

theorem branch_sound (plus : Bool) (r N u g : ℕ) (hu : Odd u)
    (h : chkBranch plus r (cen plus 1 30 r) (cen plus 1 30 (r + 1)) N u g = true) :
    g ≤ N ∧ (rhoSetInto (sgn plus) u r (N - g)).Nonempty ∧
      branchValue (sgn plus) u g r N = L212.mu (sgn plus) (r + 1) N ∧
      branchValue (sgn plus) u g r N < ladderValue (sgn plus) (r + 1) N := by
  simp only [chkBranch, Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq] at h
  obtain ⟨⟨⟨⟨hg, hN⟩, hcell⟩, heq⟩, hlt⟩ := h
  have hb : branchValue (sgn plus) u g r N =
      3 * cMu (cen plus u 19 r) (N - g) + 2 ^ (N - g) := by
    rw [branchValue, muInto_eq_cq plus hu (W := 19) (by omega)]
    rfl
  refine ⟨hg, (nonempty_iff_cq plus hu (W := 19) (by omega)).mpr hcell, ?_, ?_⟩
  · rw [hb, heq, mu_eq_cMu plus _ N (by omega)]
  · rw [hb, ladderValue_eq plus r N (by omega)]
    exact hlt

/-- `B` is the cheapest budget of a depth-r chain into `u`. -/
def chkB (plus : Bool) (u r B : ℕ) : Bool :=
  decide (B ≤ 19) && (cq (cen plus u 19 r) B).isSome &&
    (List.range B).all fun E => (cq (cen plus u 19 r) E).isNone

theorem spineB_sound (plus : Bool) (u r B : ℕ) (hu : Odd u) (h : chkB plus u r B = true) :
    spineB (sgn plus) u r = B ∧ (rhoSetInto (sgn plus) u r B).Nonempty := by
  simp only [chkB, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true,
    List.mem_range] at h
  obtain ⟨⟨hB, hcell⟩, hall⟩ := h
  have hne := (nonempty_iff_cq plus hu (W := 19) (R := r) hB).mpr hcell
  refine ⟨IsLeast.csInf_eq ⟨hne, fun E hE => ?_⟩, hne⟩
  by_contra hlt
  have h1 := hall E (not_le.mp hlt)
  have h2 := (nonempty_iff_cq plus hu (W := 19) (R := r) (E := E) (by omega)).mp hE
  rw [Option.isNone_iff_eq_none] at h1
  rw [h1] at h2
  simp at h2

/-- `V` is the unrestricted beater-entry min `min_u [e_u + B_u(r)]`,
witnessed by `(u, g)`. -/
def chkRaw (plus : Bool) (r V u g : ℕ) : Bool :=
  decide (V ≤ 19) && decide (g ≤ V) && chkB plus u r (V - g) &&
    (entryList plus).all fun p => decide (V ≤ p.2) ||
      (List.range (V - p.2)).all fun E => (cq (cen plus p.1 19 r) E).isNone

theorem raw_sound (plus : Bool) (r V u g : ℕ) (hu : NonLeafPreimage (sgn plus) u g)
    (h : chkRaw plus r V u g = true) : rawSpine (sgn plus) r = V := by
  simp only [chkRaw, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true,
    List.mem_range, Bool.or_eq_true] at h
  obtain ⟨⟨⟨hV, hg⟩, hB⟩, hall⟩ := h
  obtain ⟨hsp, hne⟩ := spineB_sound plus u r (V - g) hu.1 hB
  refine IsLeast.csInf_eq ⟨⟨u, g, hu, ⟨V - g, hne⟩, by omega⟩, ?_⟩
  rintro n ⟨u', g', hu', ⟨E, hE⟩, rfl⟩
  by_cases hVg : V ≤ g'
  · omega
  rcases hall (u', g') (entry_mem plus hu' (by omega)) with h1 | h1
  · exact absurd h1 hVg
  · have hmem : spineB (sgn plus) u' r ∈ {E | (rhoSetInto (sgn plus) u' r E).Nonempty} :=
      Nat.sInf_mem ⟨E, hE⟩
    by_contra hlt
    have hlt' : spineB (sgn plus) u' r < V - g' := by omega
    have h2 := h1 _ hlt'
    have h3 := (nonempty_iff_cq plus hu'.1 (W := 19) (R := r) (by omega)).mp hmem
    rw [Option.isNone_iff_eq_none] at h2
    rw [h2] at h3
    simp at h3

/-! ### Sections 2-3: the anchor-adjacent split and the no-holes direction -/

/-- The anchor-adjacent value of a chain of depth >= 2 is not a
multiple of 3: it has an odd preimage, and `3 ∣ 2^k u - 3 v = c` is
impossible at `c = ±1`. -/
theorem not_three_dvd_of_step (plus : Bool) {x y k : ℕ}
    (h : 3 * (x : ℤ) + sgn plus = 2 ^ k * (y : ℤ)) : ¬ 3 ∣ y := by
  rintro ⟨t, rfl⟩
  have h' : sgn plus = 3 * (2 ^ k * t - x) := by push_cast at h; linear_combination h
  cases plus <;> simp only [sgn, Bool.false_eq_true, ite_false, ite_true] at h' <;> omega

/-- Truncating a chain at the anchor end leaves a chain into the
penultimate value. -/
theorem RealizedInto.init {c : ℤ} {r : ℕ} {v e : ℕ → ℕ} {a : ℕ}
    (h : RealizedInto c (r + 1) v e a) : RealizedInto c r v e (v r) :=
  ⟨fun i hi => h.1 i (by omega), rfl, fun i hi => h.2.2 i (by omega)⟩

/-- With no beater landing at a ladder-defined cell `(r + 1, E)`, the
cell is the image of the prefix cell under the self-loop rung
`rho ↦ 3 rho + 2^(E - s)`. -/
theorem rhoSet_succ_eq_image (plus : Bool) {r E : ℕ} (hr : 1 ≤ r) (hs : sP plus ≤ E)
    (hno : ¬ ∃ u g, NonLeafPreimage (sgn plus) u g ∧ g ≤ E ∧
      (rhoSetInto (sgn plus) u r (E - g)).Nonempty) :
    L212.rhoSet (sgn plus) (r + 1) E =
      (fun ρ => 3 * ρ + 2 ^ (E - sP plus)) '' L212.rhoSet (sgn plus) r (E - sP plus) := by
  ext ρ
  constructor
  · rintro ⟨v, e, h, hw, rfl⟩
    have hstep := h.2.2 r (by omega)
    rw [h.2.1, Nat.cast_one, mul_one] at hstep
    have hsum := wE_succ e r
    by_cases hu : v r = 1
    · have hg : e r = sP plus := by
        apply eq_sP_of_two_pow plus
        rw [← hstep, hu]
        ring
      refine ⟨rho r e, ⟨v, e, ⟨fun i hi => h.1 i (by omega), hu, fun i hi => h.2.2 i (by omega)⟩,
        by omega, rfl⟩, ?_⟩
      show 3 * rho r e + 2 ^ (E - sP plus) = rho (r + 1) e
      rw [rho_succ_end]
      congr 2
      omega
    · exfalso
      refine hno ⟨v r, e r, ⟨h.1 r (by omega), hu, ?_, hstep.symm⟩, by omega,
        ⟨rho r e, v, e, RealizedInto.init (a := 1) h, by omega, rfl⟩⟩
      obtain ⟨k, rfl⟩ : ∃ k, r = k + 1 := ⟨r - 1, by omega⟩
      exact not_three_dvd_of_step plus (h.2.2 k (by omega))
  · rintro ⟨ρ', ⟨v, e, h, hw, rfl⟩, rfl⟩
    refine ⟨fun i => if i = r + 1 then 1 else v i, fun i => if i = r then sP plus else e i,
      ⟨fun i hi => ?_, by simp, fun i hi => ?_⟩, ?_, ?_⟩
    · by_cases h1 : i = r + 1
      · simp [h1]
      · simp only [h1, ite_false]
        exact h.1 i (by omega)
    · by_cases h1 : i = r
      · subst h1
        simp only [ite_true, show i ≠ i + 1 by omega, ite_false, h.2.1, Nat.cast_one]
        rw [two_pow_sP plus]
        ring
      · simp only [h1, ite_false, show i ≠ r + 1 by omega, show i + 1 ≠ r + 1 by omega]
        exact h.2.2 i (by omega)
    · have hw' : wE (fun i => if i = r then sP plus else e i) r = wE e r :=
        Finset.sum_congr rfl fun k hk => by
          simp [show k ≠ r by have := Finset.mem_range.mp hk; omega]
      rw [wE_succ, hw', hw]
      simp only [ite_true]
      omega
    · have hw' : ∀ i ≤ r, wE (fun i => if i = r then sP plus else e i) i = wE e i :=
        fun i hi => Finset.sum_congr rfl fun k hk => by
          simp [show k ≠ r by have := Finset.mem_range.mp hk; omega]
      have hrho : rho r (fun i => if i = r then sP plus else e i) = rho r e :=
        Finset.sum_congr rfl fun i hi => by
          rw [hw' i (by have := Finset.mem_range.mp hi; omega)]
      rw [rho_succ_end, hrho, hw' r le_rfl, hw]

/-- The general no-holes direction: at every pair `r ≥ 1`, a
ladder-defined cell with no beater landing has census equal to the
ladder, so every failure cell is a beater landing. -/
theorem residual_lower_bound : residualLowerBound := by
  intro c hc r hr E ⟨hd, hne⟩
  refine ⟨hd, ?_⟩
  by_contra hno
  obtain ⟨plus, rfl⟩ := exists_sgn hc
  apply hne
  obtain ⟨hs, hpre⟩ := hd
  rw [rungPrice_sgn] at hs hpre
  rw [Nat.add_sub_cancel] at hpre
  have himg := rhoSet_succ_eq_image plus hr hs hno
  set S := L212.rhoSet (sgn plus) r (E - sP plus)
  have hm : L212.mu (sgn plus) r (E - sP plus) ∈ S := Nat.sInf_mem hpre
  have hleast : IsLeast ((fun ρ => 3 * ρ + 2 ^ (E - sP plus)) '' S)
      (3 * L212.mu (sgn plus) r (E - sP plus) + 2 ^ (E - sP plus)) := by
    refine ⟨⟨_, hm, rfl⟩, ?_⟩
    rintro y ⟨x, hx, rfl⟩
    have := Nat.sInf_le hx
    show 3 * sInf S + 2 ^ (E - sP plus) ≤ 3 * x + 2 ^ (E - sP plus)
    omega
  show sInf (L212.rhoSet (sgn plus) (r + 1) E) = ladderValue (sgn plus) (r + 1) E
  rw [himg, hleast.csInf_eq, ladderValue, rungPrice_sgn, Nat.add_sub_cancel]

/-! ### Section 7: the monotone floor -/

theorem monotone_floor : monotoneFloor := by
  rintro c hc u g - r - ⟨E, hE⟩
  have hodd : Odd c := by rcases hc with rfl | rfl <;> decide
  have hmem : spineB c u (r + 1) ∈ {E | (rhoSetInto c u (r + 1) E).Nonempty} :=
    Nat.sInf_mem ⟨E, hE⟩
  obtain ⟨ρ, v, e, h, hw, -⟩ := hmem
  have hg1 : 1 ≤ e 0 := h.e_pos hodd (by omega)
  have hsum := wE_succ' e r
  have hle : spineB c u r ≤ wE (fun i => e (i + 1)) r :=
    Nat.sInf_le ⟨_, _, _, h.tail, rfl, rfl⟩
  omega

/-! ### The definedness-parity effect -/

theorem two_pow_mod_three (n : ℕ) : 2 ^ n % 3 = if n % 2 = 0 then 1 else 2 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [pow_succ, Nat.mul_mod, ih]
    split_ifs <;> omega

theorem parity_effect : parityEffect := by
  rintro c hc E ⟨hs, ρ, v, e, h, hw, -⟩
  obtain ⟨plus, rfl⟩ := exists_sgn hc
  rw [rungPrice_sgn] at hs hw
  have hstep := h.2.2 0 (by omega)
  rw [h.2.1, Nat.cast_one, mul_one] at hstep
  have he : e 0 = E - sP plus := by simpa [wE] using hw
  have hmod := two_pow_mod_three (e 0)
  rw [slack, rungPrice_sgn, Int.even_iff]
  cases plus
  · simp only [sgn, sP, Bool.false_eq_true, ite_false] at hstep he hs ⊢
    have h' : 3 * v 0 = 2 ^ e 0 + 1 := by
      have : ((3 * v 0 : ℕ) : ℤ) = ((2 ^ e 0 + 1 : ℕ) : ℤ) := by push_cast; linarith
      exact_mod_cast this
    generalize 2 ^ e 0 = P at h' hmod
    split_ifs at hmod <;> omega
  · simp only [sgn, sP, ite_true] at hstep he hs ⊢
    have h' : 3 * v 0 + 1 = 2 ^ e 0 := by exact_mod_cast hstep
    generalize 2 ^ e 0 = P at h' hmod
    split_ifs at hmod <;> omega

/-! ### The executed tables and their kernel certificates (all 14 pairs) -/

/-- The executed frontier `E_fail(r)`, r = 1..7. -/
def efT (plus : Bool) : List ℕ :=
  if plus then [10, 9, 10, 11, 13, 16, 18] else [8, 10, 12, 14, 16, 18, 19]

/-- The frontier achievers with their entry letters, r = 1..7. -/
def achT (plus : Bool) : List (ℕ × ℕ) :=
  if plus then [(85, 8), (5, 4), (5, 4), (5, 4), (5, 4), (5, 4), (5, 4)]
  else [(43, 7), (43, 7), (11, 5), (43, 7), (11, 5), (11, 5), (11, 5)]

/-- The unrestricted beater-entry min, r = 1..7. -/
def rawT (plus : Bool) : List ℕ :=
  if plus then [5, 9, 10, 11, 13, 16, 18] else [7, 10, 12, 14, 16, 18, 19]

/-- Minimizers `(u, e_u)` of the unrestricted entry min, r = 1..7. -/
def rawW (plus : Bool) : List (ℕ × ℕ) :=
  if plus then [(5, 4), (5, 4), (5, 4), (5, 4), (5, 4), (5, 4), (5, 4)]
  else [(11, 5), (43, 7), (11, 5), (11, 5), (11, 5), (11, 5), (11, 5)]

theorem pairs_minus : (List.range 7).all (fun i => chkPair false (cen false 1 30 (i + 1))
    (cen false 1 30 (i + 1 + 1)) ((efT false).getD i 0)) = true := by
  decide +kernel

theorem pairs_plus : (List.range 7).all (fun i => chkPair true (cen true 1 30 (i + 1))
    (cen true 1 30 (i + 1 + 1)) ((efT true).getD i 0)) = true := by
  decide +kernel

theorem lands_minus : (List.range 7).all (fun i => chkLand false (i + 1) (cen false 1 30 (i + 1))
    ((efT false).getD i 0) ((achT false).getD i (0, 0)).1 ((achT false).getD i (0, 0)).2) = true := by
  decide +kernel

theorem lands_plus : (List.range 7).all (fun i => chkLand true (i + 1) (cen true 1 30 (i + 1))
    ((efT true).getD i 0) ((achT true).getD i (0, 0)).1 ((achT true).getD i (0, 0)).2) = true := by
  decide +kernel

theorem branches_minus : (List.range 7).all (fun i => chkBranch false (i + 1)
    (cen false 1 30 (i + 1)) (cen false 1 30 (i + 1 + 1)) ((efT false).getD i 0)
    ((achT false).getD i (0, 0)).1 ((achT false).getD i (0, 0)).2) = true := by
  decide +kernel

theorem branches_plus : (List.range 7).all (fun i => chkBranch true (i + 1)
    (cen true 1 30 (i + 1)) (cen true 1 30 (i + 1 + 1)) ((efT true).getD i 0)
    ((achT true).getD i (0, 0)).1 ((achT true).getD i (0, 0)).2) = true := by
  decide +kernel

theorem raws_minus : (List.range 7).all (fun i => chkRaw false (i + 1) ((rawT false).getD i 0)
    ((rawW false).getD i (0, 0)).1 ((rawW false).getD i (0, 0)).2) = true := by
  decide +kernel

theorem raws_plus : (List.range 7).all (fun i => chkRaw true (i + 1) ((rawT true).getD i 0)
    ((rawW true).getD i (0, 0)).1 ((rawW true).getD i (0, 0)).2) = true := by
  decide +kernel

/-! ### Section 4-5 facts at every (sign, r) pair -/

theorem achT_mem (plus : Bool) : ∀ i < 7, (achT plus).getD i (0, 0) ∈ entryList plus := by
  cases plus <;> decide

theorem rawW_mem (plus : Bool) : ∀ i < 7, (rawW plus).getD i (0, 0) ∈ entryList plus := by
  cases plus <;> decide

theorem pair_at (plus : Bool) {i : ℕ} (hi : i < 7) :
    chkPair plus (cen plus 1 30 (i + 1)) (cen plus 1 30 (i + 1 + 1)) ((efT plus).getD i 0) = true := by
  cases plus
  · exact List.all_eq_true.mp pairs_minus i (List.mem_range.mpr hi)
  · exact List.all_eq_true.mp pairs_plus i (List.mem_range.mpr hi)

theorem land_at (plus : Bool) {i : ℕ} (hi : i < 7) :
    chkLand plus (i + 1) (cen plus 1 30 (i + 1)) ((efT plus).getD i 0)
      ((achT plus).getD i (0, 0)).1 ((achT plus).getD i (0, 0)).2 = true := by
  cases plus
  · exact List.all_eq_true.mp lands_minus i (List.mem_range.mpr hi)
  · exact List.all_eq_true.mp lands_plus i (List.mem_range.mpr hi)

theorem branch_at (plus : Bool) {i : ℕ} (hi : i < 7) :
    chkBranch plus (i + 1) (cen plus 1 30 (i + 1)) (cen plus 1 30 (i + 1 + 1)) ((efT plus).getD i 0)
      ((achT plus).getD i (0, 0)).1 ((achT plus).getD i (0, 0)).2 = true := by
  cases plus
  · exact List.all_eq_true.mp branches_minus i (List.mem_range.mpr hi)
  · exact List.all_eq_true.mp branches_plus i (List.mem_range.mpr hi)

theorem raw_at (plus : Bool) {i : ℕ} (hi : i < 7) :
    chkRaw plus (i + 1) ((rawT plus).getD i 0)
      ((rawW plus).getD i (0, 0)).1 ((rawW plus).getD i (0, 0)).2 = true := by
  cases plus
  · exact List.all_eq_true.mp raws_minus i (List.mem_range.mpr hi)
  · exact List.all_eq_true.mp raws_plus i (List.mem_range.mpr hi)

theorem eFail_val (plus : Bool) {i : ℕ} (hi : i < 7) :
    eFail (sgn plus) (i + 1) = (efT plus).getD i 0 :=
  (pair_sound plus (i + 1) _ (pair_at plus hi)).1.csInf_eq

theorem landing_least (plus : Bool) {i : ℕ} (hi : i < 7) :
    IsLeast (landingSet (sgn plus) (i + 1)) (eFail (sgn plus) (i + 1)) := by
  rw [eFail_val plus hi]
  exact land_sound plus (i + 1) _ _ _ (entry_nonLeaf plus _ (achT_mem plus i hi)) (land_at plus hi)

theorem sigmaFail_val (plus : Bool) {i : ℕ} (hi : i < 7) :
    sigmaFail (sgn plus) (i + 1) = ((efT plus).getD i 0 : ℤ) - sP plus * (i + 1 + 1) := by
  rw [sigmaFail, slack, eFail_val plus hi, rungPrice_sgn]
  push_cast
  ring

theorem rawSpine_val (plus : Bool) {i : ℕ} (hi : i < 7) :
    rawSpine (sgn plus) (i + 1) = (rawT plus).getD i 0 :=
  raw_sound plus (i + 1) _ _ _ (entry_nonLeaf plus _ (rawW_mem plus i hi)) (raw_at plus hi)

theorem frontier_law : frontierLaw := by
  intro c hc r h1 h7
  obtain ⟨plus, rfl⟩ := exists_sgn hc
  obtain ⟨i, rfl⟩ : ∃ i, r = i + 1 := ⟨r - 1, by omega⟩
  have hi : i < 7 := by omega
  have hpair := pair_sound plus (i + 1) _ (pair_at plus hi)
  have hland := landing_least plus hi
  have hval := eFail_val plus hi
  obtain ⟨hg, hne, heq, hlt⟩ := branch_sound plus (i + 1) _ _ _
    (entry_nonLeaf plus _ (achT_mem plus i hi)).1 (branch_at plus hi)
  refine ⟨hval ▸ hpair.1, hland, ⟨_, _, entry_nonLeaf plus _ (achT_mem plus i hi), ?_⟩, ?_⟩
  · rw [hval]
    exact ⟨hg, hne, heq, hlt⟩
  · rw [hland.csInf_eq, sigmaFail, slack]

theorem threshold_iff : thresholdIff := by
  intro c hc r h1 h7 E hE hd
  obtain ⟨plus, rfl⟩ := exists_sgn hc
  obtain ⟨i, rfl⟩ : ∃ i, r = i + 1 := ⟨r - 1, by omega⟩
  have hi : i < 7 := by omega
  rw [(pair_sound plus (i + 1) _ (pair_at plus hi)).2 E hE hd, sigmaFail, slack, slack,
    eFail_val plus hi]
  constructor <;> intro h <;> omega

theorem window_headroom : windowHeadroom := by
  intro c hc r h1 h7
  obtain ⟨plus, rfl⟩ := exists_sgn hc
  obtain ⟨i, rfl⟩ : ∃ i, r = i + 1 := ⟨r - 1, by omega⟩
  have hi : i < 7 := by omega
  rw [eFail_val plus hi]
  have hb : ∀ i < 7, (efT plus).getD i 0 ≤ 19 := by cases plus <;> decide
  exact hb i hi

theorem executed_frontier : executedFrontier := by
  have hB : spineB 1 5 1 = 1 := (spineB_sound true 5 1 1 (by decide) (by decide +kernel)).1
  refine ⟨?_, ?_, rawSpine_val true (i := 0) (by omega), entry_nonLeaf true (5, 4) (by decide),
    hB, ?_, entry_nonLeaf true (85, 8) (by decide), ?_, ?_⟩
  · have hm : ∀ i < 7, eFail (-1) (i + 1) = (efT false).getD i 0 :=
      fun i hi => eFail_val false hi
    rw [List.map_congr_left (fun i hi => hm i (List.mem_range.mp hi))]
    rfl
  · have hp : ∀ i < 7, eFail 1 (i + 1) = (efT true).getD i 0 :=
      fun i hi => eFail_val true hi
    rw [List.map_congr_left (fun i hi => hp i (List.mem_range.mp hi))]
    rfl
  · rw [hB]
    show ¬ LadderDefined (sgn true) (1 + 1) (4 + 1)
    rw [ladderDefined_iff true 1 (4 + 1) (by omega)]
    decide +kernel
  · exact (nonempty_iff_cq true (W := 19) (by decide) (by omega)).mpr (by decide +kernel)
  · exact (ladderDefined_iff true 1 10 (by omega)).mpr (by decide +kernel)

theorem double_refutation : doubleRefutation := by
  have hm : ∀ i < 7, sigmaFail (-1) (i + 1) = ((efT false).getD i 0 : ℤ) - 1 * (i + 1 + 1) :=
    fun i hi => sigmaFail_val false hi
  have hp : ∀ i < 7, sigmaFail 1 (i + 1) = ((efT true).getD i 0 : ℤ) - 2 * (i + 1 + 1) :=
    fun i hi => sigmaFail_val true hi
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · rw [List.map_congr_left (fun i hi => hm i (List.mem_range.mp hi))]
    decide
  · rw [List.map_congr_left (fun i hi => hp i (List.mem_range.mp hi))]
    decide
  · intro r h1 h5
    obtain ⟨i, rfl⟩ : ∃ i, r = i + 1 := ⟨r - 1, by omega⟩
    rw [hm i (by omega)]
    have hi : i ≤ 4 := by omega
    interval_cases i <;> norm_num [efT]
  · rw [hm 6 (by omega)]
    norm_num [efT]
  · intro r h1 h4
    obtain ⟨i, rfl⟩ : ∃ i, r = i + 1 := ⟨r - 1, by omega⟩
    rw [hp i (by omega), hp (i + 1) (by omega)]
    have hi : i ≤ 3 := by omega
    interval_cases i <;> norm_num [efT]
  · rw [hp 4 (by omega), hp 5 (by omega)]
    norm_num [efT]

theorem sign_face : signFace := by
  have hrm : ∀ i < 7, rawSpine (-1) (i + 1) = (rawT false).getD i 0 :=
    fun i hi => rawSpine_val false hi
  have hrp : ∀ i < 7, rawSpine 1 (i + 1) = (rawT true).getD i 0 :=
    fun i hi => rawSpine_val true hi
  refine ⟨rungPrice_sgn false, rungPrice_sgn true, ?_, ?_, ?_, ?_, ?_⟩
  · intro c hc r h1 h6
    obtain ⟨plus, rfl⟩ := exists_sgn hc
    obtain ⟨i, rfl⟩ : ∃ i, r = i + 1 := ⟨r - 1, by omega⟩
    rw [(landing_least plus (i := i + 1) (by omega)).csInf_eq,
      (landing_least plus (i := i) (by omega)).csInf_eq, sigmaFail, sigmaFail, slack, slack]
    push_cast
    ring
  · rw [List.map_congr_left (fun i hi => hrm i (List.mem_range.mp hi))]
    rfl
  · rw [List.map_congr_left (fun i hi => hrp i (List.mem_range.mp hi))]
    rfl
  · rw [List.map_congr_left (g := fun i => (rawT false).getD (i + 1) 0 - (rawT false).getD i 0)
      (fun i hi => by
        have := List.mem_range.mp hi
        rw [hrm (i + 1) (by omega), hrm i (by omega)])]
    rfl
  · rw [List.map_congr_left (g := fun i => (rawT true).getD (i + 1) 0 - (rawT true).getD i 0)
      (fun i hi => by
        have := List.mem_range.mp hi
        rw [hrp (i + 1) (by omega), hrp i (by omega)])]
    rfl

theorem frontier_achievers : frontierAchievers := by
  have key : ∀ plus : Bool, ∀ i < 7,
      Achiever (sgn plus) (i + 1) ((achT plus).getD i (0, 0)).1 := by
    intro plus i hi
    obtain ⟨hg, hne, heq, -⟩ := branch_sound plus (i + 1) _ _ _
      (entry_nonLeaf plus _ (achT_mem plus i hi)).1 (branch_at plus hi)
    refine ⟨_, entry_nonLeaf plus _ (achT_mem plus i hi), ?_⟩
    rw [eFail_val plus hi]
    exact ⟨hg, hne, heq⟩
  have hm : ∀ i < 7, [43, 43, 11, 43, 11, 11, 11].getD i 0 = ((achT false).getD i (0, 0)).1 := by
    decide
  have hp : ∀ i < 7, [85, 5, 5, 5, 5, 5, 5].getD i 0 = ((achT true).getD i (0, 0)).1 := by
    decide
  exact ⟨fun i hi => hm i hi ▸ key false i hi, fun i hi => hp i hi ▸ key true i hi⟩

theorem entry_tie : entryTie := by
  have hb43 : branchValue (-1) 43 7 4 14 = 383 := by
    show 3 * muInto (sgn false) 43 4 (14 - 7) + 2 ^ (14 - 7) = 383
    rw [muInto_eq_cq false (W := 19) (by decide) (by omega)]
    decide +kernel
  have hb11 : branchValue (-1) 11 5 4 14 = 869 := by
    show 3 * muInto (sgn false) 11 4 (14 - 5) + 2 ^ (14 - 5) = 869
    rw [muInto_eq_cq false (W := 19) (by decide) (by omega)]
    decide +kernel
  refine ⟨entry_nonLeaf false (11, 5) (by decide),
    (spineB_sound false 11 4 9 (by decide) (by decide +kernel)).1,
    entry_nonLeaf false (43, 7) (by decide),
    (spineB_sound false 43 4 7 (by decide) (by decide +kernel)).1,
    rfl, rfl, eFail_val false (i := 3) (by omega), rawSpine_val false (i := 3) (by omega),
    hb43, hb11, by norm_num, ?_⟩
  show L212.mu (sgn false) 5 14 = 383
  rw [mu_eq_cMu false 5 14 (by omega)]
  decide +kernel

/-- **L262 (slack-frontier law)**. -/
theorem claim : statement :=
  ⟨frontier_law, executed_frontier, parity_effect, window_headroom, threshold_iff,
    double_refutation, sign_face, frontier_achievers, entry_tie, monotone_floor,
    residual_lower_bound⟩

end Collatz.L262
