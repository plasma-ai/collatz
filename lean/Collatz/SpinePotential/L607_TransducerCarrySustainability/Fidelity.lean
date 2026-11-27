/-
Collatz/SpinePotential/L607_TransducerCarrySustainability/Fidelity.lean --
statement-correspondence pins for claim L607: small evaluations tying
the definitions of `Machine.lean` and `Statement.lean` to the values the
derivation prints. Compiler-evaluated `#guard`s and kernel-checked
examples; none is a proof of the claim.
-/
import Collatz.SpinePotential.L607_TransducerCarrySustainability.Statement

namespace Collatz.L607

/-! ### The AFS tape (D5's printed expansions) -/

#guard afsDigits 4 = [2, 1, 2]
#guard afsDigits 5 = [1, 0, 1, 2]
#guard afsDigits 6 = [0, 2, 1, 2]
#guard afsDigits 7 = [2, 2, 1, 2]
#guard afsDigits 8 = [1, 1, 0, 1, 2]

private theorem pin_1 : afsLen 8 = 5 := by decide

/-! ### The boundary sequence (N1's printed prefix and the cited
values `n_7 = 18`, `n_8 = 27`, `n_10 = 62`, `n_11 = 93`, `n_14 = 315`,
`n_30 = 207381`) -/

#guard (List.range 12).map (fun k => afsClassStart (k + 1)) =
  [1, 2, 3, 5, 8, 12, 18, 27, 41, 62, 93, 140]
#guard afsClassStart 14 = 315
#guard afsClassStart 30 = 207381
#guard (List.range 6).map (fun k => afsClassSize (k + 3)) = [2, 3, 4, 6, 9, 14]

/-! ### The doubling run and the offset (C1(G), D1) -/

-- `⟨14⟩ = (doubling output on ⟨7⟩) ++ ⟨c⟩` with terminal carry `c = 2`
#guard afsDoubleRun 0 (afsDigits 7) = ([1, 0, 0, 2], 2)
#guard afsDigits 14 = (afsDoubleRun 0 (afsDigits 7)).1 ++ afsDigits (afsTermCarry 7)
-- offsets: `2 -> 1` and `4 -> 2` spend 1 (the terminal cycle and its entry), `8 -> 4` spends 2
#guard (afsOffset 2, afsOffset 4, afsOffset 8) = (1, 1, 2)
#guard (List.range 40).all fun m =>
  afsOffset (2 * (m + 1)) + afsLen (m + 1) == afsLen (2 * (m + 1))

/-! ### The halving letter rule (D5's `a = (2b - c) mod 3`,
`c' = (2c + 2a - b)/3`) -/

#guard (List.range 3).all fun c => (List.range 3).all fun b =>
  (afsHalfStep c b).1 == (2 * b + 3 - c) % 3 &&
    3 * (afsHalfStep c b).2 + b == 2 * c + 2 * (afsHalfStep c b).1

/-! ### Top windows (D4) -/

#guard topWindow 4 (afsDigits 8) = [1, 0, 1, 2]
#guard topWindow 4 (afsDigits 6) = afsDigits 6
#guard trailingZeros [1, 2, 0, 0] = 2

/-! ### Anchors (L577): the orbit of 3 is `3, 5, 8, 4, 2, 1, ...`;
time 0 is an anchor of depth `v_2(4) = 2` with exit at time 2 -/

private theorem pin_2 : IsAnchor 3 0 := ⟨by decide, Or.inl rfl⟩
#guard anchorExit 3 0 = 2

end Collatz.L607
