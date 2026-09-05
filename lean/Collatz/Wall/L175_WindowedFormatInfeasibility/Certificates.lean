/-
Collatz/Wall/L175_WindowedFormatInfeasibility/Certificates.lean -- the
W1/W3 certificate layer of claim L160 (claim card
collatz/theory/wall/format/L160_windowed_format_recomputation) consumed by
claim L175: the integer certificate vectors, the kernel-checked W1 bracket
(feasible at 100477/10^5, infeasible at every q >= 100488/10^5), the
W3 feasibility pin at 50331/50000 = 100662/10^5, and the feasible-set
membership facts for the pins. The big `decide +kernel` sites of this
leaf are the cleared certificate checks (bases up to 6 digits at
powers 2523/2587 and 2459).

Shared vocabulary in plain `namespace Collatz` (first consumer: L175).
`vW3pos`/`vW3neg` double as the corner-1 certificate vectors of the
L175 corner chain (the same data, deduplicated here).
-/
import Collatz.Wall.L175_WindowedFormatInfeasibility.Windows

namespace Collatz
/-! ## The recomputed integer certificate vectors (W1/W3) -/
/-- W1 feasibility certificate vector at `q = 100477/10^5`, gauge +1
(frozen integer data, kernel-checked in `w1_feasible_pos`). -/
def uW1pos : ℕ → ℕ := fun a => [0, 6628631, 8988558, 0, 4847059, 4744336, 0, 3604869, 6572712, 0, 6433457, 8382702, 0, 6073374, 4888277, 0, 3498720, 10000000, 0, 6181841, 8723899, 0, 7374520, 4558773, 0, 3361877, 8235619].getD a 0
/-- W1 feasibility certificate vector, gauge -1 (mod-27 mirror). -/
def uW1neg : ℕ → ℕ := fun a => [0, 8235619, 3361877, 0, 4558773, 7374520, 0, 8723899, 6181841, 0, 10000000, 3498720, 0, 4888277, 6073374, 0, 8382702, 6433457, 0, 6572712, 3604869, 0, 4744336, 4847059, 0, 8988558, 6628631].getD a 0
/-- W1 infeasibility (ceiling) certificate vector at
`q = 100488/10^5`, gauge +1. -/
def vW1pos : ℕ → ℕ := fun a => [0, 6530386, 8917597, 0, 4741988, 4639608, 0, 3502028, 6475441, 0, 6335667, 8282657, 0, 6001254, 4782209, 0, 3397601, 10000001, 0, 6065418, 8651697, 0, 7323034, 4441697, 0, 3252670, 8195038].getD a 0
/-- W1 infeasibility certificate vector, gauge -1 (mirror). -/
def vW1neg : ℕ → ℕ := fun a => [0, 8195038, 3252670, 0, 4441697, 7323034, 0, 8651697, 6065418, 0, 10000001, 3397601, 0, 4782209, 6001254, 0, 8282657, 6335667, 0, 6475441, 3502028, 0, 4639608, 4741988, 0, 8917597, 6530386].getD a 0
/-- W3 (C1 = 0 control) feasibility certificate vector at
`q = 50331/50000`, gauge +1. -/
def uW3pos : ℕ → ℕ := fun a => [0, 5108724, 7793060, 0, 3327071, 3249185, 0, 2195439, 5075253, 0, 4956442, 6709151, 0, 5057547, 3349014, 0, 2129997, 10000000, 0, 4398171, 7560762, 0, 6555479, 2883211, 0, 1890083, 7714992].getD a 0
/-- W3 feasibility certificate vector, gauge -1 (mirror). -/
def uW3neg : ℕ → ℕ := fun a => [0, 7714992, 1890083, 0, 2883211, 6555479, 0, 7560762, 4398171, 0, 10000000, 2129997, 0, 3349014, 5057547, 0, 6709151, 4956442, 0, 5075253, 2195439, 0, 3249185, 3327071, 0, 7793060, 5108724].getD a 0
/-- W3 POINT-infeasibility certificate vector at `q = 100663/10^5`,
gauge +1. -/
def vW3pos : ℕ → ℕ := fun a => [0, 5101355, 7786767, 0, 3320211, 3242517, 0, 2189487, 5068008, 0, 4949416, 6700450, 0, 5053054, 3342058, 0, 2124275, 10000001, 0, 4389675, 7554845, 0, 6551314, 2875813, 0, 1884035, 7713039].getD a 0
/-- W3 POINT-infeasibility certificate vector, gauge -1 (mirror). -/
def vW3neg : ℕ → ℕ := fun a => [0, 7713039, 1884035, 0, 2875813, 6551314, 0, 7554845, 4389675, 0, 10000001, 2124275, 0, 3342058, 5053054, 0, 6700450, 4949416, 0, 5068008, 2189487, 0, 3242517, 3320211, 0, 7786767, 5101355].getD a 0
/-! ## W1: the windowed bracket, both gauges -/
/-- W1 feasibility pin at `q = 100477/10^5`, gauge +1 (bracket lower
endpoint; certificate `uW1pos`, kernel-checked). -/
theorem w1_feasible_pos : T3RFeasible 27 (100477 / 100000 : ℚ) 1 := by
  have h : ((100477 : ℕ) : ℚ) / ((100000 : ℕ) : ℚ) = (100477 / 100000 : ℚ) := by
    norm_num
  rw [← h]
  exact t3rFeasible_of_feasCert27 (by norm_num) (by norm_num)
    (by decide +kernel : FeasCert27 100477 100000 1 uW1pos)
/-- W1 feasibility pin, gauge -1 (mirror certificate). -/
theorem w1_feasible_neg : T3RFeasible 27 (100477 / 100000 : ℚ) (-1) := by
  have h : ((100477 : ℕ) : ℚ) / ((100000 : ℕ) : ℚ) = (100477 / 100000 : ℚ) := by
    norm_num
  rw [← h]
  exact t3rFeasible_of_feasCert27 (by norm_num) (by norm_num)
    (by decide +kernel : FeasCert27 100477 100000 (-1) uW1neg)
/-- W1 ceiling at `q = 100488/10^5`, gauge +1: infeasible at EVERY
`q ≥ 100488/10^5` (upward transfer valid at the `G = 27` booking,
`t3rFeasible_mono_27`). -/
theorem w1_ceiling_pos :
    ∀ q : ℚ, (100488 / 100000 : ℚ) ≤ q → ¬ T3RFeasible 27 q 1 := by
  intro q hq
  refine not_t3rFeasible_of_ceilCert27 (by norm_num) (by norm_num)
    selPos_valid (by decide +kernel : CeilCert27 100488 100000 1 vW1pos selPos)
    q ?_
  have h : ((100488 : ℕ) : ℚ) / ((100000 : ℕ) : ℚ) = (100488 / 100000 : ℚ) := by
    norm_num
  rw [h]
  exact hq
/-- W1 ceiling, gauge -1 (mirror certificate). -/
theorem w1_ceiling_neg :
    ∀ q : ℚ, (100488 / 100000 : ℚ) ≤ q → ¬ T3RFeasible 27 q (-1) := by
  intro q hq
  refine not_t3rFeasible_of_ceilCert27 (by norm_num) (by norm_num)
    selNeg_valid
    (by decide +kernel : CeilCert27 100488 100000 (-1) vW1neg selNeg) q ?_
  have h : ((100488 : ℕ) : ℚ) / ((100000 : ℕ) : ℚ) = (100488 / 100000 : ℚ) := by
    norm_num
  rw [h]
  exact hq
/-! ## W3: the C1 = 0 control feasibility pin -/
/-- W3 (C1 = 0 control) feasibility pin at `q = 50331/50000 =
100662/10^5`, gauge +1. -/
theorem w3_feasible_pos : T3RFeasible (-37) (50331 / 50000 : ℚ) 1 := by
  have h : ((50331 : ℕ) : ℚ) / ((50000 : ℕ) : ℚ) = (50331 / 50000 : ℚ) := by
    norm_num
  rw [← h]
  exact t3rFeasible_of_feasCertM37 (by norm_num) (by norm_num)
    (by decide +kernel : FeasCertM37 50331 50000 1 uW3pos)
/-- W3 feasibility pin, gauge -1 (mirror certificate). -/
theorem w3_feasible_neg : T3RFeasible (-37) (50331 / 50000 : ℚ) (-1) := by
  have h : ((50331 : ℕ) : ℚ) / ((50000 : ℕ) : ℚ) = (50331 / 50000 : ℚ) := by
    norm_num
  rw [← h]
  exact t3rFeasible_of_feasCertM37 (by norm_num) (by norm_num)
    (by decide +kernel : FeasCertM37 50331 50000 (-1) uW3neg)
/-! ## Pin membership in the feasible-rate sets -/
/-- The W1 pin is a member of the `G = 27` feasible-rate set,
gauge +1 (nonemptiness leg of the honest sup). -/
theorem w1_pin_mem_pos : ((100477 / 100000 : ℚ) : ℝ) ∈ feasSet 27 1 :=
  ⟨100477 / 100000, rfl, by norm_num, w1_feasible_pos⟩
/-- The W1 pin membership, gauge -1. -/
theorem w1_pin_mem_neg : ((100477 / 100000 : ℚ) : ℝ) ∈ feasSet 27 (-1) :=
  ⟨100477 / 100000, rfl, by norm_num, w1_feasible_neg⟩
/-- The W3 pin is a member of the `G = -37` feasible-rate set,
gauge +1. -/
theorem w3_pin_mem_pos : ((50331 / 50000 : ℚ) : ℝ) ∈ feasSet (-37) 1 :=
  ⟨50331 / 50000, rfl, by norm_num, w3_feasible_pos⟩
/-- The W3 pin membership, gauge -1. -/
theorem w3_pin_mem_neg : ((50331 / 50000 : ℚ) : ℝ) ∈ feasSet (-37) (-1) :=
  ⟨50331 / 50000, rfl, by norm_num, w3_feasible_neg⟩

end Collatz
