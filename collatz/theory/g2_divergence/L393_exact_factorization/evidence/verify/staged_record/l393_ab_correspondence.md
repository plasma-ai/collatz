---
name: theory/g2_divergence/L393_exact_factorization/evidence/verify/staged_record/l393_ab_correspondence
title: L393(a)+(b) kernel-content statement correspondence
desc: |
  Author note mapping clauses (a)+(b) of the filed L393 statement,
  sentence by sentence, to the plain Lean declarations: coordinate
  dictionary, hypothesis-direction audit, the repaired clause-(b)
  attribution, the exact dip constant, and the exclusion of clauses
  (c)+(d). The subject record of the open re-audit.
tags: []
sources: []
created: 2026-08-05T00:00:00Z
updated: 2026-09-05T00:54:50Z
---

# L393(a)+(b) kernel-content statement correspondence

***

## Scope and standing

This is a **candidate correspondence awaiting adversarial audit**.  It maps
only clauses **(a)+(b)** of the live L393 statement as it stood on
2026-07-31, `math/g2_divergence/L393_exact_factorization/_index.md:16-40`
(the repository's earlier layout, whose `math/` is today's
`collatz/theory/`), to plain declarations under
`lean/Collatz/G2Divergence/L393_ExactFactorization/`.

It is deliberately **not** a `Collatz.L393.statement`/`.claim` surface:

- clause (c), the provability-gap and two-adic/metamathematical assertion, is
  outside this kernel fragment;
- clause (d), the conditional composition over L330/L341/L343/L535, is outside
  this kernel fragment.

Consequently the intended manifest effect is three ordinary modules and zero
claims.  The fragment neither requests nor supports a `lean:` pin on the L393
claim card, and it asserts no verification tier.

## Coordinate dictionary

The filed statement imports the L325 Syracuse odd-point setting.  The Lean
carrier uses exact real coordinates; every positive-integer odd orbit embeds by
the natural-to-real cast.

| Filed component | Lean rendering | Correspondence |
|---|---|---|
| Valuation word `v_j` and `e_p = ∑_{j<p}v_j` | `v : ℕ → ℕ`; `l393ValuationSum v p` | Literal finite sum over `Finset.range p`, hence exactly `j<p`. |
| `R_p = 3^p/2^{e_p}` | `l393Ratio v p : ℝ` | Literal real powers and division. `l393Ratio_pos` proves positivity. |
| Positive odd points `x_0,x_1,…` | `x : ℕ → ℝ` with `hx : ∀j, 0 < x j` on the analytic theorems | The filed positive-integer sequence cast to reals. Integrality and oddness are not used by (a)+(b)'s proof. Dropping them is a weakening of the hypotheses and therefore strengthens, rather than weakens, the conditional theorem. |
| `P_p = ∏_{j<p}(1+1/(3x_j))` | `l393Product x p` | Literal finite real product. The additive `+1` is present in every factor. |
| `y_p=x_p/R_p` | `l393Y x v p` | Literal quotient. `l393Y_eq_x0_mul_product_syracuse` proves `y_p=x_0P_p` from the filed recurrence. |
| Syracuse step `x_{j+1}=(3x_j+1)/2^{v_j}` and L325(c)'s transfer `x_p=x_0P_pR_p` | exact hypothesis `hStep` on the Syracuse-specialized theorems; derived theorem `l393_syracuse_transfer` | Induction proves the transfer identity inline. No asymptotic, product-bound, or ratio-bound hypothesis is substituted. |
| `∑_{j<p}1/x_j` | `l393ReciprocalPartial x p` | Literal finite sum. |
| `∑_j1/x_j<∞` | `L393ReciprocalConvergent x := Summable (fun j => 1/x j)` | Standard real-series summability. Since the filed terms are positive, its negation is exactly the divergent-mass side of the second axis. |
| Divergent positive orbit, whose odd points tend to infinity by L325(a) | `L393Divergent x := Tendsto x atTop atTop` | The odd-point consequence used by the proof is rendered literally. Actual divergent positive T-orbits satisfy it by the filed L325(a) row. |
| `R_p→∞` | `L393RatioDrifts R := Tendsto R atTop atTop` | Literal filter formulation. |
| Some `W` has infinitely many `W`-tame odd times | `L393CofinallyTame R := ∃W,∀M,∃p≥M,R p≤2^W` | On a subset of `ℕ`, the cofinal form is equivalent to infinitude. `W : ℕ` is the nonnegative dyadic-width convention used by L325(e). |
| `liminf R_p<∞` versus `R_p→∞` | `l393_ratioDrifts_iff_not_cofinallyTame` | Proved for every real sequence. The reverse direction enlarges an arbitrary finite recurrent bound to `2^W`; no positivity or orbit assumption is hidden. |
| `log₂ x_0` | `l393Log2 (x 0) := log(x 0)/log 2` | Literal real base-two logarithm; positivity of `x_0` is explicit in the dip theorem. |

### Hypothesis-direction audit

The generic analytic lemmas are stated for arbitrary positive coordinate
packages satisfying `x_p=x_0P_pR_p`; this exposes their minimal mathematical
content.  The filed-facing `_syracuse` declarations do **not** assume that
bridge: they take the exact recurrence
`x_{j+1}=(3x_j+1)/2^{v_j}` and discharge it through
`l393_syracuse_transfer`.

Integrality and oddness are not used once the recurrence and positivity are in
place. Dropping those unused carrier restrictions produces a theorem over a
larger class and is therefore a safe strengthening. This remains
hypothesis-form kernel content because a positive T-orbit and its Syracuse
valuation enumeration are supplied as data rather than imported from a
kernel-absent L325 claim surface.

## Clause (a): exact factorization

The filed clause is
`math/g2_divergence/L393_exact_factorization/_index.md:25-32`
as it stood on 2026-07-31.

| Filed sentence | Lean declaration | Exact reading |
|---|---|---|
| Classify by `(R_p→∞ vs liminf R_p<∞) × (sum finite vs infinite)` | `l393_four_cell_classification`; first-axis carrier `l393_ratioDrifts_iff_not_cofinallyTame` | The four disjuncts are tame/finite, tame/infinite, drift/finite, drift/infinite. |
| `FLOOR :=` every divergent orbit has finite reciprocal mass | `L393Floor x` | `∀o, L393Divergent (x o) → L393ReciprocalConvergent (x o)`. |
| `kill(DIV)` is emptiness of the cofinally-tame/divergent-mass cell | `L393KillDIV x R` | Negated existential with exactly those three conjuncts. |
| `kill(FD)` is emptiness of the ratio-drift/divergent-mass cell | `L393KillFD x R` | Negated existential with exactly those three conjuncts. |
| `FLOOR ↔ kill(DIV) ∧ kill(FD)` | `l393_exact_factorization`; Syracuse-specialized wrapper `l393_exact_factorization_syracuse` | Both directions are proved from the partition alone. |
| The factors have disjoint scopes | `l393_cells_pairwise_disjoint`, a corollary of `l393_ratioDrifts_iff_not_cofinallyTame` | Drift and cofinal tameness are complements; the two killed cells cannot overlap. |

**Repaired attribution is syntactically enforced.**  The type of
`l393_exact_factorization` has no fake-DIV premise.  Hence clause (b) cannot be
silently used in either direction.  This matches the repaired statement line
36: "the partition alone makes the displayed factorization exact."

## Clause (b): fake-DIV emptiness

The filed clause is
`math/g2_divergence/L393_exact_factorization/_index.md:32-40`
as it stood on 2026-07-31.

| Filed sentence | Lean declaration | Exact reading |
|---|---|---|
| No divergent orbit is cofinally tame with convergent reciprocal sum | `l393_fakeDIV_empty`; Syracuse wrapper `l393_fakeDIV_empty_syracuse` | The filed-facing wrapper assumes positivity and the exact Syracuse recurrence, proves the transfer identity inline, then derives `L393Divergent x → L393CofinallyTame R → L393ReciprocalConvergent x → False`. |
| Convergent reciprocal sum makes `P_p` bounded | `l393Product_bounded_of_reciprocalConvergent` | Proved inline via `1+t≤exp t`; no `P_∞` or bounded-product premise is assumed. |
| Tame cofinality forces the divergent-sum side, one direction only | `l393_fakeDIV_empty[_syracuse]` | The theorem eliminates tame+convergent. This staged fragment contains neither a theorem, axiom, nor definition asserting `¬Summable → CofinallyTame`. |
| Clause (b) identifies `kill(DIV)` with emptiness of the whole tame side | `l393_killDIV_iff_wholeTameSideEmpty`; Syracuse wrapper `…_syracuse` | The proof splits on reciprocal summability: the convergent case dies by fake-DIV, the divergent case by `kill(DIV)`. |

The filed proof uses pairwise distinct positive integer values to turn bounded
tame values into finitely many tame indices.  The Lean proof instead uses the
filed L325(a) conclusion already chosen as the definition of divergence:
`x_p→∞` directly contradicts a cofinal bounded subsequence.  This is a
proof-route substitution only.  It changes no hypothesis or conclusion for a
filed divergent positive orbit and avoids importing an unused discrete
pigeonhole lemma.

## Clause (b): quantified dip cost

| Filed ingredient | Lean step |
|---|---|
| `R_p≤2^W`, `x_p≥2^d`, `x_p=x_0P_pR_p` | `l393_quantified_dip_cost` derives `2^d/(x_0 2^W)≤P_p`. |
| L325(c)'s `3 ln P_p≤∑_{j<p}1/x_j` | `l393_l325c_lower_constant` proves it inline from `log(1+t)≤t` and the literal product. |
| Logarithmic rearrangement | Positivity permits monotonicity of `log`; `log(2^n)=n log 2`, `log(ab)=log a+log b`, and `l393Log2` yield the filed right side exactly. |
| Displayed conclusion | `l393_quantified_dip_cost_syracuse`: `3*log 2*((d:ℝ)-(W:ℝ)-l393Log2(x 0)) ≤ l393ReciprocalPartial x p`. |

This rendering introduces neither a slack constant, rounding,
strict/non-strict switch, nor a converse.

## Sign-site

The two-completion lens does not apply to this statement-correspondence
assessment: it introduces no new transfer mechanism. The only map-specific
algebra consumed is explicit:
the Collatz `+1` enters the pinch through the factor
`1 + 1/(3x_j)` in `l393Product`, and hence through
`x_p=x_0P_pR_p`.  The fragment makes no assertion that this mechanism
distinguishes `3n+1` from `3n-1`; it renders the filed `+1` identity only.

## Kernel and namespace checks

The retained source files are:

- `Definitions.lean`;
- `Factorization.lean`;
- `FakeDiv.lean`.

The author axiom assessment gives exactly
`[propext, Classical.choice, Quot.sound]` for every load-bearing declaration.
Re-check each closure with `#print axioms` and the repository's universal
axiom audit. There are no
`Collatz.L393.*` declarations, no `sorry`, no custom axiom, and no imported
claim namespace. The build and universal audit must be re-run from the
retained source; a historical success output warrants nothing.
