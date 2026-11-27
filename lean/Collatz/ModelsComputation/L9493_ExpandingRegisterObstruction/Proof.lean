/-
Collatz/ModelsComputation/L9493_ExpandingRegisterObstruction/Proof.lean -- proof of
claim L9493.

Wiki claim: wiki/theory/models_computation/L9493_expanding_register_obstruction (see
Statement.lean for the statement transcription; the card's _proof.md page carries the
prose proof these modules render).

Proof route:

* The averaged window contradiction (`Windows.lean`, `core_contra`): along the
  literal odd chain `3·2^R u - 1 → 3^(R+1) u - 1`, averaged over the
  progressions `u ∈ [6^K, 2·6^K)`, the window counts of the Lean proof of
  claim L9491 bound every window deviation by four times its uniform average;
  the targets carry at least `R/5` more base-six digits, each window of which
  adds a mean at least `c₀ ℓ`, which a fixed loss cannot absorb.
* Part (i) (`Register.lean`, `Steer.lean`, `Expanding.lean`): a positive charge
  at position `i` is at least `delta lambda_min^i`, so each sublevel language
  has finitely many left quotients and is regular (`isRegular_hwSublevel`);
  paying unit sublevels lie in a bounded odd-height set, finite by claim L9492
  (`proper`). Pumping a zero suffix shows that the last `|Q| + 1` letters of a
  unit numeral carry a positive charge (`last_charge`), so
  `log h = g + O(1)` for the additive readout `g` of the logarithmic
  multipliers, which loses at most a constant along trajectories. Steering
  under that loss (`steer_mean_loss`, `mixed_common_mean_loss`) gives `g` one
  common mean `mu ≥ log lambda_min > 0` (`RegisterReadout.not_pays`).
* Part (ii) (`Positive.lean`): row and column sums of nonempty positive
  products are comparable, so `F(u) = log |M_u|` is additive up to
  `log (d b)` (`logTot_append`) and `log h = F + O(1)` (`lsbValue_bounds`);
  independent uniform blocks give the concentration of `F`
  (`conc_of_quasi`), and `|M_u| ≥ d^(|u|+1)` gives the positive mean in
  dimension `d ≥ 2`; dimension one is diagonal (`pos_lsb`).
* Part (iii) (`Diagonal.lean`): `h = SUM_j c_j PROD_i lambda_j(d_i)`. If every
  surviving coordinate has all entries one, `h` is constant on the units
  `1865 + 6^6 (y + 1)`, against the finite unit sublevels of claim L9492
  (`diag_lsb`); otherwise `log h` lies between the coordinate readout of
  largest mean and the largest coordinate, and numerals missing a digit are
  charged to their windows (`diag_growth`).
* Both digit orders: the most-significant-first readout is the
  least-significant-first readout of the transposed data, which keeps
  positivity and diagonality (`positivePart_holds`, `diagonalPart_holds`).
-/
import Collatz.ModelsComputation.L9493_ExpandingRegisterObstruction.Statement
import Collatz.ModelsComputation.L9493_ExpandingRegisterObstruction.Expanding
import Collatz.ModelsComputation.L9493_ExpandingRegisterObstruction.Positive

namespace Collatz.L9493

theorem claim : statement :=
  ⟨registerPart_holds, positivePart_holds, diagonalPart_holds⟩

end Collatz.L9493
