/-
Collatz/ModelsComputation/L8243_SevenHeadRefillBank/Proof.lean -- proof of
claim L8243.

Wiki claim: wiki/theory/models_computation/relational_induction/L8243_seven_head_refill_bank
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Native words: each native word is characterized by an integer affine
  equation (`Walk`, `gain`, `bias`, `native_append`, `walk_append`,
  `form`).
* Transitions: all seven length-57 transition words have exactly the
  source `B` guard and reach the next phase (`block_cert`, `block_guard`,
  `source_form`, `source_guard`, `phase_form`, `transitions`).
* Refills: four heads reach bank phases before the first refill and the
  other three after three, four and five refills; from the fifth refill
  the heads cover all seven phases and each refill permutes them
  cyclically (`loop_walk`, `entrance_cert`, `head_entry`, `march`,
  `covers`).
* Sizes: explicit power bounds give `0 < h < n` for every head
  (`size_cert`, `three_range`, `two_range`, `head_size`).
-/
import Collatz.ModelsComputation.L8243_SevenHeadRefillBank.Statement
import Mathlib.RingTheory.Coprime.Lemmas
import Mathlib.Data.Fin.VecNotation
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

open Collatz.L8243

namespace Collatz.L8243

namespace Bank8243

set_option maxRecDepth 10000
set_option maxHeartbeats 2000000

/- The graph of a guarded word is a single integral affine equation. -/

abbrev Walk (u : List Letter) (x y : ℤ) : Prop := native u x ∧ run u x = y

def multiplier : Letter → ℤ
  | .E => 1
  | .O => 3

def odds : List Letter → ℕ
  | [] => 0
  | .E :: u => odds u
  | .O :: u => odds u + 1

def gain (u : List Letter) : ℤ := 3 ^ odds u

def bias : List Letter → ℤ
  | [] => 0
  | a :: u => gain u * a.par + 2 * bias u

theorem gain_cons (a : Letter) (u : List Letter) :
    gain (a :: u) = gain u * multiplier a := by
  cases a <;> simp [gain, odds, multiplier, pow_succ]

theorem two_three : IsCoprime (2 : ℤ) 3 := ⟨-1, 1, by decide⟩

theorem letter_graph (a : Letter) (x z : ℤ) :
    x % 2 = a.par ∧ T x = z ↔ multiplier a * x + a.par = 2 * z := by
  cases a <;> simp only [multiplier, Letter.par, T, one_mul, add_zero] <;> split <;> omega

theorem graph (u : List Letter) (x y : ℤ) :
    Walk u x y ↔ gain u * x + bias u = 2 ^ u.length * y := by
  induction u generalizing x with
  | nil => simp [Walk, native, run, gain, odds, bias]
  | cons a u ih =>
    simp only [Walk, native, run, gain_cons, bias, List.length_cons, pow_succ]
    constructor
    · rintro ⟨⟨ha, hu⟩, hy⟩
      have hs := (letter_graph a x (T x)).mp ⟨ha, rfl⟩
      have ht := (ih (T x)).mp ⟨hu, hy⟩
      linear_combination gain u * hs + 2 * ht
    · intro h
      have hd : (2 : ℤ) ∣ gain u * (multiplier a * x + a.par) :=
        ⟨2 ^ u.length * y - bias u, by linear_combination h⟩
      have hc : IsCoprime (2 : ℤ) (gain u) := two_three.pow_right
      obtain ⟨z, hz⟩ := hc.dvd_of_dvd_mul_left hd
      obtain ⟨ha, hh⟩ := (letter_graph a x z).mpr hz
      have ht : Walk u (T x) y := (ih _).mpr (by
        rw [hh]
        apply mul_left_cancel₀ (by decide : (2 : ℤ) ≠ 0)
        linear_combination h - gain u * hz)
      exact ⟨⟨ha, ht.1⟩, ht.2⟩

theorem run_append (u v : List Letter) (x : ℤ) :
    run (u ++ v) x = run v (run u x) := by
  induction u generalizing x with
  | nil => rfl
  | cons a u ih => exact ih (T x)

theorem native_append (u v : List Letter) (x : ℤ) :
    native (u ++ v) x ↔ native u x ∧ native v (run u x) := by
  induction u generalizing x with
  | nil => simp [native, run]
  | cons a u ih => simp only [List.cons_append, native, run, ih, and_assoc]

theorem walk_append {u v : List Letter} {x y z : ℤ} (h : Walk u x y) (k : Walk v y z) :
    Walk (u ++ v) x z := by
  exact ⟨(native_append ..).mpr ⟨h.1, h.2 ▸ k.1⟩, by rw [run_append, h.2, k.2]⟩

def Reaches (x y : ℤ) : Prop := ∃ u, Walk u x y

theorem Reaches.trans {x y z : ℤ} (h : Reaches x y) (k : Reaches y z) : Reaches x z := by
  obtain ⟨u, hu⟩ := h
  obtain ⟨v, hv⟩ := k
  exact ⟨u ++ v, walk_append hu hv⟩

theorem shift_walk {u : List Letter} {x y : ℤ} (h : Walk u x y) (t : ℤ) :
    Walk u (2 ^ u.length * t + x) (gain u * t + y) := by
  apply (graph ..).mpr
  linear_combination (graph ..).mp h

/- States 0 through 6 form the bank. States 7 through 17 describe the three
   paths into it. State 18 is the source of the refill guard. -/

abbrev State := Fin 19

def exponent : State → ℕ := ![2,18,9,2,2,3,2, 2,2,10,3, 2,2,17, 1,1,1,15, 1]
def offset : State → ℕ := ![5,1,43277,37,7,10,17, 91,82,1,55, 61,10,1, 82,68,55,1, 17]
def next : State → State := ![1,2,3,4,5,6,0, 8,9,10,0, 12,13,2, 15,16,17,10, 18]
def form (s : State) (Y : ℤ) : ℤ := 3 ^ exponent s * Y - offset s

def base : ℤ := -16012798675095099
def baseImage : ℤ := -(3 ^ 34)
def imageAt (t : ℤ) : ℤ := baseImage + 3 ^ 36 * t

def block : State → List Letter := ![
  word "EEEOEEOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOO",
  word "EEOOEOEEOOOEOOEOOOOOOEOOEEOEOOEEOEOEEEEOEEEOEEOEOOEOEEEEE",
  word "EOEOEEOOOEOOOOOEEEEOOOOEOEEOEEEEEOOOEEEOEEOEEOOOEOOOEEEOO",
  word "EEEOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEO",
  word "EOOEEOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOO",
  word "OEEOOOEOOOEEEOOOOEOOOEEEOOOOEOOOEEEOOOOEOOOEEEOOOOEOOOEEE",
  word "EEOOOEEOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOE",
  word "EOEOOOEEEOOOOEOOOEEEOOOOEOOOEEEOOOOEOOOEEEOOOOEOOOEEEOOOO",
  word "OOEOOOOEEEOEOOEOEEEOEEEEOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOO",
  word "EEOOEEEOOEEEOOOOOEEEOEEOOEEOOEEOOEOEOOOEEEEOOOOEEOOEEEOOO",
  word "EEEEOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOE",
  word "EEEEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOO",
  word "OOEEEEEEOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOO",
  word "EOOOEOEEOOOEOOEOOOOOOEOOEEOEOOEEOEOEEEEOEEEOEEOEOOEOEEEEE",
  word "OEEOOOOOEEOOEEEOOOOEOOOEEEOOOOEOOOEEEOOOOEOOOEEEOOOOEOOOE",
  word "OOEOEEOEOEOOOOEOOOEEEOOOOEOOOEEEOOOOEOOOEEEOOOOEOOOEEEOOO",
  word "EEEOOEEEEOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOO",
  word "EOOEOEOEOOEEOOEOEEOEEEEEEEEOEOEEEEOOOEEEOEEEEOOEOOOEEEOOO",
  B]

theorem block_cert : ∀ s : State,
    (block s).length = 57 ∧
    gain (block s) * form s base + bias (block s) =
      2 ^ 57 * form (next s) baseImage ∧
    gain (block s) * 3 ^ exponent s = 3 ^ exponent (next s) * 3 ^ 36 := by
  decide +kernel

theorem block_walk (s : State) (t : ℤ) :
    Walk (block s) (form s (base + 2 ^ 57 * t)) (form (next s) (imageAt t)) := by
  obtain ⟨hl, hb, hm⟩ := block_cert s
  apply (graph ..).mpr
  rw [hl]
  unfold form at hb ⊢
  unfold imageAt
  linear_combination hb + ((2:ℤ)^57 * t) * hm

def Guard (Y : ℤ) : Prop := ∃ t : ℤ, Y = base + 2 ^ 57 * t

theorem block_guard (s : State) (Y : ℤ) : native (block s) (form s Y) ↔ Guard Y := by
  constructor
  · intro hn
    let z := run (block s) (form s Y)
    have hz := (graph (block s) (form s Y) z).mp ⟨hn, rfl⟩
    obtain ⟨hl, hb, _⟩ := block_cert s
    rw [hl] at hz
    have hd : (2 : ℤ)^57 ∣ 3 ^ (odds (block s) + exponent s) * (Y - base) := by
      refine ⟨z - form (next s) baseImage, ?_⟩
      rw [pow_add]
      unfold gain form at hz hb
      unfold form
      linear_combination hz - hb
    obtain ⟨t, ht⟩ := (two_three.pow).dvd_of_dvd_mul_left hd
    exact ⟨t, by linarith⟩
  · rintro ⟨t, rfl⟩
    exact (block_walk s t).1

theorem source_form (Y : ℤ) : form 18 Y = 3 * Y - 17 := by
  change 3 ^ 1 * Y - (17 : ℤ) = _
  rw [pow_one]

theorem source_guard (Y : ℤ) : native B (3 * Y - 17) ↔ Guard Y := by
  rw [← source_form]
  exact block_guard 18 Y

theorem image_eq (t : ℤ) : ((imageAt t : ℤ) : ℚ) = f ((base + 2 ^ 57 * t : ℤ) : ℚ) := by
  unfold imageAt baseImage f base
  push_cast
  ring

theorem refill {Y : ℤ} (hn : native B (3 * Y - 17)) :
    ∃ Z : ℤ, (Z : ℚ) = f Y ∧ Walk B (3 * Y - 17) (3 * Z - 17) ∧
      ∀ s, Walk (block s) (form s Y) (form (next s) Z) := by
  obtain ⟨t, rfl⟩ := (source_guard Y).mp hn
  refine ⟨imageAt t, image_eq t, ?_, fun s => block_walk s t⟩
  simpa only [show block 18 = B by rfl, show next 18 = 18 by decide, source_form]
    using block_walk 18 t

def phase (i : Fin 7) : State := ⟨i.val, by have := i.isLt; omega⟩

theorem phase_data : ∀ i : Fin 7, exponent (phase i) = e i ∧ offset (phase i) = p i ∧
    next (phase i) = phase (i + 1) := by decide +kernel

theorem phase_form (i : Fin 7) (Y : ℤ) : form (phase i) Y = H i Y := by
  simp only [form, H, (phase_data i).1, (phase_data i).2.1]

theorem cast_phase (i : Fin 7) (Y : ℤ) : ((form (phase i) Y : ℤ) : ℚ) = H i (Y : ℚ) := by
  rw [phase_form]
  simp [H]

theorem transitions :
    ∃ R : Fin 7 → List Letter, (∀ i, (R i).length = 57) ∧
      ∀ (i : Fin 7) (Y : ℤ),
        (native (R i) (H i Y) ↔ native B (3 * Y - 17)) ∧
        (native B (3 * Y - 17) →
          ((run B (3 * Y - 17) : ℤ) : ℚ) = 3 * f Y - 17 ∧
          ((run (R i) (H i Y) : ℤ) : ℚ) = H (i + 1) (f Y)) := by
  refine ⟨fun i => block (phase i), fun i => (block_cert _).1, ?_⟩
  intro i Y
  rw [← phase_form]
  refine ⟨(block_guard ..).trans (source_guard Y).symm, ?_⟩
  intro h
  obtain ⟨Z, hz, hB, hR⟩ := refill h
  have he := (hR (phase i)).2
  rw [(phase_data i).2.2] at he
  rw [hB.2, he, cast_phase, ← hz]
  simp

/- Repeating a cycle at an offset exchanges powers of two for powers of
   three. An additional prefix gives the entrance to each refill path. -/

theorem repeat_succ (u : List Letter) (m : ℕ) : pow u (m+1) = u ++ pow u m := by
  simp [pow, List.replicate_succ]

theorem loop_walk {u : List Letter} {b : ℤ} (hu : Walk u b b) (m : ℕ) (t : ℤ) :
    Walk (pow u m) (2 ^ (u.length*m) * t + b) (3 ^ (odds u*m) * t + b) := by
  induction m generalizing t with
  | zero => simp [pow, Walk, native, run]
  | succ m ih =>
    have h₁ := shift_walk hu (2 ^ (u.length*m) * t)
    have h₂ := ih (gain u * t)
    have hm : gain u * (2 ^ (u.length*m) * t) + b =
        2 ^ (u.length*m) * (gain u * t) + b := by ring
    rw [hm] at h₁
    have e₁ : (2 : ℤ) ^ (u.length * (m + 1)) * t + b =
        2 ^ u.length * (2 ^ (u.length * m) * t) + b := by ring
    have e₂ : (3 : ℤ) ^ (odds u * (m + 1)) * t + b = 3 ^ (odds u * m) * (gain u * t) + b := by
      simp only [gain]; ring
    rw [repeat_succ, e₁, e₂]
    exact walk_append h₁ h₂

theorem loop_prefix {u v : List Letter} {b c : ℤ}
    (hu : Walk u b b) (hv : Walk v b c) (m a : ℕ) (w : ℤ) :
    Reaches (2 ^ (u.length*m + v.length) * 3^a * w + b)
      (3 ^ (odds u*m + odds v + a) * w + c) := by
  have h₁ := loop_walk hu m (2 ^ v.length * (3^a * w))
  have h₂ := shift_walk hv (3 ^ (odds u*m) * (3^a * w))
  have hm : 3 ^ (odds u*m) * (2 ^ v.length * (3^a * w)) + b =
      2 ^ v.length * (3 ^ (odds u*m) * (3^a * w)) + b := by ring
  rw [hm] at h₁
  refine ⟨pow u m ++ v, ?_⟩
  simpa only [pow_add, gain, mul_comm, mul_left_comm, mul_assoc] using walk_append h₁ h₂

theorem source_entry {r w n : ℕ} (hn : 3*n + 47 = 2^(11*r+3)*w) :
    Walk (word "OOE" ++ pow V r) n (3 * (3^(7*r) * (w : ℤ)) - 17) := by
  have hn' : 3*(n:ℤ) + 47 = 2^(11*r+3)*(w:ℤ) := by exact_mod_cast hn
  rw [pow_add] at hn'
  have ho : Walk (word "OOE") n (2^(11*r)*(3*(w:ℤ)) - 17) := by
    apply (graph ..).mpr
    change 9 * (n:ℤ) + 5 = 8 * _
    linear_combination 3 * hn'
  have hv : Walk V (-17) (-17) := (graph ..).mpr (by decide +kernel)
  have h := loop_walk hv r (3*(w:ℤ))
  change Walk (pow V r) (2^(11*r)*(3*(w:ℤ)) - 17) (3^(7*r)*(3*(w:ℤ)) - 17) at h
  rw [show 3 * (3^(7*r) * (w:ℤ)) - 17 = 3^(7*r)*(3*(w:ℤ)) - 17 by ring]
  exact walk_append ho h

def seed : Fin 7 → State := ![7,11,14,0,4,5,1]
def loopWord : Fin 7 → List Letter := ![V,V,V,word "OOE",word "OEO",word "EOO",word "O"]
def tailWord : Fin 7 → List Letter := ![word "OOOOEOO",word "OOOOEO",word "OOOO",[],[],[],[]]
def origin : Fin 7 → ℤ := ![-17,-17,-17,-5,-7,-10,-1]

def loops (r : ℕ) : Fin 7 → ℕ := ![r-1,r-1,r-13,
  (7*r+2)/2,(7*r+2)/2,(7*r+3)/2,7*r+18]
def twos (r : ℕ) : Fin 7 → ℕ := ![11*r-4,11*r-5,11*r-139,
  3*((7*r+2)/2),3*((7*r+2)/2),3*((7*r+3)/2),7*r+18]
def threes (r : ℕ) : Fin 7 → ℕ := ![3,4,88,(7*r+2)%2,(7*r+2)%2,(7*r+3)%2,0]

theorem head_eq (r w : ℕ) (j : Fin 7) :
    head r w j = 2 ^ twos r j * 3 ^ threes r j * (w : ℤ) + origin j := by
  fin_cases j <;> simp [head, twos, threes, origin, sub_eq_add_neg, Fin.isValue]

theorem entrance_cert : ∀ j : Fin 7,
    gain (loopWord j) * origin j + bias (loopWord j) = 2 ^ (loopWord j).length * origin j ∧
    gain (tailWord j) * origin j + bias (tailWord j) =
      2 ^ (tailWord j).length * (-(offset (seed j) : ℤ)) := by decide +kernel

theorem entrance_powers (r : ℕ) (hr : 13 ≤ r) (j : Fin 7) :
    (loopWord j).length * loops r j + (tailWord j).length = twos r j ∧
    odds (loopWord j) * loops r j + odds (tailWord j) + threes r j =
      exponent (seed j) + 7*r := by
  fin_cases j
  · change 11*(r-1)+7 = 11*r-4 ∧ 7*(r-1)+6+3 = 2+7*r
    omega
  · change 11*(r-1)+6 = 11*r-5 ∧ 7*(r-1)+5+4 = 2+7*r
    omega
  · change 11*(r-13)+4 = 11*r-139 ∧ 7*(r-13)+4+88 = 1+7*r
    omega
  · change 3*((7*r+2)/2)+0 = 3*((7*r+2)/2) ∧ 2*((7*r+2)/2)+0+(7*r+2)%2 = 2+7*r
    omega
  · change 3*((7*r+2)/2)+0 = 3*((7*r+2)/2) ∧ 2*((7*r+2)/2)+0+(7*r+2)%2 = 2+7*r
    omega
  · change 3*((7*r+3)/2)+0 = 3*((7*r+3)/2) ∧ 2*((7*r+3)/2)+0+(7*r+3)%2 = 3+7*r
    omega
  · change 1*(7*r+18)+0 = 7*r+18 ∧ 1*(7*r+18)+0+0 = 18+7*r
    omega

theorem head_entry (r w : ℕ) (hr : 13 ≤ r) (j : Fin 7) :
    Reaches (head r w j) (form (seed j) (3^(7*r)*(w:ℤ))) := by
  obtain ⟨hc, ht⟩ := entrance_cert j
  obtain ⟨h₂, h₃⟩ := entrance_powers r hr j
  have h := loop_prefix ((graph ..).mpr hc) ((graph ..).mpr ht) (loops r j) (threes r j) (w:ℤ)
  rw [h₂, h₃, pow_add] at h
  simpa only [head_eq, form, sub_eq_add_neg, mul_assoc] using h

/- Following the source word updates every state in parallel. -/

theorem march (q : ℕ) (Y : ℤ) (hn : native (pow B q) (3*Y - 17)) :
    ∃ Z : ℤ, (Z : ℚ) = f^[q] (Y : ℚ) ∧
      ∀ s, Reaches (form s Y) (form (next^[q] s) Z) := by
  induction q generalizing Y with
  | zero => exact ⟨Y, rfl, fun _ => ⟨[], trivial, rfl⟩⟩
  | succ q ih =>
    rw [repeat_succ, native_append] at hn
    obtain ⟨Z, hz, hB, hR⟩ := refill hn.1
    have htail := hn.2
    rw [hB.2] at htail
    obtain ⟨Z', hz', hm⟩ := ih Z htail
    refine ⟨Z', ?_, fun s => ?_⟩
    · rw [Function.iterate_succ_apply, ← hz, hz']
    · exact Reaches.trans ⟨_, hR s⟩ (hm (next s))

theorem covers (q : ℕ) (hq : 5 ≤ q) :
    ∀ i : Fin 7, ∃ j : Fin 7, next^[q] (seed j) = phase i := by
  induction q, hq using Nat.le_induction with
  | base => decide +kernel
  | succ q _ ih =>
    intro i
    obtain ⟨j, hj⟩ := ih (i-1)
    have cancel : ∀ k : Fin 7, k - 1 + 1 = k := by decide +kernel
    exact ⟨j, by rw [Function.iterate_succ_apply', hj, (phase_data _).2.2, cancel]⟩

/- Bounds for the powers in the seven heads. Each row reserves enough
   factors of two to dominate its coefficient after multiplication by 3. -/

def reserve : Fin 7 → ℕ := ![7,8,142,5,5,5,5]
def minThrees : Fin 7 → ℕ := ![3,4,88,0,0,0,0]
def maxThrees : Fin 7 → ℕ := ![3,4,88,1,1,1,0]

theorem size_cert : ∀ j : Fin 7,
    0 < 16 * (3:ℤ) ^ minThrees j + origin j ∧
    3 * (3:ℤ) ^ maxThrees j + 3 ≤ (2:ℤ) ^ reserve j ∧
    origin j ≤ 0 := by decide +kernel

theorem three_range (r : ℕ) (j : Fin 7) :
    minThrees j ≤ threes r j ∧ threes r j ≤ maxThrees j := by
  fin_cases j <;> simp [minThrees, threes, maxThrees, Fin.isValue] <;> omega

theorem two_range (r : ℕ) (hr : 13 ≤ r) (j : Fin 7) :
    4 ≤ twos r j ∧ twos r j + reserve j ≤ 11*r+3 := by
  fin_cases j <;> simp [twos, reserve, Fin.isValue] <;> omega

theorem head_size {r w n : ℕ} (hr : 13 ≤ r) (hw : 0 < w) (hn : 3*n+47 = 2^(11*r+3)*w)
    (j : Fin 7) : 0 < head r w j ∧ head r w j < (n:ℤ) := by
  obtain ⟨hk, hgap⟩ := two_range r hr j
  obtain ⟨hlo, hhi⟩ := three_range r j
  obtain ⟨hpos, hcap, hb⟩ := size_cert j
  have hlo' := pow_le_pow_right₀ (by decide : (1:ℤ) ≤ 3) hlo
  have hhi' := pow_le_pow_right₀ (by decide : (1:ℤ) ≤ 3) hhi
  have hcoef : 3 * (3:ℤ)^threes r j + 3 ≤ 2 ^ reserve j := by linarith only [hhi', hcap]
  have hw' : (1:ℤ) ≤ (w:ℤ) := by exact_mod_cast hw
  have hp : (16:ℤ) ≤ 2 ^ twos r j := pow_le_pow_right₀ (by decide : (1:ℤ) ≤ 2) hk
  have hscale : 16 ≤ (2:ℤ) ^ twos r j * (w:ℤ) := calc
    16 ≤ (2:ℤ) ^ twos r j := hp
    _ = 2 ^ twos r j * 1 := (mul_one _).symm
    _ ≤ _ := mul_le_mul_of_nonneg_left hw' (by positivity)
  have htop : (2:ℤ)^twos r j * 2^reserve j ≤ 2^(11*r+3) := by
    rw [← pow_add]
    exact pow_le_pow_right₀ (by decide) hgap
  have h₁ := mul_le_mul_of_nonneg_right htop (show 0 ≤ (w:ℤ) by positivity)
  have h₂ := mul_le_mul_of_nonneg_right hcoef (show 0 ≤ (2:ℤ)^twos r j * (w:ℤ) by positivity)
  have h₃ := mul_le_mul_of_nonneg_right hscale (show 0 ≤ (3:ℤ)^threes r j by positivity)
  have hn' : 3*(n:ℤ) + 47 = 2^(11*r+3)*(w:ℤ) := by exact_mod_cast hn
  rw [head_eq]
  constructor
  · linarith only [hpos, hlo', h₃]
  · linarith only [h₁, h₂, hscale, hn', hb]

end Bank8243

open Bank8243 in
/-- Claim L8243. -/
theorem claim : statement := by
  refine ⟨transitions, ?_⟩
  intro r hr w hw _ _ q hq n hn hnative i
  have hstart := source_entry hn
  have hfull : native ((word "OOE" ++ pow V r) ++ pow B q) n := by
    simpa only [List.append_assoc] using hnative
  have htail := ((native_append ..).mp hfull).2
  rw [hstart.2] at htail
  obtain ⟨Z, hZ, hm⟩ := march q _ htail
  obtain ⟨j, hj⟩ := covers q hq i
  obtain ⟨hp, hl⟩ := head_size hr hw hn j
  obtain ⟨u, hu, he⟩ := (head_entry r w hr j).trans (hm (seed j))
  rw [hj] at he
  refine ⟨j, hp, hl, u, hu, ?_⟩
  rw [he, cast_phase, hZ]
  simp

end Collatz.L8243
