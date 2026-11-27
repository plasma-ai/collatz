/-
Collatz/SpinePotential/L24_WindowedDescentSchema/Fidelity.lean --
statement-fidelity suite for claim L24 (windowed descent schema).

Wiki statement (wiki/theory/spine_potential/L24_windowed_descent_schema):
"Let S be a set, F : S -> S a map, t in S a target, (W, <) a
well-founded strict partial order, Phi : S \ {t} -> W, and
m : S \ {t} -> Z_{>=1}. Suppose for every n in S \ {t} at least one
of: (a) t is among F(n), F^2(n), ..., F^{m(n)}(n); or (b)
F^{m(n)}(n) != t and Phi(F^{m(n)}(n)) < Phi(n). Then for every n in
S there is a k >= 0 with F^k(n) = t."

The pins transcribe the prose statement raw (no named part defs) and
prove it from `L24.claim`; the prose-domain pin closes the
totalization gap (`Φ`/`m` total vs. the prose's `S \ {t}`) by kernel
proof; the non-vacuity witness instantiates the schema on real data.
-/
import Collatz.SpinePotential.L24_WindowedDescentSchema.Proof

namespace Collatz.L24

/-- RESTATEMENT PIN, total form: the prose statement transcribed raw
-- per-point (a)/(b) exactly as on the wiki page, `m ≥ 1` carried as
the prose's side condition, `Φ`/`m` total on `S` (the documented
benign widening: neither hypothesis nor conclusion reads them at
`t`). Discharged by `claim`, so the packaged statement says no more
and no less than the prose. -/
private theorem pin_1 {S W : Type} (F : S → S) (t : S)
    (r : W → W → Prop) (hwf : WellFounded r) (Φ : S → W) (m : S → ℕ)
    (hm : ∀ n, n ≠ t → 1 ≤ m n)
    (h : ∀ n, n ≠ t →
      (∃ i, 1 ≤ i ∧ i ≤ m n ∧ F^[i] n = t) ∨
      (F^[m n] n ≠ t ∧ r (Φ (F^[m n] n)) (Φ n))) :
    ∀ n, ∃ k, F^[k] n = t :=
  L24.claim S W F t r hwf Φ m ⟨hm, h⟩

/-- NAMED-PART PINS: the statement's part defs say exactly what the
prose's (a), (b), hypothesis bundle, and conclusion say. -/
private theorem pin_2 {S : Type} (F : S → S) (t : S) (m : S → ℕ) (n : S) :
    WindowHits F t m n ↔ ∃ i, 1 ≤ i ∧ i ≤ m n ∧ F^[i] n = t :=
  Iff.rfl

private theorem pin_3 {S W : Type} (F : S → S) (t : S) (r : W → W → Prop)
    (Φ : S → W) (m : S → ℕ) (n : S) :
    WindowDescends F t r Φ m n ↔
      (F^[m n] n ≠ t ∧ r (Φ (F^[m n] n)) (Φ n)) :=
  Iff.rfl

private theorem pin_4 {S : Type} (F : S → S) (t : S) :
    Converges F t ↔ ∀ n, ∃ k, F^[k] n = t :=
  Iff.rfl

/-- RESTATEMENT PIN, PROSE DOMAIN FORM: the prose defines `Φ` and `m`
only on `S \ {t}`; the packaged statement totalizes both. This pin
PROVES the prose's partial-domain form from the total form, closing
that gap by kernel proof: transcribed with `Φ`/`m` on the subtype
`{s : S // s ≠ t}`, then totalized by cases and discharged by
`claim`. -/
theorem prose_domain_pin {S W : Type} (F : S → S) (t : S)
    (r : W → W → Prop) (hwf : WellFounded r)
    (Φ : {s : S // s ≠ t} → W) (m : {s : S // s ≠ t} → ℕ)
    (hm : ∀ n : {s : S // s ≠ t}, 1 ≤ m n)
    (h : ∀ n : {s : S // s ≠ t},
      (∃ i, 1 ≤ i ∧ i ≤ m n ∧ F^[i] n.1 = t) ∨
      (∃ hne : F^[m n] n.1 ≠ t, r (Φ ⟨F^[m n] n.1, hne⟩) (Φ n))) :
    ∀ n, ∃ k, F^[k] n = t := by
  classical
  by_cases hS : ∀ s : S, s = t
  · exact fun n => ⟨0, by simpa using hS n⟩
  · push Not at hS
    obtain ⟨s0, hs0⟩ := hS
    refine L24.claim S W F t r hwf
      (fun s => if hst : s = t then Φ ⟨s0, hs0⟩ else Φ ⟨s, hst⟩)
      (fun s => if hst : s = t then 1 else m ⟨s, hst⟩)
      ⟨fun n hn => ?_, fun n hn => ?_⟩
    · beta_reduce
      rw [dif_neg hn]
      exact hm ⟨n, hn⟩
    · unfold WindowHits WindowDescends
      beta_reduce
      rcases h ⟨n, hn⟩ with ⟨i, h1, h2, h3⟩ | ⟨hne, hr⟩
      · left
        refine ⟨i, h1, ?_, h3⟩
        rw [show (if hst : n = t then 1 else m ⟨n, hst⟩) = m ⟨n, hn⟩ from
          dif_neg hn]
        exact h2
      · right
        have hne' : F^[m ⟨n, hn⟩] n ≠ t := hne
        have hr' : r (Φ ⟨F^[m ⟨n, hn⟩] n, hne'⟩) (Φ ⟨n, hn⟩) := hr
        rw [show (if hst : n = t then 1 else m ⟨n, hst⟩) = m ⟨n, hn⟩ from
          dif_neg hn]
        refine ⟨hne', ?_⟩
        rw [dif_neg hne', dif_neg hn]
        exact hr'

/-- NON-VACUITY WITNESS: the schema's hypotheses are jointly
satisfiable and produce real content -- instantiated at
`(ℕ, n ↦ n - 1, 0)` with `W = ℕ`, `Φ = id`, `m = 1` it yields
"every n descends to 0". This also witnesses the deliberately unused
`m ≥ 1` hypothesis (a documented fidelity artifact): the witness
supplies it even though the proof never reads it. -/
private theorem pin_5 : ∀ n : ℕ, ∃ k, (fun n : ℕ => n - 1)^[k] n = 0 := by
  refine L24.claim ℕ ℕ (fun n : ℕ => n - 1) 0 (· < ·) wellFounded_lt
    id (fun _ => 1) ⟨fun _ _ => le_refl 1, fun n hn => ?_⟩
  unfold WindowHits WindowDescends
  rcases Nat.lt_or_ge n 2 with h2 | h2
  · exact Or.inl ⟨1, le_refl 1, le_refl 1, by
      simp only [Function.iterate_one]
      omega⟩
  · refine Or.inr ⟨?_, ?_⟩
    · simp only [Function.iterate_one]
      omega
    · show ((fun n : ℕ => n - 1)^[1] n : ℕ) < n
      simp only [Function.iterate_one]
      omega

end Collatz.L24
