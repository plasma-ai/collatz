/-
Collatz/ModelsComputation/L8261_UnpaidReturnDirectMerger/Proof.lean -- proof of
claim L8261.

Wiki claim: wiki/theory/models_computation/relational_induction/L8261_unpaid_return_direct_merger
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Endpoints: the affine carries of `pTail` and `qTail` (`cert_tail`) turn
  the terminal guard `Y = 4804 mod 65536` into the runs to `k` and `3k-1`
  with `65536 k = 19683 Y - 54220` (`endpoints`); the source prefix has
  coefficient `3^K/2^L > 1` and positive carry, so `k > n`
  (`lt_of_run`, `source_exceeds`).
* Local merger: with `k + 1 = 2^s w`, the odd run `O^s` and the two halvings
  of `3k-1` reach `3p+2` and `p`, and the guard `w = 3^s mod 4` makes both
  tails `EE` and `EO` meet at `(3^s w - 1)/4` (`merger_of_guard`); the
  lengths of the two words differ by three (`clock_diff`).
* Prefix margins: `GoodT A B u` records `2^(B+k) < 3^(A + odd count)` for every
  nonempty prefix of `u`; it is closed under concatenation (`GoodT.append`),
  under powers of words with coefficient at least one (`GoodT.pow`) and
  under larger starting coefficients (`GoodT.mono`). The finite certificates
  for `OOE`, `V`, `B`, `P`, `O`, `EE` at the `r = 38` template give every
  `r >= 38` (`good_source`), and a positive carry gives the margin over
  `n` (`prefix_above`).
* Progression: a source is native for the whole word `OOE V^r B^(7t) P` with
  `9 | n`; the L8242 carry certificate supplies `Y`, the head run and
  `Y = 4804 mod 65536` (`family_iff`), so `srcFamily` is one residue class.
* Density: along the class the endpoint `k` is `k0 + 9 * 3^K j` with an odd
  step, so each guard is one residue class of `j` modulo `2^(s+2)`; the
  classes are disjoint, give relative density `1/8` with the geometric tail
  (`lower_density`, `density_of`), and the count of the progression
  transfers it to the sources (`relDensity_transfer`).
-/
import Collatz.ModelsComputation.L8261_UnpaidReturnDirectMerger.Statement
import Collatz.ModelsComputation.L8258_EvenDepartureRunMergers.Proof

set_option exponentiation.threshold 30000

namespace Collatz.L8261

open Collatz Collatz.L8242 Collatz.L8258

/-! ### Certificates and affine bookkeeping -/

theorem cert_tail :
    aff pTail = (8, 57317) ∧ pTail.length = 16 ∧
    aff qTail = (10, 91049) ∧ qTail.length = 18 := by
  decide +kernel

theorem cert_len : Rall.length = 399 := by decide +kernel

theorem length_pow (u : List Letter) (m : ℕ) : (pow u m).length = m * u.length := by
  induction m with
  | zero => simp [pow_zero_word]
  | succ m ih => rw [pow_succ_word, List.length_append, ih]; ring

theorem aff_append_fst (u w : List Letter) :
    (aff (u ++ w)).1 = (aff u).1 + (aff w).1 := by
  induction u with
  | nil => simp [aff]
  | cons a u ih =>
    cases a
    · simp [aff, ih]
    · simp [aff, ih]; ring

theorem aff_pow_fst (u : List Letter) (m : ℕ) : (aff (pow u m)).1 = m * (aff u).1 := by
  induction m with
  | zero => simp [pow_zero_word, aff]
  | succ m ih => rw [pow_succ_word, aff_append_fst, ih]; ring

theorem lt_of_run {u : List Letter} {n y : ℕ} (h : 2 ^ (Letter.O :: u).length <
    3 ^ (aff (Letter.O :: u)).1) (hr : run (Letter.O :: u) n = some y) : n < y := by
  rw [run_iff] at hr
  have hc : 0 < (aff (Letter.O :: u)).2 := by
    simp only [aff]
    have : 0 < 3 ^ (aff u).1 := by positivity
    omega
  by_contra hle
  rw [not_lt] at hle
  have h1 : 2 ^ (Letter.O :: u).length * y ≤ 2 ^ (Letter.O :: u).length * n :=
    Nat.mul_le_mul_left _ hle
  have h2 : 2 ^ (Letter.O :: u).length * n ≤ 3 ^ (aff (Letter.O :: u)).1 * n :=
    Nat.mul_le_mul_right _ h.le
  omega

/-! ### Dominance and prefix margins -/

/-- Every nonempty prefix of `u`, started with `A` odd letters in `B` steps,
has coefficient above one. -/
def GoodT (A B : ℕ) (u : List Letter) : Prop :=
  ∀ k, 1 ≤ k → k ≤ u.length → 2 ^ (B + k) < 3 ^ (A + (aff (u.take k)).1)

/-- The coefficient `3^A'/2^B'` is at least `3^A/2^B`. -/
def Dom (A B A' B' : ℕ) : Prop :=
  3 ^ A * 2 ^ B' ≤ 3 ^ A' * 2 ^ B

theorem GoodT.append {A B : ℕ} {u v : List Letter} (hu : GoodT A B u)
    (hv : GoodT (A + (aff u).1) (B + u.length) v) : GoodT A B (u ++ v) := by
  intro k hk1 hk2
  by_cases hk : k ≤ u.length
  · rw [List.take_append_of_le_length hk]
    exact hu k hk1 hk
  · rw [List.take_append, List.take_of_length_le (by omega), aff_append_fst]
    rw [List.length_append] at hk2
    have := hv (k - u.length) (by omega) (by omega)
    have e1 : B + k = B + u.length + (k - u.length) := by omega
    rw [e1, show A + ((aff u).1 + (aff (v.take (k - u.length))).1) =
      A + (aff u).1 + (aff (v.take (k - u.length))).1 by ring]
    exact this

theorem GoodT.mono {A B A' B' : ℕ} {u : List Letter} (h : GoodT A B u)
    (hd : Dom A B A' B') : GoodT A' B' u := by
  intro k hk1 hk2
  have h0 := h k hk1 hk2
  set a := (aff (u.take k)).1
  have h1 : 3 ^ A * 2 ^ (B' + k) ≤ 3 ^ A' * 2 ^ (B + k) := by
    calc 3 ^ A * 2 ^ (B' + k) = (3 ^ A * 2 ^ B') * 2 ^ k := by ring
      _ ≤ (3 ^ A' * 2 ^ B) * 2 ^ k := Nat.mul_le_mul_right _ hd
      _ = 3 ^ A' * 2 ^ (B + k) := by ring
  have h2 : 3 ^ A' * 2 ^ (B + k) < 3 ^ A' * 3 ^ (A + a) :=
    Nat.mul_lt_mul_of_pos_left h0 (by positivity)
  have h3 : 3 ^ A * 2 ^ (B' + k) < 3 ^ A * 3 ^ (A' + a) := by
    calc 3 ^ A * 2 ^ (B' + k) ≤ 3 ^ A' * 2 ^ (B + k) := h1
      _ < 3 ^ A' * 3 ^ (A + a) := h2
      _ = 3 ^ A * 3 ^ (A' + a) := by ring
  exact Nat.lt_of_mul_lt_mul_left h3

theorem Dom.trans {A B A' B' A'' B'' : ℕ} (h1 : Dom A B A' B') (h2 : Dom A' B' A'' B'') :
    Dom A B A'' B'' := by
  unfold Dom at *
  have h := Nat.mul_le_mul h2 h1
  have hp : 0 < 3 ^ A' * 2 ^ B' := by positivity
  apply Nat.le_of_mul_le_mul_right _ hp
  calc 3 ^ A * 2 ^ B'' * (3 ^ A' * 2 ^ B') = (3 ^ A' * 2 ^ B'') * (3 ^ A * 2 ^ B') := by ring
    _ ≤ (3 ^ A'' * 2 ^ B') * (3 ^ A' * 2 ^ B) := h
    _ = 3 ^ A'' * 2 ^ B * (3 ^ A' * 2 ^ B') := by ring

theorem Dom.congr {A B A' B' C D : ℕ} (h : Dom A B C D) (e1 : A' = C) (e2 : B' = D) :
    Dom A B A' B' := by
  subst e1 e2
  exact h

theorem Dom.shift {A B a b : ℕ} (h : 2 ^ b ≤ 3 ^ a) : Dom A B (A + a) (B + b) := by
  unfold Dom
  calc 3 ^ A * 2 ^ (B + b) = (3 ^ A * 2 ^ B) * 2 ^ b := by ring
    _ ≤ (3 ^ A * 2 ^ B) * 3 ^ a := Nat.mul_le_mul_left _ h
    _ = 3 ^ (A + a) * 2 ^ B := by ring

theorem GoodT.pow {u : List Letter} (hu : 2 ^ u.length ≤ 3 ^ (aff u).1) (m : ℕ) :
    ∀ A B : ℕ, GoodT A B u → GoodT A B (pow u m) := by
  induction m with
  | zero =>
    intro A B _ k hk1 hk2
    simp [pow_zero_word] at hk2
    omega
  | succ m ih =>
    intro A B h
    rw [pow_succ_word]
    refine h.append (ih _ _ (h.mono ?_))
    exact Dom.shift hu

theorem dshift (j i : ℕ) : 2 ^ (11 * j + 399 * i) ≤ 3 ^ (7 * j + 252 * i) := by
  have h1 : 2 ^ (11 * j) ≤ 3 ^ (7 * j) := by
    rw [pow_mul, pow_mul]
    exact Nat.pow_le_pow_left (by norm_num) j
  have h2 : 2 ^ (399 * i) ≤ 3 ^ (252 * i) := by
    rw [pow_mul, pow_mul]
    exact Nat.pow_le_pow_left (by norm_num) i
  rw [pow_add, pow_add]
  exact Nat.mul_le_mul h1 h2


/-! ### The prefix margins of the source word -/

theorem cert_good_OOE : ∀ k < 4, 1 ≤ k → 2 ^ (0 + k) < 3 ^ (0 + (aff ((word "OOE").take k)).1) := by
  decide +kernel

theorem cert_good_V : ∀ k < 12, 1 ≤ k → 2 ^ (3 + k) < 3 ^ (2 + (aff (V.take k)).1) := by
  decide +kernel

theorem cert_good_B : ∀ k < 58, 1 ≤ k → 2 ^ (421 + k) < 3 ^ (268 + (aff (B.take k)).1) := by
  decide +kernel

theorem cert_good_P : ∀ k < 17, 1 ≤ k →
    2 ^ (820 + k) < 3 ^ (520 + (aff (pTail.take k)).1) := by
  decide +kernel

theorem cert_good_O : ∀ k < 2, 1 ≤ k →
    2 ^ (836 + k) < 3 ^ (528 + (aff (([Letter.O] : List Letter).take k)).1) := by
  decide +kernel

theorem cert_good_EE : ∀ k < 3, 1 ≤ k →
    2 ^ (838 + k) < 3 ^ (530 + (aff ((word "EE").take k)).1) := by
  decide +kernel

theorem cert_aff_small :
    aff (word "OOE") = (2, 5) ∧ (word "OOE").length = 3 ∧ (aff V).1 = 7 ∧ V.length = 11 ∧
    (aff B).1 = 36 ∧ B.length = 57 ∧ aff [Letter.O] = (1, 1) ∧ ([Letter.O] : List Letter).length = 1 ∧
    aff (word "EE") = (0, 0) ∧ (word "EE").length = 2 ∧ (aff (word "EO")).1 = 1 := by
  decide +kernel

theorem good_of_cert {A B : ℕ} {u : List Letter}
    (h : ∀ k < u.length + 1, 1 ≤ k → 2 ^ (B + k) < 3 ^ (A + (aff (u.take k)).1)) :
    GoodT A B u :=
  fun k hk1 hk2 => h k (by omega) hk1

theorem good_source (r t s : ℕ) (hr : 38 ≤ r) (ht : 1 ≤ t) (hs : 2 ≤ s) :
    GoodT 0 0 (sourceWord r t s) := by
  obtain ⟨j, rfl⟩ : ∃ j, r = 38 + j := ⟨r - 38, by omega⟩
  obtain ⟨i, rfl⟩ : ∃ i, t = 1 + i := ⟨t - 1, by omega⟩
  obtain ⟨l, rfl⟩ : ∃ l, s = 2 + l := ⟨s - 2, by omega⟩
  obtain ⟨hA1, hA2, hA3, hA4, hA5, hA6, hA7, hA8, hA9, hA10, hA11⟩ := cert_aff_small
  have hlO : ([Letter.O] : List Letter).length = 1 := hA8
  have hA1f : (aff (word "OOE")).1 = 2 := by rw [hA1]
  have hA7f : (aff [Letter.O]).1 = 1 := by rw [hA7]
  have gOOE : GoodT 0 0 (word "OOE") := good_of_cert (by simpa [hA2] using cert_good_OOE)
  have gV : GoodT 2 3 V := good_of_cert (by simpa [hA4] using cert_good_V)
  have gB : GoodT 268 421 B := good_of_cert (by simpa [hA6] using cert_good_B)
  have gP : GoodT 520 820 pTail := good_of_cert (by simpa [cert_tail.2.1] using cert_good_P)
  have gO : GoodT 528 836 [Letter.O] := good_of_cert (by simpa [hlO] using cert_good_O)
  have gEE : GoodT 530 838 (word "EE") := good_of_cert (by simpa [hA10] using cert_good_EE)
  -- OOE V^r
  have g1 : GoodT 0 0 (word "OOE" ++ pow V (38 + j)) := by
    refine gOOE.append ?_
    rw [hA1f, hA2]
    refine GoodT.pow (by rw [hA4, hA3]; norm_num) _ _ _ gV
  have e1 : (aff (word "OOE" ++ pow V (38 + j))).1 = 2 + 7 * (38 + j) := by
    rw [aff_append_fst, aff_pow_fst, hA1f, hA3]
    ring
  have l1 : (word "OOE" ++ pow V (38 + j)).length = 3 + 11 * (38 + j) := by
    rw [List.length_append, length_pow, hA2, hA4]
    ring
  -- B^(7t)
  have g2 : GoodT 0 0 (word "OOE" ++ pow V (38 + j) ++ pow B (7 * (1 + i))) := by
    refine g1.append ?_
    rw [e1, l1]
    refine GoodT.mono (A := 268) (B := 421) ?_ ?_
    · exact GoodT.pow (by rw [hA6, hA5]; norm_num) _ _ _ gB
    · have := Dom.shift (A := 268) (B := 421) (dshift j 0)
      exact this.congr (by ring) (by ring)
  have e2 : (aff (word "OOE" ++ pow V (38 + j) ++ pow B (7 * (1 + i)))).1 =
      2 + 7 * (38 + j) + 36 * (7 * (1 + i)) := by
    rw [aff_append_fst, e1, aff_pow_fst, hA5]
    ring
  have l2 : (word "OOE" ++ pow V (38 + j) ++ pow B (7 * (1 + i))).length =
      3 + 11 * (38 + j) + 57 * (7 * (1 + i)) := by
    rw [List.length_append, l1, length_pow, hA6]
    ring
  -- P
  have g3 : GoodT 0 0 (sourcePrefix (38 + j) (1 + i) ++ pTail) := by
    refine (g2.append ?_)
    rw [e2, l2]
    refine GoodT.mono gP ?_
    have := Dom.shift (A := 520) (B := 820) (dshift j i)
    exact this.congr (by ring) (by ring)
  have e3 : (aff (sourcePrefix (38 + j) (1 + i) ++ pTail)).1 = 528 + 7 * j + 252 * i := by
    rw [aff_append_fst]
    unfold sourcePrefix
    rw [e2, cert_tail.1]
    simp only []
    ring
  have l3 : (sourcePrefix (38 + j) (1 + i) ++ pTail).length = 836 + 11 * j + 399 * i := by
    unfold sourcePrefix
    rw [List.length_append, l2, cert_tail.2.1]
    ring
  -- O^s
  have g4 : GoodT 0 0 (sourcePrefix (38 + j) (1 + i) ++ pTail ++ pow [Letter.O] (2 + l)) := by
    refine (g3.append ?_)
    rw [e3, l3]
    refine GoodT.mono (A := 528) (B := 836) ?_ ?_
    · exact GoodT.pow (by rw [hA8, hA7f]; norm_num) _ _ _ gO
    · have := Dom.shift (A := 528) (B := 836) (dshift j i)
      exact this.congr (by ring) (by ring)
  have e4 : (aff (sourcePrefix (38 + j) (1 + i) ++ pTail ++ pow [Letter.O] (2 + l))).1 =
      528 + 7 * j + 252 * i + (2 + l) := by
    rw [aff_append_fst, e3, aff_pow_fst, hA7f]
    ring
  have l4 : (sourcePrefix (38 + j) (1 + i) ++ pTail ++ pow [Letter.O] (2 + l)).length =
      836 + 11 * j + 399 * i + (2 + l) := by
    rw [List.length_append, l3, length_pow, hA8]
    ring
  -- EE
  refine g4.append ?_
  rw [e4, l4]
  refine GoodT.mono gEE ?_
  have h2l : 2 ^ (11 * j + 399 * i + l) ≤ 3 ^ (7 * j + 252 * i + l) := by
    have h1 := dshift j i
    have h2 : 2 ^ l ≤ 3 ^ l := Nat.pow_le_pow_left (by norm_num) l
    have := Nat.mul_le_mul h1 h2
    rw [← pow_add, ← pow_add] at this
    exact this
  have := Dom.shift (A := 530) (B := 838) h2l
  exact this.congr (by ring) (by ring)


theorem sourceWord_cons (r t s : ℕ) : ∃ rest, sourceWord r t s = Letter.O :: rest :=
  ⟨word "OE" ++ pow V r ++ pow B (7 * t) ++ pTail ++ pow [Letter.O] s ++ word "EE", by
    have h : word "OOE" = Letter.O :: word "OE" := by decide +kernel
    simp [sourceWord, sourcePrefix, h]⟩

theorem prefix_above {r t s n : ℕ} (hg : GoodT 0 0 (sourceWord r t s)) {pre : List Letter}
    (hp : pre <+: sourceWord r t s) (hne : pre ≠ []) {y : ℕ} (hy : run pre n = some y) :
    n < y := by
  obtain ⟨u, hu⟩ := hp
  obtain ⟨rest, hrest⟩ := sourceWord_cons r t s
  cases pre with
  | nil => exact absurd rfl hne
  | cons a pre' =>
    have hO : a = Letter.O := by
      rw [hrest] at hu
      exact (List.cons.inj hu).1
    have h1 := hg (a :: pre').length (by simp) (by
      rw [← hu, List.length_append]; omega)
    rw [← hu, List.take_left, zero_add, zero_add] at h1
    rw [hO] at h1 hy
    exact lt_of_run h1 hy

theorem source_exceeds {r t n k : ℕ} (hr : 37 ≤ r) (ht : 1 ≤ t)
    (h : run (sourcePrefix r t ++ pTail) n = some k) : n < k := by
  obtain ⟨j, rfl⟩ : ∃ j, r = 37 + j := ⟨r - 37, by omega⟩
  obtain ⟨i, rfl⟩ : ∃ i, t = 1 + i := ⟨t - 1, by omega⟩
  obtain ⟨hA1, hA2, hA3, hA4, hA5, hA6, -⟩ := cert_aff_small
  have hlen : (sourcePrefix (37 + j) (1 + i) ++ pTail).length = 825 + 11 * j + 399 * i := by
    unfold sourcePrefix
    rw [List.length_append, List.length_append, List.length_append, length_pow, length_pow,
      hA2, hA4, hA6, cert_tail.2.1]
    ring
  have hodd : (aff (sourcePrefix (37 + j) (1 + i) ++ pTail)).1 = 521 + 7 * j + 252 * i := by
    unfold sourcePrefix
    rw [aff_append_fst, aff_append_fst, aff_append_fst, aff_pow_fst, aff_pow_fst, hA1, hA3,
      hA5, cert_tail.1]
    simp only []
    ring
  obtain ⟨rest, hrest⟩ : ∃ rest, sourcePrefix (37 + j) (1 + i) ++ pTail = Letter.O :: rest :=
    ⟨word "OE" ++ pow V (37 + j) ++ pow B (7 * (1 + i)) ++ pTail, by
      have h : word "OOE" = Letter.O :: word "OE" := by decide +kernel
      simp [sourcePrefix, h]⟩
  rw [hrest] at h hlen hodd
  refine lt_of_run ?_ h
  rw [hlen, hodd]
  have hb : 2 ^ 825 < 3 ^ 521 := by decide +kernel
  have hd := dshift j i
  calc 2 ^ (825 + 11 * j + 399 * i) = 2 ^ 825 * 2 ^ (11 * j + 399 * i) := by ring
    _ < 3 ^ 521 * 3 ^ (7 * j + 252 * i) :=
        Nat.mul_lt_mul_of_lt_of_le hb hd (by positivity)
    _ = 3 ^ (521 + 7 * j + 252 * i) := by ring

theorem endpoints {r t n Y : ℕ} (hY : Y % 65536 = 4804)
    (hs : run (sourcePrefix r t) n = some (3 * Y - 17))
    (hh : run (headPrefix r t) (hOf n) = some (4 * Y - 17)) :
    ∃ k : ℕ, run (sourcePrefix r t ++ pTail) n = some k ∧
      run (headPrefix r t ++ qTail) (hOf n) = some (3 * k - 1) ∧
      65536 * k + 54220 = 19683 * Y := by
  obtain ⟨u, hu⟩ : ∃ u, Y = 65536 * u + 4804 := ⟨Y / 65536, by omega⟩
  refine ⟨19683 * u + 1442, ?_, ?_, by omega⟩
  · refine run_append_of hs (run_of_eq _ _ _ ?_)
    rw [cert_tail.1, cert_tail.2.1]
    norm_num
    omega
  · refine run_append_of hh (run_of_eq _ _ _ ?_)
    rw [cert_tail.2.2.1, cert_tail.2.2.2]
    norm_num
    omega


/-! ### The local merger -/

theorem clock_diff (r t s : ℕ) (hs : 2 ≤ s) :
    (headWord r t s).length = (sourceWord r t s).length + 3 := by
  obtain ⟨-, hA2, -, hA4, -, hA6, -, hA8, -, hA10, -⟩ := cert_aff_small
  have h4 : (word "OOEO").length = 4 := by decide +kernel
  have h2 : (word "EO").length = 2 := cert_tails.2.1
  unfold headWord sourceWord headPrefix sourcePrefix
  simp only [List.length_append, length_pow, hA2, hA4, hA6, hA8, hA10, h4, h2, cert_len,
    cert_tail.2.1, cert_tail.2.2.2]
  omega

theorem merger_of_guard {r t n k : ℕ}
    (hk : run (sourcePrefix r t ++ pTail) n = some k)
    (hh : run (headPrefix r t ++ qTail) (hOf n) = some (3 * k - 1))
    (hs : 2 ≤ sOf k) (hw : wOf k % 4 = 3 ^ sOf k % 4) : mergerClause r t n k := by
  obtain ⟨s0, w0, hodd, hkw⟩ := exists_two_adic (x := k)
  obtain ⟨hs0, hw0⟩ := sOf_wOf hodd hkw
  rw [hs0] at hs hw
  rw [hw0] at hw
  unfold mergerClause
  rw [hs0, hw0]
  clear hs0 hw0
  obtain ⟨s', rfl⟩ : ∃ s', s0 = s' + 2 := ⟨s0 - 2, by omega⟩
  obtain ⟨-, hEOl, hEE, hEEl⟩ := cert_tails
  have hwpos : 0 < w0 := hodd.pos
  have hpos : 0 < 3 ^ (s' + 2) * w0 := by positivity
  -- the residue condition: `3^s w = 1 mod 4`
  have h1mod : 3 ^ (s' + 2) * w0 % 4 = 1 := by
    have hm : 3 ^ (s' + 2) * w0 % 4 = (3 ^ (s' + 2) % 4) * (w0 % 4) % 4 := Nat.mul_mod _ _ _
    rw [hw] at hm
    rcases pow3_mod4 (s' + 2) with h | h <;> rw [h] at hm <;> omega
  obtain ⟨m, hm⟩ : ∃ m, 4 * m + 1 = 3 ^ (s' + 2) * w0 := ⟨3 ^ (s' + 2) * w0 / 4, by omega⟩
  -- the odd runs
  have hz : run (pow [Letter.O] (s' + 2)) k = some (3 ^ (s' + 2) * w0 - 1) := by
    rw [Opow_iff]
    have : 3 ^ (s' + 2) * w0 - 1 + 1 = 3 ^ (s' + 2) * w0 := by omega
    rw [this, hkw]; ring
  have hEEz : run (word "EE") (3 ^ (s' + 2) * w0 - 1) = some m := by
    apply run_of_eq
    rw [hEE, hEEl]
    simp only []
    omega
  have hg : run (word "EE") (3 * k - 1) = some (3 * 2 ^ s' * w0 - 1) := by
    apply run_of_eq
    rw [hEE, hEEl]
    have hX : 2 ^ (s' + 2) * w0 = 4 * (2 ^ s' * w0) := by ring
    have hgv : 3 * 2 ^ s' * w0 = 3 * (2 ^ s' * w0) := by ring
    have hXpos : 0 < 2 ^ s' * w0 := by positivity
    rw [hX] at hkw
    rw [hgv]
    norm_num
    generalize 2 ^ s' * w0 = X at *
    omega
  have hp : run (pow [Letter.O] s') (3 * 2 ^ s' * w0 - 1) = some (3 ^ (s' + 1) * w0 - 1) := by
    rw [Opow_iff]
    have hp1 : 0 < 3 * 2 ^ s' * w0 := by positivity
    have hp2 : 0 < 3 ^ (s' + 1) * w0 := by positivity
    have e1 : 3 * 2 ^ s' * w0 - 1 + 1 = 3 * 2 ^ s' * w0 := by omega
    have e2 : 3 ^ (s' + 1) * w0 - 1 + 1 = 3 ^ (s' + 1) * w0 := by omega
    rw [e1, e2]; ring
  have hEO : run (word "EO") (3 ^ (s' + 1) * w0 - 1) = some m := by
    apply run_of_eq
    rw [cert_tails.1, hEOl]
    simp only []
    have hp2 : 0 < 3 ^ (s' + 1) * w0 := by positivity
    have e3 : 3 ^ (s' + 2) * w0 = 3 * (3 ^ (s' + 1) * w0) := by ring
    omega
  have hsrc : run (sourceWord r t (s' + 2)) n = some m := by
    unfold sourceWord
    exact run_append_of (run_append_of hk hz) hEEz
  have hhead : run (headWord r t (s' + 2)) (hOf n) = some m := by
    unfold headWord
    rw [show s' + 2 - 2 = s' by omega]
    exact run_append_of (run_append_of (run_append_of hh hg) hp) hEO
  exact ⟨m, hsrc, hhead, hm, clock_diff r t _ (by omega)⟩


theorem prefix_native {w pre : List Letter} {n m : ℕ} (hp : pre <+: w) (h : run w n = some m) :
    ∃ y, run pre n = some y := by
  obtain ⟨u, rfl⟩ := hp
  rw [run_append] at h
  cases hr : run pre n with
  | none => rw [hr] at h; simp at h
  | some y => exact ⟨y, rfl⟩

theorem part_one : ∀ r t n Y : ℕ, 37 ≤ r → 1 ≤ t → OriginalSource r t n Y →
    Y % 65536 = 4804 →
    ∃ k : ℕ, run (sourcePrefix r t ++ pTail) n = some k ∧
      run (headPrefix r t ++ qTail) (hOf n) = some (3 * k - 1) ∧ n < k ∧
      (2 ≤ sOf k → wOf k % 4 = 3 ^ sOf k % 4 →
        mergerClause r t n k ∧ (38 ≤ r → prefixClause r t n k)) := by
  intro r t n Y hr ht hfam hY
  obtain ⟨w, -, -, -, -, -, -, -, hs, hh⟩ := hfam
  obtain ⟨k, hk, hhk, -⟩ := endpoints hY hs hh
  refine ⟨k, hk, hhk, source_exceeds hr ht hk, fun h2 hw => ?_⟩
  have hm := merger_of_guard hk hhk h2 hw
  refine ⟨hm, fun h38 pre hpre hne => ?_⟩
  obtain ⟨m, hmS, -⟩ := hm
  obtain ⟨y, hy⟩ := prefix_native hpre hmS
  exact ⟨y, hy, prefix_above (good_source r t (sOf k) h38 ht h2) hpre hne hy⟩


/-! ### The source progression -/

theorem family_iff {r t n : ℕ} (hr : 37 ≤ r) (ht : 1 ≤ t) :
    n ∈ srcFamily r t ↔
      n % 9 = 0 ∧ ∃ k, run (sourcePrefix r t ++ pTail) n = some k := by
  constructor
  · rintro ⟨Y, hfam, hY⟩
    obtain ⟨w, -, -, -, -, ⟨c, hc⟩, -, -, hs, hh⟩ := hfam
    obtain ⟨k, hk, -, -⟩ := endpoints hY hs hh
    exact ⟨by omega, k, hk⟩
  · rintro ⟨h9, k0, hk0⟩
    have hrun : run (word "OOE" ++ (pow V r ++ (pow B (7 * t) ++ pTail))) n = some k0 := by
      simpa [sourcePrefix, List.append_assoc] using hk0
    obtain ⟨w, hw0, hwodd, hmod, hnO, hn3⟩ := source_w ht (Nat.dvd_of_mod_eq_zero h9) hrun
    have hw1 : 1 ≤ w := hw0
    subst hnO
    obtain ⟨za, z0, zb, z0', hn3', hh9, hn100, hza, hz0, hz0f, hzb, hz0', hz0f'⟩ :=
      prefix_runs hr hw1 hmod
    have hrun' := hrun
    rw [run_append, hza, Option.bind_some, run_append, hz0, Option.bind_some] at hrun'
    have hY10 : 10 ≤ 3 ^ (7 * r) * w := by
      have h3r : 10 ≤ 3 ^ (7 * r) := by
        calc 10 ≤ 3 ^ 3 := by norm_num
          _ ≤ 3 ^ (7 * r) := Nat.pow_le_pow_right (by norm_num) (by omega)
      calc 10 ≤ 3 ^ (7 * r) := h3r
        _ = 3 ^ (7 * r) * 1 := (Nat.mul_one _).symm
        _ ≤ 3 ^ (7 * r) * w := Nat.mul_le_mul_left _ hw1
    obtain ⟨Y, z1, z1', hY10', -, hz1, hB, hU, hz1', hR⟩ :=
      cycles t pTail hY10 hz0f hz0f' hrun'
    have hz1e : z1 = 3 * Y - 17 := by omega
    have hz1e' : z1' = 4 * Y - 17 := by omega
    rw [hz1e] at hB hU
    rw [hz1e'] at hR
    have hU' := (run_iff _ _ _).1 hU
    rw [cert_tail.1, cert_tail.2.1] at hU'
    norm_num at hU'
    have hY : Y % 65536 = 4804 := by omega
    refine ⟨Y, ⟨w, hw0, hwodd, hmod, rfl, ⟨_, hh9.symm⟩, by omega, by omega, ?_, ?_⟩, hY⟩
    · unfold sourcePrefix
      rw [run_append, run_append, hza, Option.bind_some, hz0, Option.bind_some]
      exact hB
    · unfold headPrefix
      rw [run_append, run_append, hzb, Option.bind_some, hz0', Option.bind_some]
      exact hR

/-! ### Counting residue classes -/

theorem sum_le_cnt4 (ρ : ℕ → ℕ) (hρ : ∀ j, ρ j < 2 ^ (j + 4)) (S : Set ℕ)
    (hsub : ∀ j Y, Y % 2 ^ (j + 4) = ρ j → Y ∈ S)
    (hdisj : ∀ j j' Y, Y % 2 ^ (j + 4) = ρ j → Y % 2 ^ (j' + 4) = ρ j' → j = j')
    (N : ℕ) : ∀ K, ∑ j ∈ Finset.range K, N / 2 ^ (j + 4) ≤ cnt S N := by
  intro K
  have key : ∑ j ∈ Finset.range K, N / 2 ^ (j + 4) ≤
      cnt {Y : ℕ | ∃ j < K, Y % 2 ^ (j + 4) = ρ j} N := by
    induction K with
    | zero => simp
    | succ K ih =>
      have hU : {Y : ℕ | ∃ j < K + 1, Y % 2 ^ (j + 4) = ρ j} =
          {Y : ℕ | ∃ j < K, Y % 2 ^ (j + 4) = ρ j} ∪ {Y : ℕ | Y % 2 ^ (K + 4) = ρ K} := by
        ext Y
        simp only [Set.mem_ofPred_eq, Set.mem_union]
        constructor
        · rintro ⟨j, hj, h⟩
          rcases Nat.lt_succ_iff_lt_or_eq.1 hj with hj | rfl
          · exact Or.inl ⟨j, hj, h⟩
          · exact Or.inr h
        · rintro (⟨j, hj, h⟩ | h)
          · exact ⟨j, by omega, h⟩
          · exact ⟨K, by omega, h⟩
      have hdj : Disjoint {Y : ℕ | ∃ j < K, Y % 2 ^ (j + 4) = ρ j}
          {Y : ℕ | Y % 2 ^ (K + 4) = ρ K} := by
        rw [Set.disjoint_left]
        rintro Y ⟨j, hj, h⟩ h'
        have := hdisj j K Y h h'
        omega
      rw [hU, cnt_union hdj, Finset.sum_range_succ]
      have := (cnt_class (2 ^ (K + 4)) (ρ K) N (by positivity) (hρ K)).1
      omega
  refine key.trans (cnt_mono ?_ N)
  rintro Y ⟨j, -, h⟩
  exact hsub j Y h

theorem geom_sum_real4 (N : ℝ) (K : ℕ) :
    ∑ j ∈ Finset.range K, N / 2 ^ (j + 4) = N * (1 / 8) * (1 - (1 / 2) ^ K) := by
  induction K with
  | zero => simp
  | succ K ih =>
    rw [Finset.sum_range_succ, ih, pow_add, pow_succ, one_div_pow, one_div_pow]
    field_simp
    ring

theorem lower_density4 (ρ : ℕ → ℕ) (hρ : ∀ j, ρ j < 2 ^ (j + 4)) (S : Set ℕ)
    (hsub : ∀ j Y, Y % 2 ^ (j + 4) = ρ j → Y ∈ S)
    (hdisj : ∀ j j' Y, Y % 2 ^ (j + 4) = ρ j → Y % 2 ^ (j' + 4) = ρ j' → j = j') :
    ∀ a : ℝ, a < 1 / 8 → ∀ᶠ N : ℕ in Filter.atTop, a < (cnt S N : ℝ) / N := by
  intro a ha
  set η : ℝ := 1 / 8 - a with hη
  have hηpos : 0 < η := by rw [hη]; linarith
  obtain ⟨K, hK⟩ := exists_pow_lt_of_lt_one (show 0 < 8 * η / 2 by positivity)
    (show (1 / 2 : ℝ) < 1 by norm_num)
  obtain ⟨N0, hN0⟩ := exists_nat_gt (2 * K / η)
  filter_upwards [Filter.eventually_ge_atTop (N0 + 1)] with N hN
  have hNpos : (0 : ℝ) < N := by
    have : (0 : ℝ) ≤ N0 := Nat.cast_nonneg _
    have : (N0 : ℝ) + 1 ≤ N := by exact_mod_cast hN
    linarith
  have h1 := sum_le_cnt4 ρ hρ S hsub hdisj N K
  have h2 : ∑ j ∈ Finset.range K, ((N : ℝ) / 2 ^ (j + 4) - 1) ≤
      ((∑ j ∈ Finset.range K, N / 2 ^ (j + 4) : ℕ) : ℝ) := by
    rw [Nat.cast_sum]
    refine Finset.sum_le_sum (fun j _ => ?_)
    have h := Nat.lt_div_mul_add (a := N) (b := 2 ^ (j + 4)) (by positivity)
    have h' : (N : ℝ) < ((N / 2 ^ (j + 4) : ℕ) : ℝ) * 2 ^ (j + 4) + 2 ^ (j + 4) := by
      exact_mod_cast h
    have hp : (0 : ℝ) < 2 ^ (j + 4) := by positivity
    rw [sub_le_iff_le_add, div_le_iff₀ hp]
    nlinarith
  have h3 : ((∑ j ∈ Finset.range K, N / 2 ^ (j + 4) : ℕ) : ℝ) ≤ cnt S N := by
    exact_mod_cast h1
  rw [Finset.sum_sub_distrib, geom_sum_real4] at h2
  simp only [Finset.sum_const, Finset.card_range, nsmul_eq_mul, mul_one] at h2
  rw [lt_div_iff₀ hNpos]
  have hNK : (2 * K / η : ℝ) < N := by
    have : (N0 : ℝ) + 1 ≤ N := by exact_mod_cast hN
    linarith
  have hNK' : 2 * (K : ℝ) < N * η := by
    rw [div_lt_iff₀ hηpos] at hNK; linarith
  have hKN : (1 / 8 : ℝ) * (1 / 2) ^ K < η / 2 := by
    have : (1 / 2 : ℝ) ^ K < 8 * η / 2 := hK
    nlinarith
  have hfin : a * N < (N : ℝ) * (1 / 8) * (1 - (1 / 2) ^ K) - K := by
    have e : (N : ℝ) * (1 / 8) * (1 - (1 / 2) ^ K) =
        N * (1 / 8) - N * ((1 / 8) * (1 / 2) ^ K) := by ring
    have h4 : (N : ℝ) * ((1 / 8) * (1 / 2) ^ K) < N * (η / 2) :=
      mul_lt_mul_of_pos_left hKN hNpos
    have : a = 1 / 8 - η := by rw [hη]; ring
    rw [e, this]
    nlinarith
  linarith

theorem density_of4 {S S' A : Set ℕ}
    (hS : ∀ a : ℝ, a < 1 / 8 → ∀ᶠ N : ℕ in Filter.atTop, a < (cnt S N : ℝ) / N)
    (hS' : ∀ a : ℝ, a < 1 / 8 → ∀ᶠ N : ℕ in Filter.atTop, a < (cnt S' N : ℝ) / N)
    (hdis : Disjoint S S') (hSA : S ⊆ A) (hS'A : S' ⊆ A)
    (hA : ∀ N, cnt A N ≤ N / 4 + 1) :
    natDensity S (1 / 8) := by
  unfold natDensity
  refine tendsto_order.2 ⟨fun a ha => hS a ha, fun b hb => ?_⟩
  set η : ℝ := b - 1 / 8 with hη
  have hηpos : 0 < η := by rw [hη]; linarith
  obtain ⟨N0, hN0⟩ := exists_nat_gt (2 / η)
  filter_upwards [hS' (1 / 8 - η / 4) (by linarith), Filter.eventually_ge_atTop (N0 + 1)]
    with N hN1 hN2
  have hNpos : (0 : ℝ) < N := by
    have : (0 : ℝ) ≤ N0 := Nat.cast_nonneg _
    have : (N0 : ℝ) + 1 ≤ N := by exact_mod_cast hN2
    linarith
  have hsum : cnt S N + cnt S' N ≤ N / 4 + 1 := by
    have h1 := cnt_union hdis N
    have h2 := cnt_mono (Set.union_subset hSA hS'A) N
    have h3 := hA N
    omega
  have hsumR : (cnt S N : ℝ) + cnt S' N ≤ (N : ℝ) / 4 + 1 := by
    have h1 : ((N / 4 : ℕ) : ℝ) ≤ (N : ℝ) / 4 := Nat.cast_div_le
    have h2 : ((cnt S N + cnt S' N : ℕ) : ℝ) ≤ ((N / 4 + 1 : ℕ) : ℝ) := by
      exact_mod_cast hsum
    push_cast at h2
    linarith
  rw [lt_div_iff₀ hNpos] at hN1
  have hNη : 2 / η < N := by
    have : (N0 : ℝ) + 1 ≤ N := by exact_mod_cast hN2
    linarith
  have hNη' : 2 < N * η := by
    rw [div_lt_iff₀ hηpos] at hNη; linarith
  show (cnt S N : ℝ) / N < b
  rw [div_lt_iff₀ hNpos]
  have : b = 1 / 8 + η := by rw [hη]; ring
  rw [this]
  nlinarith

/-! ### The densities along the progression -/

theorem two_adic_decomp (k : ℕ) : k + 1 = 2 ^ sOf k * wOf k := by
  obtain ⟨s, w, hw, h⟩ := exists_two_adic (x := k)
  obtain ⟨hs, hw'⟩ := sOf_wOf hw h
  rw [hs, hw']
  exact h

theorem class_j {D k0 : ℕ} (hD : Odd D) (s κ : ℕ) (hκ : κ = 1 ∨ κ = 3) :
    ∃ ρ : ℕ, ρ < 2 ^ (s + 2) ∧ ∀ j : ℕ, j % 2 ^ (s + 2) = ρ →
      sOf (k0 + D * j) = s ∧ wOf (k0 + D * j) % 4 = κ := by
  obtain ⟨u0, hu0, hiff⟩ := lin_class D (k0 + 1) (2 ^ s * κ) (s + 2) hD
  refine ⟨u0, hu0, fun j hj => ?_⟩
  have hb := (hiff j).2 hj
  have hκ4 : κ < 4 := by omega
  have hlt : 2 ^ s * κ < 2 ^ (s + 2) := by
    have : 0 < 2 ^ s := by positivity
    rw [pow_add]; nlinarith
  rw [Nat.mod_eq_of_lt hlt] at hb
  set q := (D * j + (k0 + 1)) / 2 ^ (s + 2) with hq
  have hbq : D * j + (k0 + 1) = 2 ^ s * (κ + 4 * q) := by
    have := Nat.div_add_mod (D * j + (k0 + 1)) (2 ^ (s + 2))
    rw [hb, ← hq] at this
    rw [pow_add] at this
    nlinarith
  have hodd : Odd (κ + 4 * q) := by
    rcases hκ with rfl | rfl
    · exact ⟨2 * q, by ring⟩
    · exact ⟨1 + 2 * q, by ring⟩
  have hk : k0 + D * j + 1 = 2 ^ s * (κ + 4 * q) := by rw [← hbq]; ring
  obtain ⟨hs, hw⟩ := sOf_wOf hodd hk
  refine ⟨hs, ?_⟩
  rw [hw]
  omega

theorem density_j {D k0 : ℕ} (hD : Odd D) :
    natDensity {j : ℕ | ∃ s : ℕ, 2 ≤ s ∧ sOf (k0 + D * j) = s ∧
      wOf (k0 + D * j) % 4 = 3 ^ s % 4} (1 / 8) := by
  choose ρ hρ hcls using fun j : ℕ =>
    class_j (D := D) (k0 := k0) hD (j + 2) (3 ^ (j + 2) % 4) (by
      rcases pow3_mod4 (j + 2) with h | h
      · exact Or.inl h
      · exact Or.inr h)
  choose ρ' hρ' hcls' using fun j : ℕ =>
    class_j (D := D) (k0 := k0) hD (j + 2) (3 ^ (j + 2 + 1) % 4) (by
      rcases pow3_mod4 (j + 2 + 1) with h | h
      · exact Or.inl h
      · exact Or.inr h)
  obtain ⟨u0, hu0, hiff⟩ := lin_class D (k0 + 1) 0 2 hD
  refine density_of4 (S' := {j : ℕ | ∃ s : ℕ, 2 ≤ s ∧ sOf (k0 + D * j) = s ∧
      wOf (k0 + D * j) % 4 = 3 ^ (s + 1) % 4}) (A := {j : ℕ | j % 4 = u0}) ?_ ?_ ?_ ?_ ?_ ?_
  · refine lower_density4 ρ hρ _ (fun j Y hY => ?_) (fun j j' Y h1 h2 => ?_)
    · obtain ⟨h1, h2⟩ := hcls j Y hY
      exact ⟨j + 2, by omega, h1, h2⟩
    · obtain ⟨h1', -⟩ := hcls j Y h1
      obtain ⟨h2', -⟩ := hcls j' Y h2
      omega
  · refine lower_density4 ρ' hρ' _ (fun j Y hY => ?_) (fun j j' Y h1 h2 => ?_)
    · obtain ⟨h1, h2⟩ := hcls' j Y hY
      exact ⟨j + 2, by omega, h1, h2⟩
    · obtain ⟨h1', -⟩ := hcls' j Y h1
      obtain ⟨h2', -⟩ := hcls' j' Y h2
      omega
  · rw [Set.disjoint_left]
    rintro Y ⟨s, -, hs, hw⟩ ⟨s', -, hs', hw'⟩
    have : s = s' := hs.symm.trans hs'
    subst this
    exact pow3_succ_mod4 _ (hw'.symm.trans hw)
  · rintro Y ⟨s, hs, hsO, -⟩
    have h := two_adic_decomp (k0 + D * Y)
    rw [hsO] at h
    have h4 : 4 ∣ 2 ^ s * wOf (k0 + D * Y) :=
      Dvd.dvd.mul_right (by
        obtain ⟨c, rfl⟩ : ∃ c, s = c + 2 := ⟨s - 2, by omega⟩
        exact ⟨2 ^ c, by ring⟩) _
    have hb : (D * Y + (k0 + 1)) % 2 ^ 2 = 0 % 2 ^ 2 := by
      rw [show D * Y + (k0 + 1) = k0 + D * Y + 1 by ring, h]
      omega
    exact (hiff Y).1 hb
  · rintro Y ⟨s, hs, hsO, -⟩
    have h := two_adic_decomp (k0 + D * Y)
    rw [hsO] at h
    have h4 : 4 ∣ 2 ^ s * wOf (k0 + D * Y) :=
      Dvd.dvd.mul_right (by
        obtain ⟨c, rfl⟩ : ∃ c, s = c + 2 := ⟨s - 2, by omega⟩
        exact ⟨2 ^ c, by ring⟩) _
    have hb : (D * Y + (k0 + 1)) % 2 ^ 2 = 0 % 2 ^ 2 := by
      rw [show D * Y + (k0 + 1) = k0 + D * Y + 1 by ring, h]
      omega
    exact (hiff Y).1 hb
  · intro N
    exact (cnt_class 4 u0 N (by norm_num) (by simpa using hu0)).2

/-! ### The progression as an arithmetic sequence -/

theorem progression {r t : ℕ} (hr : 37 ≤ r) (ht : 1 ≤ t) :
    ∃ ρ M k0 D : ℕ, 0 < M ∧ ρ < M ∧ Odd D ∧
      (∀ n : ℕ, n ∈ srcFamily r t ↔ ∃ j : ℕ, n = ρ + M * j) ∧
      ∀ j : ℕ, run (sourcePrefix r t ++ pTail) (ρ + M * j) = some (k0 + D * j) := by
  set W := sourcePrefix r t ++ pTail with hW
  set a := (aff W).1 with ha
  set c := (aff W).2 with hc
  set L := W.length with hL
  have hodd : Odd (9 * 3 ^ a) := by
    refine Odd.mul (by decide) (Odd.pow (by decide))
  obtain ⟨m0, hm0, hiff⟩ := lin_class (9 * 3 ^ a) c 0 L hodd
  have hdiv : 2 ^ L ∣ 3 ^ a * (9 * m0) + c := by
    have := (hiff m0).2 (Nat.mod_eq_of_lt hm0)
    rw [Nat.zero_mod] at this
    have e : 3 ^ a * (9 * m0) + c = 9 * 3 ^ a * m0 + c := by ring
    rw [e]
    exact Nat.dvd_of_mod_eq_zero this
  obtain ⟨k0, hk0⟩ := hdiv
  have hLpos : 0 < 2 ^ L := by positivity
  have hrun : ∀ j : ℕ, run W (9 * m0 + 9 * 2 ^ L * j) = some (k0 + 9 * 3 ^ a * j) := by
    intro j
    apply run_of_eq
    rw [← hL, ← ha, ← hc]
    have : 2 ^ L * (k0 + 9 * 3 ^ a * j) = 3 ^ a * (9 * m0 + 9 * 2 ^ L * j) + c := by
      calc 2 ^ L * (k0 + 9 * 3 ^ a * j) = 2 ^ L * k0 + 2 ^ L * (9 * 3 ^ a * j) := by ring
        _ = 3 ^ a * (9 * m0) + c + 2 ^ L * (9 * 3 ^ a * j) := by rw [← hk0]
        _ = _ := by ring
    exact this
  refine ⟨9 * m0, 9 * 2 ^ L, k0, 9 * 3 ^ a, by positivity, by omega, hodd, ?_, hrun⟩
  intro n
  rw [family_iff hr ht]
  constructor
  · rintro ⟨h9, k, hk⟩
    obtain ⟨m, rfl⟩ : ∃ m, n = 9 * m := ⟨n / 9, by omega⟩
    have hk' := (run_iff _ _ _).1 hk
    rw [← hL, ← ha, ← hc] at hk'
    have hmod : (9 * 3 ^ a * m + c) % 2 ^ L = 0 % 2 ^ L := by
      rw [Nat.zero_mod]
      apply Nat.mod_eq_zero_of_dvd
      refine ⟨k, ?_⟩
      rw [hk']; ring
    have hm := (hiff m).1 hmod
    refine ⟨m / 2 ^ L, ?_⟩
    have := Nat.div_add_mod m (2 ^ L)
    rw [hm] at this
    have e : 9 * m = 9 * m0 + 9 * 2 ^ L * (m / 2 ^ L) := by
      calc 9 * m = 9 * (2 ^ L * (m / 2 ^ L) + m0) := by rw [this]
        _ = _ := by ring
    exact e
  · rintro ⟨j, rfl⟩
    refine ⟨?_, _, hrun j⟩
    rw [show 9 * m0 + 9 * 2 ^ L * j = 9 * (m0 + 2 ^ L * j) by ring]
    exact Nat.mul_mod_right _ _

theorem relDensity_transfer {P A : Set ℕ} {ρ M : ℕ} {d : ℝ} (hM : 0 < M) (hρ : ρ < M)
    (hP : ∀ n : ℕ, n ∈ P ↔ ∃ j : ℕ, n = ρ + M * j)
    (h : natDensity {j : ℕ | ρ + M * j ∈ A} d) : relDensity A P d := by
  set J : ℕ → ℕ := fun N => (N + M - 1 - ρ) / M with hJ
  have hlt : ∀ N j : ℕ, ρ + M * j < N ↔ j < J N := by
    intro N j
    have h1 : j < (N + M - 1 - ρ) / M ↔ (j + 1) * M ≤ N + M - 1 - ρ := by
      rw [Nat.lt_iff_add_one_le, Nat.le_div_iff_mul_le hM]
    have e : (j + 1) * M = M * j + M := by ring
    show ρ + M * j < N ↔ j < (N + M - 1 - ρ) / M
    rw [h1, e]
    omega
  have hinj : Function.Injective (fun j : ℕ => ρ + M * j) := by
    intro j j' hj
    exact Nat.eq_of_mul_eq_mul_left hM (Nat.add_left_cancel hj)
  have hIio : ∀ n : ℕ, (Set.Iio n : Set ℕ) = ((Finset.range n : Finset ℕ) : Set ℕ) := by
    intro n; ext x; simp
  have hcard : ∀ n : ℕ, (Set.Iio n : Set ℕ).ncard = n := by
    intro n
    rw [hIio, Set.ncard_coe_finset, Finset.card_range]
  have hnum : ∀ N : ℕ, A ∩ P ∩ Set.Iio N =
      (fun j : ℕ => ρ + M * j) '' ({j : ℕ | ρ + M * j ∈ A} ∩ Set.Iio (J N)) := by
    intro N
    ext x
    constructor
    · rintro ⟨⟨hxA, hxP⟩, hxN⟩
      obtain ⟨j, rfl⟩ := (hP x).1 hxP
      exact ⟨j, ⟨hxA, (hlt N j).1 hxN⟩, rfl⟩
    · rintro ⟨j, ⟨hjA, hjJ⟩, rfl⟩
      exact ⟨⟨hjA, (hP _).2 ⟨j, rfl⟩⟩, (hlt N j).2 hjJ⟩
  have hden : ∀ N : ℕ, P ∩ Set.Iio N =
      (fun j : ℕ => ρ + M * j) '' (Set.Iio (J N)) := by
    intro N
    ext x
    constructor
    · rintro ⟨hxP, hxN⟩
      obtain ⟨j, rfl⟩ := (hP x).1 hxP
      exact ⟨j, (hlt N j).1 hxN, rfl⟩
    · rintro ⟨j, hjJ, rfl⟩
      exact ⟨(hP _).2 ⟨j, rfl⟩, (hlt N j).2 hjJ⟩
  have hJtop : Filter.Tendsto J Filter.atTop Filter.atTop := by
    rw [Filter.tendsto_atTop_atTop]
    intro b
    refine ⟨b * M, fun a ha => ?_⟩
    rw [hJ]
    show b ≤ (a + M - 1 - ρ) / M
    rw [Nat.le_div_iff_mul_le hM]
    omega
  refine (h.comp hJtop).congr (fun N => ?_)
  show ((({j : ℕ | ρ + M * j ∈ A} ∩ Set.Iio (J N)).ncard : ℕ) : ℝ) / (J N : ℝ) =
    ((A ∩ P ∩ Set.Iio N).ncard : ℝ) / ((P ∩ Set.Iio N).ncard : ℝ)
  rw [hnum N, hden N, Set.ncard_image_of_injective _ hinj, Set.ncard_image_of_injective _ hinj,
    hcard]

/-! ### The claim -/

theorem density_part {r t : ℕ} (hr : 37 ≤ r) (ht : 1 ≤ t) :
    (∀ s s' : ℕ, 2 ≤ s → 2 ≤ s' → s ≠ s' →
      Disjoint (guardSet r t s) (guardSet r t s')) ∧
    relDensity {n : ℕ | ∃ s : ℕ, 2 ≤ s ∧ n ∈ guardSet r t s} (srcFamily r t) (1 / 8) := by
  refine ⟨fun s s' _ _ hne => ?_, ?_⟩
  · rw [Set.disjoint_left]
    rintro n ⟨-, k, hk, hs, -⟩ ⟨-, k', hk', hs', -⟩
    rw [hk] at hk'
    cases hk'
    exact hne (hs.symm.trans hs')
  · obtain ⟨ρ, M, k0, D, hM, hρ, hD, hP, hrun⟩ := progression hr ht
    refine relDensity_transfer hM hρ hP ?_
    have hset : {j : ℕ | ρ + M * j ∈ {n : ℕ | ∃ s : ℕ, 2 ≤ s ∧ n ∈ guardSet r t s}} =
        {j : ℕ | ∃ s : ℕ, 2 ≤ s ∧ sOf (k0 + D * j) = s ∧
          wOf (k0 + D * j) % 4 = 3 ^ s % 4} := by
      ext j
      constructor
      · rintro ⟨s, hs, -, k, hk, hsk, hw⟩
        rw [hrun j] at hk
        cases hk
        exact ⟨s, hs, hsk, hw⟩
      · rintro ⟨s, hs, hsk, hw⟩
        exact ⟨s, hs, (hP _).2 ⟨j, rfl⟩, _, hrun j, hsk, hw⟩
    rw [hset]
    exact density_j hD

/-- The claim: the endpoints, the local merger and the prefix margins, and
the disjoint guards of relative density `1/8`. -/
theorem claim : statement :=
  ⟨part_one, fun _ _ hr ht => density_part hr ht⟩

end Collatz.L8261
