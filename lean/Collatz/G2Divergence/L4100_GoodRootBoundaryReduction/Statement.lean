/-
Collatz/G2Divergence/L4100_GoodRootBoundaryReduction/Statement.lean -- the
statement of claim L4100 (good roots and the full P5 boundary condition).

Wiki claim: wiki/theory/g2_divergence/L4100_good_root_boundary_reduction.
Statement field: Put D={z>=4:v_2(z) in {2,3}}, f_d(z)=(3^d*z+2^d)/2^(d+1),
and g_d(z)=2^d*(2z-1)/3^d, for d in {2,3}. An inverse is
admissible when integral and at least four. Let past(z) be the
maximum total odd count of an inverse history, fut(z) its forward
P5 time with all anchors in D and the exit block excluded,
b(z)=floor(log_2 z), and K_b=min{k:3^k>2^(b+1)}.
The unique maximizing inverse chooses depth three whenever admissible,
then depth two, and terminates. A boundary passes past(z)>=K_b(z)
while its maximizing predecessor u fails its own threshold. Its class
(s,d,kappa,delta,e), where s=past(z)-K_b(z), d=v_2(u),
kappa=K_b(z)-K_b(u), delta=b(z)-b(u), e=v_2(z), satisfies
d,e in {2,3}, 0<=kappa<=delta<=1, and 0<=s<d-kappa,
giving 26 local possibilities. Every full hit, which additionally
has fut(z)>=b(z)+1, descends to a full boundary hit.
Good roots are
inverse-free points of D other than those divisible by three with
depth two. Boundary states are in bijection with good roots whose
forward chain crosses the past threshold before exit. If J_* is
the first crossing time and Theta(rho)=J_*+b(z_*)+1, then absence
of all full boundary hits is equivalent to fut(rho)<Theta(rho) for
every such root. With eta_minus=(2log_2(3)-3)/3 and
eta_plus=(3log_2(3)-4)/4, this absence implies
fut(z)<(2+eta_plus)log_2(z+4)+6 for every z in D;
the bound fut(rho)<=(2+eta_minus)log_2(rho) for every good root
suffices for that absence. No unconditional future bound is asserted.

Rendering notes:

* Integers are natural numbers; `depth z` is `v_2(z)` (`padicValNat 2`),
  `InD z` is `z ∈ D`, `back d z` is `g_d(z)` with natural-number
  division (exact when `3^d ∣ 2z - 1`), and `nxt z` is
  `f_d(z)` for `d = v_2(z)` (`f_d` is only used at anchors, where
  `d = v_2(z)`; the division is exact there).
* `Adm d z` is "`g_d(z)` is an admissible inverse of `z`": `d ∈ {2,3}`,
  `3^d ∣ 2z - 1` (integral) and `4 ≤ g_d(z)`. An inverse history is
  `BackReach z k`: a finite chain of admissible inverses, `k` the sum
  of the depths (the empty history is allowed). `past z` is the
  `sSup` of the totals; the statement itself includes that this
  supremum is attained and bounds every history (first part, with
  termination `g_d(z) < z`).
* `MaxEdge z d u` says that the inverse `u = g_d(z)` of depth `d` is
  maximizing: `d + past u = past z`. The first part states that this
  holds exactly for the greedy choice (depth three if admissible, else
  depth two if admissible), that such a choice exists as soon as some
  inverse is admissible (and then is unique), and that `past z = 0`
  when there is none. It is stated for every `z ≥ 4`, not only on `D`.
* `b z = ⌊log_2 z⌋` is `Nat.log 2 z`, `K z = sInf {k | 2^(b z + 1) <
  3^k}`. The class `(s, d, κ, δ, e)` is read over `ℤ`, so that
  `s`, `κ`, `δ` are the true differences; `IsLocalClass` is the list of
  constraints, and "26 local possibilities" is the `Set.ncard` of the
  set of integer 5-tuples satisfying it. The class statement is made
  for every maximizing predecessor `u` of a boundary `z`.
* The forward chain of `z` is `nxt^[j] z`, with `Valid z n` saying that
  the anchors `nxt^[0] z, …, nxt^[n] z` all lie in `D`, and
  `timeUpTo z n = ∑_{i<n} (v_2(nxt^[i] z) + 1)` the total time of the
  first `n` complete blocks. `fut z : ℕ∞` is the supremum of
  `timeUpTo z n` over `n` with `Valid z n`: all anchors in `D`, the
  exit block (to an image outside `D`) excluded; it is `0` if `z ∉ D`
  or the first image leaves `D`, and `⊤` for an infinite chain in `D`.
* `Boundary z`: `z ∈ D`, `K z ≤ past z`, and a maximizing predecessor
  `u` with `past u < K u`. "Full hit" is `InD z`, `K z ≤ past z`,
  `b z + 1 ≤ fut z`. "Descends to" is `MaxDesc z z'`: `z'` is reached
  from `z` by iterating maximizing predecessors (zero or more times).
* `GoodRoot ρ`: `ρ ∈ D`, no admissible inverse, and not (`v_2 ρ = 2`
  and `3 ∣ ρ`). `Crosses ρ`: some index `j` with `Valid ρ j` and
  `K (nxt^[j] ρ) ≤ past (nxt^[j] ρ)`; `FirstCross ρ j` is the least
  such `j`, so `J_* = timeUpTo ρ j`, `z_* = nxt^[j] ρ` and
  `Theta ρ j = J_* + b z_* + 1`.
* The bijection is `Set.BijOn φ` between the boundaries and the good
  roots that cross, with `φ z` the root reached by greedy descent from
  `z` (`MaxDesc z (φ z)`) and `z` the first crossing of its forward
  chain.
* "Absence of all full boundary hits" is `NoFullBoundaryHit`, i.e. no
  boundary `z` has `b z + 1 ≤ fut z`. The equivalence is over every
  good root `ρ` and first crossing index `j`. The bounds on `fut` are
  stated as `fut z = n` for a natural number `n` with the real
  inequality, so they include finiteness. `η_-`, `η_+` are
  `etaMinus`, `etaPlus` with `Real.logb 2 3`. The closing remark that no
  unconditional bound is asserted adds no Lean content.
-/
import Mathlib

namespace Collatz.L4100

/-- The 2-adic valuation `v_2(z)`. -/
def depth (z : ℕ) : ℕ := padicValNat 2 z

/-- The set `D = {z ≥ 4 : v_2(z) ∈ {2, 3}}` of P5 anchors. -/
def InD (z : ℕ) : Prop := 4 ≤ z ∧ (depth z = 2 ∨ depth z = 3)

/-- The forward block `f_d(z) = (3^d z + 2^d) / 2^(d+1)` with
`d = v_2(z)`. -/
def nxt (z : ℕ) : ℕ := (3 ^ depth z * z + 2 ^ depth z) / 2 ^ (depth z + 1)

/-- The inverse `g_d(z) = 2^d (2z - 1) / 3^d`. -/
def back (d z : ℕ) : ℕ := 2 ^ d * (2 * z - 1) / 3 ^ d

/-- `g_d(z)` is an admissible inverse: `d ∈ {2, 3}`, integral and at
least four. -/
def Adm (d z : ℕ) : Prop := (d = 2 ∨ d = 3) ∧ 3 ^ d ∣ 2 * z - 1 ∧ 4 ≤ back d z

/-- An inverse history from `z` with total odd count `k`, the sum of
the depths of its admissible inverse blocks. -/
inductive BackReach : ℕ → ℕ → Prop
  | nil (z : ℕ) : BackReach z 0
  | step {z k : ℕ} (d : ℕ) : Adm d z → BackReach (back d z) k → BackReach z (d + k)

/-- `past z`, the maximum total odd count of an inverse history. -/
noncomputable def past (z : ℕ) : ℕ := sSup {k | BackReach z k}

/-- The maximizing inverse edge `z ← u = g_d(z)`. -/
def MaxEdge (z d u : ℕ) : Prop := Adm d z ∧ u = back d z ∧ d + past u = past z

/-- The band `b(z) = ⌊log_2 z⌋`. -/
def band (z : ℕ) : ℕ := Nat.log 2 z

/-- The threshold `K_b(z) = min {k : 3^k > 2^(b(z)+1)}`. -/
noncomputable def thr (z : ℕ) : ℕ := sInf {k | 2 ^ (band z + 1) < 3 ^ k}

/-- Iterated maximizing predecessors (zero or more). -/
inductive MaxDesc : ℕ → ℕ → Prop
  | refl (z : ℕ) : MaxDesc z z
  | step {z d u r : ℕ} : MaxEdge z d u → MaxDesc u r → MaxDesc z r

/-- The anchors `nxt^[0] z, …, nxt^[n] z` all lie in `D`. -/
def Valid (z n : ℕ) : Prop := ∀ j ≤ n, InD (nxt^[j] z)

/-- The total time of the first `n` forward blocks, `∑ (d_i + 1)`. -/
def timeUpTo (z n : ℕ) : ℕ := ∑ i ∈ Finset.range n, (depth (nxt^[i] z) + 1)

/-- The forward P5 time of `z`: all anchors in `D`, exit block excluded. -/
noncomputable def fut (z : ℕ) : ℕ∞ := ⨆ n, ⨆ (_ : Valid z n), (timeUpTo z n : ℕ∞)

/-- A boundary: passes the past threshold while its maximizing
predecessor fails its own. -/
def Boundary (z : ℕ) : Prop :=
  InD z ∧ thr z ≤ past z ∧ ∃ d u, MaxEdge z d u ∧ past u < thr u

/-- A full boundary hit. -/
def FullBoundaryHit (z : ℕ) : Prop := Boundary z ∧ ((band z + 1 : ℕ) : ℕ∞) ≤ fut z

/-- Absence of all full boundary hits. -/
def NoFullBoundaryHit : Prop := ∀ z, ¬ FullBoundaryHit z

/-- The local constraints on a class `(s, d, κ, δ, e)`. -/
def IsLocalClass (s d κ δ e : ℤ) : Prop :=
  (d = 2 ∨ d = 3) ∧ (e = 2 ∨ e = 3) ∧ 0 ≤ κ ∧ κ ≤ δ ∧ δ ≤ 1 ∧ 0 ≤ s ∧ s < d - κ

/-- A good root: an inverse-free point of `D`, other than a depth-two
point divisible by three. -/
def GoodRoot (ρ : ℕ) : Prop :=
  InD ρ ∧ (∀ d, ¬ Adm d ρ) ∧ ¬ (depth ρ = 2 ∧ 3 ∣ ρ)

/-- The forward chain of `ρ` crosses the past threshold before exit. -/
def Crosses (ρ : ℕ) : Prop :=
  ∃ j, Valid ρ j ∧ thr (nxt^[j] ρ) ≤ past (nxt^[j] ρ)

/-- `j` is the first crossing index of the forward chain of `ρ`. -/
def FirstCross (ρ j : ℕ) : Prop :=
  Valid ρ j ∧ thr (nxt^[j] ρ) ≤ past (nxt^[j] ρ) ∧
    ∀ i < j, past (nxt^[i] ρ) < thr (nxt^[i] ρ)

/-- `Theta(ρ) = J_* + b(z_*) + 1` for the first crossing index `j`. -/
def Theta (ρ j : ℕ) : ℕ := timeUpTo ρ j + band (nxt^[j] ρ) + 1

/-- `η_- = (2 log_2 3 - 3) / 3`. -/
noncomputable def etaMinus : ℝ := (2 * Real.logb 2 3 - 3) / 3

/-- `η_+ = (3 log_2 3 - 4) / 4`. -/
noncomputable def etaPlus : ℝ := (3 * Real.logb 2 3 - 4) / 4

/-- The claim: greedy maximality, the 26 local classes, descent of
full hits to full boundary hits, the bijection of boundaries with
crossing good roots, the root equivalence, and the conditional
logarithmic bounds. -/
def statement : Prop :=
  -- greedy maximality and termination, for every `z ≥ 4`
  (∀ z : ℕ, 4 ≤ z →
      (∀ d, Adm d z → back d z < z) ∧
      (BackReach z (past z) ∧ ∀ k, BackReach z k → k ≤ past z) ∧
      ((∀ d, ¬ Adm d z) → past z = 0) ∧
      ((∃ d, Adm d z) → ∃! p : ℕ × ℕ, MaxEdge z p.1 p.2) ∧
      (∀ d u, MaxEdge z d u ↔
        (((d = 3 ∧ Adm 3 z) ∨ (d = 2 ∧ ¬ Adm 3 z ∧ Adm 2 z)) ∧ u = back d z))) ∧
  -- the local class of a boundary, and the count of local classes
  (∀ z d u : ℕ, InD z → thr z ≤ past z → MaxEdge z d u → past u < thr u →
      IsLocalClass ((past z : ℤ) - thr z) (depth u) ((thr z : ℤ) - thr u)
        ((band z : ℤ) - band u) (depth z)) ∧
  Set.ncard {t : ℤ × ℤ × ℤ × ℤ × ℤ |
      IsLocalClass t.1 t.2.1 t.2.2.1 t.2.2.2.1 t.2.2.2.2} = 26 ∧
  -- every full hit descends to a full boundary hit
  (∀ z, InD z → thr z ≤ past z → ((band z + 1 : ℕ) : ℕ∞) ≤ fut z →
      ∃ z', MaxDesc z z' ∧ FullBoundaryHit z') ∧
  -- boundaries are in bijection with the crossing good roots
  (∃ φ : ℕ → ℕ,
      Set.BijOn φ {z | Boundary z} {ρ | GoodRoot ρ ∧ Crosses ρ} ∧
      ∀ z, Boundary z → MaxDesc z (φ z) ∧ ∃ j, FirstCross (φ z) j ∧ nxt^[j] (φ z) = z) ∧
  -- absence of full boundary hits is the root condition `fut ρ < Θ(ρ)`
  (NoFullBoundaryHit ↔
      ∀ ρ j, GoodRoot ρ → FirstCross ρ j → fut ρ < (Theta ρ j : ℕ∞)) ∧
  -- absence implies the logarithmic bound on `D`
  (NoFullBoundaryHit → ∀ z, InD z → ∃ n : ℕ, fut z = n ∧
      (n : ℝ) < (2 + etaPlus) * Real.logb 2 ((z : ℝ) + 4) + 6) ∧
  -- the root bound suffices for absence
  ((∀ ρ, GoodRoot ρ → ∃ n : ℕ, fut ρ = n ∧
      (n : ℝ) ≤ (2 + etaMinus) * Real.logb 2 (ρ : ℝ)) → NoFullBoundaryHit)

end Collatz.L4100
