/-
Collatz/G1Tower/L3668_ProportionalGapWeightedEscape/Proof.lean -- proof of claim L3668.

Wiki claim: wiki/theory/g1_tower/L3668_proportional_gap_weighted_escape (see Statement.lean for
the statement transcription; the card's _proof.md page carries the prose proof this module
renders).

Proof route:

* Adic.lean, the exact residue sublattice: L3663's leading terms of `A_0` and `C_0` (`Aj_lead`,
  `Cm_lead`) at `a = 3` and the ring `ℤ_(3)[t]` (`R3sub`, with the inverse of `1 + 3 s` in
  `1 + 3 R`, `inv_one_add`) give the member `U = N A_0^(-1) 3^α` of `S_h` with `A_U` rational and
  `c_0` a unit at three, since `π(t^E (1 - t^(-6)))` is a unit for `E ≡ 0, 8, 16 (mod 20)`
  (`proj_lead_form`, `exists_unit_member`).
* Index.lean: `c_1` and `c_0` are additive on the inputs; `3^e_h ∣ c_1` from L3667's integral
  constraint rows (`c1_div`); the homomorphism `c_0 mod 3^e_h : S_h → ℤ/3^e_h` is onto, so its
  kernel `B_h` has index `3^e_h` (`relIndex_eq`); outside `B_h` the form `c_1 M + c_0` has
  `v_3(c_0) < e_h ≤ v_3(c_1)` and is nonzero at every integer (`primitive_ne`, `form_ne`).
* Lattice.lean: a nonzero integer combination of a family has length at least the
  Gram--Schmidt length of its last nonzero coefficient (`gs_lower`); the Gram determinant of an
  integral change of basis is multiplied by the square of its determinant (`gram_change`);
  Minkowski's convex body theorem for the lattice of an orthonormal-coordinate cube and a
  finiteness argument give a shortest vector with `(|x|^2/n)^n ≤ det Gram` (`exists_shortest`,
  `lattice_abstract`).
* Glue.lean: `E_h` is additive and injective, so `L_h = E_h(S_h)` and `N_h = E_h(B_h)` are lattices of
  rank `55` (`finrank_LS`, `finrank_NS`) with `[L_h : N_h] = 3^e_h` (`relIndex_NS_LS`), whence
  `det Gram(N_h) = 3^(2 e_h) det Gram(L_h)` for any basis (`change_basis`, `lattice_main`).
* Estimate.lean and Escape.lean: if `δ_h ≤ h^2/20 + C h` and `log_2 3 > 19/12`, then the shortest
  vector of `L_h` is shorter than `γ_h` (`norm_lt_gamma`, `hT_ok`), hence lies outside `N_h`, so it
  is `E_h(U)` with `U ∈ S_h \ B_h`; it is no longer than L3667's input (`weighted_part`), so its
  coordinates are at most `2^((3862/275) h^2 + O(h))`; the rational majorant (`Rmaj_le_gen`,
  `exponent_ok`) bounds `‖Q_U‖_1`; for a positive integer bank `M = ρ` (L3650) the dyadic value
  bound `2^K ∣ c_1 M + c_0 ≠ 0` contradicts `K ≥ (299/20) h^2` for large `h` (`val_bound`,
  `final_contra`, `no_bank`).
-/
import Collatz.G1Tower.L3668_ProportionalGapWeightedEscape.Escape

namespace Collatz.L3668

theorem claim : statement := by
  unfold statement
  refine ⟨fun η hη h hh => ⟨?_, ?_, ?_, ?_, ?_⟩, fun η hη bs hcof => no_bank η hη bs hcof⟩
  · exact relIndex_eq η hη hh
  · intro x _ c hc
    exact c1_div hh hc
  · intro x hx hxB c hc M
    exact primitive_ne η hh hx hxB hc M
  · exact (LinearEquiv.ofEq _ _ (span_Nh η hη hh)).finrank_eq.trans (finrank_NS η hη hh)
  · intro b w hw hw0
    exact gamma_le_norm η b hw hw0

end Collatz.L3668
