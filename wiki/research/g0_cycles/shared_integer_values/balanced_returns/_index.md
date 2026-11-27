---
name: research/g0_cycles/shared_integer_values/balanced_returns
desc: >-
  Balanced closure reduction, finite anchored certificates and literal global returns, with the integer unit-entry supplier open.
tags: []
sources: []
created: 2026-10-27T15:00:00Z
updated: 2026-10-27T17:23:23Z
---

# research/g0_cycles/shared_integer_values/balanced_returns

[[research/g0_cycles/shared_integer_values/_index|..]]

[[research/g0_cycles/shared_integer_values/balanced_returns/evidence/_index|evidence/]]: Exact replay of legal returns, bounded stabilized orbits, prime-power controls and complete rational height windows.

[[research/g0_cycles/shared_integer_values/balanced_returns/examples|examples]]: Exact literal returns, additive norm repair, stabilized gcds, prime-power controls and complete finite failure domains.

***

The target is that every positive shortcut-Collatz periodic point is
one or two. A hypothetical nontrivial cycle supplies a primitive list
of odd integers y_i>=3 and the same cyclic rows
3*y_i+1=2^e_i*y_(i+1), e_i>=1, including exact return.
Put K=len(e), E=sum(e), D=2^E-3^K, S_i=sum_(j<i)e_j,
P_e(X)=sum_i 2^S_i*X^(K-1-i), N=P_e(3), g=gcd(D,N).
Then y_0=N/D and 3^K<2^E<4^K.

Rotate at a minimum of KS_i-Ei and set

```text
T_i=ceil(Ei/K), epsilon_i=T_(i+1)-T_i,
q_i=S_i-T_i>=0, f_i=2^q_i, x_i=2^q_i*y_i,
(Mx)_i=2^epsilon_i*x_(i+1)-3*x_i=f_i.
```

All coordinates refer to one connected source. Subtracting an integer
column combination changes its actual quotient to x-u. This supplies
an additive operation beyond a multiplicative change of norm and
beyond separate local relations. Maximum-value rotation is not the
normalization: [[theory/g0_cycles/L2503_maximum_phase_discrepancy/_index|L2503]] gives its exact failure.

## Whole-target sketch and the missing input

1. **Held reduction.** A nontrivial integer cycle supplies the above
   primitive minimum-three word with g=D. Conversely, g=D on such
   a word makes every phase an odd positive integer: transport
   propagates divisibility, and the positive labels are the actual
   valuations. Therefore g<D on all these words is equivalent to
   the target; it is not a weaker keystone.
2. **Proved construction, [[theory/g0_cycles/L2494_balanced_closure_stabilization/_index|L2494]].** Legal closure-column
   reduction terminates in bounded forcing. Stabilized doubling
   gives a finite orbit. Its eventual period is the order of two
   modulo the reduced source denominator, so its eventual output
   alone cannot supply an independent nonintegrality theorem.
3. **Proved arithmetic consumer, [[theory/g0_cycles/L2495_anchored_stabilized_norm_consumer/_index|L2495]].** Combining
   the neutral norms along that orbit with a nonzero added anchor
   gives a positive certificate C_stab divisible by g, hence by D
   on an integer source. A finite strict prefix bound suffices.
4. **Proved descent consumer, [[theory/g0_cycles/L2496_literal_global_return/_index|L2496]].** A global
   nonnegative integer odometer returning forcing to powers of
   two and keeping positive recovered labels produces another
   literal unit source, retaining ordinary integrality and every
   true closure prime power. If its minimum is at least three
   and its maximum decreases, it contradicts the choice of an
   integer cycle of least maximum. A repeated returned word can
   be reduced to its primitive component without changing values.
5. **[GAP 1] Integer unit entry.** Show that a hypothetical primitive
   integer unit input supplies either a strict certificate from
   step 3 or a smaller nontrivial literal return from step 4.
   No forcing-sensitive size estimate or global-odometer theorem
   establishes this. The uniform rational certificate version is
   [[theory/g0_cycles/L2500_strict_stabilized_norm_supplier/_index|L2500]], open. The integer-only universal return
   supplier is equivalent to the target by least-maximum descent
   and vacuity in the other direction; no weaker standing is claimed.
6. **Conditional conclusion.** Either supplied outcome excludes a
   least-maximum nontrivial integer cycle and proves the target.

The [[research/g0_cycles/shared_integer_values/balanced_returns/examples|exact instances]] include a legal eight-state return
whose neutral norm core drops from 661391129 to seven, below D=1631,
and a seventeen-state return at true closure primes whose maximum
decreases while its neutral norm increases. The constructors work
on actual closed sources. Neither example supplies GAP 1 uniformly.

## What the failures require of a repair

[[theory/g0_cycles/L2497_greatest_stable_nonliteral/_index|L2497]] shows that the greatest stable representative
can never have literal power-of-two forcing in this domain. Literal
returns therefore must be intercepted before complete stabilization.
[[theory/g0_cycles/L2505_nearest_halving_obstruction/_index|L2505]] rules out nearest halving; complete larger
componentwise correction windows are tested in the evidence.
[[theory/g0_cycles/L2498_rational_fixed_count_descent/_index|L2498]] proves a stronger rational obstruction:
the offset-five terminal seventeen-cycle has no smaller source of
the same counts and denominator, regardless of the algorithm.
An integer-specific input or a permitted count change is essential
to a universal descent repair of that rational assertion.

[[theory/g0_cycles/L2499_literal_height_norm_monotonicity/_index|L2499]] rules out maximum-only norm monotonicity.
[[theory/g0_cycles/L2501_three_swap_neutral_bound/_index|L2501]] refutes the three-disjoint-swap norm bound,
[[theory/g0_cycles/L2502_stable_literal_neutral_bound/_index|L2502]] refutes the stable-literal single-norm bound,
and [[theory/g0_cycles/L2504_bounded_christoffel_conjugates/_index|L2504]] supplies arbitrarily large rational
minimum-three sources with a bounded individual conjugate. None
rules out a coupled estimate using the original integer unit entry.

The next useful link is a quantitative theorem coupling initial
powers of two, their positive-label differences and the quotient
heights before stabilization, sufficient for one of steps 3 and 4.
The actual global return and anchored-gcd constructions have exact
first tests; repeated census data or mere identification of g does
not provide this missing theorem.

The [[research/g0_cycles/shared_integer_values/paired_anchors/_index|paired-anchor construction]]
retains both changed-state upper anchors or adds a nonzero lower-degree
anchor. It repairs the primitive thirty-six-state neutral-zero fixture
with two stable observations or one pair of opposite-degree anchors.
L2508 and L2509 state the resulting strict suppliers, both open.
L2506 bounds the dyadic transient by two steps for positive unit entry;
the sharp example shows why the first observations still matter.
Neither a general stable-box estimate nor an arbitrary-root paired
bound survives its exact test, so these repairs retain the normalized
primitive literal entry explicitly.

The [[research/g0_cycles/shared_integer_values/cyclic_norms/_index|cyclic added-norm route]]
retains its distinct supplier L2490 and derivative forcing L2489.
The [[research/g0_cycles/shared_integer_values/cyclic_transport/_index|two-lap route]]
and its existential L2483 also remain open. These are not closed by
unrestricted denominator characterizations.

## Integrality and controls

The integral consumer uses this same closed source and the ordinary
integer quotient x. It uses neither rational density nor a separately
integral matching. Physical forcing c gives f=c*2^q, and every row,
derivative and resultant retains c. Offset-five, offset-47, offset-59
and the surplus-nineteen offset-125 clearing survive. The signed
cycles through five and seventeen lie outside positive dissipation;
the multiplier-five cycles are checked with their actual multiplier.
The ordinary 27 transient and the packet of origin 65 fail the closing
identity and do not enter either consumer. All new claims retain
author standing; the target and both uniform suppliers are open.
