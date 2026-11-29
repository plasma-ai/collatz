/-
Collatz/G2Divergence/L4714_FixedOddInverseMinimum/Proof.lean -- proof of
claim L4714.

Wiki claim: wiki/theory/g2_divergence/L4714_fixed_odd_inverse_minimum (see
Statement.lean for the statement transcription; the card's own prose
carries the proof this module renders).

Proof route:

* Relative carry: `Rel` records that an alternate path's exponent total
  exceeds the original's by `s` and its value is `2^s * y_j + K` with
  `K ≥ 0`; `step_rel` is the one-step recursion
  `3 K' = 2^b K + 2^s' - 1`.
* Block steps: `Inv` is the invariant at a complete reverse-block
  boundary (`s = 0 → K = 0`, plus the offset bound
  `2^E (y + 5) ≤ 3^j (y_j + 5)` of the card's `D ≤ 5(3^j - 2^E)`,
  `Q2`/`Q3`). `first_step` excludes a first exponent saving (a
  mod-3 clash), and `block2`/`block3` carry `Inv` across a block of
  depth 2 or 3, ruling out a cost tie at positive `K` through
  `alt_bound` (the minimum alternate offset `3^j - 2^j`), `K_lt`
  (`K < 4`) and the divisibility `27 K_end = 8 K_start`-type identity.
* `outer` iterates over the reversed blocks (`ExpsFrom`, `Bdry`) and
  also handles a partially traversed block (`good_first`, `good_next`).
* The original path of a realized word: `block_link` and `link` show
  by induction on the blocks that `origVal` is the exact reverse path,
  ends at `n`, and stays at least `n`.
* Ancestors: `anc` turns a forward orbit of a positive `m` reaching `y`
  into an alternate inverse path with positive values whose last value
  is the odd part of `m`; with the comparison this gives
  `k < oddSteps m t` for `m < n`.
* `claim` composes these.
-/
import Collatz.G2Divergence.L4714_FixedOddInverseMinimum.Statement

namespace Collatz.L4714

/-! Part I: the exponent comparison for integral inverse paths -/

/-- Block structure of the original exponents from index `j` on. -/
def ExpsFrom (a : ℕ → ℕ) : ℕ → List ℕ → Prop
  | _, [] => True
  | j, d :: rb => a j = 2 ∧ (∀ i, 1 ≤ i → i < d → a (j + i) = 1) ∧ ExpsFrom a (j + d) rb

/-- Original and alternate exponent prefixes differ by `s`, values by `K ≥ 0`. -/
def Rel (a b : ℕ → ℕ) (o z : ℕ → ℤ) (i s : ℕ) (K : ℤ) : Prop :=
  expTotal b i = expTotal a i + s ∧ 0 ≤ K ∧ z i = 2 ^ s * o i + K

def Good (a b : ℕ → ℕ) (o z : ℕ → ℤ) (i : ℕ) : Prop :=
  ∃ (s : ℕ) (K : ℤ), Rel a b o z i s K

/-- The invariant at a complete block boundary. -/
def Inv (a b : ℕ → ℕ) (o z : ℕ → ℤ) (i : ℕ) : Prop :=
  ∃ (s : ℕ) (K : ℤ), Rel a b o z i s K ∧ (s = 0 → K = 0) ∧
    2 ^ expTotal a i * (o 0 + 5) ≤ 3 ^ i * (o i + 5)

theorem expTotal_succ (a : ℕ → ℕ) (i : ℕ) : expTotal a (i + 1) = expTotal a i + a i := by
  simp [expTotal, Finset.sum_range_succ]

theorem step_rel {a b : ℕ → ℕ} {o z : ℕ → ℤ} {i s : ℕ} {K : ℤ}
    (hr : Rel a b o z i s K) (hle : a i ≤ s + b i)
    (ho : 3 * o (i + 1) = 2 ^ a i * o i - 1) (hz : 3 * z (i + 1) = 2 ^ b i * z i - 1) :
    ∃ (s' : ℕ) (K' : ℤ), s' + a i = s + b i ∧ Rel a b o z (i + 1) s' K' ∧
      3 * K' = 2 ^ b i * K + 2 ^ s' - 1 := by
  obtain ⟨hE, hK, hzi⟩ := hr
  have hs : s + b i - a i + a i = s + b i := by omega
  have hp : (2 : ℤ) ^ (s + b i - a i) * 2 ^ a i = 2 ^ s * 2 ^ b i := by
    rw [← pow_add, ← pow_add, hs]
  have hK3 : 3 * (z (i + 1) - 2 ^ (s + b i - a i) * o (i + 1)) =
      2 ^ b i * K + 2 ^ (s + b i - a i) - 1 := by
    linear_combination hz - (2 : ℤ) ^ (s + b i - a i) * ho + (2 : ℤ) ^ b i * hzi - o i * hp
  have hpos : (1 : ℤ) ≤ 2 ^ (s + b i - a i) := one_le_pow₀ (by norm_num)
  have hKb : 0 ≤ (2 : ℤ) ^ b i * K := by positivity
  refine ⟨s + b i - a i, z (i + 1) - 2 ^ (s + b i - a i) * o (i + 1), hs, ⟨?_, by linarith, by ring⟩, hK3⟩
  rw [expTotal_succ, expTotal_succ, hE]
  omega

theorem alt_bound {b : ℕ → ℕ} {z : ℕ → ℤ} :
    ∀ j : ℕ, (∀ i < j, 1 ≤ b i ∧ 3 * z (i + 1) = 2 ^ b i * z i - 1) →
      (3 : ℤ) ^ j - 2 ^ j ≤ 2 ^ expTotal b j * z 0 - 3 ^ j * z j ∧ j ≤ expTotal b j := by
  intro j
  induction j with
  | zero => intro _; simp [expTotal]
  | succ j ih =>
    intro hz
    obtain ⟨ih1, ih2⟩ := ih (fun i hi => hz i (by omega))
    obtain ⟨hb, hzj⟩ := hz j (by omega)
    rw [expTotal_succ]
    refine ⟨?_, by omega⟩
    have h2 : (2 : ℤ) ≤ 2 ^ b j := by
      calc (2 : ℤ) = 2 ^ 1 := by norm_num
        _ ≤ 2 ^ b j := pow_le_pow_right₀ (by norm_num) hb
    have h3 : (2 : ℤ) ^ j ≤ 3 ^ j := pow_le_pow_left₀ (by norm_num) (by norm_num) j
    have e : (2 : ℤ) ^ (expTotal b j + b j) * z 0 - 3 ^ (j + 1) * z (j + 1) =
        2 ^ b j * (2 ^ expTotal b j * z 0 - 3 ^ j * z j) + 3 ^ j := by
      rw [pow_add, pow_succ]
      linear_combination (-(3 : ℤ) ^ j) * hzj
    rw [e, pow_succ, pow_succ]
    nlinarith [mul_le_mul_of_nonneg_right h2 (show (0:ℤ) ≤ 3 ^ j - 2 ^ j by linarith)]

theorem K_lt {a b : ℕ → ℕ} {o z : ℕ → ℤ} {J s : ℕ} {K : ℤ}
    (hr : Rel a b o z J s K) (hs : s = 0)
    (hQ : 2 ^ expTotal a J * (o 0 + 5) ≤ 3 ^ J * (o J + 5))
    (hD : (3 : ℤ) ^ J - 2 ^ J ≤ 2 ^ expTotal b J * z 0 - 3 ^ J * z J)
    (hJ : J ≤ expTotal b J) (hz0 : z 0 = o 0) : K < 4 := by
  obtain ⟨hE, hK, hzJ⟩ := hr
  subst hs
  simp only [pow_zero, one_mul, add_zero] at hE hzJ
  rw [hE, hzJ, hz0] at hD
  rw [hE] at hJ
  by_contra hc
  replace hc := not_lt.mp hc
  have h2 : (2 : ℤ) ^ J ≤ 2 ^ expTotal a J := pow_le_pow_right₀ (by norm_num) hJ
  have h3 : (0 : ℤ) < 3 ^ J := by positivity
  have h4 : (0 : ℤ) < 2 ^ expTotal a J := by positivity
  nlinarith [mul_le_mul_of_nonneg_left hc h3.le]

theorem Q2 {a : ℕ → ℕ} {o : ℕ → ℤ} {j : ℕ}
    (hQ : 2 ^ expTotal a j * (o 0 + 5) ≤ 3 ^ j * (o j + 5))
    (ha0 : a j = 2) (ha1 : a (j + 1) = 1)
    (ho0 : 3 * o (j + 1) = 2 ^ a j * o j - 1)
    (ho1 : 3 * o (j + 1 + 1) = 2 ^ a (j + 1) * o (j + 1) - 1) :
    2 ^ expTotal a (j + 1 + 1) * (o 0 + 5) ≤ 3 ^ (j + 1 + 1) * (o (j + 1 + 1) + 5) := by
  rw [ha0] at ho0
  rw [ha1] at ho1
  norm_num at ho0 ho1
  have h9 : 9 * o (j + 1 + 1) = 8 * o j - 5 := by omega
  have e : (3 : ℤ) ^ (j + 1 + 1) * (o (j + 1 + 1) + 5) = 8 * (3 ^ j * (o j + 5)) := by
    rw [pow_succ, pow_succ]
    linear_combination (3 : ℤ) ^ j * h9
  have eE : expTotal a (j + 1 + 1) = expTotal a j + 3 := by
    rw [expTotal_succ, expTotal_succ, ha0, ha1]
  rw [e, eE, pow_add]
  norm_num
  nlinarith [hQ]

theorem Q3 {a : ℕ → ℕ} {o : ℕ → ℤ} {j : ℕ}
    (hQ : 2 ^ expTotal a j * (o 0 + 5) ≤ 3 ^ j * (o j + 5))
    (ha0 : a j = 2) (ha1 : a (j + 1) = 1) (ha2 : a (j + 1 + 1) = 1)
    (ho0 : 3 * o (j + 1) = 2 ^ a j * o j - 1)
    (ho1 : 3 * o (j + 1 + 1) = 2 ^ a (j + 1) * o (j + 1) - 1)
    (ho2 : 3 * o (j + 1 + 1 + 1) = 2 ^ a (j + 1 + 1) * o (j + 1 + 1) - 1) :
    2 ^ expTotal a (j + 1 + 1 + 1) * (o 0 + 5) ≤
      3 ^ (j + 1 + 1 + 1) * (o (j + 1 + 1 + 1) + 5) := by
  rw [ha0] at ho0
  rw [ha1] at ho1
  rw [ha2] at ho2
  norm_num at ho0 ho1 ho2
  have h27 : 27 * o (j + 1 + 1 + 1) = 16 * o j - 19 := by omega
  have e : (3 : ℤ) ^ (j + 1 + 1 + 1) * (o (j + 1 + 1 + 1) + 5) =
      16 * (3 ^ j * (o j + 5)) + 36 * 3 ^ j := by
    rw [pow_succ, pow_succ, pow_succ]
    linear_combination (3 : ℤ) ^ j * h27
  have eE : expTotal a (j + 1 + 1 + 1) = expTotal a j + 4 := by
    rw [expTotal_succ, expTotal_succ, expTotal_succ, ha0, ha1, ha2]
  have h3 : (0 : ℤ) < 3 ^ j := by positivity
  rw [e, eE, pow_add]
  norm_num
  nlinarith [hQ]

theorem first_step {a b : ℕ → ℕ} {o z : ℕ → ℤ} {j : ℕ} (hI : Inv a b o z j)
    (ha0 : a j = 2) (hb0 : 1 ≤ b j)
    (ho0 : 3 * o (j + 1) = 2 ^ a j * o j - 1) (hz0 : 3 * z (j + 1) = 2 ^ b j * z j - 1) :
    ∃ (s : ℕ) (K : ℤ) (s1 : ℕ) (K1 : ℤ), Rel a b o z j s K ∧ (s = 0 → K = 0) ∧
      Rel a b o z (j + 1) s1 K1 ∧ s1 + 2 = s + b j ∧ 3 * K1 = 2 ^ b j * K + 2 ^ s1 - 1 := by
  obtain ⟨s, K, hr, hsK, hQ⟩ := hI
  have hle : a j ≤ s + b j := by
    rw [ha0]
    by_cases hs : s = 0
    · have hK := hsK hs
      by_contra hc
      have hb : b j = 1 := by omega
      obtain ⟨_, _, hzj⟩ := hr
      have e1 : z j = o j := by rw [hzj, hs, hK]; simp
      have e2 : 3 * z (j + 1) = 2 * z j - 1 := by rw [hb] at hz0; simpa using hz0
      have e3 : 3 * o (j + 1) = 4 * o j - 1 := by rw [ha0] at ho0; simpa using ho0
      omega
    · omega
  obtain ⟨s1, K1, hs1, hr1, hK1⟩ := step_rel hr hle ho0 hz0
  rw [ha0] at hs1
  exact ⟨s, K, s1, K1, hr, hsK, hr1, hs1, hK1⟩

theorem block2 {a b : ℕ → ℕ} {o z : ℕ → ℤ} {j : ℕ} (hI : Inv a b o z j)
    (ha0 : a j = 2) (ha1 : a (j + 1) = 1) (hb0 : 1 ≤ b j) (hb1 : 1 ≤ b (j + 1))
    (ho0 : 3 * o (j + 1) = 2 ^ a j * o j - 1)
    (ho1 : 3 * o (j + 1 + 1) = 2 ^ a (j + 1) * o (j + 1) - 1)
    (hz0 : 3 * z (j + 1) = 2 ^ b j * z j - 1)
    (hz1 : 3 * z (j + 1 + 1) = 2 ^ b (j + 1) * z (j + 1) - 1)
    (hD : (3 : ℤ) ^ (j + 1 + 1) - 2 ^ (j + 1 + 1) ≤
      2 ^ expTotal b (j + 1 + 1) * z 0 - 3 ^ (j + 1 + 1) * z (j + 1 + 1))
    (hJ : j + 1 + 1 ≤ expTotal b (j + 1 + 1)) (hz00 : z 0 = o 0) :
    Inv a b o z (j + 1 + 1) := by
  obtain ⟨_, _, _, _, hQ⟩ := id hI
  obtain ⟨s, K, s1, K1, hr, hsK, hr1, hs1, hK1⟩ := first_step hI ha0 hb0 ho0 hz0
  have hle1 : a (j + 1) ≤ s1 + b (j + 1) := by omega
  obtain ⟨s2, K2, hs2, hr2, hK2⟩ := step_rel hr1 hle1 ho1 hz1
  have hQ2 := Q2 hQ ha0 ha1 ho0 ho1
  refine ⟨s2, K2, hr2, fun h2 => ?_, hQ2⟩
  have hlt := K_lt hr2 h2 hQ2 hD hJ hz00
  rw [ha1] at hs2
  have hb1' : b (j + 1) = 1 := by omega
  have hs1' : s1 = 0 := by omega
  rw [hb1', h2] at hK2
  norm_num at hK2
  have hK0 := hr.2.1
  have hK20 := hr2.2.1
  by_cases hs : s = 0
  · have hKz := hsK hs
    have hbj : b j = 2 := by omega
    rw [hbj, hKz, hs1'] at hK1
    norm_num at hK1
    omega
  · have hs' : s = 1 := by omega
    have hbj : b j = 1 := by omega
    rw [hbj, hs1'] at hK1
    norm_num at hK1
    omega

theorem block3 {a b : ℕ → ℕ} {o z : ℕ → ℤ} {j : ℕ} (hI : Inv a b o z j)
    (ha0 : a j = 2) (ha1 : a (j + 1) = 1) (ha2 : a (j + 1 + 1) = 1)
    (hb0 : 1 ≤ b j) (hb1 : 1 ≤ b (j + 1)) (hb2 : 1 ≤ b (j + 1 + 1))
    (ho0 : 3 * o (j + 1) = 2 ^ a j * o j - 1)
    (ho1 : 3 * o (j + 1 + 1) = 2 ^ a (j + 1) * o (j + 1) - 1)
    (ho2 : 3 * o (j + 1 + 1 + 1) = 2 ^ a (j + 1 + 1) * o (j + 1 + 1) - 1)
    (hz0 : 3 * z (j + 1) = 2 ^ b j * z j - 1)
    (hz1 : 3 * z (j + 1 + 1) = 2 ^ b (j + 1) * z (j + 1) - 1)
    (hz2 : 3 * z (j + 1 + 1 + 1) = 2 ^ b (j + 1 + 1) * z (j + 1 + 1) - 1)
    (hD : (3 : ℤ) ^ (j + 1 + 1 + 1) - 2 ^ (j + 1 + 1 + 1) ≤
      2 ^ expTotal b (j + 1 + 1 + 1) * z 0 - 3 ^ (j + 1 + 1 + 1) * z (j + 1 + 1 + 1))
    (hJ : j + 1 + 1 + 1 ≤ expTotal b (j + 1 + 1 + 1)) (hz00 : z 0 = o 0) :
    Inv a b o z (j + 1 + 1 + 1) := by
  obtain ⟨_, _, _, _, hQ⟩ := id hI
  obtain ⟨s, K, s1, K1, hr, hsK, hr1, hs1, hK1⟩ := first_step hI ha0 hb0 ho0 hz0
  have hle1 : a (j + 1) ≤ s1 + b (j + 1) := by omega
  obtain ⟨s2, K2, hs2, hr2, hK2⟩ := step_rel hr1 hle1 ho1 hz1
  have hle2 : a (j + 1 + 1) ≤ s2 + b (j + 1 + 1) := by omega
  obtain ⟨s3, K3, hs3, hr3, hK3⟩ := step_rel hr2 hle2 ho2 hz2
  have hQ3 := Q3 hQ ha0 ha1 ha2 ho0 ho1 ho2
  refine ⟨s3, K3, hr3, fun h3 => ?_, hQ3⟩
  have hlt := K_lt hr3 h3 hQ3 hD hJ hz00
  rw [ha1] at hs2
  rw [ha2] at hs3
  have hb2' : b (j + 1 + 1) = 1 := by omega
  have hs2' : s2 = 0 := by omega
  have hb1' : b (j + 1) = 1 := by omega
  have hs1' : s1 = 0 := by omega
  rw [hb2', h3] at hK3
  rw [hb1', hs2'] at hK2
  norm_num at hK3 hK2
  have hK0 := hr.2.1
  have hK30 := hr3.2.1
  by_cases hs : s = 0
  · have hKz := hsK hs
    have hbj : b j = 2 := by omega
    rw [hbj, hKz, hs1'] at hK1
    norm_num at hK1
    omega
  · have hs' : s = 1 := by omega
    have hbj : b j = 1 := by omega
    rw [hbj, hs1'] at hK1
    norm_num at hK1
    omega

theorem good_first {a b : ℕ → ℕ} {o z : ℕ → ℤ} {j : ℕ} (hI : Inv a b o z j)
    (ha0 : a j = 2) (hb0 : 1 ≤ b j)
    (ho0 : 3 * o (j + 1) = 2 ^ a j * o j - 1) (hz0 : 3 * z (j + 1) = 2 ^ b j * z j - 1) :
    Good a b o z (j + 1) := by
  obtain ⟨s, K, s1, K1, _, _, hr1, _⟩ := first_step hI ha0 hb0 ho0 hz0
  exact ⟨s1, K1, hr1⟩

theorem good_next {a b : ℕ → ℕ} {o z : ℕ → ℤ} {i : ℕ} (hG : Good a b o z i)
    (ha : a i = 1) (hb : 1 ≤ b i)
    (ho : 3 * o (i + 1) = 2 ^ a i * o i - 1) (hz : 3 * z (i + 1) = 2 ^ b i * z i - 1) :
    Good a b o z (i + 1) := by
  obtain ⟨s, K, hr⟩ := hG
  obtain ⟨s', K', _, hr', _⟩ := step_rel hr (by omega) ho hz
  exact ⟨s', K', hr'⟩

/-- `m` is a complete-block boundary of the block list `rb`. -/
def Bdry (rb : List ℕ) (m : ℕ) : Prop := ∃ r ≤ rb.length, m = (rb.take r).sum

theorem bdry_cons {d : ℕ} {rb : List ℕ} {m : ℕ} (hd : 1 ≤ d) (hm : d ≤ m)
    (h : Bdry (d :: rb) m) : Bdry rb (m - d) := by
  obtain ⟨r, hr, rfl⟩ := h
  cases r with
  | zero => simp at hm; omega
  | succ r => exact ⟨r, by simpa using hr, by simp⟩

theorem not_bdry_cons {d : ℕ} {rb : List ℕ} {m : ℕ} (hm : m < d)
    (h : Bdry (d :: rb) m) : m = 0 := by
  obtain ⟨r, hr, rfl⟩ := h
  cases r with
  | zero => simp
  | succ r => simp at hm

theorem outer {a b : ℕ → ℕ} {o z : ℕ → ℤ} (hz00 : z 0 = o 0) :
    ∀ (rb : List ℕ) (j0 : ℕ), (∀ d ∈ rb, d = 2 ∨ d = 3) → ExpsFrom a j0 rb →
      Inv a b o z j0 → ∀ m ≤ rb.sum,
      (∀ i < j0 + m, 1 ≤ b i ∧ 3 * z (i + 1) = 2 ^ b i * z i - 1) →
      (∀ i < j0 + m, 3 * o (i + 1) = 2 ^ a i * o i - 1) →
      Good a b o z (j0 + m) ∧ (Bdry rb m → Inv a b o z (j0 + m)) := by
  intro rb
  induction rb with
  | nil =>
    intro j0 _ _ hI m hm _ _
    have hm0 : m = 0 := by simpa using hm
    subst hm0
    obtain ⟨s, K, hr, _⟩ := id hI
    exact ⟨⟨s, K, hr⟩, fun _ => hI⟩
  | cons d rb ih =>
    intro j0 hd hE hI m hm hz ho
    obtain ⟨ha0, hE1, hE2⟩ := hE
    have hd' : d = 2 ∨ d = 3 := hd d (by simp)
    have hdrb : ∀ e ∈ rb, e = 2 ∨ e = 3 := fun e he => hd e (by simp [he])
    simp only [List.sum_cons] at hm
    by_cases hmd : m < d
    · by_cases hm0 : m = 0
      · subst hm0
        obtain ⟨s, K, hr, _⟩ := id hI
        exact ⟨⟨s, K, hr⟩, fun _ => hI⟩
      · refine ⟨?_, fun hb => absurd (not_bdry_cons hmd hb) hm0⟩
        have hG1 := good_first hI ha0 (hz j0 (by omega)).1 (ho j0 (by omega)) (hz j0 (by omega)).2
        by_cases hm1 : m = 1
        · subst hm1; exact hG1
        · have hm2 : m = 2 := by omega
          subst hm2
          exact good_next hG1 (hE1 1 (by omega) (by omega)) (hz (j0 + 1) (by omega)).1
            (ho (j0 + 1) (by omega)) (hz (j0 + 1) (by omega)).2
    · have hdm : d ≤ m := by omega
      have hInv : Inv a b o z (j0 + d) := by
        have hD := alt_bound (b := b) (z := z) (j0 + d) (fun i hi => hz i (by omega))
        rcases hd' with rfl | rfl
        · exact block2 hI ha0 (hE1 1 (by omega) (by omega)) (hz j0 (by omega)).1
            (hz (j0 + 1) (by omega)).1 (ho j0 (by omega)) (ho (j0 + 1) (by omega))
            (hz j0 (by omega)).2 (hz (j0 + 1) (by omega)).2 hD.1 hD.2 hz00
        · exact block3 hI ha0 (hE1 1 (by omega) (by omega)) (hE1 2 (by omega) (by omega))
            (hz j0 (by omega)).1 (hz (j0 + 1) (by omega)).1 (hz (j0 + 1 + 1) (by omega)).1
            (ho j0 (by omega)) (ho (j0 + 1) (by omega)) (ho (j0 + 1 + 1) (by omega))
            (hz j0 (by omega)).2 (hz (j0 + 1) (by omega)).2 (hz (j0 + 1 + 1) (by omega)).2
            hD.1 hD.2 hz00
      have key := ih (j0 + d) hdrb hE2 hInv (m - d) (by omega)
        (by intro i hi; exact hz i (by omega)) (by intro i hi; exact ho i (by omega))
      have e : j0 + d + (m - d) = j0 + m := by omega
      rw [e] at key
      exact ⟨key.1, fun hb => key.2 (bdry_cons (by omega) hdm hb)⟩

theorem length_blockExps {d : ℕ} (hd : 1 ≤ d) : (blockExps d).length = d := by
  simp [blockExps]; omega

theorem expsFrom_getD : ∀ (rb pre : List ℕ), (∀ d ∈ rb, 1 ≤ d) →
    ExpsFrom (fun i => (pre ++ rb.flatMap blockExps).getD i 0) pre.length rb := by
  intro rb
  induction rb with
  | nil => intro pre _; trivial
  | cons d rb ih =>
    intro pre hd
    have hd1 : 1 ≤ d := hd d (by simp)
    have key := ih (pre ++ blockExps d) (fun e he => hd e (by simp [he]))
    rw [List.length_append, length_blockExps hd1] at key
    have e : ∀ i, (pre ++ blockExps d ++ rb.flatMap blockExps).getD i 0 =
        (pre ++ (d :: rb).flatMap blockExps).getD i 0 := by
      intro i; simp
    simp only [e] at key
    refine ⟨?_, ?_, key⟩
    · simp [blockExps]
    · intro i hi1 hid
      obtain ⟨i', rfl⟩ : ∃ i', i = i' + 1 := ⟨i - 1, by omega⟩
      simp only [List.getD_eq_getElem?_getD, List.flatMap_cons, blockExps, List.cons_append]
      rw [List.getElem?_append_right (by omega), Nat.add_sub_cancel_left, List.getElem?_cons_succ,
        List.getElem?_append_left (by simp; omega)]
      simp [show i' < d - 1 by omega]

/-! Part II: the original reverse path of a realized word -/

theorem realizes_append : ∀ (u v : List Bool) (x : ℕ),
    Realizes (u ++ v) x ↔ Realizes u x ∧ Realizes v (collatzT^[u.length] x) := by
  intro u
  induction u with
  | nil => intro v x; simp [Realizes]
  | cons c u ih =>
    intro v x
    simp only [List.cons_append, Realizes, List.length_cons, Function.iterate_succ_apply, ih]
    tauto

theorem origVal_add (y : ℤ) (a : ℕ → ℕ) (d : ℕ) : ∀ i : ℕ,
    origVal y a (d + i) = origVal (origVal y a d) (fun t => a (d + t)) i := by
  intro i
  induction i with
  | zero => simp [origVal]
  | succ i ih => rw [← add_assoc]; simp only [origVal, ih]

theorem ediv_exact {u v : ℤ} {e : ℕ} (h : 3 * v = 2 ^ e * u - 1) : (2 ^ e * u - 1) / 3 = v := by
  omega

theorem block_link2 (x : ℕ) (hr : Realizes (blockWord 2) x) (y : ℤ)
    (hy : y = ((collatzT^[3] x : ℕ) : ℤ)) (a : ℕ → ℕ) (ha0 : a 0 = 2) (ha1 : a 1 = 1) :
    3 * origVal y a 1 = 2 ^ a 0 * origVal y a 0 - 1 ∧
    3 * origVal y a 2 = 2 ^ a 1 * origVal y a 1 - 1 ∧
    origVal y a 2 = x ∧ (x : ℤ) ≤ origVal y a 0 ∧ (x : ℤ) ≤ origVal y a 1 := by
  simp [blockWord, Realizes] at hr
  obtain ⟨h0, h1, h2⟩ := hr
  simp only [Function.iterate_succ_apply', Function.iterate_zero, id] at hy
  have hx1 : 2 * collatzT x = 3 * x + 1 := by have := collatzT_of_odd h0; omega
  have hx2 : 2 * collatzT (collatzT x) = 3 * collatzT x + 1 := by
    have := collatzT_of_odd h1; omega
  have hx3 : 2 * collatzT (collatzT (collatzT x)) = collatzT (collatzT x) := by
    have := collatzT_of_even h2; omega
  generalize collatzT (collatzT (collatzT x)) = x3 at *
  generalize collatzT (collatzT x) = x2 at *
  generalize collatzT x = x1 at *
  simp only [origVal, ha0, ha1]
  norm_num
  omega

theorem block_link3 (x : ℕ) (hr : Realizes (blockWord 3) x) (y : ℤ)
    (hy : y = ((collatzT^[4] x : ℕ) : ℤ)) (a : ℕ → ℕ) (ha0 : a 0 = 2) (ha1 : a 1 = 1)
    (ha2 : a 2 = 1) :
    3 * origVal y a 1 = 2 ^ a 0 * origVal y a 0 - 1 ∧
    3 * origVal y a 2 = 2 ^ a 1 * origVal y a 1 - 1 ∧
    3 * origVal y a 3 = 2 ^ a 2 * origVal y a 2 - 1 ∧
    origVal y a 3 = x ∧ (x : ℤ) ≤ origVal y a 0 ∧ (x : ℤ) ≤ origVal y a 1 ∧
    (x : ℤ) ≤ origVal y a 2 := by
  simp [blockWord, Realizes] at hr
  obtain ⟨h0, h1, h2, h3⟩ := hr
  simp only [Function.iterate_succ_apply', Function.iterate_zero, id] at hy
  have hx1 : 2 * collatzT x = 3 * x + 1 := by have := collatzT_of_odd h0; omega
  have hx2 : 2 * collatzT (collatzT x) = 3 * collatzT x + 1 := by
    have := collatzT_of_odd h1; omega
  have hx3 : 2 * collatzT (collatzT (collatzT x)) = 3 * collatzT (collatzT x) + 1 := by
    have := collatzT_of_odd h2; omega
  have hx4 : 2 * collatzT (collatzT (collatzT (collatzT x))) =
      collatzT (collatzT (collatzT x)) := by
    have := collatzT_of_even h3; omega
  generalize collatzT (collatzT (collatzT (collatzT x))) = x4 at *
  generalize collatzT (collatzT (collatzT x)) = x3 at *
  generalize collatzT (collatzT x) = x2 at *
  generalize collatzT x = x1 at *
  simp only [origVal, ha0, ha1, ha2]
  norm_num
  omega

theorem block_link (d : ℕ) (hd : d = 2 ∨ d = 3) (x : ℕ) (hr : Realizes (blockWord d) x) (y : ℤ)
    (hy : y = ((collatzT^[d + 1] x : ℕ) : ℤ)) (a : ℕ → ℕ) (ha0 : a 0 = 2) (ha1 : a 1 = 1)
    (ha2 : d = 3 → a 2 = 1) :
    (∀ i < d, 3 * origVal y a (i + 1) = 2 ^ a i * origVal y a i - 1) ∧
      origVal y a d = x ∧ ∀ i ≤ d, (x : ℤ) ≤ origVal y a i := by
  rcases hd with rfl | rfl
  · obtain ⟨h1, h2, h3, h4, h5⟩ := block_link2 x hr y hy a ha0 ha1
    refine ⟨fun i hi => ?_, h3, fun i hi => ?_⟩
    · interval_cases i <;> assumption
    · interval_cases i
      · exact h4
      · exact h5
      · simp [h3]
  · obtain ⟨h1, h2, h3, h4, h5, h6, h7⟩ := block_link3 x hr y hy a ha0 ha1 (ha2 rfl)
    refine ⟨fun i hi => ?_, h4, fun i hi => ?_⟩
    · interval_cases i <;> assumption
    · interval_cases i
      · exact h5
      · exact h6
      · exact h7
      · simp [h4]

theorem getD_flatMap_cons {d : ℕ} (hd : 1 ≤ d) (rb : List ℕ) (i : ℕ) :
    ((d :: rb).flatMap blockExps).getD (d + i) 0 = (rb.flatMap blockExps).getD i 0 := by
  have hl := length_blockExps hd
  simp only [List.getD_eq_getElem?_getD, List.flatMap_cons]
  rw [List.getElem?_append_right (by omega)]
  simp [hl]

theorem link : ∀ (rb : List ℕ), (∀ d ∈ rb, d = 2 ∨ d = 3) → ∀ n : ℕ,
    Realizes (wordOf rb.reverse) n → ∀ y : ℤ,
    y = ((collatzT^[(wordOf rb.reverse).length] n : ℕ) : ℤ) →
    ∀ a : ℕ → ℕ, (∀ i, a i = (rb.flatMap blockExps).getD i 0) →
    (∀ i < rb.sum, 3 * origVal y a (i + 1) = 2 ^ a i * origVal y a i - 1) ∧
      origVal y a rb.sum = n ∧ ∀ i ≤ rb.sum, (n : ℤ) ≤ origVal y a i := by
  intro rb
  induction rb with
  | nil =>
    intro _ n _ y hy a _
    simp [wordOf] at hy
    simp [origVal, hy]
  | cons d rb ih =>
    intro hd n hr y hy a ha
    have hd' : d = 2 ∨ d = 3 := hd d (by simp)
    have hdrb : ∀ e ∈ rb, e = 2 ∨ e = 3 := fun e he => hd e (by simp [he])
    have hw : wordOf (d :: rb).reverse = wordOf rb.reverse ++ blockWord d := by
      simp [wordOf]
    rw [hw, realizes_append] at hr
    obtain ⟨hr1, hr2⟩ := hr
    have hlen : (wordOf rb.reverse ++ blockWord d).length =
        (d + 1) + (wordOf rb.reverse).length := by
      simp [blockWord]; omega
    rw [hw, hlen, Function.iterate_add_apply] at hy
    have hd1 : 1 ≤ d := by omega
    have hA : ∀ i, a (d + i) = (rb.flatMap blockExps).getD i 0 := fun i => by
      rw [ha, getD_flatMap_cons hd1]
    have hB := block_link d hd' _ hr2 y hy a (by rw [ha]; simp [blockExps])
      (by rw [ha]; simp only [List.flatMap_cons]; have h : d - 1 = (d - 2) + 1 := by omega
          simp [blockExps, h, List.replicate_succ]) (by
        rintro rfl; rw [ha]; simp [blockExps])
    obtain ⟨hB1, hB2, hB3⟩ := hB
    obtain ⟨i1, i2, i3⟩ := ih hdrb n hr1 _ rfl (fun t => a (d + t)) hA
    have key : ∀ i, origVal y a (d + i) =
        origVal ((collatzT^[(wordOf rb.reverse).length] n : ℕ) : ℤ) (fun t => a (d + t)) i := by
      intro i; rw [origVal_add, hB2]
    have hn : (n : ℤ) ≤ ((collatzT^[(wordOf rb.reverse).length] n : ℕ) : ℤ) := by
      simpa [origVal] using i3 0 (by omega)
    rw [List.sum_cons]
    refine ⟨fun i hi => ?_, ?_, fun i hi => ?_⟩
    · by_cases hid : i < d
      · exact hB1 i hid
      · obtain ⟨i', rfl⟩ : ∃ i', i = d + i' := ⟨i - d, by omega⟩
        have := i1 i' (by omega)
        rw [show d + i' + 1 = d + (i' + 1) by omega, key (i' + 1), key i']
        exact this
    · rw [key]; exact i2
    · by_cases hid : i ≤ d
      · exact hn.trans (hB3 i hid)
      · obtain ⟨i', rfl⟩ : ∃ i', i = d + i' := ⟨i - d, by omega⟩
        rw [key]; exact i3 i' (by omega)

/-! Part III: ancestors give alternate inverse paths -/

theorem collatzT_pos {m : ℕ} (hm : 0 < m) : 0 < collatzT m := by
  unfold collatzT
  split_ifs <;> omega

theorem anc : ∀ (t m : ℕ), 0 < m → ∀ y : ℕ, collatzT^[t] m = y →
    ∃ (b : ℕ → ℕ) (z : ℕ → ℤ) (c : ℕ), z 0 = y ∧
      (∀ i < oddSteps m t, 1 ≤ b i ∧ 3 * z (i + 1) = 2 ^ b i * z i - 1) ∧
      (∀ i ≤ oddSteps m t, 0 < z i) ∧ (m : ℤ) = 2 ^ c * z (oddSteps m t) := by
  intro t
  induction t with
  | zero =>
    intro m hm y h
    simp only [Function.iterate_zero, id] at h
    subst h
    exact ⟨fun _ => 0, fun _ => m, 0, rfl, by simp [oddSteps], by simp [oddSteps, hm], by simp⟩
  | succ t ih =>
    intro m hm y h
    rw [Function.iterate_succ_apply] at h
    obtain ⟨b, z, c, hz0, hz, hpos, hm1⟩ := ih (collatzT m) (collatzT_pos hm) y h
    by_cases hmo : m % 2 = 1
    · have hT : 2 * collatzT m = 3 * m + 1 := by
        have := collatzT_of_odd hmo; omega
      have hos : oddSteps m (t + 1) = oddSteps (collatzT m) t + 1 := by
        simp [oddSteps, hmo]; omega
      rw [hos]
      set j := oddSteps (collatzT m) t with hj
      have hT' : (2 : ℤ) * (collatzT m : ℕ) = 3 * m + 1 := by exact_mod_cast hT
      refine ⟨fun i => if i = j then c + 1 else b i, fun i => if i = j + 1 then m else z i, 0,
        ?_, ?_, ?_, ?_⟩
      · simpa using hz0
      · intro i hi
        by_cases hij : i = j
        · subst hij
          simp
          rw [pow_succ]
          linear_combination (-1 : ℤ) * hT' + 2 * hm1
        · have hi' : i < j := by omega
          simp [show i ≠ j by omega, show i ≠ j + 1 by omega]
          exact hz i hi'
      · intro i hi
        by_cases hij : i = j + 1
        · subst hij; simp [hm]
        · simp [hij]
          exact hpos i (by omega)
      · simp
    · have hT : 2 * collatzT m = m := by
        have := collatzT_of_even (by omega : m % 2 = 0); omega
      have hT' : (2 : ℤ) * (collatzT m : ℕ) = m := by exact_mod_cast hT
      have hos : oddSteps m (t + 1) = oddSteps (collatzT m) t := by
        simp [oddSteps, hmo]
      rw [hos]
      refine ⟨b, z, c + 1, hz0, hz, hpos, ?_⟩
      rw [pow_succ]
      linear_combination (-1 : ℤ) * hT' + 2 * hm1

/-! Assembly -/

theorem count_wordOf : ∀ bs : List ℕ, (wordOf bs).count true = bs.sum := by
  intro bs
  induction bs with
  | nil => simp [wordOf]
  | cons d bs ih =>
    simp only [wordOf, List.flatMap_cons, List.count_append, List.sum_cons] at ih ⊢
    rw [ih]
    simp [blockWord]

theorem claim : statement := by
  intro bs _ hd n hn hr k hk y hy
  subst hk
  rw [count_wordOf]
  have hdrb : ∀ d ∈ bs.reverse, d = 2 ∨ d = 3 := fun d h => hd d (List.mem_reverse.mp h)
  have hsum : bs.reverse.sum = bs.sum := List.sum_reverse bs
  obtain ⟨L1, L2, L3⟩ := link bs.reverse hdrb n (by rwa [List.reverse_reverse])
    (y : ℤ) (by rw [hy, List.reverse_reverse]) (revExp bs) (fun i => rfl)
  rw [hsum] at L1 L2 L3
  have main : ∀ j ≤ bs.sum, ∀ (b : ℕ → ℕ) (z : ℕ → ℤ), z 0 = y →
      (∀ i < j, 1 ≤ b i ∧ 3 * z (i + 1) = 2 ^ b i * z i - 1) →
      expTotal (revExp bs) j ≤ expTotal b j ∧
      ((∀ i ≤ j, 0 < z i) →
        origVal y (revExp bs) j ≤ z j ∧ (n : ℤ) ≤ origVal y (revExp bs) j ∧ (n : ℤ) ≤ z j) ∧
      ((∃ r ≤ bs.length, j = ((bs.reverse).take r).sum) →
        expTotal b j = expTotal (revExp bs) j → z j = origVal y (revExp bs) j) := by
    intro j hj b z hz0 hz
    have hz00 : z 0 = origVal (y : ℤ) (revExp bs) 0 := by simp [origVal, hz0]
    have hI : Inv (revExp bs) b (origVal (y : ℤ) (revExp bs)) z 0 :=
      ⟨0, 0, ⟨by simp [expTotal], le_rfl, by simpa using hz00⟩, fun _ => rfl, by simp [expTotal]⟩
    have hE : ExpsFrom (revExp bs) 0 bs.reverse := by
      exact expsFrom_getD bs.reverse [] (fun d h => by have := hdrb d h; omega)
    have key := outer hz00 bs.reverse 0 hdrb hE hI j (by omega)
      (by simpa using hz) (by simpa using fun i hi => L1 i (by omega))
    obtain ⟨⟨s, K, hE', hK, hzj⟩, hB⟩ := key
    simp only [zero_add] at hE' hzj hB
    refine ⟨by omega, fun hpos => ?_, fun ⟨r, hr, hjr⟩ hEq => ?_⟩
    · have hnj := L3 j hj
      have hpos' : (0 : ℤ) < origVal y (revExp bs) j := by
        have : (0 : ℤ) < n := by exact_mod_cast hn
        omega
      have h2 : (1 : ℤ) ≤ 2 ^ s := one_le_pow₀ (by norm_num)
      refine ⟨by nlinarith, hnj, le_trans hnj (by nlinarith)⟩
    · obtain ⟨s', K', hr', hsK', _⟩ := hB ⟨r, by simpa using hr, hjr⟩
      obtain ⟨hE'', _, hz''⟩ := hr'
      have hs0 : s' = 0 := by omega
      rw [hz'', hs0, hsK' hs0]
      simp
  refine ⟨⟨L1, L2⟩, main, fun m t hm hlt h => ?_⟩
  by_contra hc
  have hj : oddSteps m t ≤ bs.sum := not_lt.mp hc
  obtain ⟨b, z, c, hz0, hz, hpos, hm1⟩ := anc t m hm y h
  have := (main _ hj b z hz0 hz).2.1 hpos
  have hzpos := hpos (oddSteps m t) le_rfl
  have h2 : (1 : ℤ) ≤ 2 ^ c := one_le_pow₀ (by norm_num)
  have h3 : (z (oddSteps m t)) ≤ m := by nlinarith
  have : (n : ℤ) ≤ m := le_trans this.2.2 h3
  omega

end Collatz.L4714
