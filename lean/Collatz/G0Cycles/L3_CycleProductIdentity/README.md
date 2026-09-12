# L3 clauses (i)–(ii): cycle product and positive bounds

This fragment proves the rational telescoping product identity and the
positive-cycle inequalities in
[L3's clauses (i) and (ii)](../../../../collatz/theory/g0_cycles/L3_cycle_product_identity/_proof.md).
For a shortcut traversal on nonzero integers,
`x₀, …, xₙ = x₀`, with n steps and k odd steps, it proves

\[
\frac{2^n}{3^k}
  = \prod_{\substack{0\leq j<n\\x_j\text{ odd}}}
      \left(1+\frac{1}{3x_j}\right).
\]

The kernel scope is **clauses (i) and (ii)**. Clause (ii) additionally assumes
that every displayed value is positive and that k ≥ 1; its full logarithmic
chain is stated below. L3's approximation form, Legendre convergent window,
and negative-cycle inequalities in clauses (iii)-(v) are outside this fragment.
The declarations live in plain `namespace Collatz`; there is no L3 statement/claim triple or
independent fidelity-audit file. This author-written correspondence account
and the author checks confer no independent verification tier.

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
a transport of the log bounds to a charter-map traversal. The new minimum
definition also makes sense at n=0, but both principal theorems retain n>0
through `IsNonzeroTCycleTraversal`. The results remain a fragment of L3:
clauses (iii)-(v) have no kernel conclusion here.

## Author checks and verification

The accessible examination basis is the
[Standing paragraph on L3's page](../../../../collatz/theory/g0_cycles/L3_cycle_product_identity/_index.md)
and the source proof. Standing records an independent fresh-context whole-claim
refutation campaign that failed to refute clauses (i)-(v): 5n+1 stress with
independent rational atanh enclosures and certified convergent windows, an
independent e² < 8 certification, re-derivation of the unreduced direction,
the converse guard, and the 3n-1 twin. This citation reports the page's retained
summary, which does not identify the exact reviewed inputs or link the primary
assessment. It does not assert an independent audit of the declarations in this
directory, nor extend their kernel scope to clauses (iii)-(v).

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

From `lean/`, the focused author checks are:

```sh
lake build Collatz.G0Cycles.L3_CycleProductIdentity.AuthorChecks
lake build Collatz.G0Cycles.L3_CycleProductIdentity.AuthorChecksPositive
```

The full kernel build and universal axiom audit are:

```sh
lake build
lake exe audit --check
```

The manifest records these modules, without an L3 claim row. It is generated
by `lake exe audit --emit` after the full build when the module list changes.
Compilation and axiom hygiene do not independently establish correspondence
with the prose; the account above and the consumed definition bodies remain
part of what a reader must inspect.
