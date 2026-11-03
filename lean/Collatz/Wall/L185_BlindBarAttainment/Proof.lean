/-
Collatz/Wall/L185_BlindBarAttainment/Proof.lean -- proof of claim L185.

Wiki claim: wiki/theory/wall/wallk/L185_blind_bar_attainment (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Word arithmetic at general q (proof section (I), and (V)'s bar):
  the staircase split `sum_split`, the geometric identity
  `(q - 2) barSum + 2^r = q^r` (`geomQ`, `barQ_eq`), letters >= 1 give
  `E_{i-1} >= i` (`le_wE`), hence `barSum <= rho` termwise, with
  equality exactly when every partial sum is `E_{i-1} = i`, i.e. the
  all-ones prefix (`rhoQ_eq_iff`); rho never reads the last letter
  (`rhoQ_congr`).
* Realized chains at general q: the telescoped margin identity
  `2^E = q^r v_0 + rho` (`marginQ`), letters >= 1 by parity
  (`RealizedQ.e_pos`), and the completion equation
  `q^r v_0 + barSum = 2^((r-1) + last letter)` on all-ones-prefix
  chains (`completionQ`).
* The construction (Steps 1-2 of (II), and (V)'s mechanism): a solution
  of the completion equation with `E >= r` unrolls forward as the
  all-ones run `g (i+1) = (q g i + 1)/2`, kept odd by the invariant
  `q^r ((q-2) g_i + 1) = q^i 2^(r-i) ((q-2) 2^(E-r) + 1)` (`gSeq_inv`),
  and the last step lands exactly on `2^(E-r+1)` (`constructQ`).
* q = 3: the bridge to Wall/Common.lean's `Realized` (`realized_iff`);
  the completion equation is `3^r ∣ 2^(L-1) + 1` (`key3`, `comp3`).
* Step 3: `2^(3^s) == -1 mod 3^(s+1)` from Common's LTE-exact
  factorization `exists_exact`, and `2^(2 3^(s-1)) != 1 mod 3^(s+1)`
  (`not_three_pow_dvd`), so `orderOf 2 = 2 3^s` (`orderOf_two`) and
  `2^x == -1` iff `x == 3^s mod 2 3^s` (`two_pow_neg_one_iff`,
  `dvd_iff_modEq`). Step 4: `nu_3(2^(3^s) + 1) = s + 1`
  (`padicValNat_lte`) and `t + 1` exact, positive, prime to 3
  (`tW1_spec`).
* Step 5: the witness solves the completion equation at
  `2j - 1 = 3^(r-1)` (`witness_eq`, `witness_chain`); every
  bar-attaining chain has last letter `L` with `L - 1 >= 3^(r-1)`, so
  its start value is at least the witness (`witness_min`).
* The all-ones-prefix class on the forward Syracuse dynamics: the first
  letter is 1 iff `v == 3 mod 4`, and the class condition shifts one
  2-adic level per step (`padicValNat_three_mul_add_one`, `dvd_shift`,
  `prefix_class`).
* (III): the bar is a member (witness, or the c = -1 one-loop) and a
  lower bound (I), so it is the least realized rho; `gap = 0`.
* (IV): the last-letter progression (`lastLetter`), the exact
  bar-attaining classes (`barClass_iff`) and their unboundedness; the
  (2, 10) class by the margin identity at r = 2 (`class_plus_lower`,
  `class_minus_lower`) with the explicit chains; the sign congruence
  `c rho == 2^E mod 3^r` and its disjointness (`margin_congr`,
  `sign_disjoint`).
* (V): the explicit q = 9 and q = 17 chains; the reduction: the margin
  identity read in `ZMod (q^r)` for one direction, and for the other
  Euler's theorem lifts the exponent above r and `constructQ` builds the
  chain (`reduction`).
-/
import Collatz.Wall.L185_BlindBarAttainment.Statement

namespace Collatz.L185

/-! ### Word arithmetic at general q -/

/-- The bar's geometric sum `sum_{i<r} q^{r-1-i} 2^i`. -/
def barSum (q r : ℕ) : ℕ := ∑ i ∈ Finset.range r, q ^ (r - 1 - i) * 2 ^ i

/-- Peeling the last term off a staircase sum. -/
theorem sum_split (q n : ℕ) (f : ℕ → ℕ) :
    ∑ i ∈ Finset.range (n + 1), q ^ (n + 1 - 1 - i) * f i
      = q * ∑ i ∈ Finset.range n, q ^ (n - 1 - i) * f i + f n := by
  rw [Finset.sum_range_succ, Nat.add_sub_cancel, Nat.sub_self, pow_zero, one_mul,
    Finset.mul_sum]
  congr 1
  refine Finset.sum_congr rfl fun i hi => ?_
  have hlt := Finset.mem_range.mp hi
  have hni : n - i = (n - 1 - i) + 1 := by omega
  rw [hni, pow_succ]
  ring

theorem barSum_succ (q n : ℕ) : barSum q (n + 1) = q * barSum q n + 2 ^ n :=
  sum_split q n (fun i => 2 ^ i)

/-- `(q - 2) * barSum q r + 2^r = q^r`, written with `q = a + 2`. -/
theorem geomQ (a r : ℕ) : a * barSum (a + 2) r + 2 ^ r = (a + 2) ^ r := by
  induction r with
  | zero => simp [barSum]
  | succ n ih =>
    rw [barSum_succ, pow_succ, pow_succ, ← ih]
    ring

theorem barQ_eq {q : ℕ} (hq : 3 ≤ q) (r : ℕ) : barQ q r = barSum q r := by
  obtain ⟨a, rfl⟩ : ∃ a, q = a + 2 := ⟨q - 2, by omega⟩
  have h := geomQ a r
  have ha : 0 < a := by omega
  unfold barQ
  rw [Nat.add_sub_cancel, ← h, Nat.add_sub_cancel, Nat.mul_div_cancel_left _ ha]

theorem bar_eq_barSum (r : ℕ) : bar r = barSum 3 r := by
  have h : barSum 3 r + 2 ^ r = 3 ^ r := geom_bar r
  unfold bar
  rw [← h, Nat.add_sub_cancel]

theorem bar_add (r : ℕ) : bar r + 2 ^ r = 3 ^ r := by
  rw [bar_eq_barSum]
  exact geom_bar r

theorem wE_of_prefix {r : ℕ} {e : ℕ → ℕ} (h : AllOnesPrefix r e) :
    ∀ i < r, wE e i = i := by
  intro i
  induction i with
  | zero => intro _; simp [wE]
  | succ n ih => intro hn; rw [wE_succ, ih (by omega), h n hn]

theorem wE_total {r : ℕ} {e : ℕ → ℕ} (h : AllOnesPrefix r e) (hr : 1 ≤ r) :
    wE e r = (r - 1) + e (r - 1) := by
  obtain ⟨s, rfl⟩ : ∃ s, r = s + 1 := ⟨r - 1, by omega⟩
  rw [wE_succ, wE_of_prefix h s (by omega)]
  simp

theorem prefix_of_wE {r : ℕ} {e : ℕ → ℕ} (h : ∀ i < r, wE e i = i) : AllOnesPrefix r e := by
  intro i hi
  have h1 := h (i + 1) hi
  have h0 := h i (by omega)
  rw [wE_succ, h0] at h1
  omega

theorem le_wE {r : ℕ} {e : ℕ → ℕ} (h : ∀ i < r, 1 ≤ e i) : ∀ i ≤ r, i ≤ wE e i := by
  intro i
  induction i with
  | zero => intro _; simp
  | succ n ih =>
    intro hn
    rw [wE_succ]
    have := ih (by omega)
    have := h n (by omega)
    omega

theorem rhoQ_eq_barSum {q r : ℕ} {e : ℕ → ℕ} (h : AllOnesPrefix r e) :
    rhoQ q r e = barSum q r :=
  Finset.sum_congr rfl fun i hi => by rw [wE_of_prefix h i (Finset.mem_range.mp hi)]

theorem barSum_le_rhoQ {q r : ℕ} {e : ℕ → ℕ} (h : ∀ i < r, 1 ≤ e i) :
    barSum q r ≤ rhoQ q r e :=
  Finset.sum_le_sum fun i hi => Nat.mul_le_mul_left _
    (Nat.pow_le_pow_right (by norm_num) (le_wE h i (Finset.mem_range.mp hi).le))

theorem rhoQ_eq_iff {q r : ℕ} (hq : 1 ≤ q) {e : ℕ → ℕ} (h : ∀ i < r, 1 ≤ e i) :
    rhoQ q r e = barSum q r ↔ AllOnesPrefix r e := by
  constructor
  · intro heq
    have hle : ∀ i ∈ Finset.range r,
        q ^ (r - 1 - i) * 2 ^ i ≤ q ^ (r - 1 - i) * 2 ^ wE e i := fun i hi =>
      Nat.mul_le_mul_left _
        (Nat.pow_le_pow_right (by norm_num) (le_wE h i (Finset.mem_range.mp hi).le))
    unfold rhoQ barSum at heq
    have hall := (Finset.sum_eq_sum_iff_of_le hle).mp heq.symm
    refine prefix_of_wE fun i hi => ?_
    have hi' := hall i (Finset.mem_range.mpr hi)
    have hpos : 0 < q ^ (r - 1 - i) := by positivity
    have h2 : 2 ^ i = 2 ^ wE e i := Nat.eq_of_mul_eq_mul_left hpos hi'
    exact (Nat.pow_right_injective (le_refl 2) h2).symm
  · exact rhoQ_eq_barSum

theorem rhoQ_congr {q r : ℕ} {e e' : ℕ → ℕ} (h : ∀ i, i + 1 < r → e i = e' i) :
    rhoQ q r e = rhoQ q r e' := by
  refine Finset.sum_congr rfl fun i hi => ?_
  have hi := Finset.mem_range.mp hi
  have : wE e i = wE e' i := Finset.sum_congr rfl fun k hk => by
    have := Finset.mem_range.mp hk
    exact h k (by omega)
  rw [this]

/-! ### Realized chains at general q: margin, letters, construction -/

theorem marginQ_prefix {q r : ℕ} {v e : ℕ → ℕ} (h : RealizedQ q r v e) :
    ∀ k ≤ r, 2 ^ wE e k * v k
      = q ^ k * v 0 + ∑ i ∈ Finset.range k, q ^ (k - 1 - i) * 2 ^ wE e i := by
  intro k
  induction k with
  | zero => intro _; simp [wE]
  | succ n ih =>
    intro hn
    have hstep := h.2.2 n (by omega)
    have ihn := ih (by omega)
    rw [sum_split, wE_succ, pow_add, mul_assoc, ← hstep, pow_succ]
    calc 2 ^ wE e n * (q * v n + 1) = q * (2 ^ wE e n * v n) + 2 ^ wE e n := by ring
    _ = _ := by rw [ihn]; ring

theorem marginQ {q r : ℕ} {v e : ℕ → ℕ} (h : RealizedQ q r v e) :
    2 ^ wE e r = q ^ r * v 0 + rhoQ q r e := by
  have hm := marginQ_prefix h r le_rfl
  rw [h.2.1, mul_one] at hm
  exact hm

theorem RealizedQ.e_pos {q r : ℕ} {v e : ℕ → ℕ} (h : RealizedQ q r v e) (hq : Odd q)
    {i : ℕ} (hi : i < r) : 1 ≤ e i := by
  by_contra h0
  have he : e i = 0 := by omega
  have hstep := h.2.2 i hi
  rw [he, pow_zero, one_mul] at hstep
  have h1 : Even (q * v i + 1) := (hq.mul (h.1 i hi.le)).add_one
  rw [hstep] at h1
  exact (Nat.not_even_iff_odd.mpr (h.1 (i + 1) hi)) h1

/-- The forward all-ones run from `v0`: `g (i+1) = (q g i + 1)/2`. -/
def gSeq (q v0 : ℕ) : ℕ → ℕ
  | 0 => v0
  | i + 1 => (q * gSeq q v0 i + 1) / 2

/-- The candidate chain: the all-ones run below index `r`, then 1. -/
def chainOf (q r v0 : ℕ) : ℕ → ℕ := fun i => if i < r then gSeq q v0 i else 1

theorem odd_of_inv {a r i K g : ℕ} (ha : Odd a)
    (h : (a + 2) ^ r * (a * g + 1) = (a + 2) ^ i * 2 ^ (r - i) * K) (hi : i < r) :
    Odd g := by
  have hev : Even ((a + 2) ^ r * (a * g + 1)) := by
    rw [h]
    have h2 : 2 ^ (r - i) = 2 * 2 ^ (r - i - 1) := by
      rw [← pow_succ']
      congr 1
      omega
    rw [h2]
    exact ⟨(a + 2) ^ i * 2 ^ (r - i - 1) * K, by ring⟩
  have hq : Odd ((a + 2) ^ r) := (ha.add_even even_two).pow
  rcases Nat.even_mul.mp hev with h1 | h1
  · exact absurd h1 (Nat.not_even_iff_odd.mpr hq)
  · have h3 : Odd (a * g) := Nat.not_even_iff_odd.mp (Nat.even_add_one.mp h1)
    exact (Nat.odd_mul.mp h3).2

theorem gSeq_inv {a r K v0 : ℕ} (ha : Odd a)
    (hbase : (a + 2) ^ r * (a * v0 + 1) = 2 ^ r * K) :
    ∀ i < r, (a + 2) ^ r * (a * gSeq (a + 2) v0 i + 1) = (a + 2) ^ i * 2 ^ (r - i) * K := by
  intro i
  induction i with
  | zero => intro _; simpa [gSeq] using hbase
  | succ n ih =>
    intro hn
    have ihn := ih (by omega)
    have hodd : Odd (gSeq (a + 2) v0 n) := odd_of_inv ha ihn (by omega)
    have hq : Odd (a + 2) := ha.add_even even_two
    have h2 : 2 * gSeq (a + 2) v0 (n + 1) = (a + 2) * gSeq (a + 2) v0 n + 1 :=
      Nat.two_mul_div_two_of_even (hq.mul hodd).add_one
    have hrn : 2 ^ (r - n) = 2 * 2 ^ (r - (n + 1)) := by
      rw [← pow_succ']
      congr 1
      omega
    apply Nat.eq_of_mul_eq_mul_left (show 0 < 2 by norm_num)
    calc 2 * ((a + 2) ^ r * (a * gSeq (a + 2) v0 (n + 1) + 1))
        = (a + 2) ^ r * (a * (2 * gSeq (a + 2) v0 (n + 1)) + 2) := by ring
    _ = (a + 2) ^ r * (a * ((a + 2) * gSeq (a + 2) v0 n + 1) + 2) := by rw [h2]
    _ = (a + 2) * ((a + 2) ^ r * (a * gSeq (a + 2) v0 n + 1)) := by ring
    _ = (a + 2) * ((a + 2) ^ n * 2 ^ (r - n) * K) := by rw [ihn]
    _ = 2 * ((a + 2) ^ (n + 1) * 2 ^ (r - (n + 1)) * K) := by rw [hrn]; ring

/-- The construction: a start value solving the completion equation
`q^r v0 + barSum = 2^E` (with `E >= r`) realizes the word
`(1, ..., 1, E - r + 1)`. -/
theorem constructQ {q r E v0 : ℕ} (hq : Odd q) (hq3 : 3 ≤ q) (hr : 1 ≤ r) (hE : r ≤ E)
    (h : q ^ r * v0 + barSum q r = 2 ^ E) :
    RealizedQ q r (chainOf q r v0) (onesThen r (E - r + 1)) ∧ chainOf q r v0 0 = v0 := by
  obtain ⟨a, rfl⟩ : ∃ a, q = a + 2 := ⟨q - 2, by omega⟩
  have ha : Odd a := by
    obtain ⟨k, hk⟩ := hq
    exact ⟨k - 1, by omega⟩
  have hapos : 0 < a := ha.pos
  have hgeom := geomQ a r
  have h2E : 2 ^ E = 2 ^ r * 2 ^ (E - r) := by
    rw [← pow_add]
    congr 1
    omega
  have hbase : (a + 2) ^ r * (a * v0 + 1) = 2 ^ r * (a * 2 ^ (E - r) + 1) := by
    calc (a + 2) ^ r * (a * v0 + 1) = a * ((a + 2) ^ r * v0) + (a + 2) ^ r := by ring
    _ = a * ((a + 2) ^ r * v0) + (a * barSum (a + 2) r + 2 ^ r) := by rw [hgeom]
    _ = a * ((a + 2) ^ r * v0 + barSum (a + 2) r) + 2 ^ r := by ring
    _ = a * 2 ^ E + 2 ^ r := by rw [h]
    _ = 2 ^ r * (a * 2 ^ (E - r) + 1) := by rw [h2E]; ring
  have inv := gSeq_inv ha hbase
  have hq' : Odd (a + 2) := ha.add_even even_two
  refine ⟨⟨fun i hi => ?_, by simp [chainOf], fun i hi => ?_⟩, by simp [chainOf, show 0 < r by omega, gSeq]⟩
  · by_cases hir : i < r
    · simp only [chainOf, hir, ↓reduceIte]
      exact odd_of_inv ha (inv i hir) hir
    · simp only [chainOf, hir, ↓reduceIte]
      exact odd_one
  · have hodd : Odd (gSeq (a + 2) v0 i) := odd_of_inv ha (inv i hi) hi
    by_cases hi1 : i + 1 < r
    · simp only [chainOf, hi, hi1, ↓reduceIte, onesThen, pow_one]
      exact (Nat.two_mul_div_two_of_even (hq'.mul hodd).add_one).symm
    · simp only [chainOf, hi, hi1, ↓reduceIte, onesThen, mul_one]
      have hinv := inv i hi
      have hri : r - i = 1 := by omega
      have hr' : (a + 2) ^ r = (a + 2) ^ i * (a + 2) := by
        rw [← pow_succ]
        congr 1
        omega
      rw [hri, hr', pow_one] at hinv
      have hpos : 0 < (a + 2) ^ i := by positivity
      have hk : (a + 2) * (a * gSeq (a + 2) v0 i + 1) = 2 * (a * 2 ^ (E - r) + 1) := by
        apply Nat.eq_of_mul_eq_mul_left hpos
        linarith [hinv]
      have hk2 : a * ((a + 2) * gSeq (a + 2) v0 i + 1) = a * 2 ^ (E - r + 1) := by
        rw [pow_succ]
        nlinarith [hk]
      exact Nat.eq_of_mul_eq_mul_left hapos hk2

/-- On a realized chain with all-ones prefix, the start value solves
the completion equation `q^r v0 + barSum = 2^((r-1) + last letter)`. -/
theorem completionQ {q r : ℕ} {v e : ℕ → ℕ} (h : RealizedQ q r v e) (hp : AllOnesPrefix r e)
    (hr : 1 ≤ r) : q ^ r * v 0 + barSum q r = 2 ^ (r - 1 + e (r - 1)) := by
  rw [← wE_total hp hr, ← rhoQ_eq_barSum hp]
  exact (marginQ h).symm

theorem onesThen_prefix (r L : ℕ) : AllOnesPrefix r (onesThen r L) := fun i hi => by
  simp [onesThen, hi]

theorem onesThen_last {r L : ℕ} (hr : 1 ≤ r) : onesThen r L (r - 1) = L := by
  simp only [onesThen]
  split_ifs with h
  · omega
  · rfl

/-! ### The q = 3 bridge and the completion congruence -/

theorem realized_iff {r : ℕ} {v e : ℕ → ℕ} : Realized 1 r v e ↔ RealizedQ 3 r v e := by
  refine and_congr Iff.rfl (and_congr Iff.rfl (forall₂_congr fun i _ => ?_))
  constructor <;> intro h <;> exact_mod_cast h

theorem rho_eq_rhoQ (r : ℕ) (e : ℕ → ℕ) : rho r e = rhoQ 3 r e := rfl

/-- The q = 3 completion equation is the congruence `3^r ∣ 2^(L-1) + 1`. -/
theorem key3 {r L : ℕ} (hr : 1 ≤ r) (hL : 1 ≤ L) :
    (∃ v0, 3 ^ r * v0 + barSum 3 r = 2 ^ (r - 1 + L)) ↔ 3 ^ r ∣ 2 ^ (L - 1) + 1 := by
  have hg : barSum 3 r + 2 ^ r = 3 ^ r := geom_bar r
  have hpow : 2 ^ (r - 1 + L) = 2 ^ r * 2 ^ (L - 1) := by
    rw [← pow_add]
    congr 1
    omega
  constructor
  · rintro ⟨v0, hv⟩
    have h1 : 3 ^ r * (v0 + 1) = 2 ^ r * (2 ^ (L - 1) + 1) := by
      calc 3 ^ r * (v0 + 1) = 3 ^ r * v0 + (barSum 3 r + 2 ^ r) := by rw [hg]; ring
      _ = 2 ^ (r - 1 + L) + 2 ^ r := by rw [← hv]; ring
      _ = _ := by rw [hpow]; ring
    have hcop : Nat.Coprime (3 ^ r) (2 ^ r) := Nat.Coprime.pow r r (by norm_num)
    exact (Nat.Coprime.dvd_mul_left hcop).mp ⟨v0 + 1, h1.symm⟩
  · rintro ⟨t, ht⟩
    have htpos : 0 < t := by
      rcases Nat.eq_zero_or_pos t with h0 | h0
      · rw [h0] at ht
        simp at ht
      · exact h0
    have h1 : 0 < 2 ^ r * t := Nat.mul_pos (by positivity) htpos
    refine ⟨2 ^ r * t - 1, ?_⟩
    have hv : 2 ^ r * t - 1 + 1 = 2 ^ r * t := by omega
    apply Nat.add_right_cancel (m := 2 ^ r)
    calc 3 ^ r * (2 ^ r * t - 1) + barSum 3 r + 2 ^ r
        = 3 ^ r * (2 ^ r * t - 1) + 3 ^ r := by rw [add_assoc, hg]
    _ = 3 ^ r * (2 ^ r * t - 1 + 1) := by ring
    _ = 2 ^ r * (3 ^ r * t) := by rw [hv]; ring
    _ = 2 ^ (r - 1 + L) + 2 ^ r := by rw [← ht, hpow]; ring

/-- Completion into 1 at q = 3, last letter `L >= 1`. -/
theorem comp3 {r L : ℕ} (hr : 1 ≤ r) (hL : 1 ≤ L) :
    (∃ v, Realized 1 r v (onesThen r L)) ↔ 3 ^ r ∣ 2 ^ (L - 1) + 1 := by
  rw [← key3 hr hL]
  constructor
  · rintro ⟨v, hv⟩
    refine ⟨v 0, ?_⟩
    have := completionQ (realized_iff.mp hv) (onesThen_prefix r L) hr
    rwa [onesThen_last hr] at this
  · rintro ⟨v0, hv0⟩
    have hc := constructQ (q := 3) (E := r - 1 + L) ⟨1, rfl⟩ le_rfl hr (by omega) hv0
    have hL' : r - 1 + L - r + 1 = L := by omega
    rw [hL'] at hc
    exact ⟨chainOf 3 r v0, realized_iff.mpr hc.1⟩

/-! ### 2 is a primitive root mod 3^r; LTE -/

theorem modEq_neg_one_iff (a m : ℕ) : (a : ℤ) ≡ -1 [ZMOD (m : ℤ)] ↔ m ∣ a + 1 := by
  rw [Int.modEq_iff_dvd, show (-1 : ℤ) - a = -((a + 1 : ℕ) : ℤ) by push_cast; ring, dvd_neg,
    Int.natCast_dvd_natCast]

theorem two_pow_zmod_neg_one (s : ℕ) : (2 : ZMod (3 ^ (s + 1))) ^ 3 ^ s = -1 := by
  obtain ⟨u, hu, -⟩ := exists_exact s
  have h : ((2 ^ 3 ^ s + 1 : ℕ) : ZMod (3 ^ (s + 1))) = 0 := by
    rw [hu, Nat.cast_mul, ZMod.natCast_self, zero_mul]
  push_cast at h
  exact eq_neg_of_add_eq_zero_left h

theorem not_three_pow_dvd (n : ℕ) : ¬ 3 ^ (n + 1 + 1) ∣ 2 ^ (2 * 3 ^ n) - 1 := by
  obtain ⟨u, hu, hu3⟩ := exists_exact n
  have hw : 2 ^ (2 * 3 ^ n) = (2 ^ 3 ^ n) ^ 2 := by rw [← pow_mul, mul_comm]
  have hw1 : 1 ≤ 2 ^ 3 ^ n := Nat.one_le_two_pow
  rw [hw]
  generalize 2 ^ 3 ^ n = w at hu hw1 ⊢
  obtain ⟨m, rfl⟩ : ∃ m, w = m + 1 := ⟨w - 1, by omega⟩
  intro hd
  have hsq : (m + 1) ^ 2 - 1 = m * (m + 1 + 1) := by
    rw [show (m + 1) ^ 2 = m * (m + 1 + 1) + 1 by ring, Nat.add_sub_cancel]
  rw [hsq, hu] at hd
  have hd' : 3 ^ (n + 1) * 3 ∣ 3 ^ (n + 1) * (m * u) := by
    rw [← pow_succ]
    obtain ⟨k, hk⟩ := hd
    exact ⟨k, by rw [← hk]; ring⟩
  have h3 := (Nat.mul_dvd_mul_iff_left (by positivity)).mp hd'
  have hm2 : 3 ∣ m + 1 + 1 := by
    rw [hu, pow_succ]
    exact ⟨3 ^ n * u, by ring⟩
  rcases (Nat.Prime.dvd_mul Nat.prime_three).mp h3 with h | h
  · omega
  · exact hu3 h

theorem orderOf_two (s : ℕ) : orderOf (2 : ZMod (3 ^ (s + 1))) = 2 * 3 ^ s := by
  have h1 := two_pow_zmod_neg_one s
  have hne : (-1 : ZMod (3 ^ (s + 1))) ≠ 1 := by
    have : Fact (2 < 3 ^ (s + 1)) := ⟨by
      have := Nat.one_le_pow s 3 (by norm_num)
      rw [pow_succ]
      omega⟩
    exact ZMod.neg_one_ne_one
  have h2 : (2 : ZMod (3 ^ (s + 1))) ^ (2 * 3 ^ s) = 1 := by
    rw [mul_comm, pow_mul, h1]
    norm_num
  have hd : orderOf (2 : ZMod (3 ^ (s + 1))) ∣ 2 * 3 ^ s := orderOf_dvd_of_pow_eq_one h2
  have h2d : 2 ∣ orderOf (2 : ZMod (3 ^ (s + 1))) := by
    by_contra hn
    have hcop : Nat.Coprime (orderOf (2 : ZMod (3 ^ (s + 1)))) 2 :=
      Nat.coprime_comm.mp ((Nat.Prime.coprime_iff_not_dvd Nat.prime_two).mpr hn)
    have h3 : orderOf (2 : ZMod (3 ^ (s + 1))) ∣ 3 ^ s :=
      (Nat.Coprime.dvd_mul_left hcop).mp hd
    exact hne (h1.symm.trans (orderOf_dvd_iff_pow_eq_one.mp h3))
  have h3d : 3 ^ s ∣ orderOf (2 : ZMod (3 ^ (s + 1))) := by
    rcases s with _ | n
    · simp
    · have := Fact.mk Nat.prime_three
      have hy : orderOf ((2 : ZMod (3 ^ (n + 1 + 1))) ^ 2) = 3 ^ (n + 1) := by
        apply orderOf_eq_prime_pow
        · intro hx
          have hc : ((2 ^ (2 * 3 ^ n) : ℕ) : ZMod (3 ^ (n + 1 + 1)))
              = ((1 : ℕ) : ZMod (3 ^ (n + 1 + 1))) := by
            push_cast
            rw [pow_mul]
            exact hx
          rw [ZMod.natCast_eq_natCast_iff] at hc
          exact not_three_pow_dvd n ((Nat.modEq_iff_dvd' Nat.one_le_two_pow).mp hc.symm)
        · rw [← pow_mul]
          exact h2
      rw [← hy]
      apply orderOf_dvd_of_pow_eq_one
      rw [← pow_mul, mul_comm, pow_mul, pow_orderOf_eq_one, one_pow]
  have hcop : Nat.Coprime 2 (3 ^ s) := Nat.Coprime.pow_right _ (by norm_num)
  exact Nat.dvd_antisymm hd (hcop.mul_dvd_of_dvd_of_dvd h2d h3d)

theorem two_pow_neg_one_iff (s x : ℕ) :
    (2 : ℤ) ^ x ≡ -1 [ZMOD 3 ^ (s + 1)] ↔ x ≡ 3 ^ s [MOD 2 * 3 ^ s] := by
  have hc : ((3 ^ (s + 1) : ℕ) : ℤ) = (3 : ℤ) ^ (s + 1) := by push_cast; rfl
  rw [← hc, ← ZMod.intCast_eq_intCast_iff]
  push_cast
  have hfin : IsOfFinOrder (2 : ZMod (3 ^ (s + 1))) :=
    orderOf_pos_iff.mp (by rw [orderOf_two s]; positivity)
  rw [← two_pow_zmod_neg_one s, hfin.pow_eq_pow_iff_modEq, orderOf_two s]

/-- The completion congruence in divisibility form. -/
theorem dvd_iff_modEq {r : ℕ} (hr : 1 ≤ r) (x : ℕ) :
    3 ^ r ∣ 2 ^ x + 1 ↔ x ≡ 3 ^ (r - 1) [MOD 2 * 3 ^ (r - 1)] := by
  obtain ⟨s, rfl⟩ : ∃ s, r = s + 1 := ⟨r - 1, by omega⟩
  rw [Nat.add_sub_cancel, ← two_pow_neg_one_iff, ← modEq_neg_one_iff]
  push_cast
  rfl

theorem padicValNat_lte (s : ℕ) : padicValNat 3 (2 ^ 3 ^ s + 1) = s + 1 := by
  have := Fact.mk Nat.prime_three
  obtain ⟨u, hu, hu3⟩ := exists_exact s
  have hu0 : u ≠ 0 := by
    rintro rfl
    exact hu3 (dvd_zero 3)
  rw [hu, padicValNat.mul (by positivity) hu0, padicValNat.prime_pow,
    padicValNat.eq_zero_of_not_dvd hu3]

theorem tW1_spec {r : ℕ} (hr : 1 ≤ r) :
    3 ^ r * tW1 r = 2 ^ 3 ^ (r - 1) + 1 ∧ 0 < tW1 r ∧ ¬ 3 ∣ tW1 r := by
  obtain ⟨s, rfl⟩ : ∃ s, r = s + 1 := ⟨r - 1, by omega⟩
  obtain ⟨u, hu, hu3⟩ := exists_exact s
  have ht : tW1 (s + 1) = u := by
    unfold tW1
    rw [Nat.add_sub_cancel, hu, Nat.mul_div_cancel_left _ (by positivity)]
  rw [ht, Nat.add_sub_cancel, hu]
  refine ⟨rfl, ?_, hu3⟩
  rcases Nat.eq_zero_or_pos u with h0 | h0
  · subst h0
    exact absurd (dvd_zero 3) hu3
  · exact h0

theorem jW_spec (r : ℕ) : 2 * jW r = 3 ^ (r - 1) + 1 := by
  obtain ⟨k, hk⟩ : Odd (3 ^ (r - 1)) := Odd.pow (by decide)
  unfold jW
  rw [hk]
  omega

/-! ### The witness family -/

theorem witness_eq {r : ℕ} (hr : 1 ≤ r) :
    3 ^ r * witness r + barSum 3 r = 2 ^ (r - 1 + 2 * jW r) := by
  obtain ⟨ht, htpos, -⟩ := tW1_spec hr
  have hg : barSum 3 r + 2 ^ r = 3 ^ r := geom_bar r
  have hj := jW_spec r
  have hE : r - 1 + 2 * jW r = r + 3 ^ (r - 1) := by omega
  have h1 : 0 < 2 ^ r * tW1 r := Nat.mul_pos (by positivity) htpos
  have hw : witness r + 1 = 2 ^ r * tW1 r := by unfold witness; omega
  apply Nat.add_right_cancel (m := 2 ^ r)
  calc 3 ^ r * witness r + barSum 3 r + 2 ^ r = 3 ^ r * (witness r + 1) := by
        rw [add_assoc, hg]; ring
  _ = 2 ^ r * (3 ^ r * tW1 r) := by rw [hw]; ring
  _ = 2 ^ (r - 1 + 2 * jW r) + 2 ^ r := by rw [ht, hE, pow_add]; ring

theorem witness_chain {r : ℕ} (hr : 1 ≤ r) :
    ∃ v : ℕ → ℕ, v 0 = witness r ∧ Realized 1 r v (onesThen r (2 * jW r)) ∧
      rho r (onesThen r (2 * jW r)) = bar r := by
  have hj1 : 1 ≤ jW r := by
    have h := jW_spec r
    generalize 3 ^ (r - 1) = P at h
    omega
  have hc := constructQ (q := 3) (E := r - 1 + 2 * jW r) ⟨1, rfl⟩ le_rfl hr (by omega)
    (witness_eq hr)
  have hL : r - 1 + 2 * jW r - r + 1 = 2 * jW r := by omega
  rw [hL] at hc
  refine ⟨chainOf 3 r (witness r), hc.2, realized_iff.mpr hc.1, ?_⟩
  rw [rho_eq_rhoQ, rhoQ_eq_barSum (onesThen_prefix r _), bar_eq_barSum]

/-- Letters of realized chains at the family pair are positive. -/
theorem letters_pos {c : ℤ} (hc : c = 1 ∨ c = -1) {r : ℕ} {v e : ℕ → ℕ}
    (h : Realized c r v e) : ∀ i < r, 1 ≤ e i := by
  have hodd : Odd c := by
    rcases hc with rfl | rfl
    · exact odd_one
    · exact ⟨-1, by norm_num⟩
  exact fun i hi => h.e_pos hodd hi

theorem bar_iff {r : ℕ} {e : ℕ → ℕ} (h : ∀ i < r, 1 ≤ e i) :
    rho r e = bar r ↔ AllOnesPrefix r e := by
  rw [rho_eq_rhoQ, bar_eq_barSum]
  exact rhoQ_eq_iff (by norm_num) h

/-- The witness is the least start value among realized c = +1
bar-attaining chains. -/
theorem witness_min {r : ℕ} (hr : 1 ≤ r) {v e : ℕ → ℕ} (h : Realized 1 r v e)
    (hb : rho r e = bar r) : witness r ≤ v 0 := by
  have hpos := letters_pos (Or.inl rfl) h
  have hp := (bar_iff hpos).mp hb
  have hcomp := completionQ (realized_iff.mp h) hp hr
  have hL : 1 ≤ e (r - 1) := hpos (r - 1) (by omega)
  have hdvd := (key3 hr hL).mp ⟨v 0, hcomp⟩
  have hmod := (dvd_iff_modEq hr _).mp hdvd
  have hlt : 3 ^ (r - 1) < 2 * 3 ^ (r - 1) := by
    have := Nat.one_le_pow (r - 1) 3 (by norm_num)
    omega
  have hge : 3 ^ (r - 1) ≤ e (r - 1) - 1 := by
    have h1 : (e (r - 1) - 1) % (2 * 3 ^ (r - 1)) = 3 ^ (r - 1) := by
      rw [hmod, Nat.mod_eq_of_lt hlt]
    have h2 := Nat.mod_le (e (r - 1) - 1) (2 * 3 ^ (r - 1))
    omega
  have hj := jW_spec r
  have hle : 2 ^ (r - 1 + 2 * jW r) ≤ 2 ^ (r - 1 + e (r - 1)) :=
    Nat.pow_le_pow_right (by norm_num) (by omega)
  have hw := witness_eq hr
  have : 3 ^ r * witness r ≤ 3 ^ r * v 0 := by omega
  exact Nat.le_of_mul_le_mul_left this (by positivity)

/-! ### The all-ones-prefix class on the forward Syracuse dynamics -/

theorem padicValNat_three_mul_add_one {v : ℕ} (hv : Odd v) :
    padicValNat 2 (3 * v + 1) = 1 ↔ v % 4 = 3 := by
  have := Fact.mk Nat.prime_two
  obtain ⟨k, hk⟩ := hv
  constructor
  · intro h
    by_contra hne
    have h4 : 2 ^ 2 ∣ 3 * v + 1 := Nat.dvd_of_mod_eq_zero (by omega)
    have := (padicValNat_dvd_iff_le (by omega)).mp h4
    omega
  · intro h
    have hw : 3 * v + 1 = 2 * ((3 * v + 1) / 2) := by omega
    have hodd : ¬ 2 ∣ (3 * v + 1) / 2 := by omega
    rw [hw, padicValNat.mul (by norm_num) (by omega), padicValNat.self (by norm_num),
      padicValNat.eq_zero_of_not_dvd hodd]

theorem syracuse_of_one {v : ℕ} (h : padicValNat 2 (3 * v + 1) = 1) :
    syracuse v = (3 * v + 1) / 2 := by
  unfold syracuse oddPart
  rw [h, pow_one]

theorem dvd_shift {n v : ℕ} (hv : v % 4 = 3) :
    2 ^ (n + 1) ∣ (3 * v + 1) / 2 + 1 ↔ 2 ^ (n + 1 + 1) ∣ v + 1 := by
  obtain ⟨m, hm⟩ : ∃ m, v + 1 = 2 * m := ⟨(v + 1) / 2, by omega⟩
  have h1 : (3 * v + 1) / 2 + 1 = 3 * m := by omega
  rw [h1, hm, pow_succ' 2 (n + 1), Nat.mul_dvd_mul_iff_left (by norm_num)]
  exact Nat.Coprime.dvd_mul_left (Nat.Coprime.pow_left _ (by norm_num))

theorem prefix_class (n : ℕ) : ∀ v : ℕ, Odd v →
    ((∀ i, i + 1 < n + 1 → padicValNat 2 (3 * syracuse^[i] v + 1) = 1) ↔
      2 ^ (n + 1) ∣ v + 1) := by
  induction n with
  | zero =>
    intro v hv
    obtain ⟨k, hk⟩ := hv
    simp only [zero_add, pow_one]
    constructor
    · intro _
      exact ⟨k + 1, by omega⟩
    · intro _ i hi
      omega
  | succ n ih =>
    intro v hv
    constructor
    · intro h
      have h0 := h 0 (by omega)
      simp only [Function.iterate_zero, id] at h0
      have h4 := (padicValNat_three_mul_add_one hv).mp h0
      have hs := syracuse_of_one h0
      have hodd' : Odd ((3 * v + 1) / 2) := Nat.odd_iff.mpr (by omega)
      have := (ih _ hodd').mp fun i hi => by
        have := h (i + 1) (by omega)
        rwa [Function.iterate_succ_apply, hs] at this
      exact (dvd_shift h4).mp this
    · intro hd
      have h4' : 4 ∣ v + 1 :=
        dvd_trans (pow_dvd_pow 2 (by omega : 2 ≤ n + 1 + 1)) hd
      have h4 : v % 4 = 3 := by omega
      have h0 := (padicValNat_three_mul_add_one hv).mpr h4
      have hs := syracuse_of_one h0
      have hodd' : Odd ((3 * v + 1) / 2) := Nat.odd_iff.mpr (by omega)
      have hrest := (ih _ hodd').mpr ((dvd_shift h4).mpr hd)
      intro i hi
      rcases i with _ | i
      · simpa using h0
      · rw [Function.iterate_succ_apply, hs]
        exact hrest i (by omega)

/-! ### (III) the gap object; (IV) floors -/

theorem realizedRhos_least (c : ℤ) (hc : c = 1 ∨ c = -1) (r : ℕ)
    (hmem : bar r ∈ realizedRhos c r) : IsLeast (realizedRhos c r) (bar r) := by
  refine ⟨hmem, ?_⟩
  rintro ρ ⟨v, e, h, rfl⟩
  rw [rho_eq_rhoQ, bar_eq_barSum]
  exact barSum_le_rhoQ (letters_pos hc h)

theorem gap_zero {c : ℤ} {r : ℕ} (h : IsLeast (realizedRhos c r) (bar r)) : gap c r = 0 := by
  unfold gap
  rw [h.csInf_eq]
  have := bar_add r
  have hz : ((bar r : ℕ) : ℤ) + 2 ^ r = 3 ^ r := by exact_mod_cast this
  linarith

theorem bar_mem_plus (r : ℕ) : bar r ∈ realizedRhos 1 r := by
  rcases Nat.eq_zero_or_pos r with rfl | hr
  · exact ⟨fun _ => 1, fun _ => 1, ⟨fun _ _ => odd_one, rfl, fun i hi => absurd hi (by omega)⟩,
      by simp [bar]⟩
  · obtain ⟨v, -, hv, hb⟩ := witness_chain hr
    exact ⟨v, _, hv, hb⟩

theorem bar_mem_minus (r : ℕ) : bar r ∈ realizedRhos (-1) r := by
  refine ⟨fun _ => 1, fun _ => 1, oneLoop_realized r, ?_⟩
  rw [bar_iff (fun _ _ => le_rfl)]
  exact fun _ _ => rfl

theorem lastLetter {r : ℕ} (hr : 1 ≤ r) (L : ℕ) :
    (∃ v : ℕ → ℕ, Realized 1 r v (onesThen r L)) ↔
      ∃ j : ℕ, L = 2 * j ∧ 1 ≤ j ∧ 2 * j - 1 ≡ 3 ^ (r - 1) [MOD 2 * 3 ^ (r - 1)] := by
  constructor
  · rintro ⟨v, hv⟩
    have hL : 1 ≤ L := by
      have := letters_pos (Or.inl rfl) hv (r - 1) (by omega)
      rwa [onesThen_last hr] at this
    have hmod := (dvd_iff_modEq hr _).mp ((comp3 hr hL).mp ⟨v, hv⟩)
    have h2 : (L - 1) % 2 = 3 ^ (r - 1) % 2 := Nat.ModEq.of_mul_right (3 ^ (r - 1)) hmod
    have h3 : 3 ^ (r - 1) % 2 = 1 := Nat.odd_iff.mp (Odd.pow (by decide))
    refine ⟨L / 2, by omega, by omega, ?_⟩
    have : 2 * (L / 2) - 1 = L - 1 := by omega
    rw [this]
    exact hmod
  · rintro ⟨j, rfl, hj, hmod⟩
    exact (comp3 hr (by omega)).mpr ((dvd_iff_modEq hr _).mpr hmod)

theorem barClass_iff {r : ℕ} (hr : 1 ≤ r) (E : ℕ) :
    BarAttainingClass r E ↔ r ≤ E ∧ E - r ≡ 3 ^ (r - 1) [MOD 2 * 3 ^ (r - 1)] := by
  constructor
  · rintro ⟨v, e, h, hE, hb⟩
    have hpos := letters_pos (Or.inl rfl) h
    have hp := (bar_iff hpos).mp hb
    have hcomp := completionQ (realized_iff.mp h) hp hr
    have hL : 1 ≤ e (r - 1) := hpos (r - 1) (by omega)
    have hmod := (dvd_iff_modEq hr _).mp ((key3 hr hL).mp ⟨v 0, hcomp⟩)
    have hEt := wE_total hp hr
    refine ⟨by omega, ?_⟩
    have : E - r = e (r - 1) - 1 := by omega
    rw [this]
    exact hmod
  · rintro ⟨hrE, hmod⟩
    have hL : 1 ≤ E - r + 1 := by omega
    have hmod' : E - r + 1 - 1 ≡ 3 ^ (r - 1) [MOD 2 * 3 ^ (r - 1)] := by
      rw [Nat.add_sub_cancel]
      exact hmod
    obtain ⟨v, hv⟩ := (comp3 hr hL).mpr ((dvd_iff_modEq hr _).mpr hmod')
    refine ⟨v, _, hv, ?_, ?_⟩
    · rw [wE_total (onesThen_prefix r _) hr, onesThen_last hr]
      omega
    · rw [bar_iff (letters_pos (Or.inl rfl) hv)]
      exact onesThen_prefix r _

theorem barClass_unbounded {r : ℕ} (hr : 1 ≤ r) (N : ℕ) :
    ∃ E : ℕ, N ≤ E ∧ BarAttainingClass r E := by
  have hM : 1 ≤ 2 * 3 ^ (r - 1) := by
    have := Nat.one_le_pow (r - 1) 3 (by norm_num)
    omega
  refine ⟨r + 3 ^ (r - 1) + N * (2 * 3 ^ (r - 1)), ?_, (barClass_iff hr _).mpr ⟨by omega, ?_⟩⟩
  · have := Nat.le_mul_of_pos_right N hM
    omega
  · have : r + 3 ^ (r - 1) + N * (2 * 3 ^ (r - 1)) - r
        = 3 ^ (r - 1) + N * (2 * 3 ^ (r - 1)) := by omega
    rw [this]
    exact Nat.add_mul_mod_self_right _ _ _

/-- Two-step words: `wE` and `rho` at length 2. -/
theorem wE_two (e : ℕ → ℕ) : wE e 2 = e 0 + e 1 := by
  simp [wE, Finset.sum_range_succ]

theorem rho_two (e : ℕ → ℕ) : rho 2 e = 3 + 2 ^ e 0 := by
  simp [rho, wE, Finset.sum_range_succ]

theorem class_plus_lower {v e : ℕ → ℕ} (h : Realized 1 2 v e) (hE : wE e 2 = 10) :
    7 ≤ rho 2 e := by
  have hm := margin h
  rw [hE, rho_two] at hm
  have h0 := letters_pos (Or.inl rfl) h 0 (by norm_num)
  rw [rho_two]
  by_cases h1 : e 0 = 1
  · rw [h1] at hm
    norm_num at hm
    omega
  · have : 2 ^ 2 ≤ 2 ^ e 0 := Nat.pow_le_pow_right (by norm_num) (by omega)
    omega

theorem class_minus_lower {v e : ℕ → ℕ} (h : Realized (-1) 2 v e) (hE : wE e 2 = 10) :
    11 ≤ rho 2 e := by
  have hm := margin h
  rw [hE, rho_two] at hm
  have h0 := letters_pos (Or.inr rfl) h 0 (by norm_num)
  rw [rho_two]
  by_cases h1 : e 0 = 1
  · rw [h1] at hm
    norm_num at hm
    omega
  · by_cases h2 : e 0 = 2
    · rw [h2] at hm
      norm_num at hm
      omega
    · have : 2 ^ 3 ≤ 2 ^ e 0 := Nat.pow_le_pow_right (by norm_num) (by omega)
      omega

theorem chain_plus : Realized 1 2 (ofList [113, 85, 1]) (ofList [2, 8]) := by
  refine ⟨fun i hi => ?_, rfl, fun i hi => ?_⟩
  · interval_cases i <;> decide
  · interval_cases i <;> norm_num [ofList]

theorem chain_minus : Realized (-1) 2 (ofList [115, 43, 1]) (ofList [3, 7]) := by
  refine ⟨fun i hi => ?_, rfl, fun i hi => ?_⟩
  · interval_cases i <;> decide
  · interval_cases i <;> norm_num [ofList]

theorem margin_congr {c : ℤ} {r : ℕ} {v e : ℕ → ℕ} (h : Realized c r v e) :
    c * (rho r e : ℤ) ≡ 2 ^ wE e r [ZMOD 3 ^ r] := by
  rw [Int.modEq_iff_dvd]
  exact ⟨v 0, by linarith [margin h]⟩

theorem sign_disjoint {r : ℕ} {v e v' e' : ℕ → ℕ} (hr : 1 ≤ r) (h : Realized 1 r v e)
    (h' : Realized (-1) r v' e') (hE : wE e r = wE e' r) :
    ¬ (rho r e : ℤ) ≡ rho r e' [ZMOD 3 ^ r] := by
  intro hc
  have h1 := Int.modEq_iff_dvd.mp (margin_congr h)
  have h2 := Int.modEq_iff_dvd.mp (margin_congr h')
  have h3 := Int.modEq_iff_dvd.mp hc
  rw [← hE] at h2
  have h4 : (3 : ℤ) ^ r ∣ 2 ^ (wE e r + 1) := by
    have := dvd_sub (dvd_add h1 h2) h3
    have e1 : (2 : ℤ) ^ wE e r - 1 * (rho r e : ℤ) + ((2 : ℤ) ^ wE e r - -1 * (rho r e' : ℤ))
        - ((rho r e' : ℤ) - rho r e) = 2 ^ (wE e r + 1) := by ring
    rw [e1] at this
    exact this
  have h5 : (3 : ℤ) ∣ 2 ^ (wE e r + 1) := dvd_trans (dvd_pow_self 3 (by omega)) h4
  have h6 : (3 : ℕ) ∣ 2 ^ (wE e r + 1) := by exact_mod_cast h5
  have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three h6
  omega

/-! ### (V) general q -/

theorem barQ_lt {q r : ℕ} (hq3 : 3 ≤ q) : barQ q r < q ^ r := by
  obtain ⟨a, rfl⟩ : ∃ a, q = a + 2 := ⟨q - 2, by omega⟩
  rw [barQ_eq hq3]
  have h := geomQ a r
  have : barSum (a + 2) r ≤ a * barSum (a + 2) r := Nat.le_mul_of_pos_left _ (by omega)
  have : 0 < 2 ^ r := by positivity
  omega

theorem reduction {q r : ℕ} (hq : Odd q) (hq3 : 3 ≤ q) (hr : 1 ≤ r) :
    (∃ v e : ℕ → ℕ, RealizedQ q r v e ∧ rhoQ q r e = barQ q r) ↔
      ∃ n : ℕ, (2 : ZMod (q ^ r)) ^ n = (barQ q r : ZMod (q ^ r)) := by
  constructor
  · rintro ⟨v, e, h, hb⟩
    refine ⟨wE e r, ?_⟩
    have hm := congrArg (Nat.cast : ℕ → ZMod (q ^ r)) (marginQ h)
    rw [hb, Nat.cast_add, Nat.cast_mul, ZMod.natCast_self, zero_mul, zero_add,
      Nat.cast_pow, Nat.cast_ofNat] at hm
    exact hm
  · rintro ⟨n, hn⟩
    have hcop : Nat.Coprime 2 (q ^ r) := Nat.Coprime.pow_right _ (Nat.coprime_two_left.mpr hq)
    have hqr : 0 < q ^ r := by positivity
    have : NeZero (q ^ r) := ⟨hqr.ne'⟩
    have hphi : 1 ≤ Nat.totient (q ^ r) := Nat.totient_pos.mpr hqr
    have hu : (2 : ZMod (q ^ r)) ^ Nat.totient (q ^ r) = 1 := by
      have h2 := congrArg Units.val (ZMod.pow_totient (ZMod.unitOfCoprime 2 hcop))
      rw [Units.val_pow_eq_pow_val, ZMod.coe_unitOfCoprime, Units.val_one] at h2
      exact_mod_cast h2
    set E := n + Nat.totient (q ^ r) * r with hEdef
    have hrE : r ≤ E := by
      have := Nat.le_mul_of_pos_left r hphi
      omega
    have h2E : ((2 ^ E : ℕ) : ZMod (q ^ r)) = ((barQ q r : ℕ) : ZMod (q ^ r)) := by
      rw [Nat.cast_pow, Nat.cast_ofNat, hEdef, pow_add, pow_mul, hu, one_pow, mul_one, hn]
    rw [ZMod.natCast_eq_natCast_iff] at h2E
    have hmod : 2 ^ E % q ^ r = barQ q r := by
      rw [h2E, Nat.mod_eq_of_lt (barQ_lt hq3)]
    have hsol : q ^ r * (2 ^ E / q ^ r) + barSum q r = 2 ^ E := by
      rw [← barQ_eq hq3, ← hmod]
      exact Nat.div_add_mod _ _
    obtain ⟨hc, -⟩ := constructQ hq hq3 hr hrE hsol
    exact ⟨_, _, hc, by rw [rhoQ_eq_barSum (onesThen_prefix r _), barQ_eq hq3]⟩

/-! ### The claim -/

theorem marginIdentity_holds : marginIdentity := by
  intro c _ r v e h
  have := margin h
  linarith

theorem blindBar_holds : blindBar := by
  refine ⟨fun c hc r v e h => letters_pos hc h, fun r => ⟨bar_add r, ?_⟩,
    fun r e h => ⟨?_, bar_iff h⟩, fun r e e' h => rhoQ_congr h⟩
  · rw [barQ_eq le_rfl, bar_eq_barSum]
  · rw [rho_eq_rhoQ, bar_eq_barSum]
    exact barSum_le_rhoQ h

theorem attainment_holds : attainment := by
  intro r hr
  obtain ⟨s, rfl⟩ : ∃ s, r = s + 1 := ⟨r - 1, by omega⟩
  have hj := jW_spec (s + 1)
  rw [Nat.add_sub_cancel] at hj
  have hj1 : 1 ≤ jW (s + 1) := by
    generalize 3 ^ s = P at hj
    omega
  refine ⟨witness_chain hr, fun v hv => ?_, fun j hj => ?_, ⟨?_, ?_⟩, fun x => ?_,
    ⟨hj1, ?_, ?_⟩, ⟨?_, tW1_spec hr⟩, fun v e h hb => witness_min hr h hb⟩
  · rw [prefix_class s v hv, show ((2 : ℤ) ^ (s + 1)) = ((2 ^ (s + 1) : ℕ) : ℤ) by push_cast; rfl,
      modEq_neg_one_iff]
  · rw [comp3 hr (by omega), show ((3 : ℤ) ^ (s + 1)) = ((3 ^ (s + 1) : ℕ) : ℤ) by push_cast; rfl,
      show ((2 : ℤ) ^ (2 * j - 1)) = ((2 ^ (2 * j - 1) : ℕ) : ℤ) by push_cast; rfl,
      modEq_neg_one_iff]
  · rw [Nat.add_sub_cancel]
    exact orderOf_two s
  · rw [Nat.totient_prime_pow Nat.prime_three (by omega), Nat.add_sub_cancel]
    ring
  · rw [Nat.add_sub_cancel]
    exact two_pow_neg_one_iff s x
  · rw [Nat.add_sub_cancel]
    omega
  · have h3 : 2 * jW (s + 1) - 1 = 3 ^ s := by
      generalize 3 ^ s = P at hj
      omega
    rw [two_pow_neg_one_iff, h3]
  · rw [Nat.add_sub_cancel]
    exact padicValNat_lte s

theorem knownMinima_holds : knownMinima := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> decide

theorem gapDies_holds : gapDies := by
  refine ⟨oneLoop_realized, fun r => ?_⟩
  have hp := realizedRhos_least 1 (Or.inl rfl) r (bar_mem_plus r)
  have hm := realizedRhos_least (-1) (Or.inr rfl) r (bar_mem_minus r)
  exact ⟨hp, gap_zero hp, hm, gap_zero hm⟩

theorem floorKill_holds : floorKill := by
  have hplus : IsLeast (realizedClassRhos 1 2 10) 7 :=
    ⟨⟨_, _, chain_plus, by rw [wE_two]; rfl, by rw [rho_two]; rfl⟩,
      by rintro ρ ⟨v, e, h, hE, rfl⟩; exact class_plus_lower h hE⟩
  have hminus : IsLeast (realizedClassRhos (-1) 2 10) 11 :=
    ⟨⟨_, _, chain_minus, by rw [wE_two]; rfl, by rw [rho_two]; rfl⟩,
      by rintro ρ ⟨v, e, h, hE, rfl⟩; exact class_minus_lower h hE⟩
  have hneed : ∀ v e : ℕ → ℕ, Realized 1 2 v e → wE e 2 = 10 → rho 2 e = bar 2 →
      9 * v 0 = 1019 := by
    intro v e h hE hb
    have hm := margin h
    rw [hE, hb] at hm
    norm_num [bar] at hm
    omega
  refine ⟨fun f r hr hf => ?_, fun r hr L => lastLetter hr L, fun r hr E => barClass_iff hr E,
    fun r hr N => barClass_unbounded hr N, fun f r E hc hf => ?_,
    ⟨by decide, by decide, by decide, hneed, ?_⟩,
    ⟨chain_plus, by rw [wE_two]; rfl, by rw [rho_two]; rfl, hplus, hplus.csInf_eq⟩,
    ⟨chain_minus, by rw [wE_two]; rfl, by rw [rho_two]; rfl, hminus, hminus.csInf_eq⟩,
    fun c _ r v e h => margin_congr h,
    fun r v e v' e' hr h h' hE => sign_disjoint hr h h' hE⟩
  · obtain ⟨v, hv0, hv, hb⟩ := witness_chain hr
    exact ⟨v, _, hv0, hv, by omega⟩
  · obtain ⟨v, e, h, hE, hb⟩ := hc
    exact ⟨v, e, h, hE, by omega⟩
  · rintro ⟨v, e, h, hE, hb⟩
    have := hneed v e h hE hb
    omega

theorem generalQ_holds : generalQ := by
  refine ⟨fun q hq hq3 r e h => ?_, ⟨?_, ?_, by decide⟩, ⟨⟨ofList [29722957, 252645135, 1],
    ofList [1, 32], ?_, ?_⟩, by decide, by decide⟩, fun q r hq hq3 hr => reduction hq hq3 hr⟩
  · rw [barQ_eq hq3]
    exact ⟨barSum_le_rhoQ h, rhoQ_eq_iff (by omega) h⟩
  · refine ⟨fun i hi => ?_, rfl, fun i hi => ?_⟩
    · interval_cases i <;> decide
    · interval_cases i <;> norm_num [ofList]
  · simp [rhoQ, wE, Finset.sum_range_succ, ofList]
  · refine ⟨fun i hi => ?_, rfl, fun i hi => ?_⟩
    · interval_cases i <;> decide
    · interval_cases i <;> norm_num [ofList]
  · simp [rhoQ, wE, Finset.sum_range_succ, ofList]

theorem claim : statement :=
  ⟨marginIdentity_holds, blindBar_holds, attainment_holds, knownMinima_holds, gapDies_holds,
    floorKill_holds, generalQ_holds⟩

end Collatz.L185
