/-
Collatz/SpinePotential/L24_WindowedDescentSchema/Proof.lean -- the
proof of claim L24 (windowed descent schema), by minimal
counterexample over the well-founded value order.

The argument is the wiki proof page's
(collatz/theory/spine_potential/L24_windowed_descent_schema/_proof.md): if some
orbit misses the target, the Φ-image of the set of bad starting
points has an `r`-minimal element Φ(n) (well-foundedness); `n` is not
the target (its own orbit at k = 0), so the per-point alternative
applies; (a) contradicts badness directly, and in case (b) the window
endpoint `F^[m n] n` is itself a bad point with strictly `r`-smaller
Φ, contradicting minimality.
-/
import Collatz.SpinePotential.L24_WindowedDescentSchema.Statement

namespace Collatz.L24

theorem claim : L24.statement := by
  unfold L24.statement L24.Hypothesis L24.Converges L24.WindowHits
    L24.WindowDescends
  intro S W F t r hwf Φ m ⟨_hm, h⟩
  classical
  by_contra hbad
  push Not at hbad
  obtain ⟨n0, hn0⟩ := hbad
  -- minimal element of the Phi-image of the bad set
  have hne : (Φ '' {n | ∀ k, F^[k] n ≠ t}).Nonempty :=
    ⟨Φ n0, n0, hn0, rfl⟩
  obtain ⟨w, ⟨n, hn, rfl⟩, hmin⟩ := hwf.has_min _ hne
  have hnt : n ≠ t := fun heq => hn 0 (by simpa using heq)
  rcases h n hnt with ⟨i, _, _, hit⟩ | ⟨_, hr⟩
  · exact hn i hit
  · -- the window endpoint is bad too, with strictly smaller Phi
    have hbad' : ∀ k, F^[k] (F^[m n] n) ≠ t := fun k hk =>
      hn (k + m n) (by rw [Function.iterate_add_apply]; exact hk)
    exact hmin (Φ (F^[m n] n)) ⟨_, hbad', rfl⟩ hr

end Collatz.L24
