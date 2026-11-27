---
name: research/g0_cycles/shared_integer_values/cyclic_transport
desc: >-
  A shared-value cycle attack using affine subset order and selective
  full-lap transport, with exact certificates, failed stronger variants,
  and an open uniform two-lap supplier.
tags: []
sources: []
created: 2026-10-27T09:00:21Z
updated: 2026-10-27T12:01:00Z
---

# research/g0_cycles/shared_integer_values/cyclic_transport

[[research/g0_cycles/shared_integer_values/_index|..]]

[[research/g0_cycles/shared_integer_values/cyclic_transport/evidence/_index|evidence/]]: Exact replay of affine transport certificates, finite placement obstructions, supplier tests, relation failures and literal controls.

[[research/g0_cycles/shared_integer_values/cyclic_transport/failed_routes|failed_routes]]: Exact limits of the tested cyclic relation module, local templates, vanishing sums, label factors, same-label recurrence and domain coupling.

[[research/g0_cycles/shared_integer_values/cyclic_transport/finite_tests|finite_tests]]: Exact finite support for the open two-lap supplier, sparse all-valuation absences, and complete algorithms with explicitly bounded scope.

***

The target is that every positive shortcut-Collatz periodic point is 1
or 2 (L526). A nontrivial source would give a connected cyclic list of
distinct odd integers y_i>1 and literal rows
3y_i+1=2^e_i y_(i+1). The same y_i must occur in its incoming
and outgoing row. Rational closed sources and changed-forcing integer
cycles calibrate constructions; separately integral edges cannot replace
this shared-value requirement.

The [[research/g0_cycles/shared_integer_values/adaptive_arity/_index|adaptive
prefix argument]] supplies a zero-or-detector alternative. Its proved
[[theory/g0_cycles/L2187_adaptive_prefix_alternative/_index|L2187]] removes
the zero branch when the reduced denominator q exceeds a prefix slope
bound H, leaving every integer source in q<=H. The present construction
uses affine signs to guarantee nonvanishing for selected comparisons,
and actual closed laps to change those signs while preserving the value.
It does not yet supply such a comparison uniformly in that branch.

## Whole-target sketch and standing

1. **Held:** a hypothetical nontrivial positive integer cycle supplies
   the literal rows, one shared value at each vertex and exact closure.
2. **Proved at author standing:** pull actual prefix occurrences back
   to one positive anchor. A subset becomes a point (U,V), its slope
   and unit forcing numerator. Strict coordinatewise comparison gives
   a nonzero positive value. [[theory/g0_cycles/L2480_selective_lap_cone/_index|L2480]]
   supplies the construction and its selective full-lap interval.
3. **Open supplier [GAP 1]:** force some comparable pair with value
   in (0,1), or a comparable smooth-congruent pair with subunit core,
   using the same closed literal-unit source. Exact zeros must remain
   in the domain; an independent reason must produce a new nonzero gap.
   [[theory/g0_cycles/L2483_two_lap_cone_supplier/_index|L2483]] is a
   precise existential two-lap version, not a proved intermediate step.
4. **Proved consumer:** a strict subunit-core combination of the same
   integer values is impossible. This contradicts the hypothetical
   source and would prove the target if the supplier were established.

No whole-target proof, independent tier or strictly weaker keystone is
claimed. The rational supplier is at least as strong as the integer-cycle
target on the required domain. The conditional transport results do not
resolve the exact-zero branch.

## The construction to continue

With prefix sums S_j, set
u_j=3^j 2^(S-S_j), v_j=B_j 2^(S-S_j), where
B_(j+1)=3B_j+2^S_j and S=S_(r-1). Then
2^S y_j=u_j y_0+v_j. The subset point set carries the partial
order U increasing, V nondecreasing. A comparable pair has a strictly
positive value gap, without deleting any exact-zero pairs beforehand.

Put Q=2^E,P=3^K,D=Q-P,N=D y_0. The next actual copy of a
prefix point is governed by the closed affine operator
(a,b) -> ((P/Q)a,b+(D/Q)y_0 a). Selecting occurrences to move
one lap changes a folded comparison by

```text
U_mix = Q U_0 - D U_L,
V_mix = Q V_0 + N U_L,
-Q V_0/N <= U_L < Q U_0/D   exactly when U_mix>0,V_mix>=0.
```

This is the concrete matching-dependent subset-sum problem: the allowed
U_L are signed sums of actual occurrence slopes. At x=0 the interval
is empty. At x>0 it has positive width but its permitted discrete slope
set may miss it. The missing input is a global order or interval-transversal
estimate that supplies some nonzero small gap from the full two-lap set.
No such estimate is available for the q<=H branch.

[[theory/g0_cycles/L2481_cyclic_cone_completion/_index|L2481]] proves that
every already positive integer-coefficient comparison has a cone
representation after sufficiently many common full-lap delays at a
suitable phase. It preserves its value and coefficients. This is useful
localization, but it cannot create a strict arithmetic certificate from
zero, or bound the required laps by two.

## Tested repairs and their consequence

The [[theory/g0_cycles/L2482_universal_two_lap_placement/_index|universal
supplied-comparison variant]] is false: a four-state source has a positive
5/47 comparison for which all 96 two-lap placements fail. Three laps
repair it, while another comparison on the same source succeeds in two.
The existential quantifier in GAP 1 survives this test.

The [[theory/g0_cycles/L2480_selective_lap_cone/certificates|retained
certificates]] construct strict comparisons on the small-denominator
ten-state and seventeen-state exact-zero fixtures. On the 15,601-state
source, an eight-occurrence comparison has folded forcing -98429609;
selective placement on two laps makes both coefficients positive while
preserving a value strictly between 5683427841/10^10 and
5683427842/10^10. This is a genuine use of closed selective placement,
although that rational source was already rejected by L2187.

The [[research/g0_cycles/shared_integer_values/cyclic_transport/finite_tests|finite
searches]] also show why whole-chain surplus is unnecessarily strong and
why restricting each subset to three terms fails at two hard phases of
the long fixture. Increasing arity and using selective laps repairs those
tested restrictions; it is not a universal arity bound.

## Controls and integrality

The controls are the 3x-1 cycles through 5 and 17, the 5x+1 cycles
through 13 and 17, the offset-59 cycle, and the offset-5, offset-47 and
offset-499 integer clearings. The ordinary 27 transient tests purely
local claims. All survive the exact cone searches at their stated finite
supports. With negative forcing the forcing order reverses and a
positive cycle has rho>1. With changed positive forcing the order is
unchanged but numerical widths scale. Multiplier five changes the digit
vectors while preserving the positive-forcing conditional consumer.

Consequently neither positivity nor the closed operator alone supplies
the missing distinction. A successful estimate must use multiplier three
and the full positive unit. The final contradiction uses a linear
combination of one ordinary integer cycle, not a rational density,
2-adic orbit, or separately integral matching.

## Remaining alternatives and exact failures

The [[research/g0_cycles/shared_integer_values/cyclic_transport/failed_routes|failure
analysis]] records the relation module's limited conclusion, negative
affine roots of the local templates, integer transient lifts, degenerate
vanishing sums, label factors, signed same-label recurrence and exact
pullback-domain coupling. The domain construction really enforces the
same incident integer, but a uniform narrow-domain supplier remains open.
The signed same-label construction does not supply a second recurrent
component even on the four-state rational source at any height.

The two-lap interval/order supplier remains open, with its existential
quantifier intact and exact zeros retained. The unrestricted finite-lap
version is characterized by [[theory/g0_cycles/L2484_finite_lap_denominator_equivalence/_index|L2484]]:
it exists exactly when q>1, so unrestricted placement cannot supply
arithmetic nonintegrality. This is not an equivalence for the two-lap
claim and not a universal obstruction to unit-specific methods.

The [[research/g0_cycles/shared_integer_values/cyclic_norms/_index|cyclic norm
sketch]] retains a different affine forcing term around all actual
phases. Its nonzero consumer is proved; a uniform strict divisor estimate
remains the missing source-exclusion link.
