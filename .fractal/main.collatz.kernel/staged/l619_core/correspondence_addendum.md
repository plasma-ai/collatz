# L619 stage-1 correspondence — CONVERGE 70.7 addendum (Tier-0)

Extends `tmp/attack/correspondence.md` with the three modules staged by the
CONVERGE seat. Ground truth is the live row: `math/lemmas.md` row 461 and
`math/g0_cycles/L619_corner_prefix_budget_exclusion/_index.md`, read at this
seat — never a paraphrase. No `Collatz.L619` namespace, `statement`, `claim`,
`Fidelity`, pin, or tier assertion appears in any staged file.

## Row-to-declaration map (new rows only)

| Filed sentence or mechanism | Staged declaration | Correspondence |
|---|---|---|
| `t0 = floor(T)` (the row states the floor as an equality, not only as a sandwich) | `cornerThreshold_floor_eq` | `⌊cornerThreshold⌋ = (cornerT0 : ℤ)`, from the inherited strict sandwich. This is the row's literal `floor` sentence; no inherited declaration states it. |
| "`Delta == 2 mod 3` … so `gcd(Delta, 3) = 1`" | `cornerNatDelta_mod_three_eq`, `three_not_dvd_cornerNatDelta` | The residue is carried from the inherited `ZMod` form to `(2^A − 3^K) % 3 = 2` and then to `¬(3 ∣ Δ)`, on the *natural* delta. |
| "`Delta == 7 mod 8` … so `Delta > 1`" | `cornerNatDelta_mod_eight_eq`, `one_lt_cornerNatDelta` | Same shape, giving the row's `Δ > 1`. |
| "hence `Delta` does not divide `3^K`" | `cornerNatDelta_not_dvd_three_pow` | Coprimality to 3 lifts to coprimality to `3^K` (`Nat.Prime.coprime_pow_of_not_dvd`), so a divisor of `3^K` would divide `gcd = 1`; `Δ > 1` contradicts it. |
| "`T` is not an integer" | `cornerThreshold_ne_natCast` | `∀ m : ℕ, cornerThreshold ≠ (m : ℚ)`, via `cornerDelta_eq_natCast` back to the filed natural divisibility. Together with the certified floor this is the row's stated route to strict `t0 < T`; the inherited `cornerT0_lt_threshold` reaches the same strictness directly, so the two routes agree rather than compete. |
| "(ii) … odd `x == 1 (mod 4)`, `x > 1` has `T^2(x) = (3x+1)/4 < x`" | `four_mul_collatzT_two_of_one_mod_four`, `collatzT_two_lt_of_one_mod_four` | The two-step value is stated division-free as `4·T²(x) = 3x + 1`, so no `Nat` division appears in a statement; the descent follows by `omega`. |
| "a nontrivial T-cycle minimum `x > 1` is odd with `x == 3 (mod 4)`" | `orbit_min_three_mod_four` (primitive), `cycle_min_three_mod_four` (resident `IsCycle` vocabulary), `row461_clause_ii` | The primitive form consumes only orbit minimality — no closure, no cell, no window. The `IsCycle` form uses `Collatz.IsCycle collatzT` from `L1_CycleBijection.Statement`, the resident T-cycle notion whose trivial cycle is `{1,2}`; `1 < x` is exactly the row's "nontrivial … `x > 1`". |
| "so the class enumeration over `x == 3 (mod 4)` prefixes loses no corner-cell cycle minimum" | `not_cycle_min_of_one_mod_four` | Contrapositive packaging: an `x ≡ 1 (mod 4)`, `x > 1` is never the least element of a `collatzT`-cycle. This is the form the enumeration consumes. |
| clause (i), as one sentence with the row's own hypotheses | `row461_clause_i` | Binds `hodd`, the full window `InCornerWindow`, `2 ≤ k`, `k ≤ 122`, and `ClosesAtCorner`; concludes the envelope, the rational cap, and the integer-state cap as a conjunction. |
| "`B_k < (D+1)/t0`, **equivalently** `b t0 < (D+1) 3^f`" | `prefixBudget_lt_cap_iff_integer_cap` | The row asserts an equivalence; the inherited core proves each side separately. Stated here as an actual `↔`, unconditionally, from the state/sum binding. |
| the class-exclusion sentence, with the row's own hypotheses | `row461_class_exclusion` | Binds `hyodd`, the window, and `2 ≤ k` alongside the strict predicate and closure. Because minimality is never consumed, `ClosesAtCorner y` is exactly "y is an element of a `T`-cycle at the corner cell", which is the row's stronger reading. |

## Recorded omissions (hypotheses bound but not consumed)

`row461_clause_i` does not consume `hodd`, the window's lower bound
`cornerThreshold < x`, or `2 ≤ k`. `row461_class_exclusion` does not consume
`hyodd`, the window's lower bound, or `2 ≤ k`. Both bind them anyway, with
`set_option linter.unusedVariables false in` and the omission stated in the
docstring. Dropping them would silently restate the row; binding them keeps the
declaration comparable to the filed sentence while the docstring records that the
proof is stronger than filed.

## What is still NOT rendered (stage 2's remainder)

- The rigid `Collatz.L619` `Statement/Proof/Fidelity` triple, its manifest claim
  entry, and its pin. Fenced to 70.8 by the 70.7 plan.
- A bridge from `IsCycle collatzT Γ` to `ClosesAtCorner y` for members of a cycle
  "at the corner cell". Deliberately not invented here: the row *defines* closure
  at the cell as `T^A(x) = x` with exactly `K` odd steps, so `ClosesAtCorner` is
  already the row's own rendering, and manufacturing a period-divides-`A` bridge
  would add a claim the row does not make.
- Nothing else in row 461 is unrendered. Every filed sentence of clauses (i) and
  (ii), and every step of the stated mechanism and cap chain, now has a named
  declaration.
