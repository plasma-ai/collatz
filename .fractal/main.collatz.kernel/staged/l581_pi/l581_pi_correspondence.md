70.2

# L581-PI statement-correspondence note

## Kernel scope

This module formalizes only the **CLAIM** sentence on
`math/g2_divergence/div/L581_supercritical_count_escape/_index.md:24-32`.
It is a permanent hypothesis-form fragment in plain `namespace Collatz`;
it is not a `Collatz.L581` claim surface.  The critical-mechanical-word
corollary at lines 33-50, and therefore its L583/L362 dependencies, are
outside scope.  The single absent mathematical input is the filed
L326(iii) unbounded-ratio result, exposed as `L581RatioEscape`.

Source:
`tmp/attack_l581/lean/Collatz/G2Divergence/L581_SupercriticalCountEscape/Content.lean`.

## Component correspondence

| Filed component | Lean rendering | Correspondence |
|---|---|---|
| Positive shortcut orbit, `T(x)=(3x+1)/2` on odd values and `x/2` on even values (card lines 16-17) | `x : ℕ → ℤ`, `hpos : ∀ n, 1 ≤ x n`, `hT : ∀ n, x (n+1) = TInt 3 1 (x n)` in `l581_pi_supercritical_count_escape`; `TInt` is L260's integer shortcut vocabulary | The recurrence is literal and total; positivity restricts it to the card's positive integer domain. |
| Tail at `r`; parity before step (lines 17-18) | `l581W x r j := decide (Odd (x (r+j)))` (line 23) | `true` is exactly integer oddness of the value before step `r+j`; the `r+j` convention is used uniformly. |
| `O(N)` (line 18) | `l581O` (line 27) | Cardinality of odd `j` in `Finset.range N`, hence exactly `j<N`. |
| `A(N)=3^{O(N)}/2^N` (line 18) | `l581A : ℚ` (line 31) | Exact rational powers and division; no floating point or logarithm. |
| `T_W={N≥1:A(N)≤2^W}` (line 19) | `L581Tame` (line 35) | Both `1 ≤ N` and non-strict `≤` are conjuncts. `W : ℕ`, the nonnegative width convention implicit in the card's power notation. |
| Strict inventory for `ν,S` (lines 20-22) | `l581SupercriticalIndices` (line 39) | Simultaneously `j<N`, odd at `r+j`, and strict `A(j)<A(N)`. |
| `ν(N)` (lines 21-22) | `l581Nu` (line 44) | Exact finite cardinality. |
| `S(N)=(A(N)/3) Σ 1/A(j)` (lines 20-21) | `l581S : ℚ` (line 48) | Literal outer `/3`, reciprocal sum, and strict inventory. Empty inventory is `0`. |
| `Ψ=max({S(N):N≤M,N∈T_W}∪{0})` (lines 23-24) | `l581PsiCandidates`, `l581Psi` (lines 54-66) | `Finset.range (M+1)` is exactly `N≤M`; union with `{0}` is explicit and supplies the `max'` nonemptiness proof. |
| `T_W` infinite/cofinal (line 27) | `L581TameCofinal := ∀M,∃N≥M,L581Tame ... N` (line 69) | On a subset of `ℕ`, this is the card's cofinal form of infinitude. |
| Not eventually periodic (lines 24-26) | `¬ L581EventuallyPeriodic x` (line 74) | Standard eventual-periodicity quantifiers. `l581_injective_of_not_eventually_periodic` proves the repeated-value-closes-a-cycle consequence from `hT`; no divergent hypothesis is substituted. |
| Odd-point coordinates of L325/L326 | `l581OddTime`, `l581OddPoint`, `l581OddA`, `l581OddP`, `l581OddR` (lines 82-105) | `Nat.nth` enumerates the tail's odd T-clock times; positivity plus the recurrence prove this set infinite before use. `l581OddP` is literally the product over prior odd-point values, `l581OddR=x_p/(x_0P_p)`, and `l581OddA` resets the multiplier clock at the first odd point. |
| L325(c) factorization bridge | `l581P`, `l581R`, `l581_l325c_factorization`, `l581P_at_oddTime_eq_oddP`, `l581A_oddTime_eq_oddR_mul`, `l581OddR_eq_oddA` (lines 109-128, 262-299, 441-537) | Induction proves `x_{r+N}=x_rA(N)P_N`. A finite-product enumeration lemma proves that at `dt_p` its neutral-even T-clock product is literally `P_p`. Consequently `R_p=A(dt_p)` in first-odd-point coordinates; in original-tail coordinates `A_r(dt_p)=R_p x_0/x_r`. This is proved inline, not assumed. |
| L326(iii), the one divergence consumption (L581 lines 31-32; L326 lines 16-31) | `L581RatioEscape` (line 123), consumed only by `l581A_cofinally_unbounded` (line 628) | The interface receives derived injectivity of the canonical odd-point sequence and states `∀B q,∃p≥q,R_p≥B`, exactly in the odd-point index with `R_p=x_p/(x_0P_p)`. L326(iii)'s quantitative lower bound implies this qualitative form; hence the exposed hypothesis is weaker than that conclusion, never stronger. The discharge is absent because L326 has no kernel declaration. |
| `limsup_{N∈T_{W+1}} ν(N)=∞` (line 28) | `l581_nu_escape`: `∀B M,∃N≥M,N∈T_{W+1}∧ν(N)≥B` (line 739) | Arbitrarily-large and arbitrarily-late rendering; width is exactly `W+1`. |
| `S(N)≥ν(N)/3`, strict for nonempty inventory | `l581S_ge_nu_div_three`, `l581S_gt_nu_div_three_of_pos` (lines 783, 821) | Includes the empty-sum equality and proves strictness whenever `ν(N)>0`. |
| `limsup_{N∈T_{W+1}}S(N)=∞` (lines 29-30) | `l581_s_escape` (line 866) | Natural thresholds embedded in `ℚ`; cofinal and unbounded. |
| `Ψ^{sc}_{r,W+1}(M)→∞` (line 30) | `l581_psi_escape` (line 901) | Literal eventual-threshold form; `l581S_le_Psi` proves maximum domination. |
| All three conclusions as one named PI object | `l581_pi_supercritical_count_escape` (line 920) | Conjunction of the three named parts, with the card hypotheses plus H326. |

## Cited interface text

- L325 lines 19-20 and 33 give `R_p=3^p/2^{e_p}`,
  `P_p=∏_{j<p}(1+1/(3x_j))`, and
  `y_p=x_p/R_p=x_0P_p`; rearrangement is
  `x_p=x_0R_pP_p`.
- L326 lines 28-31 bound `R_j` below at an odd-point prefix
  argmax by a leading factor growing as `p^{8/9}`. This quantitative
  clause implies the qualitative cofinal escape exposed by
  `L581RatioEscape`.

## Proof-route substitution and fidelity risks

1. **Direct crossing instead of the filed convergence trichotomy.**
   `l581_nu_escape` proves the same first conclusion by a stronger,
   shorter route: H326 plus the proved factorization makes `A`
   cofinally unbounded; `L581TameCofinal` plus positivity supplies
   cofinally many odd tame indices; a later high-to-tame crossing
   dominates any pre-banked finite set.  Consequently the module does
   not formalize cases 1a/1b/2a/2b.  The only width enlargement is in
   `l581_crossing`, rather than specifically in filed case 1b.  This is
   a proof-shape deviation from the PLAN, but it neither weakens nor
   strengthens any theorem hypothesis or conclusion.  CONVERGE should
   adjudicate this explicitly.
2. **H326 remains an external discharge, not a representation gap.**
   `L581RatioEscape` now uses the canonical odd-point index, the first
   odd point as base, and the literal odd-point product.
   `l581OddR_eq_oddA` proves the exact L325(c) identity. What remains
   outside this fragment is only the implication from L326(iii)'s
   quantitative lower bound to qualitative cofinal escape; L326 has no
   kernel declaration to import.
3. **Carrier choices.** Orbit values are integers and multiplier/mass
   values are rationals.  This makes every comparison exact.  Natural
   thresholds suffice for divergence to `+∞`; no extended-real
   `Filter.limsup` machinery is imported.
4. **No claim surface.** The module imports L260's plain vocabulary but
   declares no `Collatz.L<digits>` namespace.  It therefore supplies
   kernel content for the PI fragment only and cannot be read as a
   whole-statement L581 triple.

## Sign-site

The iteration pose is a kernel integration instrument, so the
two-completion/sign lens is inapplicable as declared by the PLAN.  The
`+1` nevertheless appears literally at the only map-specific algebra
site: `TInt 3 1` in `hT`, and in the odd-step factorization
`2x_{n+1}=3x_n+1` used by `l581_tail_step_odd_q`.  No sign-blind claim
about the transfer is being made.
