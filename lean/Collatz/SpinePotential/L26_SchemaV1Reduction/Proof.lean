/-
Collatz/SpinePotential/L26_SchemaV1Reduction/Proof.lean -- proof of
claim L26 (schema v1 reduction).

The prose proof is
collatz/theory/spine_potential/L26_schema_v1_reduction/_proof.md; the stage
comments below name its paragraphs. Route: the block algebra (B1)/(B2),
the discretized potential Psi with its descent-transfer and positivity
halves, the (C4) obligation at threshold by cross-multiplication, and
the L24 instantiation on the odd positives, finishing through the
Syracuse-side certificate-transfer component of `Collatz.L25.claim`
exactly as the prose does.
-/
import Collatz.SpinePotential.L26_SchemaV1Reduction.Statement
import Collatz.SpinePotential.L25_ReachingOneEquivalence.Proof
import Mathlib.Algebra.Order.Archimedean.Basic

namespace Collatz.L26

/-! ### The iterator, unfolded one block at a time -/

theorem winR_zero (r d : ℕ) : winR r d 0 = r := rfl

theorem winD_zero (r d : ℕ) : winD r d 0 = d := rfl

theorem winR_succ (r d i : ℕ) :
    winR r d (i + 1) =
      oddPart (3 * winR r d i + 1) % 2 ^ (winD r d i - winV r d i) := by
  show (classStep^[i + 1] (r, d)).1 = _
  rw [Function.iterate_succ_apply']
  rfl

theorem winD_succ (r d i : ℕ) :
    winD r d (i + 1) = winD r d i - winV r d i := by
  show (classStep^[i + 1] (r, d)).2 = _
  rw [Function.iterate_succ_apply']
  rfl

theorem winS_succ (r d i : ℕ) :
    winS r d (i + 1) = winS r d i + winV r d i :=
  Finset.sum_range_succ _ _

theorem winV_def (r d i : ℕ) :
    winV r d i = padicValNat 2 (3 * winR r d i + 1) := rfl

/-- Depth bookkeeping: after `i` blocks the remaining depth is `d`
minus the partial valuation sum (ℕ subtraction; unconditional, by
`Nat.sub_sub`). -/
theorem winD_eq (r d : ℕ) : ∀ i, winD r d i = d - winS r d i := by
  intro i
  induction i with
  | zero => simp [winD_zero, winS]
  | succ j ih => rw [winD_succ, winS_succ, ih, Nat.sub_sub]

/-! ### Stage (B1): block determination -/

/-- The 2-adic valuation of `2^k·w` for odd `w` is `k` (the companion
of Core's `oddPart_two_pow_mul`). -/
theorem padicValNat_two_pow_mul_odd {k w : ℕ} (hw : Odd w) :
    padicValNat 2 (2 ^ k * w) = k := by
  have hw0 : w ≠ 0 := by rcases hw with ⟨j, hj⟩; omega
  have hnd : ¬ 2 ∣ w := by have := Nat.odd_iff.mp hw; omega
  rw [padicValNat.mul (pow_ne_zero _ (by norm_num)) hw0, padicValNat.prime_pow,
    padicValNat.eq_zero_of_not_dvd hnd, add_zero]

/-- **(B1) determination.** For odd `r` and `n ≡ r (mod 2^d)` with
`v := v2(3r+1) < d`: the block valuation of `n` is exactly `v`, and
`Syr(n) = (3r+1)/2^v + 3·2^{d-v}·((n-r)/2^d)` -- the proof page's
`3n+1 = (3r+1) + 3·2^d·s` divided by `2^v`. -/
theorem b1_step {r d n : ℕ} (hr : r % 2 = 1) (hn : n % 2 ^ d = r)
    (hv : padicValNat 2 (3 * r + 1) < d) :
    padicValNat 2 (3 * n + 1) = padicValNat 2 (3 * r + 1) ∧
      syracuse n = oddPart (3 * r + 1) +
        3 * 2 ^ (d - padicValNat 2 (3 * r + 1)) * (n / 2 ^ d) := by
  set v := padicValNat 2 (3 * r + 1) with hvdef
  set w := oddPart (3 * r + 1) with hwdef
  have hw_odd : Odd w := L25.oddPart_odd (by omega)
  have hwmul : 2 ^ v * w = 3 * r + 1 := two_pow_padicValNat_mul_oddPart _
  set s := n / 2 ^ d with hsdef
  have hdecomp : n = 2 ^ d * s + r := by
    conv_lhs => rw [← Nat.div_add_mod n (2 ^ d)]
    rw [hn]
  have h3n : 3 * n + 1 = 2 ^ v * (w + 3 * 2 ^ (d - v) * s) := by
    have hdv : 2 ^ d = 2 ^ v * 2 ^ (d - v) := by
      rw [← pow_add]
      congr 1
      omega
    calc 3 * n + 1 = (3 * r + 1) + 3 * 2 ^ d * s := by rw [hdecomp]; ring
      _ = 2 ^ v * w + 3 * (2 ^ v * 2 ^ (d - v)) * s := by rw [hwmul, hdv]
      _ = 2 ^ v * (w + 3 * 2 ^ (d - v) * s) := by ring
  have hodd : Odd (w + 3 * 2 ^ (d - v) * s) := by
    obtain ⟨j, hj⟩ := hw_odd
    obtain ⟨t, ht⟩ : 2 ∣ 2 ^ (d - v) := dvd_pow_self 2 (by omega)
    exact ⟨j + 3 * t * s, by rw [hj, ht]; ring⟩
  refine ⟨?_, ?_⟩
  · rw [h3n, padicValNat_two_pow_mul_odd hodd]
  · rw [syracuse, h3n, oddPart_two_pow_mul hodd]

/-! ### Stage (B1) iterated: the window-on-class bridge -/

theorem syracuse_iterate_odd {n : ℕ} (hn : Odd n) (i : ℕ) :
    Odd (syracuse^[i] n) := by
  cases i with
  | zero => exact hn
  | succ j => rw [Function.iterate_succ_apply']; exact L25.syracuse_odd _

/-- The window-on-class bridge: on a class member, the iterator's
residue track is the actual orbit's residue track -- after `i ≤ L`
determined blocks, `Syr^i(n) ≡ winR(i) (mod 2^{winD(i)})`. -/
theorem window_bridge {r d L n : ℕ} (hd : n % 2 ^ d = r) (hn : Odd n)
    (hdet : Determined r d L) :
    ∀ i, i ≤ L → (syracuse^[i] n) % 2 ^ winD r d i = winR r d i := by
  intro i
  induction i with
  | zero => intro _; simpa [winR_zero, winD_zero] using hd
  | succ j ih =>
    intro hj
    have hres : (syracuse^[j] n) % 2 ^ winD r d j = winR r d j := ih (by omega)
    have hv : winV r d j < winD r d j := hdet j (by omega)
    have hDpos : 1 ≤ winD r d j := by omega
    have hit_odd : (syracuse^[j] n) % 2 = 1 :=
      Nat.odd_iff.mp (syracuse_iterate_odd hn j)
    have hrj_odd : winR r d j % 2 = 1 := by
      rw [← hres, Nat.mod_mod_of_dvd _ (dvd_pow_self 2 (by omega))]
      exact hit_odd
    have hv' : padicValNat 2 (3 * winR r d j + 1) < winD r d j := by
      rw [← winV_def]; exact hv
    obtain ⟨-, hstep⟩ := b1_step hrj_odd hres hv'
    rw [Function.iterate_succ_apply', winR_succ, winD_succ, winV_def, hstep]
    have hre : oddPart (3 * winR r d j + 1) +
        3 * 2 ^ (winD r d j - padicValNat 2 (3 * winR r d j + 1)) *
          (syracuse^[j] n / 2 ^ winD r d j) =
        oddPart (3 * winR r d j + 1) +
          2 ^ (winD r d j - padicValNat 2 (3 * winR r d j + 1)) *
            (3 * (syracuse^[j] n / 2 ^ winD r d j)) := by
      ring
    rw [hre, Nat.add_mul_mod_self_left]

/-- The window-on-class valuation reading: on a class member, the
iterator's valuations are the member's actual block valuations. -/
theorem window_valuation {r d L n : ℕ} (hd : n % 2 ^ d = r) (hn : Odd n)
    (hdet : Determined r d L) :
    ∀ i, i < L → padicValNat 2 (3 * syracuse^[i] n + 1) = winV r d i := by
  intro i hi
  have hres := window_bridge hd hn hdet i (by omega)
  have hv : winV r d i < winD r d i := hdet i hi
  have hit_odd : (syracuse^[i] n) % 2 = 1 :=
    Nat.odd_iff.mp (syracuse_iterate_odd hn i)
  have hri_odd : winR r d i % 2 = 1 := by
    rw [← hres, Nat.mod_mod_of_dvd _ (dvd_pow_self 2 (by omega))]
    exact hit_odd
  exact (b1_step hri_odd hres hv).1

/-! ### Stage (B2): the affine window form -/

theorem rho_succ (r d M : ℕ) :
    rho r d (M + 1) = 3 * rho r d M + 2 ^ winS r d M := by
  unfold rho
  rw [Finset.sum_range_succ, Finset.mul_sum]
  congr 1
  · apply Finset.sum_congr rfl
    intro j hj
    have hjM : j < M := Finset.mem_range.mp hj
    have he : M + 1 - 1 - j = (M - 1 - j) + 1 := by omega
    rw [he, pow_succ]
    ring
  · have he : M + 1 - 1 - M = 0 := by omega
    rw [he, pow_zero, one_mul]

/-- **(B2) affine window form**, in multiplied-out shape: after `L`
determined blocks from a class member `n`,
`2^{s_L}·Syr^L(n) = 3^L·n + rho`. -/
theorem b2_affine {r d n : ℕ} (hd : n % 2 ^ d = r) (hn : Odd n) :
    ∀ L, Determined r d L →
      2 ^ winS r d L * syracuse^[L] n = 3 ^ L * n + rho r d L := by
  intro L
  induction L with
  | zero => intro _; simp [winS, rho]
  | succ M ih =>
    intro hdet
    have hih := ih (fun i hi => hdet i (by omega))
    have hval : padicValNat 2 (3 * syracuse^[M] n + 1) = winV r d M :=
      window_valuation hd hn hdet M (by omega)
    have hx : 2 ^ winV r d M * syracuse (syracuse^[M] n) =
        3 * syracuse^[M] n + 1 := by
      rw [← hval, syracuse]
      exact two_pow_padicValNat_mul_oddPart _
    calc 2 ^ winS r d (M + 1) * syracuse^[M + 1] n
        = 2 ^ winS r d M * (2 ^ winV r d M * syracuse (syracuse^[M] n)) := by
          rw [winS_succ, pow_add, Function.iterate_succ_apply']; ring
      _ = 2 ^ winS r d M * (3 * syracuse^[M] n + 1) := by rw [hx]
      _ = 3 * (2 ^ winS r d M * syracuse^[M] n) + 2 ^ winS r d M := by ring
      _ = 3 * (3 ^ M * n + rho r d M) + 2 ^ winS r d M := by rw [hih]
      _ = 3 ^ (M + 1) * n + rho r d (M + 1) := by rw [rho_succ]; ring

/-! ### The gauge table, read along the orbit -/

/-- Odd numbers read the gauge table inside its domain. -/
theorem mem_tableDomain_mod {tau n : ℕ} (hn : n % 2 = 1) :
    n % 2 ^ tau ∈ tableDomain tau := by
  rcases Nat.eq_zero_or_pos tau with h0 | h1
  · subst h0
    simp [tableDomain, Nat.mod_one]
  · have hlt : n % 2 ^ tau < 2 ^ tau := Nat.mod_lt _ (by positivity)
    have hodd : (n % 2 ^ tau) % 2 = 1 := by
      rw [Nat.mod_mod_of_dvd _ (dvd_pow_self 2 (by omega))]
      exact hn
    simp [tableDomain, Finset.mem_filter, Finset.mem_range, hlt, hodd]

theorem gmin_le_of_mem {tau : ℕ} {gamma : ℕ → ℚ} {r : ℕ}
    (hr : r ∈ tableDomain tau) : gmin tau gamma ≤ gamma r :=
  Finset.min'_le _ _ (Finset.mem_image_of_mem gamma hr)

theorem le_gmax_of_mem {tau : ℕ} {gamma : ℕ → ℚ} {r : ℕ}
    (hr : r ∈ tableDomain tau) : gamma r ≤ gmax tau gamma :=
  Finset.le_max' _ _ (Finset.mem_image_of_mem gamma hr)

theorem gmin_pos {tau : ℕ} {gamma : ℕ → ℚ} (hg : gaugeTable tau gamma) :
    0 < gmin tau gamma := by
  unfold gmin
  obtain ⟨r, hr, hval⟩ := Finset.mem_image.mp
    (Finset.min'_mem _ ((tableDomain_nonempty tau).image gamma))
  rw [← hval]
  exact hg.1 r hr

theorem gmax_pos {tau : ℕ} {gamma : ℕ → ℚ} (hg : gaugeTable tau gamma) :
    0 < gmax tau gamma := by
  obtain ⟨r, hr⟩ := tableDomain_nonempty tau
  exact lt_of_lt_of_le (hg.1 r hr) (le_gmax_of_mem hr)

/-! ### Stage Phi/Psi: the discretized potential -/

/-- The gauged size potential `Phi(n) = n·gamma(n mod 2^tau)`. -/
def phi (tau : ℕ) (gamma : ℕ → ℚ) (n : ℕ) : ℚ :=
  n * gamma (n % 2 ^ tau)

theorem phi_pos {tau : ℕ} {gamma : ℕ → ℚ} {n : ℕ}
    (hg : gaugeTable tau gamma) (hn : n % 2 = 1) :
    0 < phi tau gamma n := by
  have h1 : 0 < (n : ℚ) := by
    have : 0 < n := by omega
    exact_mod_cast this
  exact mul_pos h1 (hg.1 _ (mem_tableDomain_mod hn))

open Classical in
/-- The discretization `Psi(n)`: the least `t ≥ 0` with
`Phi(n)·q^t ≤ gmax` (the proof page's `Phi(n) ≤ gmax·q^{-t}`, cleared
of the negative power; junk 0 where no such `t` exists -- every use
site carries the existence hypothesis). -/
noncomputable def psi (tau : ℕ) (gamma : ℕ → ℚ) (q : ℚ) (n : ℕ) : ℕ :=
  if h : ∃ t : ℕ, phi tau gamma n * q ^ t ≤ gmax tau gamma then Nat.find h
  else 0

theorem psi_exists {tau : ℕ} {gamma : ℕ → ℚ} {q : ℚ} {n : ℕ}
    (hq1 : q < 1) (hphi : 0 < phi tau gamma n) (hgmax : 0 < gmax tau gamma) :
    ∃ t : ℕ, phi tau gamma n * q ^ t ≤ gmax tau gamma := by
  obtain ⟨t, ht⟩ := exists_pow_lt_of_lt_one (div_pos hgmax hphi) hq1
  refine ⟨t, le_of_lt ?_⟩
  calc phi tau gamma n * q ^ t = q ^ t * phi tau gamma n := by ring
    _ < gmax tau gamma / phi tau gamma n * phi tau gamma n := by
        exact mul_lt_mul_of_pos_right ht hphi
    _ = gmax tau gamma := div_mul_cancel₀ _ (ne_of_gt hphi)

theorem psi_spec {tau : ℕ} {gamma : ℕ → ℚ} {q : ℚ} {n : ℕ}
    (h : ∃ t : ℕ, phi tau gamma n * q ^ t ≤ gmax tau gamma) :
    phi tau gamma n * q ^ psi tau gamma q n ≤ gmax tau gamma := by
  rw [psi, dif_pos h]
  exact Nat.find_spec h

theorem psi_le {tau : ℕ} {gamma : ℕ → ℚ} {q : ℚ} {n t : ℕ}
    (h : ∃ t : ℕ, phi tau gamma n * q ^ t ≤ gmax tau gamma)
    (ht : phi tau gamma n * q ^ t ≤ gmax tau gamma) :
    psi tau gamma q n ≤ t := by
  rw [psi, dif_pos h]
  exact Nat.find_le ht

/-- *Guaranteed positivity* (the proof page): above the table's
dynamic range, the potential exceeds `gmax`, so `Psi ≥ 1`. -/
theorem one_le_psi {tau : ℕ} {gamma : ℕ → ℚ} {q : ℚ} {n : ℕ}
    (h : ∃ t : ℕ, phi tau gamma n * q ^ t ≤ gmax tau gamma)
    (hgt : gmax tau gamma < phi tau gamma n) :
    1 ≤ psi tau gamma q n := by
  rw [psi, dif_pos h]
  rcases Nat.eq_zero_or_pos (Nat.find h) with h0 | h1
  · exfalso
    have hspec := Nat.find_spec h
    rw [h0, pow_zero, mul_one] at hspec
    linarith
  · exact h1

/-- *Descent transfer* (the proof page): a `q`-contraction step strictly
decreases `Psi` wherever `Psi ≥ 1`. -/
theorem psi_descent {tau : ℕ} {gamma : ℕ → ℚ} {q : ℚ} {m n : ℕ}
    (hq0 : 0 < q)
    (hm : ∃ t : ℕ, phi tau gamma m * q ^ t ≤ gmax tau gamma)
    (hn : ∃ t : ℕ, phi tau gamma n * q ^ t ≤ gmax tau gamma)
    (hstep : phi tau gamma m ≤ q * phi tau gamma n)
    (hpos : 1 ≤ psi tau gamma q n) :
    psi tau gamma q m < psi tau gamma q n := by
  have hspec : phi tau gamma n * q ^ psi tau gamma q n ≤ gmax tau gamma :=
    psi_spec hn
  have hkey : phi tau gamma m * q ^ (psi tau gamma q n - 1) ≤ gmax tau gamma := by
    have h1 : phi tau gamma m * q ^ (psi tau gamma q n - 1) ≤
        q * phi tau gamma n * q ^ (psi tau gamma q n - 1) :=
      mul_le_mul_of_nonneg_right hstep (by positivity)
    obtain ⟨t', ht'⟩ : ∃ t', psi tau gamma q n = t' + 1 :=
      ⟨psi tau gamma q n - 1, by omega⟩
    have h2 : q * phi tau gamma n * q ^ (psi tau gamma q n - 1) =
        phi tau gamma n * q ^ psi tau gamma q n := by
      rw [ht', Nat.add_sub_cancel, pow_succ]
      ring
    linarith
  have := psi_le hm hkey
  omega

/-- The stall guard: at or above `N**`, the potential exceeds `gmax`
(the `floor(gmax/gmin)+1` term of `NstarBound` is exactly what makes
this work). -/
theorem gmax_lt_phi {tau : ℕ} {gamma : ℕ → ℚ} {q : ℚ}
    {classes : List (ℕ × ℕ × ℕ)} {n : ℕ} (hg : gaugeTable tau gamma)
    (hn : n % 2 = 1) (hge : NstarBound tau gamma q classes ≤ n) :
    gmax tau gamma < phi tau gamma n := by
  have hguard : (⌊gmax tau gamma / gmin tau gamma⌋).toNat + 1 ≤ n :=
    le_trans (le_max_right _ _) hge
  have hmin := gmin_pos hg
  have hcast : gmax tau gamma / gmin tau gamma < (n : ℚ) := by
    have h1 : gmax tau gamma / gmin tau gamma <
        (⌊gmax tau gamma / gmin tau gamma⌋ : ℚ) + 1 := Int.lt_floor_add_one _
    have h2 : (⌊gmax tau gamma / gmin tau gamma⌋ : ℚ) + 1 ≤ (n : ℚ) := by
      have h3 : (⌊gmax tau gamma / gmin tau gamma⌋ : ℤ) ≤
          (⌊gmax tau gamma / gmin tau gamma⌋).toNat := Int.self_le_toNat _
      have h4 : ((⌊gmax tau gamma / gmin tau gamma⌋).toNat : ℚ) + 1 ≤ (n : ℚ) := by
        exact_mod_cast hguard
      have h5 : (⌊gmax tau gamma / gmin tau gamma⌋ : ℚ) ≤
          ((⌊gmax tau gamma / gmin tau gamma⌋).toNat : ℚ) := by
        exact_mod_cast h3
      linarith
    linarith
  have h6 : gmax tau gamma < (n : ℚ) * gmin tau gamma := by
    rwa [div_lt_iff₀ hmin] at hcast
  have h7 : (n : ℚ) * gmin tau gamma ≤ phi tau gamma n :=
    mul_le_mul_of_nonneg_left (gmin_le_of_mem (mem_tableDomain_mod hn))
      (by positivity)
  linarith

/-! ### Stage (C4) at threshold: the window obligation -/

/-- The **(C4) obligation at threshold**: on a class member at or above
the class threshold, one window is a `q`-contraction of the potential.
Cross-multiplication route: the obligation is equivalent to
`n·K_c ≥ rho_c·g_end(c)` (the proof page's two-directional reading;
this proof consumes the ≥ direction at `n ≥ N_c`). -/
theorem window_obligation {tau : ℕ} {gamma : ℕ → ℚ} {q : ℚ}
    {r d L n : ℕ} (hg : gaugeTable tau gamma)
    (hd : n % 2 ^ d = r) (hn : Odd n) (hdet : Determined r d L)
    (hs : winS r d L ≤ d - 1) (hd1 : 1 ≤ d) (htau : tau ≤ d)
    (htau2 : tau ≤ d - winS r d L) (hK : 0 < Kcoef tau gamma q r d L)
    (hthr : Nthr tau gamma q r d L ≤ n) :
    phi tau gamma (syracuse^[L] n) ≤ q * phi tau gamma n := by
  have hnodd : n % 2 = 1 := Nat.odd_iff.mp hn
  -- the residue readings: Phi(n) through gStart, Phi(Syr^L n) through gEnd
  have hstart : phi tau gamma n = (n : ℚ) * gStart tau gamma r := by
    unfold phi gStart
    rw [← hd, Nat.mod_mod_of_dvd _ (pow_dvd_pow 2 htau)]
  have hDL : winD r d L = d - winS r d L := winD_eq r d L
  have hbridge : (syracuse^[L] n) % 2 ^ winD r d L = winR r d L :=
    window_bridge hd hn hdet L (le_refl L)
  have hend : phi tau gamma (syracuse^[L] n) =
      (syracuse^[L] n : ℚ) * gEnd tau gamma r d L := by
    unfold phi gEnd
    rw [← hbridge, Nat.mod_mod_of_dvd _ (pow_dvd_pow 2 (by omega))]
  -- the endpoint's oddness, and the two gauge reads' positivity
  have hxodd : (syracuse^[L] n) % 2 = 1 :=
    Nat.odd_iff.mp (syracuse_iterate_odd hn L)
  have hwodd : winR r d L % 2 = 1 := by
    rw [← hbridge, Nat.mod_mod_of_dvd _ (dvd_pow_self 2 (by omega))]
    exact hxodd
  have hend_pos : 0 < gEnd tau gamma r d L :=
    hg.1 _ (mem_tableDomain_mod hwodd)
  -- the threshold reading: n ≥ N_c gives rho·gEnd ≤ n·K
  have hceil : (rho r d L : ℚ) * gEnd tau gamma r d L /
      Kcoef tau gamma q r d L ≤ (n : ℚ) := by
    have h1 : (⌈(rho r d L : ℚ) * gEnd tau gamma r d L /
        Kcoef tau gamma q r d L⌉).toNat ≤ n :=
      le_trans (le_max_right _ _) hthr
    calc (rho r d L : ℚ) * gEnd tau gamma r d L / Kcoef tau gamma q r d L
        ≤ (⌈(rho r d L : ℚ) * gEnd tau gamma r d L /
            Kcoef tau gamma q r d L⌉ : ℚ) := Int.le_ceil _
      _ ≤ ((⌈(rho r d L : ℚ) * gEnd tau gamma r d L /
            Kcoef tau gamma q r d L⌉).toNat : ℚ) := by
          exact_mod_cast Int.self_le_toNat _
      _ ≤ (n : ℚ) := by exact_mod_cast h1
  have hcross : (rho r d L : ℚ) * gEnd tau gamma r d L ≤
      (n : ℚ) * Kcoef tau gamma q r d L := by
    rw [div_le_iff₀ hK] at hceil
    linarith
  -- the affine form, cast to ℚ
  have hb2 : 2 ^ winS r d L * syracuse^[L] n = 3 ^ L * n + rho r d L :=
    b2_affine hd hn L hdet
  have hb2q : (2 : ℚ) ^ winS r d L * (syracuse^[L] n : ℚ) =
      3 ^ L * (n : ℚ) + (rho r d L : ℚ) := by
    exact_mod_cast congrArg (fun x : ℕ => (x : ℚ)) hb2
  -- cross-multiply back and divide by 2^s
  have hKdef : Kcoef tau gamma q r d L =
      q * gStart tau gamma r * 2 ^ winS r d L -
        3 ^ L * gEnd tau gamma r d L := rfl
  rw [hstart, hend]
  have h2s : (0 : ℚ) < 2 ^ winS r d L := by positivity
  refine le_of_mul_le_mul_right ?_ h2s
  calc (syracuse^[L] n : ℚ) * gEnd tau gamma r d L * 2 ^ winS r d L
      = (2 ^ winS r d L * (syracuse^[L] n : ℚ)) * gEnd tau gamma r d L := by
        ring
    _ = (3 ^ L * (n : ℚ) + (rho r d L : ℚ)) * gEnd tau gamma r d L := by
        rw [hb2q]
    _ = 3 ^ L * gEnd tau gamma r d L * (n : ℚ) +
        (rho r d L : ℚ) * gEnd tau gamma r d L := by ring
    _ ≤ 3 ^ L * gEnd tau gamma r d L * (n : ℚ) +
        (n : ℚ) * Kcoef tau gamma q r d L := by linarith
    _ = q * ((n : ℚ) * gStart tau gamma r) * 2 ^ winS r d L := by
        rw [hKdef]; ring

/-! ### The L24 instantiation data -/

/-- The class list's maximum threshold bounds each member's. -/
theorem le_foldr_max {l : List ℕ} {x : ℕ} (hx : x ∈ l) (b : ℕ) :
    x ≤ l.foldr max b := by
  induction l with
  | nil => cases hx
  | cons a t ih =>
    rcases List.mem_cons.mp hx with h | h
    · subst h
      exact le_max_left _ _
    · exact le_trans (ih h) (le_max_right _ _)

/-- The class of `n`, selected from the list (junk when `n` is in no
class; `partitionC1` guarantees the selection at every odd `n`). -/
def classAt (classes : List (ℕ × ℕ × ℕ)) (n : ℕ) : ℕ × ℕ × ℕ :=
  (classes.find? fun c => n % 2 ^ c.2.1 == c.1).getD (1, 1, 1)

theorem classAt_spec {classes : List (ℕ × ℕ × ℕ)} {n : ℕ}
    (h : ∃ c ∈ classes, n % 2 ^ c.2.1 = c.1) :
    classAt classes n ∈ classes ∧
      n % 2 ^ (classAt classes n).2.1 = (classAt classes n).1 := by
  obtain ⟨c, hc, hcp⟩ := h
  have hsome : (classes.find? fun c => n % 2 ^ c.2.1 == c.1).isSome := by
    rw [List.find?_isSome]
    exact ⟨c, hc, by simpa using hcp⟩
  obtain ⟨c', hc'⟩ := Option.isSome_iff_exists.mp hsome
  have hmem := List.mem_of_find?_eq_some hc'
  have hpred := List.find?_some hc'
  rw [classAt, hc']
  exact ⟨hmem, by simpa using hpred⟩

open Classical in
/-- The hitting time of 1 under `Syr` (junk 1 where the orbit misses
1; used only under a `ReachesOne` hypothesis). -/
noncomputable def hitTime (n : ℕ) : ℕ :=
  if h : ∃ k : ℕ, syracuse^[k] n = 1 then Nat.find h else 1

theorem hitTime_spec {n : ℕ} (h : ∃ k : ℕ, syracuse^[k] n = 1) :
    syracuse^[hitTime n] n = 1 := by
  rw [hitTime, dif_pos h]
  exact Nat.find_spec h

theorem one_le_hitTime {n : ℕ} (hne : n ≠ 1) : 1 ≤ hitTime n := by
  rw [hitTime]
  split
  · next h =>
    rcases Nat.eq_zero_or_pos (Nat.find h) with h0 | h1
    · exfalso
      have hspec := Nat.find_spec h
      rw [h0] at hspec
      exact hne hspec
    · exact h1
  · exact le_refl 1

/-- The L24 window-length data `m(n)`: the (C5) hitting time below
`N**`, the class window length at or above it. -/
noncomputable def wLen (tau : ℕ) (gamma : ℕ → ℚ) (q : ℚ)
    (classes : List (ℕ × ℕ × ℕ)) (n : ℕ) : ℕ :=
  if n < NstarBound tau gamma q classes then hitTime n
  else (classAt classes n).2.2

/-- Iterating the lifted Syracuse map projects to iterating `Syr`. -/
theorem oddSyr_iterate_val (p : L25.OddPos) (i : ℕ) :
    (L25.oddSyr^[i] p).1 = syracuse^[i] p.1 := by
  induction i with
  | zero => rfl
  | succ j ih =>
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply', ← ih]
    rfl

/-! ### The claim -/

/-- **L26 (schema v1 reduction).** If a schema-v1 certificate exists,
every `C`-orbit from every `n ≥ 1` reaches 1: the certificate data
instantiate L24 on the odd positives through the discretized potential,
and the Syracuse-side transfer component of L25 finishes. -/
theorem claim : statement := by
  intro tau gamma q classes hgauge hmargin hclasses hpart hwin hleg hdec hbase
  obtain ⟨hq0, hq1⟩ := hmargin
  have hgmax : 0 < gmax tau gamma := gmax_pos hgauge
  -- L25's Syracuse-side certificate transfer
  have htrans : L25.transferSyr := by
    have h := Collatz.L25.claim
    unfold L25.statement at h
    exact h.2.2.2
  refine htrans ℕ (· < ·) (Nat.lt_wfRel.wf)
    (fun p => psi tau gamma q p.1)
    (fun p => wLen tau gamma q classes p.1) ⟨?_, ?_⟩
  -- window lengths are positive off the target
  · intro p hp
    show 1 ≤ wLen tau gamma q classes p.1
    have hpodd : p.1 % 2 = 1 := Nat.odd_iff.mp p.2
    have hne : p.1 ≠ 1 := fun h => hp (Subtype.ext h)
    by_cases hlt : p.1 < NstarBound tau gamma q classes
    · simpa [wLen, hlt] using one_le_hitTime hne
    · have hspec := classAt_spec (hpart p.1 hpodd).exists
      have hcls := hclasses (classAt classes p.1).1 (classAt classes p.1).2.1
        (classAt classes p.1).2.2 (by exact hspec.1)
      simpa [wLen, hlt] using hcls.2.2
  -- every non-target point hits inside its window or descends across it
  · intro p hp
    have hpodd : p.1 % 2 = 1 := Nat.odd_iff.mp p.2
    have hne : p.1 ≠ 1 := fun h => hp (Subtype.ext h)
    have hgt1 : 1 < p.1 := by omega
    by_cases hlt : p.1 < NstarBound tau gamma q classes
    -- below N**: the (C5) base cases put 1 inside the hitting-time window
    · left
      have hreach : ReachesOne syracuse p.1 := hbase p.1 hpodd hgt1 hlt
      obtain ⟨k, hk⟩ := hreach
      have hex : ∃ k : ℕ, syracuse^[k] p.1 = 1 := ⟨k, hk⟩
      refine ⟨hitTime p.1, one_le_hitTime hne, ?_, ?_⟩
      · show hitTime p.1 ≤ wLen tau gamma q classes p.1
        simp [wLen, hlt]
      · apply Subtype.ext
        rw [oddSyr_iterate_val]
        exact hitTime_spec hex
    -- at or above N**: the class window either hits 1 or q-contracts
    · have hge : NstarBound tau gamma q classes ≤ p.1 := by omega
      have hspec := classAt_spec (hpart p.1 hpodd).exists
      set c := classAt classes p.1 with hcdef
      have hcls := hclasses c.1 c.2.1 c.2.2 (by exact hspec.1)
      obtain ⟨hrodd, hrlt, hL1⟩ := hcls
      have hwc := hwin c.1 c.2.1 c.2.2 (by exact hspec.1)
      obtain ⟨hdet, hsle⟩ := hwc
      have hlc := hleg c.1 c.2.1 c.2.2 (by exact hspec.1)
      obtain ⟨htau, htau2⟩ := hlc
      have hKc := hdec c.1 c.2.1 c.2.2 (by exact hspec.1)
      have hd1 : 1 ≤ c.2.1 := by
        rcases Nat.eq_zero_or_pos c.2.1 with h0 | h1
        · rw [h0, pow_zero] at hrlt
          omega
        · exact h1
      have hmval : wLen tau gamma q classes p.1 = c.2.2 := by
        simp [wLen, hlt, hcdef]
      by_cases hhit : ∃ i, 1 ≤ i ∧ i ≤ c.2.2 ∧ syracuse^[i] p.1 = 1
      · left
        obtain ⟨i, hi1, hiL, hival⟩ := hhit
        refine ⟨i, hi1, ?_, ?_⟩
        · show i ≤ wLen tau gamma q classes p.1
          rwa [hmval]
        · apply Subtype.ext
          rw [oddSyr_iterate_val]
          exact hival
      · right
        have hendne : syracuse^[c.2.2] p.1 ≠ 1 := by
          intro h1
          exact hhit ⟨c.2.2, hL1, le_refl _, h1⟩
        have hendodd : (syracuse^[c.2.2] p.1) % 2 = 1 :=
          Nat.odd_iff.mp (syracuse_iterate_odd p.2 c.2.2)
        -- the threshold: N** dominates every class threshold
        have hthr : Nthr tau gamma q c.1 c.2.1 c.2.2 ≤ p.1 := by
          have h1 : Nthr tau gamma q c.1 c.2.1 c.2.2 ∈
              classes.map fun c => Nthr tau gamma q c.1 c.2.1 c.2.2 :=
            List.mem_map_of_mem hspec.1
          have h2 := le_foldr_max h1 0
          exact le_trans (le_trans h2 (le_max_left _ _)) hge
        have hoblig : phi tau gamma (syracuse^[c.2.2] p.1) ≤
            q * phi tau gamma p.1 :=
          window_obligation hgauge hspec.2 p.2 hdet hsle hd1 htau htau2
            hKc hthr
        have hex_n : ∃ t : ℕ, phi tau gamma p.1 * q ^ t ≤ gmax tau gamma :=
          psi_exists hq1 (phi_pos hgauge hpodd) hgmax
        have hex_m : ∃ t : ℕ,
            phi tau gamma (syracuse^[c.2.2] p.1) * q ^ t ≤ gmax tau gamma :=
          psi_exists hq1 (phi_pos hgauge hendodd) hgmax
        have hpsi1 : 1 ≤ psi tau gamma q p.1 :=
          one_le_psi hex_n (gmax_lt_phi hgauge hpodd hge)
        constructor
        · show L25.oddSyr^[wLen tau gamma q classes p.1] p ≠ L25.oddPosOne
          intro h1
          apply hendne
          have h2 := congrArg Subtype.val h1
          rw [oddSyr_iterate_val, hmval] at h2
          exact h2
        · show psi tau gamma q
              (L25.oddSyr^[wLen tau gamma q classes p.1] p).1 <
            psi tau gamma q p.1
          rw [oddSyr_iterate_val, hmval]
          exact psi_descent hq0 hex_m hex_n hoblig hpsi1

end Collatz.L26
