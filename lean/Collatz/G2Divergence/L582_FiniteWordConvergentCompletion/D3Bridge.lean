/-
Collatz/G2Divergence/L582_FiniteWordConvergentCompletion/D3Bridge.lean
-- L582's clause-(iv) score vocabulary, identified with the corpus's.

L582's clause (iv) speaks of "D3/pd certificates displayed inside u".  The
corpus's formal home for that vocabulary is L527 (`L527.d3Term`, `L527.d3`,
`L527.IsPd`), while `Content.lean` states clause (iv) with a based term
`l582D3TermAt n j k` so that the L582 claim surface depends on L260 alone
(`collatz/` discloses `depends_on: [L260]`, and the audit's per-claim
dependency row is gated against that disclosure by `collatz reflint`).

These two theorems discharge the resulting obligation: the based term IS
L527's `d3Term` at the based point, and L582's full-orbit pd certificate IS
L527's `IsPd` there.  They live in a sibling plain-namespace module that the
claim surface does NOT import, so the L582 claim's kernel dependency row is
unaffected and a consumer holding L527-shaped certificates can still cross
over in one rewrite.
-/
import Collatz.G2Divergence.L582_FiniteWordConvergentCompletion.Content
import Collatz.SpinePotential.L527_G1TowerKill.Statement

namespace Collatz

/-- L582's based D3 term is L527's `d3Term` at the based orbit point:
`3 v₂(T^(j+k)(n)+1) - 2k` read from `j` is the `k`-th `D3` term of
`T^j(n)`. -/
theorem l582_d3TermAt_eq_l527_d3Term (n j k : ℕ) :
    l582D3TermAt n j k = L527.d3Term (collatzT^[j] n) k := by
  unfold l582D3TermAt L527.d3Term
  rw [show j + k = k + j from Nat.add_comm j k, Function.iterate_add_apply]

/-- L582's full-orbit pd certificate at `j` is exactly L527's `IsPd` at the
based orbit point: the attained `D3` maximum sits at `k = 0`.  The forward
direction reads off `d3_isGreatest`; the backward direction uses that the
`k = 0` term is both a member and an upper bound of the term set. -/
theorem l582PdCertificateAt_iff_l527_isPd (n j : ℕ) :
    L582PdCertificateAt n j ↔ L527.IsPd (collatzT^[j] n) := by
  unfold L582PdCertificateAt L527.IsPd
  set x := collatzT^[j] n with hx
  have hzero : L527.pdVal x = L527.d3Term x 0 := (L527.d3Term_zero x).symm
  constructor
  · intro h
    have hgreat := L527.d3_isGreatest x
    have hub : ∀ y ∈ L527.d3TermSet x, y ≤ L527.d3Term x 0 := by
      rintro y ⟨k, rfl⟩
      simpa [l582_d3TermAt_eq_l527_d3Term] using h k
    have hmem : L527.d3Term x 0 ∈ L527.d3TermSet x := ⟨0, rfl⟩
    rw [hzero]
    exact le_antisymm (hub _ hgreat.1) (hgreat.2 hmem)
  · intro h k
    have hgreat := L527.d3_isGreatest x
    have hmem : L527.d3Term x k ∈ L527.d3TermSet x := ⟨k, rfl⟩
    have := hgreat.2 hmem
    rw [h, hzero] at this
    simpa [l582_d3TermAt_eq_l527_d3Term] using this


/-- Clause (iv)'s pd face in the form a consumer actually holds it: a pd
certificate displayed inside `u` yields `L527.IsPd` at that orbit point on
the completed orbit.  Immediate from the bridge and
`l582_completion_preserves_displayed_pd`. -/
theorem l582_completion_preserves_displayed_isPd {u : List Bool} {E : ℕ}
    (hEN2 : u.length + 2 ≤ E)
    (hcong :
      (2 : ZMod (3 ^ wordK u)) ^ E =
        (wordC 3 u : ZMod (3 ^ wordK u)))
    (hgt : wordC 3 u < (2 : ℤ) ^ E) :
    ∀ j < u.length,
      L582DisplayedPdInside (l582CompletionNat u E) j u.length →
        L527.IsPd (collatzT^[j] (l582CompletionNat u E)) := by
  intro j hj hdisplay
  exact (l582PdCertificateAt_iff_l527_isPd (l582CompletionNat u E) j).mp
    (l582_completion_preserves_displayed_pd hEN2 hcong hgt j hj hdisplay)

end Collatz
