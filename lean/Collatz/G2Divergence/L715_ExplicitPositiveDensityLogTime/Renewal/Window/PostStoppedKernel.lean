import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Window.KernelWindow
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.PathGrowth
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Cases.Three.Stopping
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.VerticalFirstPassageBasic

/-!
# L715 support: Renewal.Window.PostStoppedKernel

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Renewal/Lemma710PostStoppedKernel.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Renewal path identities and exceptional events

Proves append and prefix identities for renewal paths and defines the vertical
and horizontal components of Tao's exceptional event `E'` on full
Hold-increment lists. The event thresholds and horizontal center remain
explicit parameters.
-/

namespace Collatz.L715
namespace Tao

noncomputable section

namespace TaoSection7Lemma710

/--
After a checked prefix, continuing along an appended tail agrees with starting
from the prefix endpoint and running along the tail.  This is the deterministic
path identity needed before post-`k` tail events are connected to the source
first-passage prefix.
-/
theorem renewalPathPoint_append_prefix_add
    (start : TaoSection7RenewalPoint) :
    ∀ (pre tail : List TaoSection7RenewalPoint) (p : ℕ),
      taoSection7RenewalPathPoint start (pre ++ tail) (pre.length + p) =
        taoSection7RenewalPathPoint
          (taoSection7RenewalPathPoint start pre pre.length) tail p
  | [], tail, p => by simp
  | h :: pre, tail, p => by
      simpa [taoSection7RenewalPathPoint, Nat.succ_add] using
        renewalPathPoint_append_prefix_add (start + h) pre tail p

/--
Taking a long enough prefix of a finite renewal path does not change any path
point before the prefix cutoff.
-/
theorem renewalPathPoint_take_eq_of_le
    (start : TaoSection7RenewalPoint) :
    ∀ (holds : List TaoSection7RenewalPoint) (n m : ℕ),
      n ≤ m →
        taoSection7RenewalPathPoint start (holds.take m) n =
          taoSection7RenewalPathPoint start holds n
  | holds, 0, m, _hm => by simp
  | [], n + 1, m, _hm => by simp
  | h :: hs, n + 1, 0, hm => by omega
  | h :: hs, n + 1, m + 1, hm => by
      have hn : n ≤ m := Nat.succ_le_succ_iff.mp hm
      simpa [taoSection7RenewalPathPoint] using
        renewalPathPoint_take_eq_of_le (start + h) hs n m hn


/--
Vertical part of Tao's exceptional event `E'`, stated on a full source-side
Hold-increment list.

The threshold is an explicit parameter; the source scale is
`2 * A^2 * (1 + p)`.
-/
def EprimeVerticalSourceEvent
    (start : TaoSection7RenewalPoint) (old : TaoSection7Triangle)
    (sourceThreshold : ℝ)
    (full : List TaoSection7RenewalPoint) : Prop :=
  sourceThreshold ≤
    (((taoSection7RenewalPathPoint start full full.length).l -
      old.cornerL : ℤ) : ℝ)


/--
Horizontal part of Tao's exceptional event `E'`, stated on a full source-side
Hold-increment list.

The center is an absolute horizontal lattice coordinate. Tao's center is
`start.j + s / 4`, rather than the relative displacement `s / 4`;
the threshold remains an explicit parameter for the `s ^ 0.6` scale.
-/
def EprimeHorizontalSourceEvent
    (start : TaoSection7RenewalPoint)
    (horizontalCenter sourceThreshold : ℝ)
    (full : List TaoSection7RenewalPoint) : Prop :=
  sourceThreshold ≤
    |(((taoSection7RenewalPathPoint start full full.length).j : ℕ) : ℝ) -
      horizontalCenter|


end TaoSection7Lemma710

end

end Tao
end Collatz.L715
