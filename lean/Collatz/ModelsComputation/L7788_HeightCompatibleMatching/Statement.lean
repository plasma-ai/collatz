/-
Collatz/ModelsComputation/L7788_HeightCompatibleMatching/Statement.lean --
the statement of claim L7788 (height-compatible matching).

Wiki claim: wiki/theory/models_computation/pair_trace/L7788_height_compatible_matching.
Statement field: Let n>=1. Let J be a finite multiset of distinct job copies with heights
0,...,n, real thresholds t(v) and nonnegative weights a(v). Let S be a
finite set of source slots with heights 0,...,n-1 and real values s(m).
Fix delta_j>=0. A job of height o can use a slot of height j precisely
when (o=j and s<=t) or (o=j+1 and s+delta_j<=t).
For A subset J, let A_o(t) and S_j(t) count jobs of height o and slots
of height j up to t. Put
D(A)=max_{t_0,...,t_n}[sum_o A_o(t_o)-
sum_{j=0}^{n-1} S_j(max(t_j,t_{j+1}-delta_j))], allowing empty thresholds.
Then the maximum size of an injectively assignable subset of A is
|A|-D(A). The maximum total assigned weight is
integral_0^infinity (|A_u|-D(A_u))du, where A_u={v:a(v)>=u}.

Rendering notes:

* The multiset of distinct job copies is a finite type `ι` (one element
  per copy) with height `h : ι → Fin (n+1)`, threshold `thr : ι → ℝ` and
  weight `a : ι → ℝ`; the slots are a finite type `κ` with height
  `g : κ → Fin n` and value `s : κ → ℝ`; `delta_j` is `δ : Fin n → ℝ`.
  Both types are in `Type`; `A ⊆ J` is `A : Finset ι`.
* "A job of height `o` can use a slot `m` of height `j`" is `Compat`:
  `o = j` (`h v = (g m).castSucc`) with `s m ≤ thr v`, or `o = j + 1`
  (`h v = (g m).succ`) with `s m + δ j ≤ thr v`.
* "Injectively assignable subset" is `Matchable`: an injection of the
  subset (as a subtype) into the slots along compatible pairs. The maximum size is the
  greatest element of the set of sizes of assignable subsets of `A`
  (`IsGreatest`), and likewise for the total weight.
* `A_o(t)` is `jobCount` (jobs of `A` of height `o` with threshold at
  most `t`) and `S_j(t)` is `slotCount`. The thresholds `t_0,…,t_n` are
  a vector `τ : Fin (n+1) → ℝ`; `t_{j+1} - δ_j` is `τ j.succ - δ j`.
* `D(A)` is `deficit`, the supremum in `ℤ` of the displayed integer
  expression over all real threshold vectors. "Allowing empty thresholds"
  is automatic: a real threshold below every job threshold and slot value
  gives empty counts, since the sets are finite; the supremum is a
  maximum (proved in `Proof.lean`).
* `A_u = {v : a v ≥ u}` is `level a A u`, the jobs of `A` of weight at
  least `u`; the integral is the Lebesgue integral over `(0, ∞)` of the
  real number `|A_u| - D(A_u)`.
* Both conclusions are asserted for every `A`, every weight vector
  `a ≥ 0` and every `δ ≥ 0`; `n ≥ 1` is a hypothesis.
-/
import Mathlib

namespace Collatz.L7788

variable {n : ℕ} {ι κ : Type}

/-- A job `v` can use the slot `m`: same height and `s ≤ t`, or one height
above and `s + δ_j ≤ t`. -/
def Compat (h : ι → Fin (n + 1)) (thr : ι → ℝ) (g : κ → Fin n) (s : κ → ℝ)
    (δ : Fin n → ℝ) (v : ι) (m : κ) : Prop :=
  (h v = (g m).castSucc ∧ s m ≤ thr v) ∨
    (h v = (g m).succ ∧ s m + δ (g m) ≤ thr v)

/-- The jobs of `B` can be assigned injectively to compatible slots. -/
def Matchable (h : ι → Fin (n + 1)) (thr : ι → ℝ) (g : κ → Fin n) (s : κ → ℝ)
    (δ : Fin n → ℝ) (B : Finset ι) : Prop :=
  ∃ f : {v // v ∈ B} → κ, Function.Injective f ∧ ∀ v, Compat h thr g s δ v.1 (f v)

/-- `A_o(t)`: the jobs of `A` of height `o` with threshold at most `x`. -/
noncomputable def jobCount (h : ι → Fin (n + 1)) (thr : ι → ℝ) (A : Finset ι) (o : Fin (n + 1))
    (x : ℝ) : ℤ :=
  ((A.filter fun v => h v = o ∧ thr v ≤ x).card : ℤ)

/-- `S_j(t)`: the slots of height `j` with value at most `x`. -/
noncomputable def slotCount [Fintype κ] (g : κ → Fin n) (s : κ → ℝ) (j : Fin n) (x : ℝ) : ℤ :=
  ((Finset.univ.filter fun m => g m = j ∧ s m ≤ x).card : ℤ)

/-- `D(A)`: the supremum over threshold vectors `τ = (t_0, …, t_n)` of
`∑_o A_o(t_o) - ∑_j S_j(max(t_j, t_(j+1) - δ_j))`. -/
noncomputable def deficit [Fintype κ] (h : ι → Fin (n + 1)) (thr : ι → ℝ)
    (g : κ → Fin n) (s : κ → ℝ) (δ : Fin n → ℝ) (A : Finset ι) : ℤ :=
  sSup (Set.range fun τ : Fin (n + 1) → ℝ =>
    ∑ o, jobCount h thr A o (τ o) -
      ∑ j : Fin n, slotCount g s j (max (τ j.castSucc) (τ j.succ - δ j)))

/-- `A_u = {v ∈ A : a v ≥ u}`. -/
noncomputable def level (a : ι → ℝ) (A : Finset ι) (u : ℝ) : Finset ι :=
  A.filter fun v => u ≤ a v

/-- The full claim: the maximum size of an assignable subset of `A` is
`|A| - D(A)`, and the maximum total assigned weight is
`∫_0^∞ (|A_u| - D(A_u)) du`. -/
def statement : Prop :=
  ∀ (n : ℕ), 1 ≤ n → ∀ (ι κ : Type) [Fintype ι] [Fintype κ]
    (h : ι → Fin (n + 1)) (thr a : ι → ℝ) (g : κ → Fin n) (s : κ → ℝ)
    (δ : Fin n → ℝ), (∀ v, 0 ≤ a v) → (∀ j, 0 ≤ δ j) → ∀ A : Finset ι,
    IsGreatest {k : ℤ | ∃ B ⊆ A, Matchable h thr g s δ B ∧ (B.card : ℤ) = k}
        ((A.card : ℤ) - deficit h thr g s δ A) ∧
      IsGreatest {w : ℝ | ∃ B ⊆ A, Matchable h thr g s δ B ∧ w = ∑ v ∈ B, a v}
        (∫ u in Set.Ioi (0 : ℝ),
          (((level a A u).card : ℝ) - (deficit h thr g s δ (level a A u) : ℝ)))

end Collatz.L7788
