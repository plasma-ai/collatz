# L3 clauses (i)–(v): cycle product, approximation, and sign

These modules prove the five clauses of
[L3's argument](../../../../collatz/theory/g0_cycles/L3_cycle_product_identity/_proof.md):
the rational telescoping product, positive-cycle inequalities, approximation
form, convergent window, and negative-cycle sign flip.
For a shortcut traversal on nonzero integers,
`x₀, …, xₙ = x₀`, with n steps and k odd steps, it proves

\[
\frac{2^n}{3^k}
  = \prod_{\substack{0\leq j<n\\x_j\text{ odd}}}
      \left(1+\frac{1}{3x_j}\right).
\]

The universal kernel declarations cover **clauses (i)–(v)** on actual
positive-length shortcut traversals. Clauses (ii)–(iv) assume positive displayed
values and k ≥ 1; (iv) adds its stated window. Clause (v) assumes displayed
values at most -1 and derives its positive odd count. The construction
declarations live in plain `namespace Collatz` and are assembled as
`Collatz.L3.claim : Collatz.L3.statement` in [Proof.lean](Proof.lean).
The [retained independent fidelity examination and accepted distinct grade](../../../../collatz/theory/g0_cycles/L3_cycle_product_identity/evidence/verify/lean_fidelity/_index.md)
cover the complete frozen five-clause proposition and its prose. This
author-written correspondence account and the author checks confer no
independent verification tier. L3 stands at tier 0, kernel-checked and
author-recorded: the filed
[non-author promotion decision](../../../../collatz/theory/g0_cycles/L3_cycle_product_identity/evidence/verify/lean_fidelity/promotion/DECISION.json)
of 2026-09-14 applied that examination and grade together with the completed
non-author clean-checkout gate on the Lean subtree of its time, which has
changed since, so tier 2 waits on a fresh non-author clean-checkout gate and a
fresh decision; the older examination summary's missing primary report remains
a distinct historical limitation.

## Registration and semantic definitions

[Statement.lean](Statement.lean) defines five named propositions in
`namespace Collatz.L3`: `productIdentity`, `positiveCycleBound`,
`approximationForm`, `convergentWindow`, and `negativeFlip`. Their full
conjunction is `statement`; `claim` has exactly that named type. Clause (ii)
includes the factor and natural-power comparisons and every comparison in the
logarithmic chain. Clause (iv) includes both sufficient-window implications.
[Proof.lean](Proof.lean) assembles the existing proofs by conjunction; their
hypotheses and mathematical arguments are unchanged.

[Definitions.lean](Definitions.lean) contains the unchanged definitions
`Collatz.IsNonzeroTCycleTraversal`, `Collatz.shortcutTraversalOddPositions`,
and `Collatz.shortcutTraversalOddCount` from [Traversal.lean](Traversal.lean),
and `Collatz.shortcutTraversalMin` from [Positive.lean](Positive.lean).
Their declaration names and bodies are preserved. Traversal imports this leaf
and retains L2's proof import for its existing lemmas; Positive receives the
minimum through its Product/Traversal imports.

The custom definitions needed to read the statement are those four and
`Collatz.collatzTZ` in
[L2's statement file](../L2_CycleEquationAdmissibility/Statement.lean).
No author proof file is required to recover their meaning. The minimum uses
`Finset.inf'` on `Finset.range (n+1)` with the Mathlib proof argument
`Finset.nonempty_range_add_one`; it takes no additional hypothesis. Closure
duplicates `X 0`, so this is also the minimum before return, as the existing
`IsNonzeroTCycleTraversal.exists_min_before_return` proves. The position filter
and its cardinality exclude the closing index and preserve repeated visits.
The map, finite indices, sign conditions, count equality and rational/real
casts remain explicit in these definitions and the named propositions.

Statement imports Definitions and Mathlib's logarithm-base and
continued-fraction interfaces. Its non-corpus operations are finite products,
integer remainder/division, the finite minimum and cardinality, ordinary
arithmetic and casts, `Real.log`, `Real.logb`, and
`Real.convergent : ℝ → ℕ → ℚ`. No custom proof argument, fixture or generated
certificate enters the statement. L2's statement file also contains unrelated
declarations, which this semantic definition closure does not consume.

| Source clause | Principal declaration in `Collatz` |
| --- | --- |
| Product identity (i) | `shortcut_cycle_product_of_traversal` |
| Positive factors and powers (ii-a) | `shortcut_positive_cycle_of_traversal` |
| Positive logarithmic chain (ii-b) | `shortcut_positive_cycle_log_bounds_of_traversal` |
| Approximation (iii) | `shortcut_positive_cycle_approximation_of_traversal` |
| Exact convergent window (iv) | `shortcut_positive_cycle_convergent_of_traversal` |
| Simpler sufficient window (iv) | `shortcut_positive_cycle_convergent_of_square_le_min`, using `two_lt_three_mul_log_two` |
| Negative factors and powers (v) | `shortcut_negative_cycle_of_traversal` |

The principal displayed-traversal theorem in [Product.lean](Product.lean) is:

```lean
theorem shortcut_cycle_product_of_traversal (X : ℕ → ℤ) (n k : ℕ)
    (h : IsNonzeroTCycleTraversal X n)
    (hk : shortcutTraversalOddCount X n = k) :
    (2 : ℚ) ^ n / 3 ^ k =
      ∏ j ∈ shortcutTraversalOddPositions X n,
        (1 + 1 / (3 * (X j : ℚ)))
```

`shortcut_cycle_product` supplies the same identity for the canonical iterate
traversal from a start `x : ℤ`, with hypotheses `x ≠ 0`, `0 < n`,
`collatzTZ^[n] x = x`, and `oddStepsZ x n = k`. The variant
`shortcut_cycle_product_iterate` writes the computed odd count directly in
the exponent. All three statements retain a positive return length.

| Prose clause (i) | Formal correspondence |
| --- | --- |
| Shortcut map on the integers | L2's `collatzTZ` is `x / 2` when `x % 2 = 0`, and `(3*x + 1) / 2` otherwise. The integer division is exact on each branch. The rational ratio lemmas derive from L2's division-free `two_mul_collatzTZ`, so they do not assume that arbitrary integer division commutes with a cast. |
| Nonzero integer values | `IsNonzeroTCycleTraversal X n` requires `X j ≠ 0` for every `j ≤ n`. Both signs are permitted. In the iterate interface, `iterate_collatzTZ_ne_zero` derives this from `x ≠ 0` using L2's preservation of strict positivity and negativity. Zero denominators are excluded before cancellation. |
| A displayed traversal | The predicate requires `X (j+1) = collatzTZ (X j)` for `j < n` and `X n = X 0`. `IsNonzeroTCycleTraversal.eq_iterate` proves `X j = collatzTZ^[j] (X 0)` for every `j ≤ n`; `.periodic` proves the return equation. |
| Finite prefix | `X : ℕ → ℤ` is a convenient carrier for the finite list of displayed values. Its tail after `n` is unrestricted and is never read by the theorem. The author checks include a valid displayed prefix whose tail is zero. |
| Period n | The predicate requires `0 < n`. As in L2's traversal convention, n is a return length, not necessarily the least period. There is no injectivity, distinct-values, or minimum-rotation condition. |
| Exactly k odd steps | `shortcutTraversalOddPositions X n` filters `Finset.range n` by `X j % 2 = 1`; `mem_shortcutTraversalOddPositions` identifies this with `j < n ∧ Odd (X j)`. Its cardinality is `shortcutTraversalOddCount X n`, and `hk` equates that actual count to k. Negative odd integers have remainder 1 modulo 2 as required. |
| L2's odd count | `.oddPositions_eq` identifies the displayed positions with L2's `oddPositions (X 0) n`; `.oddCount_eq`, using `card_oddPositions`, identifies their cardinality with L2's parity-indicator sum `oddStepsZ (X 0) n`. These are proved bridges. |
| Product over odd steps | The product ranges over positions. Repeated visits to the same value contribute repeated factors, while the closing index n is excluded. Using a finite set of visited values instead would lose multiplicity. |
| Rational equality | The base of the first power is explicitly `(2 : ℚ)`, and the product factors explicitly cast the integer `X j` to `ℚ`. Both sides, all powers, and all divisions in the conclusion are rational. |

The converse construction
`isNonzeroTCycleTraversal_iterate_iff` proves that the displayed predicate on
`X j = collatzTZ^[j] x` is equivalent to precisely `x ≠ 0`, `0 < n`,
and the return equation. Thus the iterate interface does not silently demand a
more restricted class of cycles. For example, `1 → 2 → 1 → 2 → 1`
has n=4, k=2, and product 16/9, while the repeated negative traversal through
-5 has n=6, k=4, and product 64/81. The public cycle statements exclude n=0;
the empty product appears only in the auxiliary finite-segment lemmas.

The clause-(i) proof follows the source argument. `shortcut_step_ratio_even` proves the
ratio `1/2`, and `shortcut_step_ratio_odd` proves
`(3/2) * (1 + 1/(3*x))`. `shortcut_ratio_product` telescopes the product of
successive ratios to the final value divided by the initial value on any
nonzero finite orbit segment. `shortcut_ratio_product_factorization` collects
the powers using the parity sum and retains exactly the odd-position correction
factors. The return equation makes the telescoped ratio 1; rational algebra
then gives the displayed identity. Finally, the proved traversal, position,
and count bridges transport it to arbitrary displayed traversals.

The formal dependencies from the existing base are the definitions in
[L2's statement file](../L2_CycleEquationAdmissibility/Statement.lean),
`card_oddPositions`, and the exact step, parity-branch, and sign-preserving
iterate lemmas in [L2's proof file](../L2_CycleEquationAdmissibility/Proof.lean).
The product proof does not need L2's additive cycle equation, rho bounds, or
cycle-bracket inequalities. Mathlib supplies rational field algebra and finite
product laws. L1's positive-natural cycle sets explain the charter/shortcut
convention but are not the representation used here: finite sets forget
traversal multiplicity and do not include negative values. No charter-map
product transport is asserted; such a use of L1 would need its own traversal
and count transport argument.

## Positive-cycle inequalities: clause (ii)

[Positive.lean](Positive.lean) adds two principal theorems with the same
traversal and odd-count inputs as clause (i). The first gives both conclusions
of (ii-a), including a power comparison explicitly in the naturals:

```lean
theorem shortcut_positive_cycle_of_traversal (X : ℕ → ℤ) (n k : ℕ)
    (h : IsNonzeroTCycleTraversal X n)
    (hk : shortcutTraversalOddCount X n = k)
    (hkpos : 0 < k) (hpos : ∀ j ≤ n, 0 < X j) :
    (∀ j ∈ shortcutTraversalOddPositions X n,
      (1 : ℝ) < 1 + 1 / (3 * (X j : ℝ))) ∧ (3 : ℕ) ^ k < 2 ^ n
```

The second gives all three comparisons of (ii-b), using Mathlib's natural
logarithm and an integer minimum cast to the reals:

```lean
theorem shortcut_positive_cycle_log_bounds_of_traversal
    (X : ℕ → ℤ) (n k : ℕ)
    (h : IsNonzeroTCycleTraversal X n)
    (hk : shortcutTraversalOddCount X n = k)
    (hkpos : 0 < k) (hpos : ∀ j ≤ n, 0 < X j) :
    0 < (n : ℝ) * Real.log 2 - (k : ℝ) * Real.log 3 ∧
      (n : ℝ) * Real.log 2 - (k : ℝ) * Real.log 3 ≤
        (k : ℝ) * Real.log (1 + 1 / (3 * (shortcutTraversalMin X n : ℝ))) ∧
      (k : ℝ) * Real.log (1 + 1 / (3 * (shortcutTraversalMin X n : ℝ))) <
        (k : ℝ) / (3 * (shortcutTraversalMin X n : ℝ))
```

| Prose clause (ii) | Formal correspondence |
| --- | --- |
| Positive traversal | `hpos` requires positivity at precisely the displayed indices `j ≤ n`, including the closing value. `IsNonzeroTCycleTraversal.positive_iff_start` proves equivalence with a positive start using the retained iterate bridge and L2's sign preservation. `.positive_iff_before_return` proves equivalence with positivity at `j < n`. Neither reading constrains the tail after n. |
| Period and odd steps | The retained predicate still requires `0 < n` and closure, without a least-period or distinct-values condition. The existing odd-position set, with its actual cardinality equated to k, preserves multiplicity and excludes the closing index. `hkpos` is the explicit k ≥ 1 hypothesis. |
| Least traversal value | `shortcutTraversalMin X n` is `Finset.inf'` of X over `range (n+1)`. `exists_shortcutTraversalMin_eq` proves attainment; `shortcutTraversalMin_le` bounds it by every displayed value; `shortcutTraversalMin_pos` proves positivity. `.exists_min_before_return` shows closure makes the same minimum occur at an index below n. No minimum-start, odd-minimum, or rotation hypothesis is assumed. |
| Each factor exceeds 1 | `shortcut_positive_factors_of_traversal` proves the rational factor bound from finite-prefix positivity, and the principal (ii-a) theorem transports it to the reals. All factor divisions occur after the integer value is cast. |
| `2^n > 3^k` | A nonempty product of rational factors above 1 is above 1. The retained product identity then gives the rational power comparison, which is cast back to `(3 : ℕ)^k < 2^n`. No integer or natural quotient is used. |
| `0 < n log 2 - k log 3` | `shortcut_cycle_log_sum_of_traversal` identifies this expression with the sum of the k positive logarithms over odd positions. The positive count makes the sum nonempty. |
| Middle `≤` bound | The minimum lower bound makes `1/(3 X j) ≤ 1/(3 x_min)` in the reals. Log monotonicity bounds each summand, and the cardinality equality gives exactly k copies of the upper bound. Equality is allowed and occurs on `1 → 2 → 1`. |
| Final strict `<` bound | Minimum positivity gives `t = 1/(3 x_min) > 0`. `Real.log_lt_sub_one_of_pos` proves `log(1+t) < t`, and multiplication by positive `(k : ℝ)` gives the stated strict inequality. |

The proof of (ii) follows the source argument through its product identity.
`shortcut_cycle_product_real_of_traversal` casts the rational equality to the
reals, using `Rat.cast_prod`; it introduces no numerical approximation.
`shortcut_cycle_log_sum_of_traversal` applies `Real.log_prod`, `Real.log_div`,
and `Real.log_pow`, with nonzero factors proved from positivity. Finite sum
comparison, `Real.log_le_log`, and `Real.log_lt_sub_one_of_pos` supply the
analytic bounds. The power comparison uses finite product order before casting
to the naturals. It does not consume L2's additive cycle equation or its
preexisting cycle-bracket theorem. The positivity-interface bridge additionally
uses L2's `iterate_collatzTZ_pos`, already consumed by the retained traversal
fragment.

These theorems are conditional statements about actual positive shortcut
traversals. They assert neither the existence of another positive cycle nor
a transport of the log bounds to a charter-map traversal. The minimum
definition also makes sense at n=0, but both principal theorems retain n>0
through `IsNonzeroTCycleTraversal`. The subsequent modules consume these same
interfaces to prove clauses (iii)–(v).

## Real approximation: clause (iii)

[Approximation.lean](Approximation.lean) divides the retained logarithmic
chain by positive `(k : ℝ) * Real.log 2`:

```lean
theorem shortcut_positive_cycle_approximation_of_traversal (X : ℕ → ℤ) (n k : ℕ)
    (h : IsNonzeroTCycleTraversal X n)
    (hk : shortcutTraversalOddCount X n = k)
    (hkpos : 0 < k) (hpos : ∀ j ≤ n, 0 < X j) :
    0 < (n : ℝ) / k - Real.logb 2 3 ∧
      (n : ℝ) / k - Real.logb 2 3 <
        1 / (3 * (shortcutTraversalMin X n : ℝ) * Real.log 2)
```

| Prose clause (iii) | Formal correspondence |
| --- | --- |
| `log_2 3` | Mathlib's `Real.logb 2 3` is defined as `Real.log 3 / Real.log 2`. |
| `n/k` and its error | The explicit real cast of n makes this real division; k is the actual natural odd-step count cast to the reals. |
| Division by `k log 2` | `hkpos` and `Real.log_pos` prove the denominator positive. Field algebra identifies the resulting quotient with the displayed error. |
| Strict lower and upper bounds | The first strict inequality of (ii) gives the positive quotient. Its middle non-strict comparison followed by its final strict comparison supplies the strict upper bound after division. |
| Minimum denominator | The retained attained minimum is positive by `shortcutTraversalMin_pos`. The canceled upper expression is exactly `1 / (3 * x_min * log 2)`. |

Only the positive-cycle log API and real field/order laws are needed here.
All finite-prefix, rotation, repeated-traversal, and count conventions remain
those of (i)–(ii).

## Literal convergents: clause (iv)

[Convergents.lean](Convergents.lean) states the precise window as a non-strict
real inequality and concludes an equality in the rationals:

```lean
theorem shortcut_positive_cycle_convergent_of_traversal (X : ℕ → ℤ) (n k : ℕ)
    (h : IsNonzeroTCycleTraversal X n)
    (hk : shortcutTraversalOddCount X n = k)
    (hkpos : 0 < k) (hpos : ∀ j ≤ n, 0 < X j)
    (hwin : 2 * (k : ℝ) ^ 2 ≤
      3 * (shortcutTraversalMin X n : ℝ) * Real.log 2) :
    ∃ j : ℕ, (n : ℚ) / k = (Real.logb 2 3).convergent j
```

The simpler sufficient condition has the same conclusion and preceding
hypotheses, with the final hypothesis replaced by:

```lean
(hsq : (k : ℤ) ^ 2 ≤ shortcutTraversalMin X n)
```

Its declaration is `shortcut_positive_cycle_convergent_of_square_le_min`.
The integer square is the prose's k²; casting it to the reals preserves its
value. `two_lt_three_mul_log_two` proves `2 < 3 * Real.log 2` from Mathlib's
kernel-proved rational bound `Real.log_two_gt_d9`, supplied by
`Mathlib.Analysis.Complex.ExponentialBounds`. Multiplication by the positive
minimum proves the exact window from the simpler condition. This is an exact
proof from a certified enclosure, with no floating-point logarithm evaluation.

| Prose clause (iv) | Formal correspondence |
| --- | --- |
| Exact window `2 k² ≤ 3 x_min log 2` | `hwin` uses that comparison verbatim, including its non-strict endpoint. The strict error from (iii) remains strict after the reciprocal comparison. |
| A possibly unreduced traversal ratio | Set `q = (n : ℚ) / k`. `shortcut_ratio_den_dvd` uses `Rat.den_dvd` and `Rat.divInt_eq_div` to show `q.den ∣ k`; `shortcut_ratio_den_le` derives `q.den ≤ k` from k > 0. |
| Passing to lowest terms | A rational already has a reduced denominator. `Rat.den_pos` proves it positive, and squaring `q.den ≤ k` gives `1/(2 k²) ≤ 1/(2 q.den²)`. Reduction therefore loosens the threshold. No coprimality or `q.den = k` premise is added. |
| The Legendre distance | Positivity of the approximation error gives `|log_2 3 - n/k| = n/k - log_2 3`. Real casts commute with the rational quotient. |
| Literal convergent equality | `shortcut_ratio_eq_convergent_of_abs_lt` invokes `Real.exists_rat_eq_convergent` for the rational q, giving `∃ j, q = (Real.logb 2 3).convergent j` in ℚ. |

The exact pinned Mathlib interfaces are:

```lean
Real.exists_rat_eq_convergent :
  ∀ {ξ : ℝ} {q : ℚ}, |ξ - (q : ℝ)| < 1 / (2 * (q.den : ℝ) ^ 2) →
    ∃ j, q = ξ.convergent j

Real.exists_convs_eq_rat :
  ∀ {ξ : ℝ} {q : ℚ}, |ξ - (q : ℝ)| < 1 / (2 * (q.den : ℝ) ^ 2) →
    ∃ j, (GenContFract.of ξ).convs j = (q : ℝ)
```

The first is the interface consumed by the proof. `Real.convergent` has type
`ℝ → ℕ → ℚ`; Mathlib's `Real.convs_eq_convergent` proves that its real cast
equals `(GenContFract.of ξ).convs j`. The author checks exercise that bridge.
Neither Legendre interface requires an irrationality or coprimality assumption
on its inputs. The dependency is fixed by the project's
[Mathlib lock](../../../lake-manifest.json).

The source proof cites Khinchin's Theorem 19 for the same implication direction.
Its [source card](../../../../collatz/library/khinchin_continued_fractions/theorem_19.md)
records that the statement was checked and the proof was not read. The Lean
construction uses Mathlib's kernel proof of Legendre, not a proof inferred from
that source card. It asserts neither the converse of Legendre nor equality
between the reduced denominator and the traversal count.

## Negative cycles: clause (v)

[Negative.lean](Negative.lean) keeps the actual traversal and count equality,
and adds only the source's negative-prefix hypothesis:

```lean
theorem shortcut_negative_cycle_of_traversal (X : ℕ → ℤ) (n k : ℕ)
    (h : IsNonzeroTCycleTraversal X n)
    (hk : shortcutTraversalOddCount X n = k)
    (hneg : ∀ j ≤ n, X j ≤ -1) :
    0 < k ∧
      (∀ j ∈ shortcutTraversalOddPositions X n,
        (0 : ℝ) < 1 + 1 / (3 * (X j : ℝ)) ∧
          1 + 1 / (3 * (X j : ℝ)) < 1) ∧ (2 : ℕ) ^ n < 3 ^ k
```

| Prose clause (v) | Formal correspondence |
| --- | --- |
| All displayed values at most -1 | `hneg` quantifies only over `j ≤ n`. The proved `negative_iff_start` and `negative_iff_before_return` interfaces identify it with a negative start and with negativity before the closing endpoint, respectively. The tail remains free. |
| A nonempty product | `IsNonzeroTCycleTraversal.oddCount_pos` derives the positive actual odd count from L2's `oddStepsZ_pos_of_periodic`, using the retained return and count bridges. The count equality then gives k > 0. There is no new positive-count or nonempty-product input. |
| Each factor in (0,1) | `shortcut_negative_factor_bounds` proves the stronger rational bracket `[2/3,1)` for every integer x ≤ -1. The negative denominator is justified before reversing the division comparison. The proof transports positivity and the strict upper bound separately to the reals. |
| `2^n < 3^k` | The nonempty rational product of positive factors below 1 is below 1. Rewriting by clause (i) and multiplying by positive `3^k` gives the rational power comparison, then a cast gives the displayed ℕ comparison. |

The count derivation consumes L2's actual-traversal consequence (a); its proof
uses the additive cycle equation to rule out zero odd steps. This dependency
is additional to the step, count, and sign interfaces consumed by (i)–(ii).
The negative power comparison itself follows the source's multiplicative
argument through clause (i), rather than using L2's negative power theorem as
a replacement for the factor argument.

The source's statement that the positivity consequences do not transfer means
that the hypotheses for (ii)–(iv) fail and the factor and power signs reverse.
It does not assert that every negative cycle ratio fails to be a convergent.
The author checks prove that the negative fixed point's ratio 1 is the zeroth
convergent of `Real.logb 2 3`, while its power comparison is `2 < 3`.

## Author checks and verification

The [Standing paragraph on L3's page](../../../../collatz/theory/g0_cycles/L3_cycle_product_identity/_index.md)
records an earlier independent fresh-context whole-claim verification that
failed to refute the claim: 5n+1 stress with independent rational atanh
enclosures and certified convergent windows, an independent e² < 8
certification, re-derivation of the unreduced direction, the converse guard,
and the 3n-1 twin. That summary still does not identify the exact reviewed
inputs or link its primary assessment.

The separate [current fidelity record](../../../../collatz/theory/g0_cycles/L3_cycle_product_identity/evidence/verify/lean_fidelity/_index.md)
retains the independent examination by the examiner and the accepted distinct
grade by the separate Claude Fable 5.1 grader, both fresh-context and sealed,
and both filed on 2026-09-14.
The grade covers the shared scope, clauses (i)-(v), their consequence sentences
and their conjunction at the frozen subject. It retains the positive
hypotheses of (iii)-(iv), the traversal's multiplicities, and the reading of
negative nontransfer as loss of positive deductions, allowing negative
convergent ratios. The source bindings cover all eleven bare definition and
proposition bodies, including the five shared definitions that the generated
L3 statement hash does not unfold. The retained driver checks these identities
and runs the retained finite Python keeper and standalone Lean surface and
keeper. These checks do not substitute for the adopted revision's non-author
clean-checkout gate, which the
[promotion filing](../../../../collatz/theory/g0_cycles/L3_cycle_product_identity/evidence/verify/lean_fidelity/promotion/_index.md)
records together with the decision that warranted tier 2 at the time. The
correspondence account above remains author-written; the independent fidelity
finding does not supply the primary report that the earlier verification
lacks.

[AuthorChecks.lean](AuthorChecks.lean) contains exact kernel computations on
the positive cycle, its rotation, the negative cycles through -1, -5, and -17,
and repeated traversals. It exercises both public interfaces and rejects zero
starts, zero periods, a nonclosed step, and a wrong odd count. Additional
examples distinguish the identity from a product over distinct values, a wrong
factor denominator, and integer division. The small inputs are literal finite
fixtures or iterates of the defined map; no external generator or certificate
is needed. These finite checks supplement the universal proof.

[AuthorChecksPositive.lean](AuthorChecksPositive.lean) exercises both
clause-(ii) theorems on the finite positive prefix, its even-start rotation,
and a repeated traversal with n=4 and k=2. It computes the minimum and odd
positions exactly, checks that the minimum differs from the rotated start,
and admits the zero tail. A symbolic kernel equality on the positive fixture
rules out a strict middle comparison. Negative-cycle fixtures satisfy the
retained clause-(i) predicate, fail the positive-prefix hypothesis, and violate
the positive power comparison. A universal application transcribes the
step, closure, positivity, and count hypotheses explicitly and derives
nonzeroness from positivity. The imported clause-(i) checks also reject zero
periods and distinguish rational factors from integer division. These are
author fixtures, with no independent fidelity warrant. Their inputs are small
literal traversals; no generator, external certificate, or floating-point
logarithm computation is used.

[AuthorChecksCompletion.lean](AuthorChecksCompletion.lean) applies the
approximation theorem to the same base, rotation, and repeated prefixes. It
applies both convergent-window theorems on actual satisfying inputs, including
the equality `k² = x_min = 1` for the simpler condition. On the repeated
positive traversal n=4, k=2, the minimum is still 1: both sufficient windows
fail, although 4/2 equals the convergent 2 from the base fixture. The checks
prove both the failed window hypotheses and that rational equality, and
compute reduced denominators strictly smaller than the displayed counts.
A separate generic Legendre-interface fixture uses the unreduced ratio 6/4
and the real number 301/200 with nonzero error; it exercises denominator
reduction without claiming that this number or ratio describes a T-cycle.

The negative checks apply the theorem to the cycles through -1, -5, and -17,
the repeated traversal through -5, and the rotation
`-7 → -10 → -5 → -7` with a zero tail. They check the derived count, factor
range, reversed natural power comparison, the lower factor endpoint, failed
positive hypotheses, and incorrect counts. Imported author checks retain
zero-period, zero-start, and closure rejection probes. A prose-shaped universal
application explicitly transcribes all five clauses with finite step and
nonzero hypotheses; positivity and k > 0 are scoped only to (ii)–(iv).
These checks supplement the universal proofs and do not supply an independent
fidelity warrant. All fixtures are small literal values or defined iterates;
there is no generated certificate or external computation to reproduce.

From `lean/`, the focused author checks are:

```sh
lake build Collatz.G0Cycles.L3_CycleProductIdentity.AuthorChecks
lake build Collatz.G0Cycles.L3_CycleProductIdentity.AuthorChecksPositive
lake build Collatz.G0Cycles.L3_CycleProductIdentity.AuthorChecksCompletion
```

The full kernel build and universal axiom audit are:

```sh
lake build
lake exe audit --check
```

The manifest records these modules and the L3 statement/claim surface. It is
generated by `lake exe audit --emit` after the full build when that surface or
the module list changes.
Compilation and axiom hygiene do not independently establish correspondence
with the prose; the account above and the consumed definition bodies remain
part of what a reader must inspect.
