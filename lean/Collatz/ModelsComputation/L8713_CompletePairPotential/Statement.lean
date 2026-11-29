/-
Collatz/ModelsComputation/L8713_CompletePairPotential/Statement.lean -- the
statement of claim L8713 (complete discounted source-pair potential).

Wiki claim: wiki/theory/models_computation/moving_scale_hubs/L8713_complete_pair_potential.
Statement field: For T(n)=n/2 on even n and (qn+c)/2 on odd n, with (q,c) in {(3,1),(3,-1),(5,1)}, let e_B(n) be the first value at least B, or zero if no such value occurs. For integer A>=2 and j>=0 put K_(A,j)=sum_(f>0) #{1<=n<A:e_(2^j A)(n)=f}^2, E_A=K_(A,0), mu=12/5, t=5/12 and Q_A=sum_(j>=0)t^j K_(A,j). At height 2^(j+1)A let L_j,N_j count sources in [1,A) and [A,2A), respectively, by nonzero exit; put D_(A,j)=sum_f(2L_j(f)N_j(f)+N_j(f)^2) and B_A=sum_(j>=0)t^j D_(A,j). Then E_A<=Q_A<=(12/7)(A-1)^2 and Q_(2A)=mu(Q_A-E_A)+B_A. After Q levels 0 through J, its remainder is at most t^(J+1)s_J^2/(1-t), where s_J is the surviving original count. After B levels 0 through J, its remainder is at most t^(J+1)(2ln+n^2)/(1-t), where l,n are the surviving old and newborn counts.

Rendering notes:

* `step q c` is T on ℤ (`2 ∣ n` even, else `(q n + c) / 2`, exact
  division on odd n); the pair (q,c) ranges over the three listed
  cases by the hypothesis of `statement`. `exitVal q c B n` is e_B(n)
  for `n : ℕ`: the first value at least `B` of the orbit n, T n, T² n,
  ... (index 0 included), found by `Nat.find`, and `0` when no orbit
  value is at least `B`.
* `cnt q c B lo hi f` is #{lo ≤ n < hi : e_B(n) = f}. `K q c A j`
  is K_(A,j) (height `2^j * A`, sources in [1,A)); the sum over f > 0
  is the `finsum` over `Set.Ioi 0` (only finitely many f have a
  nonzero count, so it is the genuine sum). E_A is `K q c A 0`.
* `Qpot` is Q_A as a real `tsum` of `(5/12)^j * K_(A,j)`, t = 5/12 and
  mu = 12/5 written as the literals; `statement` asserts
  summability of the Q series and of the B series, so the `tsum` is
  the true sum, not the junk value 0.
* `levL`, `levN` are L_j, N_j: counts at height `2^(j+1) * A` of the
  sources in [1,A) and [A,2A) by exit f. `D` is D_(A,j), summing over
  f > 0 (a nonzero exit is a positive exit, since an exit is at
  least `B ≥ 1`); `Bpot` is B_A.
* "Surviving count" is `surv q c B lo hi`, the number of sources in
  [lo,hi) with nonzero exit at height `B`: s_J is
  `surv q c (2^J * A) 1 A`; l and n of the birth tail are
  `surv q c (2^(J+1) * A) 1 A` and `surv q c (2^(J+1) * A) A (2*A)`.
* "Remainder after levels 0 through J" is the full sum minus the
  partial sum over `Finset.range (J+1)`; the upper bounds are
  asserted for every J. `1 - t` is `1 - 5/12`.
-/
import Mathlib

namespace Collatz.L8713

/-- The map `T` with parameters `(q, c)` on integers: halve an even `n`,
send an odd `n` to `(q * n + c) / 2`. -/
def step (q : ℕ) (c : ℤ) (n : ℤ) : ℤ :=
  if 2 ∣ n then n / 2 else ((q : ℤ) * n + c) / 2

open scoped Classical in
/-- `e_B(n)`: the first value at least `B` of the orbit `n, T n, T^2 n, ...`,
or `0` if there is none. -/
noncomputable def exitVal (q : ℕ) (c : ℤ) (B : ℕ) (n : ℕ) : ℤ :=
  if h : ∃ k : ℕ, (B : ℤ) ≤ (step q c)^[k] (n : ℤ) then
    (step q c)^[Nat.find h] (n : ℤ)
  else 0

/-- `#{lo ≤ n < hi : e_B(n) = f}`. -/
noncomputable def cnt (q : ℕ) (c : ℤ) (B lo hi : ℕ) (f : ℤ) : ℕ :=
  ((Finset.Ico lo hi).filter fun n => exitVal q c B n = f).card

/-- The number of sources `lo ≤ n < hi` with nonzero exit at height `B`. -/
noncomputable def surv (q : ℕ) (c : ℤ) (B lo hi : ℕ) : ℕ :=
  ((Finset.Ico lo hi).filter fun n => exitVal q c B n ≠ 0).card

/-- `K_(A,j) = sum_(f>0) #{1 ≤ n < A : e_(2^j A)(n) = f}^2`. -/
noncomputable def K (q : ℕ) (c : ℤ) (A j : ℕ) : ℕ :=
  ∑ᶠ f ∈ Set.Ioi (0 : ℤ), cnt q c (2 ^ j * A) 1 A f ^ 2

/-- `Q_A = sum_(j ≥ 0) t^j K_(A,j)` with `t = 5/12`. -/
noncomputable def Qpot (q : ℕ) (c : ℤ) (A : ℕ) : ℝ :=
  ∑' j : ℕ, (5 / 12 : ℝ) ^ j * (K q c A j : ℝ)

/-- `L_j(f)`: sources in `[1, A)` with exit `f` at height `2^(j+1) A`. -/
noncomputable def levL (q : ℕ) (c : ℤ) (A j : ℕ) (f : ℤ) : ℕ :=
  cnt q c (2 ^ (j + 1) * A) 1 A f

/-- `N_j(f)`: sources in `[A, 2A)` with exit `f` at height `2^(j+1) A`. -/
noncomputable def levN (q : ℕ) (c : ℤ) (A j : ℕ) (f : ℤ) : ℕ :=
  cnt q c (2 ^ (j + 1) * A) A (2 * A) f

/-- `D_(A,j) = sum_f (2 L_j(f) N_j(f) + N_j(f)^2)`, over the nonzero exits. -/
noncomputable def D (q : ℕ) (c : ℤ) (A j : ℕ) : ℕ :=
  ∑ᶠ f ∈ Set.Ioi (0 : ℤ), (2 * levL q c A j f * levN q c A j f + levN q c A j f ^ 2)

/-- `B_A = sum_(j ≥ 0) t^j D_(A,j)` with `t = 5/12`. -/
noncomputable def Bpot (q : ℕ) (c : ℤ) (A : ℕ) : ℝ :=
  ∑' j : ℕ, (5 / 12 : ℝ) ^ j * (D q c A j : ℝ)

/-- The statement of L8713. -/
def statement : Prop :=
  ∀ (q : ℕ) (c : ℤ), ((q = 3 ∧ c = 1) ∨ (q = 3 ∧ c = -1) ∨ (q = 5 ∧ c = 1)) →
    ∀ A : ℕ, 2 ≤ A →
      Summable (fun j : ℕ => (5 / 12 : ℝ) ^ j * (K q c A j : ℝ)) ∧
      Summable (fun j : ℕ => (5 / 12 : ℝ) ^ j * (D q c A j : ℝ)) ∧
      (K q c A 0 : ℝ) ≤ Qpot q c A ∧
      Qpot q c A ≤ 12 / 7 * ((A : ℝ) - 1) ^ 2 ∧
      Qpot q c (2 * A) = 12 / 5 * (Qpot q c A - (K q c A 0 : ℝ)) + Bpot q c A ∧
      (∀ J : ℕ,
        Qpot q c A - ∑ j ∈ Finset.range (J + 1), (5 / 12 : ℝ) ^ j * (K q c A j : ℝ) ≤
          (5 / 12 : ℝ) ^ (J + 1) * (surv q c (2 ^ J * A) 1 A : ℝ) ^ 2 / (1 - 5 / 12)) ∧
      (∀ J : ℕ,
        Bpot q c A - ∑ j ∈ Finset.range (J + 1), (5 / 12 : ℝ) ^ j * (D q c A j : ℝ) ≤
          (5 / 12 : ℝ) ^ (J + 1) *
            (2 * (surv q c (2 ^ (J + 1) * A) 1 A : ℝ) * (surv q c (2 ^ (J + 1) * A) A (2 * A) : ℝ)
              + (surv q c (2 ^ (J + 1) * A) A (2 * A) : ℝ) ^ 2) / (1 - 5 / 12))

end Collatz.L8713
